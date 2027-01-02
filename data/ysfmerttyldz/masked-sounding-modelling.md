# ysfmerttyldz/masked-sounding-modelling

## Resumen

Masked Sounding Modelling es una red neuronal U-Net desarrollada por Yusuf Mert Yıldız (Universidad de Hacettepe, investigación independiente) para corregir el error de profundidad regional en mapas globales de batimetría marina. El modelo aborda un problema concreto de oceanografía: la mayor parte del fondo marino nunca ha sido medida por barcos, y los modelos globales publicados pierden precisión en esos huecos, sobre todo por el nivel medio de profundidad de zonas amplias (profundidad regional). La red aprende a estimar esa profundidad regional ocultando mediciones reales de barcos durante el entrenamiento (masked sounding modelling) y recuperándolas a partir del contexto.

Es relevante ahora porque propone una corrección ligera y aplicable sobre mapas ya publicados: su salida no sustituye el mapa completo, sino solo su profundidad regional, de modo que el detalle fino del mapa original se conserva. En la prueba ciega reduce el RMSE medio de cinco modelos publicados de 137 m a 120 m (un 12,3 %). El modelo es un U-Net "plain" de la librería PyTorch, entrenado con datos de gravedad satelital y campañas de sondeo, y se distribuye con licencia CC BY 4.0. El repositorio de Hugging Face no contiene los pesos de la red completa según la model card (tamaño de repo 0,0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (masked sounding modelling, masked sounding U-Net) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen/grid espacial, no secuencial) |
| Tipos de cuantizacion | no disponible (inferencia FP32 en PyTorch; no se documenta cuantizacion) |
| Idiomas soportados | en (documentacion y metadatos; el modelo opera sobre datos geoespaciales, no texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch; grid NetCDF (`regional_depth_global.nc`) para uso sin GPU; pesos de la red en el repositorio de código |

## Arquitectura y entrenamiento

El modelo es una U-Net estandar ("plain U-Net") que opera sobre rejillas espaciales de batimetría y gravedad satelital (tags del modelo: bathymetry, satellite-gravity, SWOT, earth-observation). La innovación principal es el esquema de entrenamiento: masked sounding modelling. Durante el entrenamiento se ocultan al modelo mediciones de sondeo de barcos (soundings) y la red aprende a recuperar la profundidad regional a partir del contexto espacial disponible. De este modo se entrena específicamente en las zonas donde la cobertura es escasa, que son justamente los huecos entre trayectorias de buques donde los modelos globales fallan.

El modelo no sustituye el mapa de batimetría completo: su salida es un campo de profundidad regional que se aplica filtrando el mapa con un filtro gaussiano de desviación típica 25,3 km, restando el resultado y sumando la profundidad regional interpolada linealmente (manteniendo la altura de tierra firme durante el filtrado). La model card indica que el método completo (full method) tiene resultados principales en el paper y que los pesos de ese método están en el repositorio de código; la U-Net simple se recomienda por ser más sencilla y de rendimiento similar. La model card no detalla el número de tokens ni el volumen exacto del dataset de entrenamiento, ni si hubo RLHF o DPO (no aplica en un modelo de regresión espacial).

## Capacidades

- Corrección de mapas globales de profundidad marina (batimetría) en los huecos entre trayectorias de barcos.
- Recuperación de profundidad regional (nivel medio de una zona amplia) a partir de contexto espacial y datos de gravedad satelital.
- Aplicación de la corrección sobre mapas publicados sin perder el detalle fino del mapa original.
- Uso sin GPU mediante la rejilla global en NetCDF (`regional_depth_global.nc`), con consulta de profundidad regional y recomendación de uso por coordenada.
- Inferencia con red neuronal U-Net en GPU NVIDIA (PyTorch) para corregir mapas completos.
- Indicador `recommended` que señala las zonas donde la corrección está aconsejada (entre 75°S y 20°N, a 25-133 km de un sondeo de entrenamiento).
- Datos de región: no se documentan capacidades de texto, visión general, tool calling ni agentes (el modelo hereda los tags `en` y `pytorch` de implícito, pero no genera texto).

## Casos de uso

- Mejora de mapas globales de batimetría: el modelo corrige la profundidad regional en zonas sin cobertura de barcos, usando la rejilla NetCDF o la red U-Net, con la restricción de aplicarse solo donde `recommended` es 1 (7 % del océano por debajo de 75° latitud).
- Estudios de geofísica marina: integración de la corrección en pipelines que combinan gravedad satelital y sondeos para analizar la estructura del fondo marino en zonas de baja cobertura (por ejemplo, sur de África y Atlántico Sur, que la model card usa como ejemplos de mejora).
- Evaluación de modelos globales de batimetría: comparar el RMSE de un mapa candidato frente a las mediciones de cruceros antes y después de la corrección, en las tres pruebas documentadas (blind test, new cruises, public test set half B).
- Procesamiento masivo de mapas costeros y regionales: con la rejilla global NetCDF se puede corregir cualquier mapa en CPU aplicando el filtro gaussiano de 25,3 km y sumando la profundidad regional interpolada, sin necesidad de GPU.
- Investigación académica sobre masked modelling: el esquema de ocultar sondeos reales y recuperarlos sirve como base metodológica para otras tareas de reconstrucción de campos espaciales (por ejemplo, datos oceanográficos con huecos).
- Validación de incertidumbre y cobertura: el campo `recommended` permite filtrar regiones aptas y advertir en la visualización qué zonas quedan fuera (latitud mayor a 75°S o distancia menor a 25 km / mayor a 133 km de un sondeo de entrenamiento).
- Integración en flujos de trabajo de observación de la Tierra (SWOT, gravedad satelital): el modelo está etiquetado para datos de satélite y puede situarse como etapa de corrección de la regionalización de productos batimétricos existentes.

## Benchmarks y rendimiento

| Test | Media de cinco modelos ↓ | Método completo ↓ | Esta red ↓ | Mejora de esta red |
|:--|:-:|:-:|:-:|:-:|
| Blind test | 137 m | 121 m | 120 m | 12,3 % [8,8; 15,8] |
| New cruises | 188 m | 157 m | 166 m | 11,9 % [3,8; 19,9] |
| New cruises sin SO308/1 | 113 m | 105 m | 104 m | 7,8 % [0,4; 14,0] |
| Public test set, half B | 174 m | 146 m | 142 m | 18,4 % [12,4; 23,8] |

Valores de RMSE en metros por debajo de 75° de latitud y en puntos a más de 25 km de un sondeo de entrenamiento, con intervalos del 95 % sobre bloques de 3°. La model card marca en negrita el error más bajo y subraya el segundo; en la tabla anterior el método completo y la red quedan como publicados. Los resultados declarados en la model-index de Hugging Face (no verificados) son RMSE de 120 m en blind test, 166 m en new cruises y 142 m en el public test set (half B), todos ellos en puntos a más de 25 km de un sondeo de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible (no se publican el número de parámetros ni los requisitos de memoria; el repo de Hugging Face pesa 0,0 GB y no incluye los pesos de la red).
- GPU recomendadas: la model card indica que la inferencia con la red "necesita una GPU NVIDIA" y el código y los datos preparados según la guía de reproducción; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: PyTorch (código en GitHub, clonado con `git clone`); uso sin GPU mediante `huggingface_hub` y `netCDF4` para leer la rejilla global `regional_depth_global.nc`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplica).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Masked Sounding Modelling (este) | U-Net batimetría | no disponible | no disponible | RMSE 120 m (blind), 166 m (cruises), 142 m (half B) | CC BY 4.0 | Hugging Face + GitHub + demo + DOI |
| Media de cinco modelos publicados (Sandwell et al., 2026) | Modelos globales de batimetría | no disponible | no disponible | RMSE 137 m (blind), 188 m (cruises), 174 m (half B) | no disponible | Publicación (DOI 10.1029/2025JB032798) |
| Método completo del paper | no disponible | no disponible | no disponible | RMSE 121 m (blind), 157 m (cruises), 146 m (half B) | no disponible | Repositorio de código |

