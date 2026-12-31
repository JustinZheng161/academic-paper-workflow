# =========================================================================================
# ====================================== 1. 环境设置 =======================================
# =========================================================================================
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as mpatches
import pandas as pd
import matplotlib
import colorsys
import matplotlib.colors as mcolors
matplotlib.rcParams['pdf.fonttype'] = 42
matplotlib.rcParams['ps.fonttype'] = 42
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']
plt.rcParams['axes.unicode_minus'] = False
# =========================================================================================
# ======================================2.颜色库=======================================
# =========================================================================================
COLOR_SCHEMES = {
    1: {
        'Driving': ('#D8BDC6', '#C69BA6', '#C69BA6'),
        'Pressure': ('#AED4F2', '#86B7E3', '#2E75B6'),
        'State': ('#EACFB4', '#DE9E68', '#C67E3F'),
        'Impact': ('#FCE5B1', '#FFD26F', '#EAA816'),
        'Response': ('#C8D1A3', '#8E9E44', '#788836')
    },
    2: {
        'Driving': ('#D1E5F0', '#92C5DE', '#2166AC'),
        'Pressure': ('#92C5DE', '#4393C3', '#053061'),
        'State': ('#FDDBC7', '#F4A582', '#B2182B'),
        'Impact': ('#D6604D', '#B2182B', '#67001F'),
        'Response': ('#F7F7F7', '#D1D1D1', '#525252')
    },
    3: {
        'Driving': ('#FEE5D9', '#FCAE91', '#CB181D'),
        'Pressure': ('#FCAE91', '#FB6A4A', '#A50F15'),
        'State': ('#FB6A4A', '#DE2D26', '#67000D'),
        'Impact': ('#FFEDA0', '#FEC44F', '#993404'),
        'Response': ('#FEC44F', '#FE9929', '#662506')
    },
    4: {
        'Driving': ('#E5F5E0', '#A1D99B', '#31A354'),
        'Pressure': ('#C7E9C0', '#74C476', '#006D2C'),
        'State': ('#A1D99B', '#41AB5D', '#00441B'),
        'Impact': ('#F7FCB9', '#ADDD8E', '#238443'),
        'Response': ('#D9F0A3', '#78C679', '#005A32')
    },
    5: {
        'Driving': ('#EFEDF5', '#BCBDDC', '#756BB1'),
        'Pressure': ('#DADAEB', '#9E9AC8', '#54278F'),
        'State': ('#BCBDDC', '#807DBA', '#3F007D'),
        'Impact': ('#FDE0DD', '#FA9FB5', '#C51B8A'),
        'Response': ('#FCC5C0', '#F768A1', '#7A0177')
    },
    6: {
        'Driving': ('#E0F3DB', '#A8DDB5', '#43A2CA'),
        'Pressure': ('#CCEBC5', '#7BCCC4', '#0868AC'),
        'State': ('#A8DDB5', '#4EB3D3', '#084081'),
        'Impact': ('#7BCCC4', '#2B8CBE', '#084081'),
        'Response': ('#4EB3D3', '#0868AC', '#084081')
    },
    7: {
        'Driving': ('#E6D2C9', '#C5A99E', '#8E736A'),
        'Pressure': ('#CED9D6', '#A6B5B1', '#6E7D79'),
        'State': ('#D9D2E9', '#B7AECB', '#7A7191'),
        'Impact': ('#F2E2C4', '#D6C39F', '#9C8966'),
        'Response': ('#D3E0DC', '#ADC2BD', '#758A85')
    },
    8: {
        'Driving': ('#FF9999', '#FF0000', '#8B0000'),
        'Pressure': ('#99CCFF', '#0000FF', '#00008B'),
        'State': ('#99FF99', '#008000', '#006400'),
        'Impact': ('#FFFF99', '#FFFF00', '#8B8B00'),
        'Response': ('#FFCC99', '#FFA500', '#8B4500')
    },
    9: {
        'Driving': ('#F0F0F0', '#D9D9D9', '#595959'),
        'Pressure': ('#D9D9D9', '#BFBFBF', '#404040'),
        'State': ('#BFBFBF', '#A6A6A6', '#262626'),
        'Impact': ('#A6A6A6', '#8C8C8C', '#0D0D0D'),
        'Response': ('#8C8C8C', '#737373', '#000000')
    },
    10: {
        'Driving': ('#FFC0CB', '#FF69B4', '#C71585'),
        'Pressure': ('#98FB98', '#3CB371', '#2E8B57'),
        'State': ('#E0FFFF', '#87CEFA', '#4682B4'),
        'Impact': ('#FFFACD', '#F0E68C', '#BDB76B'),
        'Response': ('#E6E6FA', '#D8BFD8', '#8B008B')
    },
    11: {
        'Driving': ('#FFE4C4', '#DEB887', '#8B4513'),
        'Pressure': ('#F5DEB3', '#D2691E', '#A0522D'),
        'State': ('#FFDAB9', '#CD853F', '#8B4513'),
        'Impact': ('#EEE8AA', '#DAA520', '#B8860B'),
        'Response': ('#F0E68C', '#BDB76B', '#556B2F')
    },
    12: {
        'Driving': ('#E0FFFF', '#00CED1', '#008B8B'),
        'Pressure': ('#F0FFFF', '#5F9EA0', '#2F4F4F'),
        'State': ('#F5FFFA', '#66CDAA', '#2E8B57'),
        'Impact': ('#F0FFF0', '#90EE90', '#006400'),
        'Response': ('#F8F8FF', '#B0C4DE', '#4682B4')
    },
    13: {
        'Driving': ('#F8BBD0', '#F06292', '#880E4F'),
        'Pressure': ('#E1BEE7', '#BA68C8', '#4A148C'),
        'State': ('#D1C4E9', '#9575CD', '#311B92'),
        'Impact': ('#C5CAE9', '#7986CB', '#1A237E'),
        'Response': ('#B3E5FC', '#4FC3F7', '#01579B')
    },
    14: {
        'Driving': ('#FFCCBC', '#FF8A65', '#BF360C'),
        'Pressure': ('#FFE0B2', '#FFB74D', '#E65100'),
        'State': ('#FFECB3', '#FFD54F', '#FF6F00'),
        'Impact': ('#FFF9C4', '#FFF176', '#F57F17'),
        'Response': ('#DCEDC8', '#AED581', '#33691E')
    },
    15: {
        'Driving': ('#CFD8DC', '#90A4AE', '#37474F'),
        'Pressure': ('#B2DFDB', '#4DB6AC', '#004D40'),
        'State': ('#B3E5FC', '#4FC3F7', '#01579B'),
        'Impact': ('#E1F5FE', '#81D4FA', '#0277BD'),
        'Response': ('#ECEFF1', '#B0BEC5', '#455A64')
    },
    16: {
        'Driving': ('#D7CCC8', '#A1887F', '#4E342E'),
        'Pressure': ('#FFCCBC', '#FF8A65', '#D84315'),
        'State': ('#FFE0B2', '#FFB74D', '#EF6C00'),
        'Impact': ('#FFECB3', '#FFD54F', '#FF8F00'),
        'Response': ('#F0F4C3', '#DCE775', '#827717')
    },
    17: {
        'Driving': ('#E0F2F1', '#80CBC4', '#00695C'),
        'Pressure': ('#E8F5E9', '#A5D6A7', '#2E7D32'),
        'State': ('#F1F8E9', '#C5E1A5', '#558B2F'),
        'Impact': ('#F9FBE7', '#E6EE9C', '#827717'),
        'Response': ('#FFFDE7', '#FFF59D', '#F9A825')
    },
    18: {
        'Driving': ('#EDE7F6', '#B39DDB', '#512DA8'),
        'Pressure': ('#F3E5F5', '#CE93D8', '#7B1FA2'),
        'State': ('#F8BBD0', '#F48FB1', '#AD1457'),
        'Impact': ('#E1BEE7', '#BA68C8', '#6A1B9A'),
        'Response': ('#D1C4E9', '#9575CD', '#4527A0')
    },
    19: {
        'Driving': ('#EFEBE9', '#BCAAA4', '#5D4037'),
        'Pressure': ('#D7CCC8', '#A1887F', '#4E342E'),
        'State': ('#BCAAA4', '#8D6E63', '#3E2723'),
        'Impact': ('#A1887F', '#6D4C41', '#3E2723'),
        'Response': ('#8D6E63', '#5D4037', '#3E2723')
    },
    20: {
        'Driving': ('#FCE4EC', '#F06292', '#880E4F'),
        'Pressure': ('#E0F7FA', '#4DD0E1', '#006064'),
        'State': ('#F3E5F5', '#CE93D8', '#4A148C'),
        'Impact': ('#E8EAF6', '#7986CB', '#1A237E'),
        'Response': ('#E0F2F1', '#4DB6AC', '#004D40')
    },
    21: {
        'Driving': ('#E8DAEF', '#AF7AC5', '#6C3483'),
        'Pressure': ('#D4E6F1', '#5499C7', '#1A5276'),
        'State': ('#D0ECE7', '#48C9B0', '#0E6251'),
        'Impact': ('#F9E79F', '#F4D03F', '#9A7D0A'),
        'Response': ('#F5CBA7', '#EB984E', '#873600')
    },
    22: {
        'Driving': ('#FADBD8', '#F1948A', '#922B21'),
        'Pressure': ('#EBDEF0', '#C39BD3', '#633974'),
        'State': ('#D6EAF8', '#85C1E9', '#2874A6'),
        'Impact': ('#D5F5E3', '#82E0AA', '#1E8449'),
        'Response': ('#FCF3CF', '#F7DC6F', '#9C640C')
    },
    23: {
        'Driving': ('#D7BDE2', '#884EA0', '#4A235A'),
        'Pressure': ('#A9CCE3', '#2980B9', '#154360'),
        'State': ('#A3E4D7', '#16A085', '#0B5345'),
        'Impact': ('#F9E79F', '#F1C40F', '#7D6608'),
        'Response': ('#F0B27A', '#E67E22', '#6E2C00')
    },
    24: {
        'Driving': ('#D6DBDF', '#85929E', '#2E4053'),
        'Pressure': ('#D1F2EB', '#76D7C4', '#117864'),
        'State': ('#E8F8F5', '#A2D9CE', '#148F77'),
        'Impact': ('#FEF9E7', '#F9E79F', '#9C8818'),
        'Response': ('#F4ECF7', '#D2B4DE', '#6C3483')
    },
    25: {
        'Driving': ('#FDEDEC', '#E6B0AA', '#943126'),
        'Pressure': ('#F5EEF8', '#D7BDE2', '#633974'),
        'State': ('#EAF2F8', '#AED6F1', '#21618C'),
        'Impact': ('#FEF5E7', '#F5CBA7', '#A04000'),
        'Response': ('#E9F7EF', '#ABEBC6', '#186A3B')
    },
    26: {
        'Driving': ('#F2D7D5', '#CD6155', '#641E16'),
        'Pressure': ('#EB984E', '#CA6F1E', '#6E2C00'),
        'State': ('#F7DC6F', '#D4AC0D', '#7D6608'),
        'Impact': ('#82E0AA', '#27AE60', '#145A32'),
        'Response': ('#85C1E9', '#3498DB', '#1B4F72')
    },
    27: {
        'Driving': ('#E8F6F3', '#1ABC9C', '#0E6655'),
        'Pressure': ('#EAFAF1', '#2ECC71', '#186A3B'),
        'State': ('#F4ECF7', '#9B59B6', '#512E5F'),
        'Impact': ('#FDEDEC', '#E74C3C', '#78281F'),
        'Response': ('#FEF9E7', '#F1C40F', '#7F8C8D')
    },
    28: {
        'Driving': ('#FDF2E9', '#DC7633', '#873600'),
        'Pressure': ('#F4D03F', '#B7950B', '#7D6608'),
        'State': ('#58D68D', '#28B463', '#1D8348'),
        'Impact': ('#5DADE2', '#2E86C1', '#1B4F72'),
        'Response': ('#AF7AC5', '#884EA0', '#5B2C6F')
    },
    29: {
        'Driving': ('#FCE4EC', '#F48FB1', '#880E4F'),
        'Pressure': ('#F3E5F5', '#CE93D8', '#4A148C'),
        'State': ('#E3F2FD', '#64B5F6', '#0D47A1'),
        'Impact': ('#E0F2F1', '#4DB6AC', '#004D40'),
        'Response': ('#FFF3E0', '#FFB74D', '#E65100')
    },
    30: {
        'Driving': ('#FFEBEE', '#EF5350', '#B71C1C'),
        'Pressure': ('#E8EAF6', '#7986CB', '#283593'),
        'State': ('#E0F7FA', '#4DD0E1', '#006064'),
        'Impact': ('#F1F8E9', '#AED581', '#33691E'),
        'Response': ('#FFFDE7', '#FFF176', '#F57F17')
    },
    31: {
        'Driving': ('#FFD1F5', '#FF40C6', '#8F0063'),
        'Pressure': ('#D1F5FF', '#00D0FF', '#006385'),
        'State': ('#EAFFD1', '#9DFF00', '#4A7500'),
        'Impact': ('#EBD1FF', '#9E40FF', '#4B008F'),
        'Response': ('#FFEFD1', '#FFB300', '#8F6200')
    },
    32: {
        'Driving': ('#CFD8DC', '#607D8B', '#263238'),
        'Pressure': ('#D7CCC8', '#8D6E63', '#3E2723'),
        'State': ('#C5CAE9', '#3F51B5', '#1A237E'),
        'Impact': ('#B2DFDB', '#009688', '#004D40'),
        'Response': ('#FFCCBC', '#FF5722', '#BF360C')
    },
    33: {
        'Driving': ('#D5DBDB', '#808B96', '#212F3C'),
        'Pressure': ('#D2B4DE', '#8E44AD', '#4A235A'),
        'State': ('#A9DFBF', '#229954', '#145A32'),
        'Impact': ('#FAD7A0', '#F39C12', '#7E5109'),
        'Response': ('#F5B7B1', '#C0392B', '#641E16')
    },
    34: {
        'Driving': ('#F9EBEA', '#D98880', '#922B21'),
        'Pressure': ('#EAFAF1', '#7DCEA0', '#196F3D'),
        'State': ('#EBF5FB', '#85C1E9', '#21618C'),
        'Impact': ('#FEF5E7', '#F0B27A', '#AF601A'),
        'Response': ('#F4ECF7', '#D7BDE2', '#5B2C6F')
    },
    35: {
        'Driving': ('#EAECEE', '#ABB2B9', '#2C3E50'),
        'Pressure': ('#EDBB99', '#DC7633', '#6E2C00'),
        'State': ('#F9E79F', '#F1C40F', '#9A7D0A'),
        'Impact': ('#A3E4D7', '#16A085', '#0E6251'),
        'Response': ('#D2B4DE', '#8E44AD', '#512E5F')
    },
    36: {
        'Driving': ('#FDEDEC', '#F1948A', '#B03A2E'),
        'Pressure': ('#F4F6F7', '#CACFD2', '#424949'),
        'State': ('#FCF3CF', '#F4D03F', '#9C640C'),
        'Impact': ('#D1F2EB', '#76D7C4', '#0B5345'),
        'Response': ('#D6EAF8', '#5DADE2', '#1B4F72')
    },
    37: {
        'Driving': ('#E8DAEF', '#C39BD3', '#6C3483'),
        'Pressure': ('#D4EFDF', '#58D68D', '#1D8348'),
        'State': ('#FAE5D3', '#E59866', '#873600'),
        'Impact': ('#D6DBDF', '#566573', '#17202A'),
        'Response': ('#EBDEF0', '#A569BD', '#5B2C6F')
    },
    38: {
        'Driving': ('#E0F7FA', '#26C6DA', '#006064'),
        'Pressure': ('#E1F5FE', '#29B6F6', '#01579B'),
        'State': ('#E3F2FD', '#42A5F5', '#0D47A1'),
        'Impact': ('#E8EAF6', '#5C6BC0', '#1A237E'),
        'Response': ('#EDE7F6', '#7E57C2', '#311B92')
    },
    39: {
        'Driving': ('#FFF8E1', '#FFCA28', '#FF6F00'),
        'Pressure': ('#FFF3E0', '#FFB74D', '#E65100'),
        'State': ('#FBE9E7', '#FF8A65', '#BF360C'),
        'Impact': ('#FFEBEE', '#E57373', '#B71C1C'),
        'Response': ('#F3E5F5', '#BA68C8', '#4A148C')
    },
    40: {
        'Driving': ('#F5EEF8', '#AF7AC5', '#512E5F'),
        'Pressure': ('#E8F8F5', '#73C6B6', '#0B5345'),
        'State': ('#FEF9E7', '#F8C471', '#9C640C'),
        'Impact': ('#FDEBD0', '#EDBB99', '#873600'),
        'Response': ('#D5F5E3', '#82E0AA', '#196F3D')
    },
    41: {
        'Driving': ('#E6EE9C', '#C0CA33', '#827717'),
        'Pressure': ('#C5E1A5', '#7CB342', '#33691E'),
        'State': ('#80CBC4', '#009688', '#004D40'),
        'Impact': ('#81D4FA', '#039BE5', '#01579B'),
        'Response': ('#9FA8DA', '#3949AB', '#1A237E')
    },
    42: {
        'Driving': ('#FFAB91', '#FF5722', '#BF360C'),
        'Pressure': ('#FFCC80', '#FF9800', '#E65100'),
        'State': ('#FFE082', '#FFC107', '#FF6F00'),
        'Impact': ('#FFF59D', '#FFEB3B', '#F57F17'),
        'Response': ('#C5E1A5', '#8BC34A', '#33691E')
    },
    43: {
        'Driving': ('#BCAAA4', '#795548', '#3E2723'),
        'Pressure': ('#EEEEEE', '#9E9E9E', '#212121'),
        'State': ('#B0BEC5', '#607D8B', '#263238'),
        'Impact': ('#FFCCBC', '#FF7043', '#BF360C'),
        'Response': ('#FFE0B2', '#FFB74D', '#E65100')
    },
    44: {
        'Driving': ('#CE93D8', '#AB47BC', '#6A1B9A'),
        'Pressure': ('#F48FB1', '#EC407A', '#880E4F'),
        'State': ('#EF9A9A', '#EF5350', '#B71C1C'),
        'Impact': ('#90CAF9', '#1E88E5', '#0D47A1'),
        'Response': ('#A5D6A7', '#4CAF50', '#1B5E20')
    },
    45: {
        'Driving': ('#80DEEA', '#00BCD4', '#006064'),
        'Pressure': ('#4DD0E1', '#00ACC1', '#006064'),
        'State': ('#26A69A', '#00897B', '#004D40'),
        'Impact': ('#D4E157', '#C0CA33', '#827717'),
        'Response': ('#FFEE58', '#FDD835', '#F57F17')
    },
    46: {
        'Driving': ('#B39DDB', '#673AB7', '#311B92'),
        'Pressure': ('#9FA8DA', '#3F51B5', '#1A237E'),
        'State': ('#64B5F6', '#2196F3', '#0D47A1'),
        'Impact': ('#4FC3F7', '#03A9F4', '#01579B'),
        'Response': ('#4DD0E1', '#00BCD4', '#006064')
    },
    47: {
        'Driving': ('#F8BBD0', '#E91E63', '#880E4F'),
        'Pressure': ('#E1BEE7', '#9C27B0', '#4A148C'),
        'State': ('#D1C4E9', '#673AB7', '#311B92'),
        'Impact': ('#C5CAE9', '#3F51B5', '#1A237E'),
        'Response': ('#BBDEFB', '#2196F3', '#0D47A1')
    },
    48: {
        'Driving': ('#CFD8DC', '#607D8B', '#263238'),
        'Pressure': ('#FFCDD2', '#E57373', '#B71C1C'),
        'State': ('#F8BBD0', '#F06292', '#880E4F'),
        'Impact': ('#E1BEE7', '#BA68C8', '#4A148C'),
        'Response': ('#D1C4E9', '#9575CD', '#311B92')
    },
    49: {
        'Driving': ('#FFE0B2', '#FF9800', '#E65100'),
        'Pressure': ('#FFECB3', '#FFC107', '#FF6F00'),
        'State': ('#FFF9C4', '#FFEB3B', '#F57F17'),
        'Impact': ('#DCEDC8', '#8BC34A', '#33691E'),
        'Response': ('#B2DFDB', '#009688', '#004D40')
    },
    50: {
        'Driving': ('#D7CCC8', '#795548', '#3E2723'),
        'Pressure': ('#C8E6C9', '#4CAF50', '#1B5E20'),
        'State': ('#B3E5FC', '#03A9F4', '#01579B'),
        'Impact': ('#E1BEE7', '#9C27B0', '#4A148C'),
        'Response': ('#FFCCBC', '#FF5722', '#BF360C')
    },
    51: {
        'Driving': ('#FFF9C4', '#FFEB3B', '#FBC02D'),
        'Pressure': ('#E1BEE7', '#AB47BC', '#7B1FA2'),
        'State': ('#B2EBF2', '#26C6DA', '#0097A7'),
        'Impact': ('#FFCCBC', '#FF7043', '#D84315'),
        'Response': ('#DCEDC8', '#AED581', '#689F38')
    },
    52: {
        'Driving': ('#F2F3F4', '#BDC3C7', '#7F8C8D'),
        'Pressure': ('#D7BDE2', '#AF7AC5', '#76448A'),
        'State': ('#A9CCE3', '#5DADE2', '#2874A6'),
        'Impact': ('#A3E4D7', '#48C9B0', '#117A65'),
        'Response': ('#F9E79F', '#F4D03F', '#B7950B')
    },
    53: {
        'Driving': ('#F8BBD0', '#EC407A', '#880E4F'),
        'Pressure': ('#D1C4E9', '#7E57C2', '#311B92'),
        'State': ('#C5CAE9', '#5C6BC0', '#1A237E'),
        'Impact': ('#FFCCBC', '#FF5722', '#BF360C'),
        'Response': ('#C8E6C9', '#66BB6A', '#2E7D32')
    },
    54: {
        'Driving': ('#D6EAF8', '#3498DB', '#1B4F72'),
        'Pressure': ('#D5DBDB', '#808B96', '#212F3C'),
        'State': ('#D4E6F1', '#5499C7', '#154360'),
        'Impact': ('#E8F8F5', '#1ABC9C', '#0E6251'),
        'Response': ('#FCF3CF', '#F1C40F', '#7D6608')
    },
    55: {
        'Driving': ('#EA80FC', '#AA00FF', '#4A148C'),
        'Pressure': ('#80D8FF', '#00B0FF', '#01579B'),
        'State': ('#B9F6CA', '#00E676', '#1B5E20'),
        'Impact': ('#FFFF8D', '#FFEA00', '#F57F17'),
        'Response': ('#FF80AB', '#FF4081', '#880E4F')
    },
    56: {
        'Driving': ('#D7BDE2', '#9B59B6', '#5B2C6F'),
        'Pressure': ('#A3E4D7', '#48C9B0', '#0E6251'),
        'State': ('#F9E79F', '#F4D03F', '#9A7D0A'),
        'Impact': ('#F5B7B1', '#E74C3C', '#78281F'),
        'Response': ('#AED6F1', '#3498DB', '#1B4F72')
    },
    57: {
        'Driving': ('#FAD7A0', '#F5B041', '#935116'),
        'Pressure': ('#A9DFBF', '#52BE80', '#1D8348'),
        'State': ('#D2B4DE', '#AF7AC5', '#633974'),
        'Impact': ('#AED6F1', '#5DADE2', '#21618C'),
        'Response': ('#F5CBA7', '#EB984E', '#873600')
    },
    58: {
        'Driving': ('#D0ECE7', '#73C6B6', '#117864'),
        'Pressure': ('#D6EAF8', '#85C1E9', '#2874A6'),
        'State': ('#D7BDE2', '#AF7AC5', '#6C3483'),
        'Impact': ('#FADBD8', '#F1948A', '#922B21'),
        'Response': ('#FCF3CF', '#F7DC6F', '#9A7D0A')
    },
    59: {
        'Driving': ('#E8F8F5', '#A3E4D7', '#148F77'),
        'Pressure': ('#FEF9E7', '#F9E79F', '#9C8818'),
        'State': ('#Fdedec', '#F5B7B1', '#943126'),
        'Impact': ('#F4ECF7', '#D2B4DE', '#5B2C6F'),
        'Response': ('#EBF5FB', '#AED6F1', '#1B4F72')
    },
    60: {
        'Driving': ('#F5EEF8', '#D7BDE2', '#633974'),
        'Pressure': ('#EAF2F8', '#A9CCE3', '#154360'),
        'State': ('#E8F6F3', '#A3E4D7', '#0E6655'),
        'Impact': ('#E9F7EF', '#A9DFBF', '#196F3D'),
        'Response': ('#FEF5E7', '#FAD7A0', '#A04000')
    }
}
SCHEME_ID = 1  #设置使用的配色方案
color_map = COLOR_SCHEMES.get(SCHEME_ID, COLOR_SCHEMES[1])  #获取配色方案
# =========================================================================================
# ======================================4. 颜色生成函数，生成渐变色=======================================
# =========================================================================================
def generate_shades(base_hex, n):
    #将十六进制颜色字符串转换为RGB元组
    rgb = mcolors.to_rgb(base_hex)
    #将RGB颜色模型转换为HLS模型色调, 亮度, 饱和度
    h, l, s = colorsys.rgb_to_hls(*rgb)
    #如果只需要生成1个颜色，直接返回原颜色
    if n == 1:
        return [base_hex]
    #调整饱和度
    s = min(1.0, s * 1.3)
    #最大亮度
    l_max = min(0.80, l * 1.05)
    #最小亮度
    l_min = max(0.2, l * 0.6)
    #生成n个在最大亮度和最小亮度之间均匀分布的数值
    lightness_levels = np.linspace(l_max, l_min, n)
    #用于存储生成的颜色
    colors = []
    #遍历每一个亮度级别
    for light in lightness_levels:
        #转回RGB
        r, g, b = colorsys.hls_to_rgb(h, light, s)
        #转回十六进制颜色字符串，并添加到列表中
        colors.append(mcolors.to_hex((r, g, b)))
    #返回包含渐变颜色的列表
    return colors
