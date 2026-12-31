# torch-pointcloud/regtr.modelnet40.zi-jian-yew

## Resumen

RegTR (`regtr.modelnet40.zi-jian-yew`) es un modelo de registro de nubes de puntos 3D que predice correspondencias punto a punto y estima la transformacion rigida entre dos nubes mediante un transformer. Lo desarrollan Zi Jian Yew y Gim Hee Lee (paper REGTR, CVPR 2022) y esta checkpoint ha sido convertido y empaquetado por el proyecto torch-pointcloud (Arthur Dujardin) para su uso con la libreria `torch-pointcloud`.

El modelo resuelve el problema del registro end-to-end: en lugar de depender de descriptores locales y de un algoritmo de consenso como RANSAC, RegTR regresa directamente las correspondencias y la transformacion a partir de la atencion entre ambos conjuntos de puntos. Con 11,36 millones de parametros, 1 canal de entrada y 1024 caracteristicas, es un modelo compacto entrenado sobre ModelNet40 que sirve como referencia y punto de partida para tareas de alineacion de geometrias 3D.

Su relevancia actual es practica: la version original solo estaba disponible como codigo de investigacion, mientras que este checkpoint ofrece pesos en safetensors integrables en un pipeline de PyTorch con una API de creacion de modelo y decodificacion de la transformacion de 4x4. La licencia MIT facilita su uso comercial y su evaluacion frente a alternativas clasicas de registro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para registro de nubes de puntos (RegTR, correspondencias end-to-end) |
| Parametros totales | 11.356.946 (11,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre pares de nubes de puntos, no sobre tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de vision 3D, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 1 |
| Dimension de caracteristicas | 1024 |
| Libreria | torch-pointcloud |
| Dataset de entrenamiento | ModelNet40 |

## Arquitectura y entrenamiento

RegTR es un transformer de correspondencias para nubes de puntos: codifica ambas nubes, aplica atencion cruzada entre los dos conjuntos de puntos y regresa, para cada punto de la nube fuente, su correspondencia en la nube de referencia y una puntuacion de confianza. A partir de esas correspondencias se estima la transformacion rigida (matriz 4x4) dentro del propio modelo, sin RANSAC ni postprocesado geometrico. La checkpoint tiene 11.356.946 parametros, 1 canal de entrada y 1024 dimensiones de caracteristica.

El autor original entrena sobre ModelNet40, un conjunto de formas 3D sinteticas (citado en la model card como Wu et al., 3D ShapeNets, CVPR 2015). La model card no detalla el numero de tokens o muestras, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). La innovacion principal del enfoque es la estimacion end-to-end de correspondencias con transformers, que elimina el pipeline de descriptores locales mas consenso. La version publicada aqui ha sido convertida desde el repositorio oficial `yewzijian/RegTR` (MIT) al formato de `torch-pointcloud`.

## Capacidades

- Registro de nubes de puntos 3D: estima la transformacion rigida (rotacion y traslacion) entre una nube fuente y una nube de referencia.
- Prediccion de correspondencias punto a punto con puntuaciones de confianza, accesibles a traves de `model.decode(out)`.
- Regresion de la matriz de transformacion 4x4 de forma end-to-end, sin necesidad de RANSAC ni de emparejamiento por descriptores.
- Procesamiento de pares de nubes con miles de puntos (el ejemplo de la model card usa 8192 puntos por nube).
- Funciona sobre nubes de puntos en formato tensorial de PyTorch con coordenadas `pos` y `ref_pos`.
- No dispone de generacion de texto, codigo, matematicas, vision 2D, tool calling, capacidades de agente ni soporte multilingue: es un modelo puramente geometrico 3D.

## Casos de uso

