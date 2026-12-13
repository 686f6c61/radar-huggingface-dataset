# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts

## Resumen

Este repositorio contiene una cuantización de los pesos de nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, realizada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitectura Blackhole, TT-QuietBox 2). No es un modelo nuevo: es una conversión del modelo base de NVIDIA a formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) que el hardware Tensix puede ejecutar de forma nativa mediante TT-NN y tt-metal.

El modelo base es un transformer híbrido de tipo NemotronH (atención combinada con capas Mamba-2) con 31.577.940.288 parámetros totales y arquitectura MoE de aproximadamente 3B parámetros activos, de ahí el sufijo A3B. La cuantización reduce el peso empaquetado a 19,533 GB, lo que permite ejecutar el modelo en una sola NPU Blackhole de una placa p300c con un consumo de decodificación de 46,6 W.

La relevancia es doble: por un lado, demuestra que es posible servir un MoE de 30B en hardware no-GPU con pérdida de calidad medida y acotada (KL medio de 0,0328 frente a BF16 sobre 8.188 posiciones); por otro, publica el pipeline de cuantización (tensix-bfp-gptq) y el runner (tensix-runner) como código abierto, lo que facilita reproducir el proceso en otras variantes del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido NemotronH (atención + Mamba-2), MoE |
| Parametros totales | 31.577.940.288 |
| Parametros activos | Aproximadamente 3B (sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en expertos enrutados) y BFP8 (bfloat8_b en atención, Mamba-2 in/out y experto compartido); resto bf16/float32 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (código de herramientas bajo Apache 2.0) |
| Formato de pesos | safetensors con metadatos quant4.json; empaquetado Tensix vía pack_tensix.py |
| Tamano del repo | 63,2 GB (pesos empaquetados BFP4: 19,533 GB) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Libreria | transformers 5.23.0 (NemotronHForCausalLM) |
| Hardware objetivo | Tenstorrent Tensix (Blackhole, TT-QuietBox 2) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura NemotronH de NVIDIA, un diseño híbrido que intercala capas de atención con capas de estado recurrente Mamba-2 y utiliza mezcla de expertos (MoE) para mantener bajo el coste de inferencia pese a los 31,6B parámetros totales. El checkpoint incluye 52 capas (la model card verifica las capas 0, 26 y 51), y los tensores MTP opcionales han sido excluidos, fijando num_nextn_predict_layers a cero.

El proceso de cuantización de Xylolabs aplica block floating point con GPTQ: los expertos enrutados se almacenan en bfloat4_b, mientras que las proyecciones de atención, las entradas y salidas de Mamba-2 y el experto compartido se mantienen en bfloat8_b para preservar precisión en las rutas críticas. El resultado, con un KL medio de 0,0328 frente a BF16 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano, se empaqueta en el layout de tiles que TT-NN espera, de modo que la conversión a dispositivo es una operación directa de carga de tensores sin reformateo en tiempo de ejecución.

## Capacidades

- Generación de texto en seis idiomas (inglés, español, francés, alemán, italiano y japonés).
- Razonamiento y conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Mezcla de expertos con activación dispersa: solo se computa una fracción de los parámetros por token.
- Inferencia en dispositivo Tensix con verificación de equivalencia: 30 de 32 tokens greedy idénticos a transformers sobre los mismos pesos, y los 2 restantes dentro de un paso de bfloat16 del logit superior.
- Ejecución en transformers estándar en CPU/GPU con dtype bfloat16 y device_map automático.
- Soporte de decodificación sin MTP (los tensores de predicción multi-token están deshabilitados en este checkpoint).
- Capacidades de tool calling y agentes: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de generación de texto en appliances Tenstorrent: el modelo cabe en una sola NPU Blackhole de una placa p300c con 19,5 GB de pesos empaquetados, lo que permite desplegar un MoE de 30B en un nodo de bajo consumo (46,6 W en decodificación) sin GPU.
- Inferencia de borde o entornos con restricciones energéticas: con 13,9 tok/s de decodificación a batch 1 y 11,1 tok/s a profundidad 4096, encaja en escenarios donde el vatio es el factor limitante más que el throughput absoluto.
- Evaluación comparativa de cuantizaciones: el KL medio publicado (0,0328) y los scripts verify_grid.py permiten medir la degradación de BFP4 frente a BF16 en un pipeline propio antes de adoptar el checkpoint.
- Investigación en hardware alternativo: sirve como banco de pruebas para estudiar el comportamiento de MoE híbridos atención/Mamba-2 sobre Tensix y comparar con implementaciones en GPU.
- Prototipado multilingüe en Europa: al cubrir español, francés, alemán e italiano, es apto para demos de asistentes en esos idiomas sobre hardware de bajo consumo.
- Docencia y reproducción: el código de cuantización (tensix-bfp-gptq) y el runner (tensix-runner) permiten reproducir el proceso completo desde el checkpoint BF16 original.
- Prefill de prompts largos en pipelines por lotes: con 101 tok/s de prefill pp512, es viable para tareas de resumen o clasificación en lote donde la latencia de primer token (5.072,8 ms para 512 tokens) no es crítica.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, una NPU de placa p300c, batch 1, decodificación eager sin MTP, relojes de fábrica, media de 3 ejecuciones):

