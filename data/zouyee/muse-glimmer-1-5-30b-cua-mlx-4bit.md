# zouyee/Muse-Glimmer-1.5-30B-CUA-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-CUA-MLX-4bit es una cuantizacion en 4 bits (formato MLX, `group_size=64`, afin) de un ajuste fino del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario zouyee. El modelo esta especializado en tareas de computer use agent (CUA) y gui grounding para entornos de escritorio macOS y Linux, dentro del runtime de inferencia `dmlx` orientado a Apple Silicon.

La relevancia del modelo reside en que reproduce el esquema nativo de llamada a funciones `<atem:function_calls>` (herramienta `computer`) y la convencion normalizada de coordenadas `[0, 1000)` del modelo base, e incluye un ajuste con curriculum multi-resolucion (`max_image_tokens` de 1024, 1536 y 2048) y prompts bilingues en ingles y chino. En evaluacion held-out con `reasoning_effort="low"`, el ajuste CUA mejora la precision de ScreenSpot-Pro en macOS del 40,59 % del modelo base al 57,65 %, y en ScreenSpot-v2 desktop del 92,22 % al 95,81 %, con un 100 % de formato de herramienta valido frente al 15,6 % y 70,7 % del base.

Se distribuye bajo licencia Apache 2.0 y con pesos en formato MLX de 4 bits, lo que lo hace apto para equipos Apple Silicon con memoria unificada, aunque no se dispone de la arquitectura interna ni del numero de parametros activos del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; se indica que el modelo base tiene 52 capas LLM y un adaptador de vision (`vision_adapter` + `vision_projection`, ViT de 50 capas congelado) |
| Parametros totales | No disponible (el nombre indica 30B, dato sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit (`group_size=64`, affine) |
| Idiomas soportados | Ingles y chino (prompts de entrenamiento bilingues EN + ZH); no se detalla cobertura adicional |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors, 4 bits) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base `meta-models/Muse-Glimmer-1.5-30B` que conserva el esquema nativo de llamada a funciones `<atem:function_calls>` con la herramienta `computer` y la convencion de coordenadas normalizadas en el rango `[0, 1000)`. El ajuste se llevo a cabo en BF16 puro sobre las 52 capas del LLM, el `vision_adapter` y el `vision_projection`, manteniendo congelado el ViT de 50 capas. El entrenamiento aplico un curriculum multi-resolucion con `max_image_tokens` variable (1024, 1536 y 2048) y prompts de escritorio bilingues en ingles y chino bajo `reasoning_effort="low"`.

Los datos de entrenamiento proceden de subconjuntos curados de escritorio y macOS de `OS-Copilot/OS-Atlas-data`, `showlab/ShowUI-desktop` y `ServiceNow/GroundCUA`, con solapamiento cero respecto a ScreenSpot-v2 y ScreenSpot-Pro. Tras el ajuste, los pesos se fusionaron y cuantizaron a MLX 4-bit con `group_size=64` en formato affine para su ejecucion en el runtime `dmlx`. No se informa sobre SSM, hibridacion, RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de acciones de computer use sobre pantallas de escritorio macOS y Linux.
- GUI grounding: localizacion de elementos de interfaz mediante coordenadas normalizadas `[0, 1000)`.
- Llamada a funciones con el formato nativo `<atem:function_calls>` y la herramienta `computer`.
- Razonamiento de baja latencia con `reasoning_effort="low"`, orientado a flujos de reflex rapida.
- Soporte bilingue de prompts en ingles y chino.
- Procesamiento de imagenes de alta resolucion con curriculum de hasta 2048 tokens de imagen.
- Ejecucion en Apple Silicon mediante MLX y el runtime `dmlx`.

## Casos de uso

- Automatizacion de tareas de escritorio en macOS: el modelo recibe capturas de pantalla y emite llamadas a la herramienta `computer` con coordenadas normalizadas, adecuadas para agentes que hacen clic, escriben o navegan en aplicaciones nativas.
- GUI grounding en pruebas de interfaz: localizar botones, campos y menus en capturas para alimentar suites de test automatizadas o herramientas de accesibilidad.
- Asistente de soporte remoto: interpretar el estado de la pantalla del usuario y proponer o ejecutar acciones paso a paso, aprovechando el formato de herramienta valido en el 100 % de los casos evaluados.
- Agentes multi-paso en Linux: el ajuste cubre workflows de escritorio en Linux ademas de macOS, lo que permite pilotar entornos de escritorio remotos o contenedores con GUI.
- Automatizacion de tareas repetitivas en entornos bilingues: gestion de correo, hojas de calculo o navegador con prompts en ingles o chino, gracias al entrenamiento bilingue EN + ZH.
- Prototipado local en Apple Silicon: ejecutar un agente CUA en un Mac con memoria unificada usando MLX y `dmlx`, sin depender de GPUs dedicadas ni de servicios en la nube.
- Evaluacion de agentes de computer use: servir como checkpoint de referencia para comparar estrategias de grounding en ScreenSpot-Pro y ScreenSpot-v2 desktop.

