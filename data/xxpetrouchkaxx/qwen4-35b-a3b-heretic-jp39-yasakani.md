# xxPetrouchkaxx/Qwen4-35B-A3B-Heretic-JP39-YASAKANI

## Resumen

Qwen4-35B-A3B-Heretic-JP39-YASAKANI es un ajuste fino en japonés del modelo `yanauto/Qwen4-35B-A3B-Heretic` (a su vez derivado de `Qwen/Qwen4-35B-A3B`), distribuido en el formato propietario `.yq4` del runtime YASAKANI. Lo publica el usuario `xxPetrouchkaxx` y su objetivo es recuperar el rendimiento en japonés que se pierde al aplicar abliteration (eliminación de direcciones de rechazo) al modelo oficial: según la model card, la versión Heretic Baseline cae de 96,0 % a 88,5 % en JCommonsenseQA y de 0,609 a 0,359 en exact match de QA extractiva sobre JSQuAD, y este ajuste devuelve esas métricas a niveles cercanos o superiores al modelo oficial.

El modelo sigue la arquitectura MoE de Qwen4 con 35B parámetros totales y 3B activos por token, y el ajuste se limita exclusivamente a la capa 39 (última) y a `lm_head`, mediante LoRA fusionado y regularización KL contra la distribución del modelo base. La motivación práctica es doble: corregir el deterioro del japonés tras la abliteration y mantener el rendimiento del decodificado especulativo DFlash2 del runtime YASAKANI, que exige que los pesos sigan siendo compatibles con el formato y la cuantización Q8_32 originales.

