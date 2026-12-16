# rui232/openskydive-omni-3b-v4-1080-lora

## Resumen

OpenSkydive Omni-3B v4 1080p LoRA es un adaptador LoRA de tipo *action policy* desarrollado por el proyecto OpenSkydive (usuario rui232) sobre el modelo base Qwen/Qwen2.5-Omni-3B. No es un modelo independiente: se carga como adaptador PEFT sobre el checkpoint *thinker* fusionado de OpenSkydive compact-v2, que a su vez es Qwen2.5-Omni-3B más el adaptador `rui232/openskydive-omni-3b-compact-v2-lora`. Su propósito es emitir acciones compactas de escritorio en formato DSL (clics con coordenadas, pulsaciones de tecla, texto) a partir de capturas de pantalla de resolución 1080p.

El adaptador se entrenó específicamente para *grounding* de interfaz y acciones de escritorio a resolución nativa 1080p (`image_max_pixels = 2.359.296`). Con 29,93 millones de parámetros entrenables sobre un *thinker* de unos 4,73B, representa un caso de ajuste muy ligero y de bajo coste computacional: el entrenamiento completo cabe en una GPU de 16 GB (RTX 5060 Ti) gracias a una técnica de caché KV compartida por prefijo.

Es relevante porque demuestra que un adaptador LoRA de menos de 30M de parámetros puede mejorar de forma sustancial la precisión de *grounding* de un modelo omni de 3B en pantallas 1080p, con un formato de salida compacto y determinista apto para pipelines de agentes GUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el *thinker* de Qwen2.5-Omni-3B (transformer multimodal con torres de visión y audio congeladas) |
| Parametros totales | 29,93M entrenables (adaptador); ~4,73B en el *thinker* base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones propias de Qwen2.5-Omni-3B) |
| Idiomas soportados | en, zh |
| Licencia | qwen-research (Qwen Research License, uso no comercial de investigación/evaluación) |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`) |

Otros datos del adaptador: LoRA con r=16, alpha=32, dropout 0,05, aplicado a las proyecciones de atención y MLP del modelo de lenguaje; torres de visión y audio congeladas. Tamaño del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

El adaptador se aplica sobre el *thinker* de Qwen2.5-Omni-3B, un modelo multimodal que combina un modelo de lenguaje con torres de visión y audio. En este adaptador, únicamente se entrenan las proyecciones de atención y MLP del modelo de lenguaje mediante LoRA (r=16, alpha=32, dropout 0,05); las torres de visión y audio permanecen congeladas. La salida es un DSL de comandos compacto, una instrucción por línea, con línea `think:` opcional, por ejemplo `click 1280 540 Chrome app icon`, `key ctrl+l`, `type hello` o `done ...`.

El entrenamiento usó el dataset `retrain1080_mix`, con 1.432 registros y 408 imágenes, mayoritariamente pantallas de clase 1920×1080: 1.190 registros del subconjunto 1080p de GroundCUA, 120 de `desktop_game_v1` (escritorio, navegador y juegos), 80 de `synthetic_ui_v1` y 42 de una muestra de VideoCUA. La receta fue de 1 época y 179 pasos de optimizador, con learning rate 2e-5 coseno, bf16, acumulación de gradiente 8 y pérdida calculada solo sobre la respuesta. La innovación técnica destacable es el uso de caché KV compartida por prefijo (`training/train_prefix_lora.py`): el prefijo congelado de sistema e imagen se precalcula una vez por grupo de imágenes y su caché KV se clona por registro, lo que permite entrenar a 1080p en 16 GB de VRAM. La pérdida final fue 0,9592 (pérdida de ventana 0,7975), con un tiempo de entrenamiento de 1.701 s y un pico de VRAM de unos 14,0 GB en una NVIDIA RTX 5060 Ti de 16 GB.

## Capacidades

- Generación de acciones de escritorio en DSL compacto: clics con coordenadas, pulsaciones de tecla, escritura de texto y comandos `done`.
- *Grounding* de interfaz (UI grounding) sobre capturas de pantalla de resolución 1080p nativa.
- Comprensión multimodal de imagen y texto (heredada del *thinker* de Qwen2.5-Omni-3B, con torre de visión congelada).
- Soporte de línea `think:` opcional para razonamiento explícito antes de la acción.
- Capacidades multilingües limitadas a inglés y chino.
- No es un planificador de largo horizonte: emite una política de acción de un solo paso.
- Soporte de *tool calling* / *function calling*: no disponible (el formato de salida es un DSL propio, no herramientas estructuradas).
- Capacidades de audio: heredadas del modelo base, aunque el adaptador se entrenó para *grounding* visual.

## Casos de uso

- Automatización de escritorio guiada por captura de pantalla: el adaptador recibe una captura 1080p y emite un comando `click x y etiqueta` o `key ...` que un ejecutor de acciones interpreta; es adecuado porque su salida es un DSL determinista y de una línea, fácil de parsear.
- Agentes GUI en entornos controlados: integrado en un bucle de agente que captura pantalla, invoca al adaptador y ejecuta la acción, con un planificador externo que decide el objetivo de cada paso, ya que el adaptador no planifica a largo plazo.
- Evaluación de *grounding* de interfaz a 1080p: sirve como política de referencia para medir precisión de clic (bbox, strict, centro ≤24 px) en conjuntos como GroundCUA 1080p o `desktop_game_v1`.
- Refinamiento con un localizador visual: combinado con un localizador como Holo-3.1-0.8B que refina la etiqueta predicha, la precisión de clic sube de 52,5% a 60,0% en desktop60 y de 32,9% a 67,1% en GroundCUA gc73, por lo que es útil como primera etapa de un pipeline de dos modelos.
- Investigación sobre entrenamiento eficiente a alta resolución: el código de entrenamiento con caché KV compartida por prefijo (`training/train_prefix_lora.py`) sirve como referencia para ajustar modelos multimodales a 1080p en GPUs de 16 GB.
- Prototipado de automatización de juegos y navegador: el subconjunto `desktop_game_v1` cubre diseños de escritorio, navegador y juegos, por lo que es aplicable a tareas de clic y teclado en esos entornos.
- Clasificación y etiquetado de elementos de interfaz: la precisión de etiqueta alcanzada (60,0% en desktop60 y 90,4% en GroundCUA gc73) permite usarlo como etiquetador aproximado en pipelines de anotación asistida.

## Benchmarks y rendimiento

Evaluación con `eval_retrain1080.py` sobre conjuntos 1080p reservados, usando coordenadas crudas del adaptador (sin *grounder*; el acierto de bbox permite un margen de 4 px):

| Conjunto de evaluación | Base click bbox | v4 click bbox | v4 strict | v4 centro ≤24 px | Precisión de etiqueta |
|---|---:|---:|---:|---:|---:|
| `desktop_game_v1` desktop60 (40 clics, 20 teclas) | 30,0% (12/40) | 52,5% (21/40) | 52,5% (21/40) | 40,0% (16/40) | 60,0% |
| `groundcua_1080` gc73 (73 clics, ≥1600 px de ancho) | 15,0% (6/40)* | 32,9% (24/73) | 30,1% (22/73) | 19,2% (14/73) | 90,4% |

\* La base se evaluó sobre los primeros 40 registros (`eval_base_gc40.json`) y la versión final sobre los 73 registros (`eval_final_gc73.json`), por lo que esas dos filas no son una comparación homogénea.

Con el localizador visual local Holo-3.1-0.8B refinando la etiqueta predicha (`results/eval_final_*_holo.json`):

| Conjunto | click bbox | strict | centro |
|---|---:|---:|---:|
| desktop60 | 60,0% | 60,0% | 60,0% |
| GroundCUA gc73 | 67,1% | 67,1% | 50,7% |

Estos números corresponden a particiones de evaluación 1080p distintas y no son directamente comparables con los resultados del benchmark GroundCUA `strat120` para Holo-3.1-4B o GroundingHead v5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; el adaptador ocupa 0,1 GB y se suma al modelo base Qwen2.5-Omni-3B (~4,73B en el *thinker*). Como referencia de entrenamiento, el pico fue de ~14,0 GB en una RTX 5060 Ti de 16 GB a 1080p.
- GPU recomendadas: no disponible para inferencia; para entrenamiento se usó una NVIDIA RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: sí para entrenamiento con la técnica de caché KV compartida (16 GB); el requisito de inferencia depende del modelo base y de la cuantización elegida, dato no disponible.
- Opciones de despliegue: PEFT (carga del adaptador sobre el *thinker* fusionado); no se indican vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive Omni-3B v4 1080p LoRA (este) | 29,93M adaptador sobre ~4,73B | no disponible | 52,5% desktop60; 32,9% gc73 (bbox) | qwen-research | Hugging Face |
| Qwen/Qwen2.5-Omni-3B (base) | ~4,73B *thinker* | no disponible | 30,0% desktop60; 15,0% gc40 (bbox) | Qwen Research License | Hugging Face |
| OpenSkydive Omni-3B compact v2 LoRA | no disponible | no disponible | no disponible | qwen-research | Hugging Face |
| Holo-3.1-0.8B (localizador de refinamiento) | ~0,8B | no disponible | 67,1% gc73 con refinamiento | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es una política de acción de un solo paso; no es un planificador de largo horizonte ni un agente autónomo de uso de computadora general.
- La mayoría de los fotogramas de entrenamiento son recortes y fotogramas completos de UI de GroundCUA más diseños sintéticos; la generalización a escritorios reales y desordenados sigue siendo limitada.
- Riesgo de alucinación en coordenadas y etiquetas: la precisión de clic sin refinamiento es del 32,9% en GroundCUA gc73 y del 52,5% en desktop60, por lo que en producción conviene combinarlo con un localizador o validación.
- Idiomas limitados a inglés y chino.
- Licencia Qwen Research License: uso no comercial de investigación y evaluación; restringe el uso comercial.
- Requiere cargarse sobre el *thinker* fusionado de OpenSkydive compact-v2 (`qwen25-omni-3b-compact-v2-thinker-fp16`) para una fidelidad óptima; cargarlo sobre otro checkpoint puede degradar el rendimiento.
- Las métricas de evaluación no son comparables con las del benchmark GroundCUA `strat120` de Holo-3.1-4B o GroundingHead v5.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rui232/openskydive-omni-3b-v4-1080-lora
- Proyecto OpenSkydive: https://github.com/wr-web/openskydive
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Adaptador relacionado Omni-3B compact v2 LoRA: https://huggingface.co/rui232/openskydive-omni-3b-compact-v2-lora
- Grounding Head v5 524K: https://huggingface.co/rui232/openskydive-grounding-head-v5-524k
- Localizador Holo-3.1-0.8B: https://huggingface.co/Hcompany/Holo-3.1-0.8B
