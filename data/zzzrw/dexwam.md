# zzzrw/DexWAM

## Resumen

DexWAM (Dexterous World Action Model) es un modelo de accion y mundo para manipulacion robotica diestra, desarrollado por investigadores de la Universidad de Tsinghua y ShengShu. Se presenta como un "world-action model" multimodal que aprende a partir de datos humanos egocentricos a gran escala, aplicando un pipeline de tres etapas que filtra las demostraciones, las reasigna a la cinematica de la mano robotica, las alinea y las enriquece con anotaciones jerarquicas de lenguaje para facilitar la transferencia humano-robot.

El modelo se construye como un fine-tuning de Wan2.2-TI2V-5B, un modelo de generacion de video e imagen de 5.000 millones de parametros de Wan-AI, y combina modelado de video y de acciones para tareas de manipulacion diestra. El repositorio de Hugging Face distribuye unicamente el checkpoint preentrenado (`dexwam_pretrained.pt`, 24,1 GB) destinado a adaptacion posterior en tareas concretas, no un modelo listo para inferencia general.

Su relevancia radica en el enfoque de "world-action model": en lugar de entrenar exclusivamente con datos de robot, aprovecha video egocentrico humano para aprender dinamica de manipulacion, lo que reduce la dependencia de costosas recolecciones de datos en robot y abre la puerta a politicas de manipulacion diestra mas generalizables. La licencia MIT facilita su uso y adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video/accion derivado de Wan2.2-TI2V-5B (transformer multimodal texto-imagen-video) |
| Parametros totales | 5.000 millones (heredados del modelo base Wan2.2-TI2V-5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); requiere pesos VAE, text encoder y tokenizer de Wan-AI/Wan2.2-TI2V-5B |
| Tamano del repositorio | 24,1 GB |
| Pipeline | robotics |
| Modelo base | Wan-AI/Wan2.2-TI2V-5B |

## Arquitectura y entrenamiento

DexWAM parte de Wan2.2-TI2V-5B, un transformer de difusion multimodal de 5.000 millones de parametros que genera video e imagen condicionado por texto, y le anade un cabezal de modelado de acciones para producir trayectorias de manipulacion diestra junto con la prediccion visual. El entrenamiento se organiza en tres etapas segun la model card: filtrado de demostraciones humanas egocentricas, retargeting a la cinematica de la mano robotica y alineacion, y enriquecimiento con anotaciones jerarquicas de lenguaje. Este esquema busca transferir experiencia humana a politicas de robot sin requerir datos de robot a gran escala.

