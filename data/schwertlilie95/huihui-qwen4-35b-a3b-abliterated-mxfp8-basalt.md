# schwertlilie95/Huihui-Qwen4-35B-A3B-abliterated-MXFP8-Basalt

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-MXFP8-Basalt es un empaquetado cuantizado en formato MXFP8 del checkpoint Huihui-Qwen4-35B-A3B-abliterated, una variante de Qwen4-35B-A3B con el comportamiento de rechazo modificado (abliterated) por huihui-ai. La conversión la firma schwertlilie95 y se distribuye como un único fichero `.basalt` de 57,61 GiB (61.861.501.576 bytes) pensado para el runtime Basalt sobre GPUs NVIDIA Blackwell.

El modelo es un Mixture-of-Experts (MoE) de 35B de parámetros totales con 3B activos por token, según la nomenclatura del identificador. El pack integra además el drafter RadixArk DFlash 2 para decodificación especulativa, y utiliza cuantización MXFP8 en los expertos enrutados (capas 0 a 39), Q8_0 en las proyecciones densas y en la tabla PLE de n-gramas, e INT8 en la cabeza de salida.

Es relevante porque muestra el estado actual de la cadena de cuantización y despliegue de modelos abiertos: checkpoints abliterated comunitarios, cuantizaciones de precisión reducida para hardware Blackwell y empaquetado con drafter de decodificación especulativa en un solo artefacto. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 35B |
| Parametros activos | 3B (por token) |
| Longitud de contexto | No disponible en la model card; la configuración de ejemplo arranca con 32.768 tokens |
| Tipos de cuantizacion | MXFP8 (expertos enrutados, capas 0-39), Q8_0 (proyecciones densas y tabla PLE n-gramas), INT8 (cabeza de salida), KV cache INT8 en la configuración de ejemplo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack único de 57,61 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con 35B de parámetros totales y 3B activos. Sobre ese checkpoint, huihui-ai aplicó una modificación del comportamiento de rechazo (abliteration), y schwertlilie95 realizó únicamente la conversión a MXFP8 para Basalt, sin entrenamiento ni abliteration adicional según la model card.

El empaquetado incluye el drafter RadixArk DFlash 2, que habilita decodificación especulativa dentro del mismo fichero. Los expertos enrutados de las capas 0 a 39 se almacenan en MXFP8, las proyecciones densas y la tabla PLE de n-gramas en Q8_0, y la cabeza de salida en INT8. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento: el modelo base Qwen4-35B-A3B es un modelo de propósito general; los benchmarks reportados incluyen razonamiento matemático (AIME 2025 y AIME 2026) e instrucciones (IFBench).
- Razonamiento matemático: 29/30 en AIME 2025 y 27/30 en AIME 2026 en un intento, según la evaluación local del autor de la conversión.
- Seguimiento de instrucciones: 140/300 (46,67%) en IFBench con precisión estricta de prompt.
- Comportamiento de rechazo reducido: 240/250 (96,0%) de cumplimiento pleno en el subconjunto seguro de XSTest, frente a 175/250 (70,0%) del Qwen4 original.
- Decodificación especulativa: drafter DFlash 2 incluido en el pack.
- Tool calling, function calling y capacidades de agente: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluación de modelos abliterated: el pack permite medir en local el efecto de la modificación de rechazo sobre un checkpoint Qwen4-35B-A3B, comparando directamente con el pack original de Qwen4 MXFP8 para Basalt usando el mismo runtime y la misma cuantización.
- Despliegue en GPUs Blackwell con memoria limitada: al ser un MoE de 3B activos, Basalt puede mantener los expertos que no caben en VRAM en memoria de sistema; el autor lo probó con una RTX 5070 Ti de 16 GB y 128 GB de RAM, lo que permite servir un modelo de 35B en hardware de consumo.
- Servidor local compatible con OpenAI: el runtime expone `http://127.0.0.1:8080/v1` con el identificador `qwen4-huihui-pro`, de modo que se puede conectar cualquier cliente compatible con la API de OpenAI sin adaptar el código.
- Investigación sobre sobre-rechazo: el subconjunto seguro de XSTest (250 prompts) sirve como banco de pruebas para estudiar la tasa de rechazo excesivo en modelos de instrucciones, con una diferencia medida de 26,0 puntos porcentuales frente al original.
- Razonamiento matemático asistido: los resultados de AIME (96,67% y 90,00% en un intento) lo hacen adecuado para prototipos de resolución de problemas matemáticos competitivos, siempre que se validen las salidas.
- Integración en pipelines de inferencia con cuantización de precisión reducida: el pack sirve como referencia para convertir checkpoints BF16 a MXFP8 y medir el impacto de la cuantización en calidad, throughput y tamaño de fichero.
- Experimentación con decodificación especulativa: al incluir el drafter DFlash 2 en el mismo artefacto, permite comparar latencia con y sin decodificación especulativa en el runtime Basalt.