- Alineacion de escaneos LiDAR o de escaneres 3D: el modelo estima la transformacion rigida entre dos capturas parciales de la misma escena, util para construir mapas o fusionar nubes en pipelines de reconstruccion.
- Reconstruccion 3D multi-vista: con pares de nubes capturadas desde angulos distintos, RegTR predice la pose relativa para fusionar la geometria en un modelo unico.
- Control de calidad industrial: comparar una nube de puntos escaneada de una pieza con su CAD de referencia y obtener la desviacion (RTE/RMSE) para deteccion de deformaciones.
- Robatica: estimacion de pose relativa de objetos o de partes del entorno a partir de nubes de puntos, como paso de perception en tareas de manipulacion o navegacion.
- Digitalizacion de patrimonio: alineacion de escaneos de objetos o superficies arqueologicas obtenidos desde multiples posiciones.
- Benchmark academico de registro: servir como modelo base reproducible (11,4 M de parametros, licencia MIT, pesos safetensors) para comparar nuevos metodos de registro sobre ModelNet40.
- Prototipado de pipelines 3D en PyTorch: integrar la API `torch_pointcloud.create_model` y `collate` para construir rapidamente demos de registro sin reentrenar desde cero.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model-index (no verificados) sobre ModelNet40, tarea `point-cloud-registration`:

| Metrica | Valor |
|---|---|
| RRE | 1.515 |
| RTE | 0.013 |
| RMSE | 0.013 |
| ModelLoNet/RRE | 4.309 |
| ModelLoNet/RTE | 0.087 |
| ModelLoNet/RMSE | 0.083 |

RRE corresponde al error de rotacion relativa, RTE al error de traslacion relativa y RMSE al error cuadratico medio sobre correspondencias. La model card no proporciona resultados comparativos con otros modelos ni unidades explicitas de estas metricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Con 11,4 M de parametros, los pesos en fp32 ocupan aproximadamente 45 MB; el consumo real dependera del numero de puntos de entrada por nube (el ejemplo usa 8192 puntos), que introduce tensores de atencion.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con soporte CUDA capaz de ejecutar PyTorch y `pyg-lib` deberia poder cargar el modelo; se requiere una build de `pyg-lib` compatible con la version de torch y CUDA instalada (ver guia de instalacion de torch-pointcloud).
- GPU consumer: previsiblemente cabe en GPU de consumo por el tamano de los pesos, pero el consumo exacto con 8192 puntos no esta documentado.
- Opciones de despliegue: libreria `torch-pointcloud` (PyTorch + `pyg-lib`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos en la informacion disponible que permitan contrastar este modelo con alternativas de forma cuantitativa. A modo de contexto de categoria (no de rendimiento):

| Modelo | Tipo | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| regtr.modelnet40.zi-jian-yew | Transformer de registro de nubes de puntos | 11,4 M | MIT | Hugging Face (torch-pointcloud) |
| RegTR original (yewzijian/RegTR) | Implementacion de referencia | ~11,4 M (no confirmado) | MIT | GitHub |
| Otras alternativas de registro (RPMNet, Predator, GeoTransformer) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

No hay en la informacion disponible cifras de parametros, contexto, rendimiento ni licencia de los modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Entrenado especificamente sobre ModelNet40 (formas 3D sinteticas); su generalizacion a escenas reales, LiDAR o nubes con ruido y valores atipicos no esta documentada y puede degradarse.
- Los valores de benchmark son declarados por el autor y estan marcados como no verificados (`verified: false`).
- La model card describe el modelo y muestra un ejemplo con datos sinteticos; no se documentan sesgos, tasas de fallo ni limites de robustez a oclusiones parciales.
- Requiere `pyg-lib` compilado para la version concreta de PyTorch y CUDA, lo que anade una dependencia de entorno sensible a versiones.
- No es un modelo linguistico: no tiene soporte de idiomas, texto, contexto conversacional ni tool calling.
- La licencia MIT permite uso comercial, pero la model card no ofrece garantias ni declaraciones sobre rendimiento en produccion.
- No hay tipificacion ni conversion a cuantizaciones (GGUF, ONNX, TensorRT) publicadas, por lo que el despliegue en entornos optimizados requiriria trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/regtr.modelnet40.zi-jian-yew
- Paper: https://arxiv.org/abs/2203.14517
- Repositorio original (MIT): https://github.com/yewzijian/RegTR
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guia de instalacion: https://pytorch-pointcloud.org/latest/installation/
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
