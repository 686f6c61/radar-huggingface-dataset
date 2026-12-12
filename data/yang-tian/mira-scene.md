# Yang-Tian/Mira-Scene

## Resumen

Mira-Scene es un modelo de reconstruccion de escenas 3D a partir de una unica imagen, desarrollado por Yang-Tian (con codigo alojado en el repositorio de VAST-AI-Research / vast-enterprise). El modelo no genera directamente una malla GLB: predice un mapa de coordenadas canonicas (CCM, canonical coordinate map) alineado por pixel y una representacion de voxeles dispersos para cada objeto segmentado de la escena. Estos resultados alimentan las etapas posteriores de generacion de malla por objeto y ensamblaje de la escena con soporte de relaciones espaciales.

El repositorio contiene dos checkpoints compatibles con Diffusers dentro de la clase `CCMVoxelPipeline`: `pipeline/` (el checkpoint de inferencia publicado) y `pretrain_pipeline/` (el checkpoint de la etapa 1 de preentrenamiento, pensado para inicializar el entrenamiento de la segunda etapa). El pipeline completo combina segmentacion de instancias, estimacion de profundidad monoculo, prediccion de CCM y ocupacion, generacion de malla por objeto, ensamblaje de escena y generacion de mapas de entorno.

Es relevante porque aborda la reconstruccion de escenas editables desde una sola vista, un problema donde los enfoques anteriores solian limitarse a objetos aislados o requerian multiples vistas. La liberacion incluye tanto el checkpoint de inferencia como el de preentrenamiento, lo que permite reentrenar o ajustar la etapa CCM. El repositorio ocupa 11,1 GB y la licencia del codigo y artefactos propios es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (flow matching) para CCM/voxeles, con encoder de imagen y VAE de estructura dispersa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT (codigo, configuraciones y artefactos propios); componentes de terceros conservan sus licencias |
| Formato de pesos | safetensors (directorios compatibles con Diffusers `CCMVoxelPipeline`) |

## Arquitectura y entrenamiento

Mira-Scene se organiza como un pipeline por etapas. La etapa central, contenida en este repositorio, es un transformer de difusion con scheduler de flow matching que predice un mapa de coordenadas canonicas alineado por pixel y una representacion de voxeles dispersos para cada objeto segmentado. El checkpoint incluye el encoder de imagen, el scheduler de flow matching, el transformer de difusion CCM/voxel, un VAE de estructura dispersa y la configuracion del preprocesador de imagen. Las etapas de segmentacion de instancias, estimacion de profundidad monoculo y generacion de malla consumen checkpoints de terceros que no forman parte de este repositorio.

El entrenamiento se divide en dos fases: una etapa 1 de preentrenamiento, cuyo checkpoint se publica en `pretrain_pipeline/`, y una etapa 2 de ajuste fino que se inicializa desde esa etapa 1 y produce el checkpoint de inferencia en `pipeline/`. El repositorio de GitHub incluye un ejemplo de configuracion de ajuste fino (`example_train/configs/finetune.yaml`) que apunta al checkpoint de preentrenamiento. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, algo esperable en un modelo de vision 3D.

## Capacidades

