# WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3

## Resumen

Ternary Bonsai 2.5 27B PQ2_0 NInfer v3 es un artefacto cuantizado del modelo Ternary Bonsai 2.5 27B de PrismML, empaquetado en formato `.ninfer` por WaveCut para su uso exclusivo con el motor de inferencia NInfer-all (un fork de NInfer). El modelo emplea pesos ternarios con una representación PQ2_0 de 2,125 bits por peso, con escalas binary16 por grupo de 128 y rotación Hadamard, lo que reduce el modelo completo (64 capas, torre de visión y cabeza MTP) a un único fichero de 7,37 GiB.

El propósito del artefacto es permitir la ejecución de un modelo de 27B parámetros con capacidades de visión y generación especulativa (MTP) en GPUs de consumo, específicamente las RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000, donde no cabría un checkpoint en BF16. Es relevante porque demuestra que la cuantización ternaria combinada con rotaciones Hadamard puede mantener un modelo multimodal grande en menos de 8 GiB, a costa de una perplejidad de 6,665 (frente a 5,631 del modelo Bonsai 2 en la misma familia).

El modelo base subyacente es Qwen3.8-27B en su variante Bonsai, con torre de visión del Qwen3.8-27B oficial y una cabeza MTP afinada por PrismML a partir de Bonsai 2. La arquitectura incluye proyecciones ternarias en el cuerpo de texto y controles GDN (capas lineales de atención tipo Gated DeltaNet) en BF16/FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida basada en Qwen3.8-27B con 64 capas de proyecciones ternarias y controles GDN; incluye torre de visión y cabeza MTP especulativa |
| Parametros totales | 27B (denominación nominal; no se detalla desglose exacto) |
| Parametros activos | No aplica (no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria PQ2_0 (2,125 bits/peso) con escalas binary16 por grupo de 128 y rotación Hadamard; MTP en Q4_0; torre de visión en Q4/Q5/Q6/Q8; controles GDN en BF16/FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Fichero único `.ninfer` (7.916.473.344 bytes, 7,37 GiB) para NInfer-all; modelo base en GGUF |
| Tamano del repositorio | 7,9 GB |
| Libreria de inferencia | ninfer (requiere NInfer-all, no compatible con NInfer upstream) |
| Pipeline | image-text-to-text (multimodal) |

## Arquitectura y entrenamiento

El artefacto es una conversión del checkpoint GGUF `Ternary-Bonsai-2.5-27B-PQ2_0-mtp.gguf` y su proyector `Ternary-Bonsai-2.5-27B-mmproj-BF16.gguf`, ambos publicados por PrismML. La conversión se realizó con la receta `bonsai2_27b_ternary` de NInfer-all. Las proyecciones de texto (64 capas), la cabeza de salida y la tabla de tokens usan códigos ternarios PQ2_0 con escalas binary16 por cada 128 elementos, almacenados con rotación Hadamard y un vector de signos auxiliar (`hadamard_signs`) por proyección; el motor restaura cada fila de token con los signos de la anchura oculta. Los controles GDN (norms, convolución, `A_log`, `dt_bias`) se almacenan en BF16 y FP32, reconstruidos según las convenciones del exportador de llama.cpp.

La cabeza MTP proviene del bloque 64 del GGUF `-mtp` original, con matrices en formato Q4_0 copiadas byte a byte y afinada por PrismML desde la cabeza de Bonsai 2. La cabeza de propuesta usa las filas de la cabeza de salida correspondientes a los 131.072 tokens más frecuentes del ranking de NInfer. La torre de visión es la de Qwen3.8-27B en formatos de grupo Q4/Q5/Q6/Q8. El modelo no incluye adaptador DFlash2. No se proporcionan datos sobre volumen de entrenamiento, composición del dataset ni procesos de RLHF/DPO.

## Capacidades

- Generación de texto autorregresiva con decodificación especulativa mediante cabeza MTP (con opción `--full-draft-head` para usar la cabeza completa en lugar de los 131.072 tokens más frecuentes).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión de Qwen3.8-27B.
- Atención lineal mediante controles GDN (Gated DeltaNet) combinada con capas de atención estándar.
- Ejecución en GPUs de consumo de gama alta (RTX 3090, RTX 4090, RTX 5090) y profesional (RTX PRO 6000) con un solo fichero de 7,37 GiB.
- Soporte multilingüe: no confirmado en la información disponible (heredado presumiblemente del tokenizador Qwen3.8, pero no se declara).
- Tool calling, agentes y razonamiento multi-paso: no documentado explícitamente en la información disponible.

## Casos de uso

- **Inferencia multimodal en estaciones de trabajo con una sola GPU**: el fichero de 7,37 GiB cabe íntegro en una RTX 3090 (24 GB), RTX 4090 (24 GB), RTX 5090 (32 GB) o RTX PRO 6000, permitiendo procesar imágenes y texto sin descarga de pesos a RAM.
- **Chat interactivo de baja latencia en local**: con la cabeza MTP, el autor reporta 201,4 tok/s en RTX 3090, 244,8 en RTX 4090, 368,2 en RTX 5090 y 361,7 en RTX PRO 6000 para chat corto (datos de septiembre de 2026, aunque corresponden al modelo Ternary Bonsai 2 27B y no a esta variante concreta).
- **Servicio concurrente de varios usuarios**: el autor indica que PQ2_0 escala mejor que PTQ1_0 con varias peticiones simultáneas y en procesamiento de prompts, lo que lo hace adecuado para un endpoint multiusuario en una GPU.
- **Investigación en cuantización ternaria**: el artefacto sirve como referencia reproducible de un pipeline ternario con rotaciones Hadamard y escalas binary16, útil para estudiar el impacto de la cuantización en perplejidad (6,665 frente a 5,631 del modelo Bonsai 2).
- **Prototipado de aplicaciones visión-lenguaje**: con la torre mmproj de Qwen3.8-27B, se pueden crear demos de descripción de imágenes, VQA o extracción de datos de documentos en máquinas sin GPUs de datacenter.
- **Evaluación de cabezas especulativas**: la inclusión de la cabeza MTP Q4_0 y de la cabeza de propuesta truncada permite comparar estrategias de drafting y medir el impacto de `--full-draft-head` en throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado es la perplejidad: 6,665 para esta variante PQ2_0, frente a 6,667 para PTQ1_0 y 5,631 para Ternary Bonsai 2 27B (8,87 GiB).

| Modelo | Cuantizacion | Perplejidad |
|---|---|---|
| Ternary Bonsai 2.5 27B PQ2_0 (este artefacto) | Ternaria PQ2_0, 2,125 bits/peso | 6,665 |
| Ternary Bonsai 2.5 27B PTQ1_0 | Ternaria PTQ1_0 | 6,667 |
| Ternary Bonsai 2 27B | Ternaria | 5,631 |

Throughput reportado para **Ternary Bonsai 2 27B** (no esta variante) en chat corto con drafter DFlash2: 201,4 tok/s (RTX 3090), 244,8 tok/s (RTX 4090), 368,2 tok/s (RTX 5090) y 361,7 tok/s (RTX PRO 6000).

## Requisitos de hardware

- **VRAM estimada**: 7,37 GiB para los pesos; con los buffers de la torre de visión, la KV cache y el runtime, se estima holgadamente por debajo de 16 GB, aunque el autor no publica cifras exactas de pico.
- **GPU recomendadas**: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 (etiquetadas explícitamente por el autor).
- **Compatibilidad consumer**: sí, cabe en todas las GPU de gama alta mencionadas; para arquitecturas Pascal y Volta se indica la imagen Docker con `cuda12.9`.
- **Despliegue**: exclusivamente mediante NInfer-all (rama `master`), ya sea instalando desde sus releases de GitHub o usando la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. Las builds estándar de NInfer rechazan el fichero porque no soportan `t2_g128_fp16` ni el Use auxiliar `hadamard_signs`. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI para este formato `.ninfer`.
- **Latencia y throughput**: no publicados para esta variante. Con MTP se espera que PQ2_0 supere a PTQ1_0 en prompts y concurrencia, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Perplejidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PQ2_0 (este) | 27B | No disponible | PQ2_0, 2,125 bits/peso, 7,37 GiB | 6,665 | Apache-2.0 | Hugging Face; requiere NInfer-all |
| Ternary Bonsai 2.5 27B PTQ1_0 | 27B | No disponible | PTQ1_0 | 6,667 | Apache-2.0 | Hugging Face (WaveCut); requiere NInfer-all |
| Ternary Bonsai 2 27B | 27B | No disponible | Ternaria, 8,87 GiB | 5,631 | No disponible | Hugging Face; incluye drafter DFlash2 |
| Qwen3.8-27B (modelo base) | 27B | No disponible | Q4/Q5/Q6/Q8 en mmproj oficial | No disponible | No disponible | Hugging Face (prism-ml) |

La variante PQ2_0 es más rápida con MTP, con concurrencia y en prompts; PTQ1_0 decodifica una sola petición más rápido sin drafter y deja más margen para ventanas de contexto más largas. Ternary Bonsai 2 27B ofrece la mejor perplejidad de la familia pero ocupa más espacio.

## Limitaciones y advertencias

- **Dependencia de un fork no oficial**: el fichero solo funciona con NInfer-all; NInfer upstream lo rechaza. El mantenimiento depende de un único desarrollador que ha solicitado patrocinio para costear alquileres de GPU.
- **Perplejidad degradada**: 6,665 frente a 5,631 del modelo Bonsai 2, lo que sugiere un impacto medible de la cuantización ternaria en la calidad del modelado de lenguaje.
- **Sin benchmarks publicados**: no hay MMLU, HumanEval, GSM8K ni evaluaciones de visión que permitan calibrar la calidad real del modelo.
- **Sin datos de entrenamiento**: no se informa del número de tokens, composición del dataset ni si hubo RLHF/DPO.
- **Idiomas no declarados**: no se especifica el soporte multilingüe, aunque el tokenizador Qwen3.8 sugiere cobertura amplia no verificada.
- **Contexto no declarado**: no se publica la ventana máxima, y el autor advierte que PTQ1_0 deja más margen para ventanas largas que PQ2_0.
- **Licencia**: Apache-2.0 en el artefacto, pero la disponibilidad comercial depende de las condiciones del modelo base (PrismML) y del motor NInfer-all, que no se detallan.
- **Riesgo de alucinación y sesgos**: no evaluado en la información disponible; los modelos cuantizados agresivamente suelen mostrar mayor propensión a errores en tareas de razonamiento largo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Variante PTQ1_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all
- Ternary Bonsai 2 27B: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor para patrocinio: https://selit.ski/#contact