No se han documentado otros modelos comparables específicos de esta tarea en la información disponible; la comparación directa es con los cinco modelos de batimetría del artículo de Sandwell et al. y con el método completo del propio paper.

## Limitaciones y advertencias

- Uso recomendado solo entre 75°S y 20°N y a una distancia de entre 25 y 133 km de un sondeo de entrenamiento; eso cubre aproximadamente el 7 % del océano por debajo de 75° de latitud.
- Los mapas corregidos no son aptos para navegación (advertencia explícita de la model card).
- La corrección solo sustituye la profundidad regional: no mejora el detalle fino del mapa ni añade información por debajo de la escala del filtro gaussiano de 25,3 km.
- Los resultados de benchmark declarados en la model-index no están verificados (`verified: false`).
- Dependencia de datos externos: la model card indica que los datos de otros autores no se incluyen en el repo y que la inferencia con la red necesita el código y los datos preparados según la guía de reproducción.
- El repositorio de Hugging Face no contiene pesos de la red (tamaño 0,0 GB); los pesos del método completo están en el repositorio de código.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige reconocimiento y cumplimiento de las condiciones de la licencia.
- Sesgos conocidos y riesgo de alucinación: no disponible en la documentación proporcionada (modelo regresivo sobre rejillas geoespaciales, no generativo de texto).

## Enlaces

- Hugging Face: https://huggingface.co/ysfmerttyldz/masked-sounding-modelling
- Página del proyecto: https://ysfmerttyldz.github.io/masked-sounding-modelling/
- Demo (mapa de profundidad regional): https://huggingface.co/spaces/ysfmerttyldz/masked-sounding-modelling
- Código en GitHub: https://github.com/ysfmerttyldz/masked-sounding-modelling
- Guía de reproducción: https://github.com/ysfmerttyldz/masked-sounding-modelling/blob/main/docs/reproduce.md
- DOI en Zenodo: https://doi.org/10.5281/zenodo.25871215
- Artículo de referencia (Sandwell et al., 2026): https://doi.org/10.1029/2025JB032798
- Licencia: https://huggingface.co/ysfmerttyldz/masked-sounding-modelling/blob/main/LICENSE.txt