- Reconstruccion de escena 3D editable a partir de una sola imagen RGB.
- Prediccion de mapa de coordenadas canonicas (CCM) alineado por pixel para cada instancia segmentada.
- Prediccion de representacion de voxeles dispersos por objeto.
- Integracion en un pipeline con segmentacion de instancias, profundidad monoculo, generacion de malla por objeto, ensamblaje de escena con soporte de relaciones espaciales y generacion de mapas de entorno.
- Compatibilidad con Diffusers mediante la clase `CCMVoxelPipeline`.
- Disponibilidad de checkpoint de preentrenamiento para inicializar ajuste fino de la etapa 2.
- No soporta tool calling, function calling, agentes ni capacidades linguisticas o multilingues: es un modelo de vision 3D.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Reconstruccion de interiores para visualizacion inmobiliaria: a partir de una foto de una habitacion, el pipeline segmenta los objetos, predice CCM y voxeles, genera mallas por objeto y ensambla una escena 3D editable que puede revisarse en un motor de render.
- Prototipado rapido en videojuegos y realidad aumentada: convertir una captura de un entorno en una escena 3D con objetos separados para su uso como bloque de nivel o asset de AR, aprovechando la separacion por instancias del pipeline.
- Digitalizacion de escaparates y productos: con una sola imagen de un catalogo, generar mallas individuales de cada objeto para inspeccion 3D en comercio electronico, apoyandose en la etapa de segmentacion y en el CCM por instancia.
- Robotica y planificacion de manipulacion: obtener una representacion volumetrica dispersa y mallas de objetos con soporte espacial para alimentar modulos de planificacion de agarre o navegacion en entornos desconocidos.
- Edicion de escenas y sustitucion de objetos: al disponer de mallas por objeto y de un mapa de entorno, es posible reemplazar o reubicar objetos en la escena reconstruida sin rehacer la captura.
- Investigacion en reconstruccion 3D desde vista unica: el checkpoint de preentrenamiento y la configuracion de ajuste fino permiten reentrenar la etapa CCM con nuevos datasets y comparar variantes de la etapa 1 frente a la etapa 2.
- Generacion de activos para simulacion: reconstruir escenas de entrenamiento sintetico a partir de fotografias y exportar mallas y mapas de entorno para simuladores de conduccion o robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 11,1 GB y contiene dos checkpoints completos (`pipeline/` y `pretrain_pipeline/`), por lo que el checkpoint de inferencia individual es presumiblemente de varios GB; se recomienda GPU con al menos 16-24 GB de VRAM para ejecutar la etapa CCM con comodidad, aunque el dato exacto no esta confirmado.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del pipeline y el uso de difusion, son razonables GPUs de datacenter tipo A100 o H100 para produccion, si bien no se especifica.
- Compatibilidad con GPU de consumo: no confirmada. Una RTX 4090 (24 GB) es el candidato mas plausible, pero no hay dato oficial.
- Opciones de despliegue: el modelo se ejecuta mediante scripts de Python del repositorio de GitHub (`infer_scripts/pipeline.py` y `infer_scripts/2_inference_CCM.py`) y es compatible con Diffusers. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Requiere instalar entornos especificos por etapa y configurar backends de terceros (segmentacion, profundidad, malla) segun la guia de entorno del repositorio.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Contexto / escala |
|---|---|---|---|---|---|
| Mira-Scene | Difusion CCM + voxeles, pipeline multi-etapa | Imagen unica + mascaras por instancia | CCM, voxeles, mallas por objeto y escena | MIT (propio) | no disponible |
| Alternativas de image-to-3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos verificables de modelos comparables (parametros, contexto, benchmarks o disponibilidad), por lo que no se incluye una comparativa cuantitativa.

## Limitaciones y advertencias

- El checkpoint no es un modelo autonomo de imagen a GLB: requiere una imagen de escena y mascaras por instancia generadas por la etapa de segmentacion, ademas de checkpoints de terceros para profundidad y malla.
- Depende de varios componentes externos (segmentacion, profundidad, malla) cuyas licencias y terminos de uso son independientes de la licencia MIT del proyecto.
- Al ser un modelo de reconstruccion desde vista unica, la geometria de las partes ocluidas es inferida y puede ser incorrecta o inconsistente.
- Riesgo de artefactos en objetos con geometria compleja, materiales reflectantes o iluminacion ambigua, aunque no se documentan tasas de error en la informacion disponible.
- No se documentan sesgos conocidos ni evaluaciones de robustez por dominio.
- No se especifican limitaciones de idioma porque el modelo no procesa texto.
- La licencia MIT cubre el codigo y artefactos originales, pero el uso comercial del pipeline completo debe revisar las licencias de los modelos de terceros integrados.
- El repositorio incluye dos checkpoints; usar el de preentrenamiento para inferencia en lugar del de la etapa 2 puede dar resultados de menor calidad.
- No hay datos publicados de latencia, throughput ni consumo de VRAM, lo que dificulta el dimensionamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Yang-Tian/Mira-Scene
- Repositorio GitHub (vast-enterprise): https://github.com/vast-enterprise/Mira-Scene
- Repositorio GitHub (VAST-AI-Research): https://github.com/VAST-AI-Research/Mira-Scene
- Guia de entorno y checkpoints: https://github.com/VAST-AI-Research/Mira-Scene/blob/main/infer_scripts/docs/environment.md#checkpoint-download-and-configuration
- Ejemplo de ajuste fino: https://github.com/vast-enterprise/Mira-Scene/blob/main/example_train/README.md
- Licencia MIT: https://github.com/VAST-AI-Research/Mira-Scene/blob/main/LICENSE