## Benchmarks y rendimiento

Evaluacion held-out con `reasoning_effort="low"` publicada por el autor:

| Benchmark | Variante | Precision | Formato de herramienta valido | L2 medio | Tokens de salida medios |
|---|---|---:|---:|---:|---:|
| `screenspot_pro_macos` | Base Muse-Glimmer-1.5-30B | 40,59 % | 15,6 % | 0,0424 | 157,7 |
| `screenspot_pro_macos` (EN / ZH) | Base Muse-Glimmer-1.5-30B | EN 36,47 % / ZH 44,71 % | - | - | - |
| `screenspot_pro_macos` | CUA-LoRA (ajuste del autor) | 57,65 % | 100,0 % | 0,0801 | 84,3 |
| `screenspot_pro_macos` (EN / ZH) | CUA-LoRA (ajuste del autor) | EN 59,41 % / ZH 55,88 % | - | - | - |
| `screenspot_v2_desktop` | Base Muse-Glimmer-1.5-30B | 92,22 % | 70,7 % | 0,0278 | 145,7 |
| `screenspot_v2_desktop` | CUA-LoRA (ajuste del autor) | 95,81 % | 100,0 % | 0,0241 | 84,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. Los datos corresponden al ajuste CUA antes de la cuantizacion MLX 4-bit; no se reporta el impacto de la cuantizacion en la precision.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible. El autor no publica cifras de memoria; el repositorio ocupa 95,8 GB, dato que no permite inferir la memoria necesaria en ejecucion.
- GPU recomendadas: no disponible. El modelo esta pensado para Apple Silicon (MLX) y no se documentan GPUs NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada. Requiere hardware Apple Silicon con memoria unificada suficiente para un modelo de aproximadamente 30B en 4 bits, cantidad no especificada.
- Opciones de despliegue: runtime `dmlx` (https://github.com/zouyee/dmlx) sobre MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento CUA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-CUA-MLX-4bit (este) | No disponible (30B en el nombre) | No disponible | ScreenSpot-Pro macOS 57,65 %; ScreenSpot-v2 desktop 95,81 % | Apache 2.0 | Hugging Face, MLX 4-bit |
| meta-models/Muse-Glimmer-1.5-30B (base) | No disponible (30B en el nombre) | No disponible | ScreenSpot-Pro macOS 40,59 %; ScreenSpot-v2 desktop 92,22 % | No disponible en la informacion proporcionada | Hugging Face |
| Otros modelos CUA de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos de computer use comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se limita a ScreenSpot-Pro (macOS) y ScreenSpot-v2 desktop; no hay datos de otros dominios, sistemas operativos o tareas de agente de varios pasos.
- Los benchmarks publicados corresponden al ajuste CUA y no al checkpoint cuantizado en MLX 4-bit, por lo que puede existir degradacion por cuantizacion no medida.
- El modelo base muestra un formato de herramienta valido de solo el 15,6 % en ScreenSpot-Pro; aunque el ajuste alcanza el 100 %, el margen de error en entornos no vistos no esta documentado.
- Los datos de entrenamiento incluyen subconjuntos de OS-Atlas, ShowUI-desktop y GroundCUA; posibles sesgos de esas fuentes no se analizan en la model card.
- El error de localizacion (L2 medio 0,0801 en ScreenSpot-Pro) es mayor que en el base (0,0424), lo que indica mayor dispersion en las coordenadas predichas pese a la mejora de precision.
- Soporte de idiomas documentado solo para ingles y chino; no se garantiza el rendimiento en castellano.
- El modelo esta orientado a Apple Silicon (MLX) y el uso en otros entornos no esta soportado por el autor.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de las fuentes de datos de terceros.
- El alcance del recuento de parametros (30B en el nombre) no esta verificado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/zouyee/Muse-Glimmer-1.5-30B-CUA-MLX-4bit
- Repositorio de scripts de entrenamiento y runtime: https://github.com/zouyee/dmlx
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (sin enlace directo en la informacion disponible)
- Datasets mencionados: OS-Copilot/OS-Atlas-data, showlab/ShowUI-desktop, ServiceNow/GroundCUA (sin enlaces directos en la informacion disponible)