El modelo depende de los componentes de Wan2.2-TI2V-5B (VAE `Wan2.2_VAE.pth`, text encoder `models_t5_umt5-xxl-enc-bf16.pth` y tokenizer `google/umt5-xxl`), que deben descargarse por separado y referenciarse con rutas absolutas en `configs/train.yaml`. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Modelado conjunto de video y acciones para manipulacion diestra de robots.
- Generacion de trayectorias de accion condicionadas por observaciones visuales y lenguaje.
- Transferencia humano-robot mediante retargeting de demostraciones egocentricas a cinematica de mano robotica.
- Anotaciones jerarquicas de lenguaje para condicionar tareas de manipulacion.
- Checkpoint preentrenado pensado para adaptacion (fine-tuning) en tareas concretas, no para uso directo sin entrenamiento.
- Soporte multilingue limitado al ingles segun la model card.
- No se documentan capacidades de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Manipulacion diestra de objetos en robot: el modelo sirve como inicializacion para entrenar politicas de agarre y manipulacion fina con manos roboticas de multiples dedos, aprovechando el conocimiento transferido de demostraciones humanas.
- Adaptacion a tareas industriales de ensamblaje: tras fine-tuning con datos de la celda robotica, el modelo puede predecir secuencias de accion para insertar, atornillar o colocar piezas, reduciendo el volumen de datos de robot necesarios.
- Investigacion en world models para robotica: el checkpoint permite reproducir y extender el pipeline de tres etapas sobre nuevos datasets egocentricos, sirviendo como base para experimentos de transferencia humano-robot.
- Generacion de datos sinteticos de manipulacion: al combinar modelado de video y accion, el modelo puede usarse para aumentar datasets de entrenamiento con trayectorias plausibles antes de desplegar politicas reales.
- Prototipado de politicas en entornos simulados: integrado en un simulador con la configuracion de robot y estadisticas de normalizacion adecuadas, permite evaluar rapidamente variantes de tarea antes de pasar al robot fisico.
- Formacion y evaluacion de modelos de manipulacion: como baseline preentrenado de 5.000 millones de parametros con licencia MIT, es util para comparar metodos de retargeting, alineacion o anotacion de lenguaje en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el checkpoint ocupa 24,1 GB en disco, y a 5.000 millones de parametros en precision bf16 se estima un consumo de al menos 10-12 GB solo para pesos, mas el coste de los componentes VAE y text encoder de Wan2.2.
- GPU recomendadas: no especificadas por el autor; por tamano del modelo base, se espera que requiera GPUs de datacenter como A100 (40/80 GB) o H100 para entrenamiento e inferencia comoda.
- Cabe en GPU consumer: no confirmado; el entrenamiento indicado en la model card usa `NPROC_PER_NODE=8`, lo que sugiere despliegue multi-GPU.
- Opciones de despliegue: el flujo oficial es clonar el repositorio de GitHub, descargar el checkpoint y los assets de Wan2.2-TI2V-5B, y lanzar entrenamiento o adaptacion con `train.sh`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexWAM | 5.000 millones (base Wan2.2-TI2V-5B) | no disponible | World-action model para manipulacion diestra | MIT | Checkpoint en Hugging Face |
| Wan2.2-TI2V-5B | 5.000 millones | no disponible | Generacion de video e imagen texto-a-video | no disponible en la informacion | Hugging Face (Wan-AI) |
| Alternativas de world-action models para robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye otros modelos comparables de la misma categoria; la unica referencia directa es el modelo base Wan2.2-TI2V-5B, del que DexWAM hereda arquitectura y tamano pero al que anade modelado de acciones y entrenamiento con datos humanos egocentricos.

## Limitaciones y advertencias

- El repositorio distribuye un checkpoint preentrenado para adaptacion posterior; no es un modelo listo para uso directo en produccion sin fine-tuning y configuracion de robot.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez.
- El soporte de idiomas se limita al ingles segun la model card; no hay informacion sobre otros idiomas.
- Requiere descargar y configurar componentes adicionales de Wan2.2-TI2V-5B (VAE, text encoder, tokenizer) con rutas absolutas, lo que anade complejidad de despliegue.
- El entrenamiento documentado asume 8 procesos por nodo (`NPROC_PER_NODE=8`), lo que implica requisitos de hardware multi-GPU no cuantificados.
- La licencia MIT permite uso comercial, pero el modelo base Wan2.2-TI2V-5B tiene su propia licencia que debe verificarse antes de desplegar.
- No se proporcionan datos de latencia, throughput ni requisitos minimos de VRAM, por lo que la planificacion de infraestructura requiere pruebas propias.
- El pipeline declarado es `robotics`; no se documentan capacidades de chat, tool calling ni agentes, por lo que no debe asumirse su uso como modelo de lenguaje general.

## Enlaces

- Hugging Face: https://huggingface.co/zzzrw/DexWAM
- Checkpoint: https://huggingface.co/zzzrw/DexWAM/blob/main/dexwam_pretrained.pt
- Pagina del proyecto: https://zhaorw02.github.io/DexWAM
- arXiv: https://arxiv.org/abs/2612.09718
- Repositorio GitHub: https://github.com/zhaorw02/DexWAM
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE de Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/blob/main/Wan2.2_VAE.pth
- Text encoder de Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/blob/main/models_t5_umt5-xxl-enc-bf16.pth
- Tokenizer de Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/tree/main/google/umt5-xxl
