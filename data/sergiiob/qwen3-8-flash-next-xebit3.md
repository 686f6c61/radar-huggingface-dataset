# SergiioB/Qwen3.8-Flash-Next-XeBit3

## Resumen

Qwen3.8-Flash-Next-XeBit3 es un checkpoint cuantizado del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicado por el desarrollador independiente SergiioB para su motor de inferencia xe-serve v0.7.0 o superior. El objetivo no es ofrecer un modelo nuevo, sino una publicación de reproducibilidad: empaquetar los pesos en un formato nativo para GPUs Intel Arc Xe2 (Battlemage), en concreto las tarjetas Arc Pro B70, de modo que el modelo pueda cargarse y ejecutarse en hardware Intel sin depender de CUDA.

El checkpoint contiene el decodificador cuantizado (125,74 B de parámetros), una tabla PLE LM4 de 16x160 (25,6 GB), un sidecar de visión (0,836 GiB), un sidecar MTP (1,035 GiB), tokenizer y un inventario SHA-256 en `quant_receipt.json`. El formato de los expertos enrutados es XeBit3, con una media efectiva de 3,504 bits por peso en el decodificador y un payload total de repositorio de 77,03 GiB (82,71 GB). La arquitectura subyacente es un transformer MoE con capacidades de visión, según los tags del repositorio.

