# yusuf-tiryaki/clifford-forest-seg

## Resumen

Clifford forest segmentation es una red neuronal de grafos pequena (2,15 M de parametros en su variante mayor) desarrollada por Yusuf Tiryaki para segmentacion semantica de nubes de puntos LiDAR forestales. Clasifica cada punto de un escaneo en tres clases: suelo (ground), madera (wood, troncos y ramas) y hoja (leaf). El modelo emplea multivectores del algebra de Clifford Cl(3,0) como caracteristicas de punto y propaga mensajes entre puntos vecinos mediante el producto geometrico, de modo que las predicciones se leen de cantidades invariantes a rotaciones alrededor del eje vertical y a reflexiones en planos verticales.

La propuesta destaca por su eficiencia: con solo 2,15 M de parametros alcanza un mIoU de 85,6 en el conjunto de test de FOR-instanceV2, frente a los 17,5 M de ForestFormer3D (86,2 mIoU) o los modelos SegmentAnyTreeV2 y ForAINetV2, cuyos parametros no se reportan. Existe tambien una variante de 0,60 M de parametros y 8 192 puntos por bloque, apta para CPU. El modelo usa unicamente coordenadas (x, y, z), sin intensidad, color ni numero de retorno.

Es relevante ahora porque demuestra que la equivariancia geometrica explicita mediante algebras de Clifford permite competir con modelos mucho mas grandes en segmentacion de nubes de puntos, y porque su licencia MIT y su bajo coste computacional facilitan su uso en inventarios forestales y pipelines de teledeteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos con caracteristicas multivectoriales en el algebra de Clifford Cl(3,0) y paso de mensajes mediante producto geometrico |
| Parametros totales | 2,15 M (variante de 32 canales) / 0,60 M (variante de 16 canales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa bloques de 16 384 puntos (32 canales) u 8 192 puntos (16 canales) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | no disponible (modelo de vision 3D, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo es una red neuronal de grafos donde cada punto se representa como un multivector del algebra de Clifford Cl(3,0). Los puntos vecinos intercambian mensajes a traves del producto geometrico, y la capa de salida extrae las predicciones de componentes invariantes bajo rotaciones en torno al eje vertical y reflexiones en planos verticales. Esta construccion impone equivariancia geometrica de forma explicita, sin aumentos de datos rotacionales. La entrada es exclusivamente la nube de puntos (x, y, z en metros, con z hacia arriba); no se usan intensidad, color ni numero de retorno.

El entrenamiento se realizo sobre el split de entrenamiento de FOR-instanceV2 (48 parcelas) con seleccion en el split de validacion (17 parcelas). Se entrenaron 12 epocas en una unica GPU T4 (8,7 h para la variante de 32 canales y 2,3 h para la de 16), con optimizador AdamW, schedule coseno, muestreo de cilindros balanceado por clase y media movil exponencial de los pesos. En inferencia, la nube se voxeliza a 0,2 m y se cubre con cilindros verticales solapados de 4 m de radio cada 3 m; cada punto original recibe la etiqueta del punto de vóxel mas cercano.

## Capacidades

- Segmentacion semantica de nubes de puntos LiDAR forestales en tres clases: suelo (1), madera (2) y hoja (3).
- Equivariancia a rotaciones alrededor del eje vertical y a reflexiones en planos verticales, verificada empiricamente (el mIoU varia solo 0,04 puntos al rotar los cilindros de test).
- Procesamiento de nubes en formato PLY, LAS/LAZ, NPY o texto.
- Inferencia en CPU y GPU; la variante de 16 canales funciona en portatiles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision 3D).
- No separa arboles individuales: solo asigna etiquetas semanticas.

## Casos de uso

- Inventario forestal automatizado: el modelo etiqueta suelo, madera y hoja en escaneos LiDAR de drones o vehiculos, lo que permite estimar volumen de madera y cobertura foliar a partir de la proporcion de puntos de cada clase.
- Estimacion de biomasa y carbono: la separacion entre madera y hoja por punto facilita calcular fracciones de biomasa aerea en parcelas forestales con resolucion de centimetros.
- Monitorizacion de estructura de bosques: al distinguir troncos y ramas del follaje, se pueden derivar metricas de densidad de tallos y altura de copa sin necesidad de separacion de arboles individuales.
- Procesamiento en campo con hardware modesto: la variante de 16 canales (0,60 M de parametros) etiqueta una parcela de 16 x 16 m (273 000 puntos) en 6,8 min en una CPU Intel i5-8250U con 2 hilos y 1,6 GB de memoria, adecuada para dispositivos de borde.
- Pipelines de teledeteccion a gran escala: con licencia MIT y pesos de 0,60 M de parametros, el modelo se puede integrar en flujos automaticos que procesan cientos de parcelas LAS/LAZ en servidores sin GPU.
- Investigacion en aprendizaje geometrico profundo: sirve como referencia reproducible (codigo, paper y dataset publicos) para estudiar equivariancia mediante algebras de Clifford en tareas 3D.
- Control de calidad de nubes de puntos: la clasificacion suelo/madera/hoja permite filtrar puntos de vegetacion antes de generar modelos digitales del terreno.

## Benchmarks y rendimiento

Resultados en el conjunto de test de FOR-instanceV2 (29 parcelas, IoU % sobre los 70,1 M de puntos originales, evaluado una vez). Las filas de otros metodos provienen de los papers de ForestFormer3D y SegmentAnyTreeV2; esos metodos tambien separan arboles individuales, cosa que este modelo no hace.

| Metodo | Parametros | Ground | Wood | Leaf | mIoU |
|---|---|---|---|---|---|
| SegmentAnyTreeV2 (datos de entrenamiento v2) | no reportado | 98,8 | 71,4 | 94,2 | 88,2 |
| ForAINetV2_R16 | no reportado | 98,8 | 69,2 | 94,5 | 87,5 |
| ForestFormer3D | 17,5 M | 96,9 | 67,7 | 94,1 | 86,2 |
| OneFormer3D | no reportado | 97,8 | 63,1 | 93,4 | 84,8 |
| Este modelo, 32 canales | 2,15 M | 94,3 | 68,9 | 93,6 | 85,6 |
| Este modelo, 16 canales, 8 192 puntos | 0,60 M | 93,1 | 67,9 | 93,3 | 84,8 |

En el benchmark FOR-instance de cinco clases, la misma arquitectura de 32 canales alcanza 74,8 de mIoU en test usando solo coordenadas, frente a 73,0 de ForAINet con la misma entrada (IoU de tallo de 62,6 frente a 54,8).

Prueba de equivariancia: rotar cada cilindro de test alrededor del eje vertical cambia el mIoU de 85,61 a 85,65 (32 canales) y de 84,77 a 84,66 (16 canales), diferencias atribuibles solo al redondeo en punto flotante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la variante de 32 canales requiere hasta 5 GB de memoria en CPU y la de 16 canales 1,6 GB.
- GPU recomendadas: el entrenamiento se realizo en una unica GPU NVIDIA T4; el modelo es lo bastante pequeno para cualquier GPU moderna. La model card recomienda GPU para la variante de 32 canales o para parcelas pequenas.
- Cabe en GPU de consumo: si, cualquier GPU con unos pocos GB de VRAM puede ejecutar ambas variantes.
- Opciones de despliegue: script de inferencia propio del repositorio (`python -m clifford_seg.infer`), con dependencias PyTorch, PyTorch Geometric, torch_cluster, scipy, plyfile y laspy. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision 3D).
- Latencia y throughput: en CPU Intel i5-8250U con 2 hilos, la variante de 16 canales etiqueta 273 000 puntos en 6,8 min; la de 32 canales tarda aproximadamente el triple y necesita hasta 5 GB de memoria. Con espaciado de cilindros de 5 m en lugar de 3 m la inferencia es unas 2,5 veces mas rapida, pero el mIoU de la variante de 16 canales baja de 84,8 a 81,6.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | mIoU (FOR-instanceV2 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (32 canales) | 2,15 M | Segmentacion semantica | 85,6 | MIT | Pesos y codigo publicos |
| ForestFormer3D | 17,5 M | Segmentacion semantica + instancias | 86,2 | no disponible en la informacion | Publicado en paper |
| SegmentAnyTreeV2 | no reportado | Segmentacion semantica + instancias | 88,2 | no disponible en la informacion | Publicado en paper |
| ForAINetV2_R16 | no reportado | Segmentacion semantica + instancias | 87,5 | no disponible en la informacion | Publicado en paper |
| OneFormer3D | no reportado | Segmentacion semantica + instancias | 84,8 | no disponible en la informacion | Publicado en paper |

La ventaja principal de este modelo es el tamano (hasta 8 veces menos parametros que ForestFormer3D) con una perdida de mIoU inferior a un punto, junto con una licencia MIT permisiva y equivariancia geometrica verificada. Su desventaja es que no separa arboles individuales.

## Limitaciones y advertencias

- Solo etiquetas semanticas: no separa arboles individuales.
- Cada resultado proviene de una unica ejecucion de entrenamiento, sin replicas.
- Entrenado con escaneos forestales de drones, vehiculos y tripodes; no se ha probado con escaneos mas dispersos de sensores de bajo coste, huertos ni arboles urbanos.
- El espaciado de cilindros de 5 m reduce la precision de forma notable (de 84,8 a 81,6 mIoU en la variante de 16 canales), principalmente por confundir hoja y madera con suelo.
- La variante de 32 canales es aproximadamente tres veces mas lenta en CPU y necesita hasta 5 GB de memoria.
- El uso de coordenadas exclusivamente puede limitar el rendimiento en nubes con geometria ambigua donde la intensidad o el numero de retorno aportarian informacion.
- No se han publicado datos sobre sesgos, alucinacion o comportamiento fuera del dominio forestal.
- Licencia MIT: permite uso comercial sin restricciones, pero el dataset de ejemplo incluido (`forinstancev2_nibio2_plot1_10m.ply`) tiene licencia GPL-3.0 y proviene de Zenodo 16742708.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusuf-tiryaki/clifford-forest-seg
- Codigo: https://github.com/yusuftiryaki/PartNeXt
- Notebook de demostracion en Colab: https://colab.research.google.com/github/yusuftiryaki/PartNeXt/blob/main/notebooks/forest_segmentation_demo.ipynb
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25505907
- Dataset FOR-instanceV2 (Zenodo): https://zenodo.org/records/16742708
- Wheels de torch_cluster: https://data.pyg.org/whl/