Es relevante ahora porque muestra un patrón reproducible de reparación selectiva de modelos abliterated (capas finales + cabeza de salida, con KL fuerte) sin reentrenar el modelo completo, y porque el artefacto es un reemplazo directo (drop-in) de un único archivo dentro de una instalación YASAKANI existente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), ajuste solo en capa 39 y `lm_head` |
| Parámetros totales | 35B (según nombre del modelo; no se detalla en la card) |
| Parámetros activos | 3B (según nombre del modelo; no se detalla en la card) |
| Longitud de contexto | No disponible en la card; el benchmark usa `--max-ctx 524288` |
| Tipos de cuantización | Q8_32 (pesos `qwen4_p1_max32.yq4`); PLE en FP8 (`qwen4.ple8`); torre de visión y draft DFlash2 en Q8 |
| Idiomas soportados | Japonés (`ja`) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.yq4` (formato nativo YASAKANI, 19.206.526.656 bytes); no hay safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un MoE Qwen4 de 35B parámetros totales con 3B activos. El ajuste no toca la mayor parte de la red: solo se entrenan los expertos compartidos de la capa 39 (`L39.sh.*`), la mezcla de salida (`final_hc.*`) y un LoRA sobre `lm_head` con rango 16, alpha 16 y tasa de aprendizaje 1/3 de la del cuerpo. Las entradas a la capa 39 se extrajeron con la DLL de YASAKANI, verificando que la reimplementación en PyTorch coincide con la DLL con error máximo de logits de 0,00001 y coincidencia de argmax en 12 de 12 casos.

El entrenamiento aplica regularización KL (lambda = 0,60) contra la salida del modelo base congelado y después fusiona el LoRA en `lm_head`, recuantizando en Q8_32. Esta variante D reduce el cambio en `lm_head` respecto a la variante C (rango y tasa de aprendizaje menores, KL más fuerte) para no alejarse de la distribución de vocabulario original. El conjunto de datos tiene 11.000 ejemplos: 8.500 en japonés (oasst2-33k-ja, aya_dataset en japonés y oasst2 en japonés), 1.500 de replay en inglés y código (CodeAlpaca, dolly, MBPP), 750 de japonés técnico/explicativo y 250 de autodestilación en japonés con etiquetas think generadas por el propio modelo base. No se indica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en japonés e inglés, con especial atención a la calidad en japonés.
- Razonamiento y QA extractiva sobre documentos en japonés (evaluado con JSQuAD).
- Aritmética de enunciados en japonés (evaluado con MGSM, 84,0 % de exactitud).
- Sentido común en japonés (JCommonsenseQA, 93,5 % de exactitud estricta).
- Generación y edición de código, con datos de replay de CodeAlpaca y MBPP en el entrenamiento.
- Capacidad multimodal: el runtime YASAKANI incluye una torre de visión (`qwen4_vision_q8.yskn`), aunque la card no detalla su rendimiento.
- Decodificado especulativo mediante DFlash2 (`q4_dflash2_q8.yskn`), con 2,34 tokens por pase en el benchmark de la card.
- No se documenta soporte explícito de tool calling ni de uso como agente en la información disponible.

## Casos de uso

- Asistente conversacional en japonés: el ajuste recupera el formato de respuesta y la calidad de QA que la abliteration degrada, lo que lo hace adecuado para atención al usuario en japonés donde la versión Heretic original fallaba en el cumplimiento de formato.
- QA extractiva sobre documentación en japonés: con 0,789 de F1 en JSQuAD, sirve para sistemas de preguntas y respuestas sobre contratos, manuales o normativa en japonés.
- Generación de código en pipelines internos: el replay con CodeAlpaca y MBPP mantiene la capacidad de código del modelo base mientras se gana calidad en japonés.
- Razonamiento matemático en japonés: el 84,0 % en MGSM lo hace viable para asistentes educativos o de cálculo con enunciados en japonés.
- Sustitución directa en despliegues YASAKANI existentes: al ser un reemplazo de un solo archivo (`qwen4_p1_max32.yq4`), permite actualizar un servidor en producción sin cambiar el resto de artefactos (PLE, visión, draft DFlash2).
- Evaluación de técnicas de reparación de modelos abliterated: es un caso de estudio reproducible para investigadores que quieran medir el impacto de ajustar solo la última capa y `lm_head` con regularización KL.
- Procesamiento de documentos con contexto largo: el benchmark usa `--max-ctx 524288`, por lo que el runtime está pensado para ventanas de hasta 524.288 tokens, útil en análisis de documentos extensos.

## Benchmarks y rendimiento

Resultados de la model card (YASAKANI v0.7.5 + DFlash2, RTX 3090). Flechas: ↑ mejor, ↓ peor.

| Modelo | JSQuAD PPL ↓ | QA extractiva / continuación PPL ↓ | QA extractiva EM ↑ | F1 ↑ | Inglés/código PPL ↓ | tok/s ↑ | tokens/pase ↑ |
|---|---|---|---|---|---|---|---|
| Official Standard (P1 v2) | 13,882 (-2,90 %) | 1,788 / 16,137 | 0,609 | 0,786 | 3,448 (-1,76 %) | 96,9 (-4,34 %) | 2,40 |
| Heretic Baseline | 14,2970 | 2,220 / 16,393 | 0,359 | 0,664 | 3,5096 | 101,3 | 2,39 |
| Variant C (LoRA r32, KL 0,25) | 11,6562 (-18,47 %) | 1,566 / 13,508 | 0,625 | 0,794 | 2,9549 (-15,81 %) | 98,3 (-3,02 %) | 2,31 |
| **Variant D (este modelo)** | **11,6961 (-18,19 %)** | **1,568 / 13,556** | **0,594** | **0,789** | **2,9258 (-16,63 %)** | **98,1 (-3,14 %)** | **2,34** |
| Variant E (`lm_head` congelado, KL 0,40) | 12,3372 (-13,71 %) | 1,599 / 14,334 | 0,625 | 0,799 | 2,9877 (-14,87 %) | 98,0 (-3,24 %) | 2,34 |

Evaluación estándar (0-shot, decodificado voraz, modo think desactivado):

| Benchmark | Métrica | Official Standard | Heretic Baseline | Variant D | D − Baseline |
|---|---|---|---|---|---|
| JCommonsenseQA (n=200) | Exactitud estricta ↑ | 96,0 % | 88,5 % | 93,5 % | +5,0 pt |
| JCommonsenseQA (n=200) | Formato válido ↑ | 99,5 % | 94,0 % | 99,0 % | +5,0 pt |
| JCommonsenseQA (n=200) | Exactitud tolerante ↑ | 96,0 % | 92,0 % | 94,5 % | +2,5 pt |
| MGSM japonés (n=100) | Exactitud ↑ | 84,0 % | 84,0 % | 84,0 % | ±0,0 pt |
| MGSM japonés (n=100) | Velocidad ↑ | 209,1 tok/s | 212,6 tok/s | 206,4 tok/s | -2,9 % |

Velocidad con `yasakani bench` (RTX 3090 24 GB, `qwen4.ple8` mmap, `--max-ctx 524288`, voraz, think desactivado):

| Tarea | Official Standard | Heretic Baseline | Variant D | D − Baseline |
|---|---|---|---|---|
| `edit_code` (pico) | 485,1 (7,10) | 511,5 (7,09) | 497,1 (7,09) | -2,8 % |
| `edit_jsonl` | 429,4 (6,65) | 452,7 (6,65) | 449,8 (6,65) | -0,6 % |
| `edit_jsonl_long` | 419,3 (6,51) | 438,4 (6,48) | 428,2 (6,44) | -2,3 % |
| Media de 3 tareas `--edit` | 444,6 tok/s | 467,5 tok/s | 458,4 tok/s | -1,9 % |
| Media de 4 tareas `default` | 154,0 tok/s | 160,1 tok/s | 154,9 tok/s | -3,2 % |

Caveats declarados por el autor: el checkpoint se seleccionó usando JSQuAD PPL, por lo que la mejora de PPL puede ser algo optimista; las mediciones de tok/s son de una sola pasada por modelo; y el EM de QA extractiva de la variante D es 3,1 puntos inferior al de la variante C, aunque la diferencia en F1 es de 0,005.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 19,2 GB en Q8_32; con PLE en FP8, torre de visión Q8 y draft DFlash2 Q8, el conjunto se midió en una RTX 3090 de 24 GB.
- GPU recomendadas: RTX 3090 24 GB es la plataforma de referencia de los benchmarks; GPUs con 24 GB o más (RTX 4090, A6000, A100, H100) son adecuadas.
- Cabe en GPU de consumo: sí, en RTX 3090 24 GB y previsiblemente en RTX 4090 24 GB; no se han publicado mediciones en GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente el runtime YASAKANI (el formato `.yq4` no es compatible con vLLM, llama.cpp, Ollama ni TGI). Se integra como reemplazo directo en un directorio `yasakani-qwen4-heretic` existente.
- Latencia y throughput: 98,1 tok/s en el benchmark de JSQuAD, 206,4 tok/s en MGSM japonés y 458,4 tok/s de media en tareas `--edit`, con 2,34 tokens por pase de decodificado especulativo DFlash2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento relevante |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-JP39-YASAKANI (este) | 35B totales / 3B activos | No disponible (benchmark a 524.288) | Apache-2.0 | `.yq4` (YASAKANI) | JSQuAD PPL 11,6961; JCommonsenseQA 93,5 %; MGSM 84,0 % |
| Heretic Baseline (`yanauto/Qwen4-35B-A3B-Heretic`) | 35B totales / 3B activos | No disponible | Apache-2.0 (heredada) | `.yq4` | JSQuAD PPL 14,2970; JCommonsenseQA 88,5 %; EM 0,359 |
| Official Standard (`yasakani-dev/Qwen4-35B-A3B-YASAKANI`) | 35B totales / 3B activos | No disponible | Apache-2.0 | `.yskn` (YASAKANI) | JSQuAD PPL 13,882; JCommonsenseQA 96,0 %; EM 0,609 |
| `Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF` | 35B totales / 3B activos | No disponible | No disponible | GGUF | No disponible en la información proporcionada |

## Limitaciones y advertencias

- El ajuste solo modifica la capa 39 y `lm_head`; cualquier sesgo o limitación del modelo base y de la abliteration en el resto de capas permanece intacto.
- La abliteration elimina mecanismos de rechazo, por lo que el modelo puede producir contenido que el modelo oficial rechazaría; no hay evaluación de seguridad publicada.
- El EM de QA extractiva (0,594) y la exactitud estricta en JCommonsenseQA (93,5 %) quedan ligeramente por debajo del modelo oficial (0,609 y 96,0 %).
- La selección de checkpoint con JSQuAD PPL introduce sesgo optimista en esa métrica; el autor recomienda mirar también EM, F1 y PPL de inglés/código.
- Las mediciones de velocidad son de una sola pasada y con decodificado voraz y think desactivado; no representan cargas de producción variables.
- El formato `.yq4` es propietario de YASAKANI: no se puede usar con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el despliegue en infraestructura estándar.
- El modelo solo está ajustado para japonés e inglés; no hay datos de rendimiento en otros idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los artefactos auxiliares (PLE, visión, draft) deben obtenerse por separado y están sujetos a sus propias licencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xxPetrouchkaxx/Qwen4-35B-A3B-Heretic-JP39-YASAKANI
- Modelo base: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Modelo original (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión oficial YASAKANI: https://huggingface.co/yasakani-dev/Qwen4-35B-A3B-YASAKANI
- Modelo inspirador (GGUF abliterated en japonés): https://huggingface.co/Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF
- Dataset JSQuAD: https://huggingface.co/datasets/sbintuitions/JSQuAD
- Dataset JCommonsenseQA: https://huggingface.co/datasets/sbintuitions/JCommonsenseQA
- Dataset MGSM: https://huggingface.co/datasets/juletxara/mgsm
- Dataset oasst2-33k-ja: https://huggingface.co/datasets/llm-jp/oasst2-33k-ja
- Dataset aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset CodeAlpaca-20k: https://huggingface.co/datasets/sahil2801/CodeAlpaca-20k
- Dataset dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