Es relevante porque documenta una ruta de despliegue de un modelo MoE de gran tamaño en GPUs Intel Arc profesionales mediante cuantización agresiva y caché de expertos en tres niveles, un escenario poco cubierto por las herramientas habituales (vLLM, llama.cpp, TGI). Conviene subrayar que el autor declara explícitamente que se trata de un checkpoint de reproducibilidad y no de un resultado de calidad BF16, velocidad de serving, validación de visión ni receta para VRAM baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión (modelo base Qwen3.8-Flash-Next); checkpoint cuantizado en formato XeBit3 |
| Parametros totales | 16.064.096.163 (según safetensors del repo); el decodificador del modelo base se reporta como 125,74 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | XeBit3 para expertos enrutados (3,504 bits efectivos por peso en decodificador); dequantización FP8 por bloques 128x128 en FP32, bloques Hadamard firmados con semilla 101, selección de escala MSE por grupo de 16 pasos; tabla PLE LM4 v2 16x160 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (100 archivos, 2.011 tensores); sidecars de visión y MTP; tokenizer; `quant_receipt.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con mezcla de expertos (MoE) y capacidades multimodales de imagen-texto, según los tags del repositorio (`moe`, `vision`, `image-text-to-text`). El checkpoint XeBit3 no reentrena el modelo: aplica una cuantización post-entrenamiento orientada a hardware Intel Arc. El decodificador ocupa 51,294 GiB con 125,74 B de parámetros y 3,504 bits efectivos por peso; los expertos enrutados suponen 46,055 GiB del total.

El proceso de conversión se documenta en `quant_receipt.json`: dequantización FP8 por bloques 128x128 en FP32, bloques Hadamard firmados con semilla 101 y selección exhaustiva de escala MSE por grupo en 16 pasos. Además del decodificador, el paquete incluye una tabla PLE LM4 v2 de 16x160 (80 bytes por fila, 12.800 valores BF16 verificados contra el oráculo de Hugging Face), un sidecar de visión de 0,836 GiB y un sidecar MTP de 1,035 GiB. El motor xe-serve soporta ejecución en pipeline paralelo (PP2) con paridad de vocabulario completa frente a la configuración de una tarjeta con caché de tres niveles (`ndiff = 0 / 248.320`), así como caché automática de expertos en tres niveles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno, según la pipeline `image-text-to-text` y el tag `conversational`.
- Procesamiento de imagen y texto (visión), aunque el autor indica que la inferencia extremo a extremo con imágenes está pendiente de validación.
- Razonamiento y mezcla de expertos: el decodificador MoE enruta tokens a expertos especializados, con caché de expertos en tres niveles en xe-serve.
- Decodificación especulativa mediante el sidecar MTP incluido, si bien el autor no reclama mejoras de velocidad ni igualdad de salida para MTP.
- Despliegue en GPUs Intel Arc Xe2 (Battlemage), incluyendo Arc Pro B70 en configuraciones de una y dos tarjetas con pipeline paralelo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de modelos MoE grandes en hardware Intel Arc: el checkpoint permite cargar un decodificador de 125,74 B en una o dos Arc Pro B70 y medir rutas de carga y decodificación, útil para equipos que quieren validar Battlemage como plataforma de inferencia.
- Reproducibilidad de cuantización: `quant_receipt.json` incluye método, censo, resultados de control y hashes SHA-256, lo que permite reproducir la conversión XeBit3 y verificar la integridad de los 100 archivos safetensors.
- Investigación en cuantización extrema: con 3,504 bits efectivos por peso y selección de escala MSE por grupo, sirve como caso de estudio para analizar el impacto de la cuantización en modelos MoE con visión.
- Desarrollo y pruebas de xe-serve: el checkpoint es el artefacto de referencia para probar pipeline paralelo (PP2), caché automática de expertos en tres niveles y colocación automática entre GPUs Arc visibles.
- Serving experimental en entornos Intel: con `xe-serve serve --pp auto --devices all --moe-cache-slots auto` se puede levantar un endpoint HTTP en el puerto 8000 para pruebas internas de integración.
- Benchmarking de decodificación especulativa: el sidecar MTP incluido permite experimentar con decodificación especulativa, aunque el autor no reclama ganancias de velocidad ni igualdad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reclama calidad BF16, velocidad de serving, validación de visión ni receta para VRAM baja a partir de este checkpoint. Los únicos resultados de control publicados son de paridad y verificación:

| Prueba | Estado | Resultado |
|---|---|---|
| Cargador de almacenamiento xe-serve | Superada | 100 archivos safetensors, 2.011 tensores |
| Control de tabla LM4 | Superada | LM4 v2 16x160, 80 B/fila; 12.800 valores BF16 coinciden con el oráculo |
| PP2 frente a una tarjeta con caché de tres niveles | Superada | `ndiff = 0 / 248.320` en vocabulario completo |
| Ejecución en una Arc Pro B70 | Probada | Ruta de carga y decodificación medida; sin cifra de throughput |
| Ejecución en dos Arc Pro B70 | Probada | Ruta de carga y decodificación PP2 medida; sin cifra de throughput |
| Evaluación de calidad KL frente a BF16 | Pendiente | No reclamar calidad BF16 |
| Aceleración MTP e igualdad de salida | Pendiente | Sin cifra de velocidad ni calidad MTP |
| Inferencia de visión extremo a extremo | Pendiente | Sin soporte de entrada de imagen reclamado |
| Serving concurrente | Pendiente | Sin cifra de throughput agregado ni multi-cliente |
| Tarjetas de 10-16 GB de VRAM | Pendiente | No validado para B570, B580 ni Pro B50 |

## Requisitos de hardware

- VRAM estimada: el payload del repositorio es de 77,03 GiB (82,71 GB); el decodificador solo ocupa 51,294 GiB. No se documenta una cifra de VRAM mínima para inferencia.
- GPU validadas: Intel Arc Pro B70 (Xe2 Battlemage), en configuraciones de una y dos tarjetas. El autor probó carga y decodificación en ambas, sin publicar throughput.
- GPU no validadas: Intel Arc B570, B580 y Pro B50 (tarjetas de 10-16 GB de VRAM); el autor marca esta validación como pendiente.
- Cabe en GPU de consumo: no disponible. El autor no valida tarjetas de consumo ni de VRAM reducida.
- Opciones de despliegue: exclusivamente xe-serve v0.7.0 o superior (repositorio `SergiioB/xe-serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Modos de serving: pipeline paralelo (`--pp 2` o `--pp auto`), caché automática de expertos en tres niveles (`--moe-cache-slots auto`) y colocación automática entre GPUs visibles (`--devices all`).
- Latencia y throughput: no disponibles. El autor declara explícitamente que no se reclama ninguna cifra de velocidad de serving.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-XeBit3 (este) | 125,74 B en decodificador; 16,06 B en safetensors del repo | no disponible | safetensors XeBit3 | qwen-community-1.0 | Intel Arc Xe2 (B70) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | qwen-community-1.0 | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros checkpoints cuantizados del mismo modelo base ni de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor califica el checkpoint como publicación de reproducibilidad, no como resultado de calidad BF16, velocidad de serving, validación de visión ni receta para VRAM baja.
- Evaluación de calidad KL frente a BF16 pendiente: no se puede afirmar que la cuantización XeBit3 preserve la calidad del modelo base.
- Inferencia de visión extremo a extremo pendiente: aunque se incluye el sidecar de visión, no se reclama soporte de entrada de imagen en serving.
- Aceleración MTP pendiente: el sidecar está incluido, pero no se reclama ganancia de velocidad ni igualdad de salida.
- Serving concurrente pendiente: no hay cifras de throughput agregado ni soporte multi-cliente validado.
- Tarjetas de 10-16 GB de VRAM (B570, B580, Pro B50) no validadas.
- Dependencia estricta de xe-serve v0.7.0 o superior; versiones anteriores no incluyen la ruta de serving completa de Flash-Next XeBit3.
- Licencia Qwen Community License 1.0: es necesario revisar `LICENSE` antes de cualquier uso comercial; el repositorio usa `license: other` con `license_name: qwen-community-1.0`.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen3.8-Flash-Next-XeBit3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Discord de soporte: https://discord.gg/VvJ5urCfva