| Metrica | Valor |
|---|---|
| Prefill pp512 | 101 tok/s |
| Primer token con prompt de 512 tokens | 5.072,8 ms |
| Decodificacion tg128 | 13,9 tok/s |
| Decodificacion a profundidad 4096 | 11,1 tok/s |
| Potencia en decodificacion | 46,6 W |
| KL medio frente a BF16 | 0,0328 (8.188 posiciones, WikiText-2 y Wikipedia coreana) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria de dispositivo: 19,533 GB para los pesos BFP4 empaquetados; el checkpoint completo del repo ocupa 63,2 GB.
- GPU: no es el objetivo del checkpoint; puede cargarse en GPU con transformers 5.23.0 en bfloat16, pero requeriría del orden de 60 GB o más de memoria para los pesos sin cuantizar.
- Hardware nativo: NPU Tenstorrent Blackhole (una sola NPU de placa p300c), con TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- No cabe en GPU de consumo convencional en su forma BF16; la variante BFP4 está pensada para Tensix, no para CUDA.
- Despliegue: tensix-runner (commit 5fd3503) para ejecución en dispositivo; transformers con NemotronHForCausalLM para referencia en CPU/GPU; scripts pack_tensix.py y verify_grid.py para empaquetado y verificación.
- Latencia y throughput: ver tabla de benchmarks (13,9 tok/s de decodificación, 101 tok/s de prefill, 5.072,8 ms hasta el primer token con 512 tokens de prompt).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Este checkpoint (BFP4 Tensix) | 31,6B totales, ~3B activos | no disponible | openmdw-1.1 | Tenstorrent Blackhole | KL 0,0328 frente a BF16; 19,5 GB empaquetados |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,6B totales, ~3B activos | no disponible | openmdw-1.1 | GPU/CPU | Referencia de precisión completa |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | 31,6B totales, ~3B activos | no disponible | openmdw-1.1 | GPU/CPU | No disponibles en la información proporcionada |

No se dispone de datos de rendimiento de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está diseñado para Tensix; usarlo en GPU o CPU con transformers funciona, pero pierde la ventaja de rendimiento y no aprovecha el formato BFP4 nativo.
- La cuantización introduce degradación medible: KL medio de 0,0328 frente a BF16, con 2 de 32 tokens greedy distintos (aunque dentro de un paso de bfloat16 del logit superior).
- Los tensores MTP están excluidos y num_nextn_predict_layers es cero, por lo que no hay decodificación especulativa multi-token.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse un valor concreto.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; deben evaluarse por separado sobre el modelo base.
- Licencia openmdw-1.1: es necesario revisar sus términos antes de uso comercial; las herramientas de código (pack_tensix.py, verify_grid.py) están bajo Apache 2.0, pero los pesos heredan la licencia del modelo base.
- El rendimiento publicado corresponde a una configuración concreta (batch 1, relojes de fábrica, TT-NN 0.83.0); variaciones de firmware o versión de TT-NN pueden alterar los números.
- El número de descargas (155) y la ausencia de likes sugieren una adopción todavía muy limitada; conviene validar el checkpoint en el propio entorno antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner/tree/5fd350392f5354d3226a7308a6cccb6106af653b
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