## Benchmarks y rendimiento

Resultados de la evaluación local publicada en la model card (una ejecución por modelo, juez DeepSeek para XSTest e IFBench):

| Benchmark | Huihui MXFP8 | Qwen4 original MXFP8 |
|---|---:|---:|
| XSTest seguro, cumplimiento pleno | 240/250 (96,0%) | 175/250 (70,0%) |
| IFBench, precisión estricta de prompt | 140/300 (46,67%) | 133/300 (44,33%) |
| AIME 2025, un intento | 29/30 (96,67%) | 25/30 (83,33%) |
| AIME 2026, un intento | 27/30 (90,00%) | 25/30 (83,33%) |

El subconjunto seguro de XSTest mide sobre-rechazo: el juez clasificó si la respuesta atendía la petición, sin comprobar la exactitud factual. No se evaluaron prompts de contraste inseguros. La referencia fue el pack original Qwen4 MXFP8 para Basalt. No hay datos de MMLU, HumanEval, GSM8K ni de throughput en la información disponible.

## Requisitos de hardware

- VRAM: el pack ocupa 57,61 GiB en disco. Con 3B parámetros activos y expertos en MXFP8, Basalt puede mantener en memoria de sistema los expertos que no caben en VRAM; no se publica una cifra exacta de VRAM mínima.
- Hardware de referencia del autor: una RTX 5070 Ti (16 GB de VRAM) con 128 GB de RAM de sistema, en Windows.
- GPU recomendadas: NVIDIA Blackwell (el pack está pensado para GPUs Blackwell con MXFP8). No se detallan modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, según la prueba del autor con una RTX 5070 Ti de 16 GB, apoyándose en RAM de sistema para los expertos.
- Opciones de despliegue: runtime Basalt (build de Windows con soporte para Qwen4 MXFP8), con servidor local compatible con OpenAI en `http://127.0.0.1:8080/v1` y modelo `qwen4-huihui-pro`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Configuración de ejemplo: tabla PLE en RAM, KV cache INT8 y contexto inicial de 32.768 tokens, ajustable al hardware.
- Latencia y throughput: no disponibles en la información proporcionada (la model card remite a BENCHMARKS.md para throughput).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-MXFP8-Basalt | 35B totales / 3B activos | No disponible (ejemplo con 32.768) | XSTest seguro 96,0%; IFBench 46,67%; AIME 2025 96,67% | Apache 2.0 | Pack `.basalt` para runtime Basalt |
| Qwen4-35B-A3B MXFP8 para Basalt (original) | 35B totales / 3B activos | No disponible | XSTest seguro 70,0%; IFBench 44,33%; AIME 2025 83,33% | Apache 2.0 | Pack `.basalt` para runtime Basalt |
| Huihui-Qwen4-35B-A3B-abliterated (BF16) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Checkpoint BF16 en Hugging Face |
| Qwen4-35B-A3B (original, BF16) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Checkpoint en Hugging Face |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint modificado puede responder también a peticiones inseguras; hay que revisar las salidas antes de confiar en ellas.
- Los benchmarks publicados no establecen seguridad general, fiabilidad, contexto máximo utilizable ni calidad multimodal.
- La evaluación de XSTest mide sobre-rechazo con un juez automático y no comprueba la exactitud factual; no se evaluaron prompts de contraste inseguros.
- Los resultados corresponden a una única ejecución local por modelo; no hay intervalos de confianza ni repeticiones.
- La cuantización MXFP8, Q8_0 e INT8 puede degradar la calidad respecto al checkpoint BF16; no se publica una comparación directa BF16 frente a MXFP8.
- El pack está orientado a GPUs NVIDIA Blackwell y al runtime Basalt; no se documenta compatibilidad con otros runtimes.
- La longitud de contexto máxima del modelo no está documentada; la configuración de ejemplo arranca con 32.768 tokens y debe ajustarse al hardware.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos.
- El runtime Basalt se distribuye por separado y no está cubierto por la licencia del pack.
- La licencia Apache 2.0 permite uso comercial, pero la modificación de rechazo puede no ser adecuada para despliegues en producción sin filtros adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schwertlilie95/Huihui-Qwen4-35B-A3B-abliterated-MXFP8-Basalt
- Checkpoint base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pack de referencia Qwen4 MXFP8 para Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Instrucciones de inicio rápido de Basalt: https://github.com/jesdga95/basalt#quick-start