# =========================================================================================
# ======================================5.绘图函数======================================
# =========================================================================================
def plot_sunburst_chart(df):
    grouped = df.groupby('Subsystem (Inner)', sort=False)  #按照Subsystem列进行分组

    categories = grouped.first().index.tolist()  #获取分组后的内层类别并转换为列表
    inner_values = grouped['Subsystem Weight'].first().tolist()  #获取内层数值

    counts = grouped.size().tolist()  #获取每个分组包含的数量

    outer_labels = df['Indicator (Outer)'].astype(str).tolist()  #外层名称
    outer_values = df['Indicator Weight'].tolist()  #获取外层数据
    inner_colors = [color_map[cat][1] for cat in categories]  #内层颜色
    outer_colors = []  #外层颜色列表
    label_text_colors = []  #外层标签文字颜色列表
    #遍历每个类别
    for i, count in enumerate(counts):
        cat = categories[i]  #获取当前类别名称
        base_outer_color = color_map[cat][0]  #获取该类别对应的外层基础色
        wedge_shades = generate_shades(base_outer_color, count)  #根据数量生成渐变色列表
        outer_colors.extend(wedge_shades)  #将生成的渐变色添加到外层颜色列表
        label_text_colors.extend(wedge_shades)  #将生成的渐变色也用于标签文字颜色
    #创建画布
    fig, ax = plt.subplots(figsize=(10, 10))

    outer_radius = 1.0  #外层圆环的半径
    gap = 0.1 #内外层圆环之间的间隙
    inner_radius = outer_radius - 0.2 - gap  #内层圆环的半径

    start_angle = 90  #起始角度
    #绘制外层圆环
    wedges_out, _ = ax.pie(outer_values,  #数据
                           radius=outer_radius,  #半径
                           colors=outer_colors,  #颜色
                           startangle=start_angle,  #起始角度
                           counterclock=False,  #顺时针
                           #扇形属性
                           wedgeprops=dict(width=0.2,  #宽度
                                           edgecolor='w',  #边缘颜色
                                           linewidth=1.5))  #边缘线宽
    #绘制内层圆环
    wedges_in, _ = ax.pie(inner_values,  #数据
                          radius=inner_radius,  #内层半径
                          colors=inner_colors,  #颜色
                          startangle=start_angle,  #起始角度
                          counterclock=False,  #顺时针
                          #扇形属性
                          wedgeprops=dict(width=0.5,  #宽度
                                          edgecolor='w',  #边缘颜色
                                          linewidth=1.5))  #边缘线宽
    #遍历内层圆环的每一个扇形
    for i, w in enumerate(wedges_in):
        ang = (w.theta2 - w.theta1) / 2. + w.theta1  #扇形的中心角度
        rad_ang = np.deg2rad(ang)  #将角度转换为弧度

        r_label = inner_radius - 0.5 / 2  #内层标签显示的半径位置

        x = r_label * np.cos(rad_ang)  #标签x坐标
        y = r_label * np.sin(rad_ang)  #标签y坐标
        text_content = f"{categories[i]}\n{inner_values[i]:.2f}"  #文本内容
        #添加文本
        ax.text(x,  #x
                y,  #y
                text_content,  #文本内容
                ha='center',  #水平
                va='center',  #垂直
                fontsize=20,  #字体大小
                fontweight='bold',  #加粗
                color='black')  #字体颜色
    #注释框样式
    bbox_props = dict(boxstyle="square,pad=0.2",  #形状，内边距
                      fc="w",  #填充颜色
                      ec="none",  #无边框颜色
                      alpha=0)  #透明度
    #遍历外层圆环的每一个扇形
    for i, w in enumerate(wedges_out):
        ang = (w.theta2 - w.theta1) / 2. + w.theta1  #扇形的中心角度
        rad_ang = np.deg2rad(ang)  #将角度转换为弧度

        y = np.sin(rad_ang)  #计算单位圆上的y坐标
        x = np.cos(rad_ang)  #计算单位圆上的x坐标

        start_x = x * 1.001  #引导线起点的x坐标
        start_y = y * 1.001  #引导线起点的y坐标
        #根据x的正负号确定文本对齐方式
        horizontalalignment = {-1: "right", 1: "left"}[int(np.sign(x))]
        #文本标签的最终坐标位置
        xy_text = (x * 1.2, y * 1.2)

        label_str = f"{outer_labels[i]}\n{outer_values[i]:.2f}"  #构造文本
        #引导线
        arrow_props = dict(arrowstyle="-",  #样式
                           color=label_text_colors[i],  #颜色
                           linewidth=2,  #线宽
                           shrinkA=0,  #箭头起点
                           shrinkB=0)  #箭头终点
        #添加文本
        ax.annotate(label_str,  #文本
                    xy=(start_x, start_y),  #指向的点坐标
                    xytext=xy_text,  #文本放置的坐标
                    horizontalalignment=horizontalalignment,  #水平
                    verticalalignment="center",  #垂直
                    fontsize=16,  #字体大小
                    fontweight='bold',  #字体加粗
                    color=label_text_colors[i],  #字体颜色
                    arrowprops=arrow_props,  #箭头属性
                    bbox=bbox_props)  #文本框属性
    legend_patches = []  #初始化图例图块列表
    #遍历每个类别
    for i, cat in enumerate(categories):  # 遍历每个类别
        patch = mpatches.Patch(color=inner_colors[i], label=cat)  #创建对应颜色的图例色块
        legend_patches.append(patch)  #添加到图例列表
    #创建图例
    plt.legend(handles=legend_patches,  #图例图块
               loc='lower center',  #位置
               bbox_to_anchor=(0.5, -0.18),  #位置坐标
               ncol=5,  #列
               frameon=False,  #不显示图例边框
               prop={'weight': 'bold', 'size':22},#字体粗细、大小
               columnspacing=0.9,  #列间距
               handletextpad=0.1,  #色块和文字之间的距离
               labelspacing=0.5  #行间距
               )
    plt.axis('equal')  #设置坐标轴比例相等
    plt.tight_layout()  #自动调整子图参数
    #保存
    plt.savefig(fr"{SCHEME_ID}.png", dpi=300, bbox_inches='tight')
    plt.savefig(fr"{SCHEME_ID}.pdf", dpi=300, bbox_inches='tight')
# =========================================================================================
# ======================================6.执行部分======================================
# =========================================================================================
if __name__ == "__main__":
    data_file_path = fr"data.xlsx"  #文件路径
    df = pd.read_excel(data_file_path)  #读取数据
    #调用绘图函数
    plot_sunburst_chart(df)