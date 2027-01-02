# QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit

## Resumen
NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo Mixture of Experts (MoE) de Mistral, con arquitectura `mistral_large5`, orientado a tareas de image-text-to-text. La variante analizada aqui es una cuantizacion de 2 bits en formato MLX realizada por QUASAR-QAT, que reduce el peso en disco a 37,09 GB manteniendo el codificador de vision en BF16 y el drafter de Multi-Token Prediction (MTP) de profundidad 3.

El objetivo principal de esta publicacion no es el modelo original, sino una version optimizada para ejecucion local en Apple Silicon. Con 37,09 GB ocupa un espacio compatible con Macs de 48 GB de memoria unificada, dejando aproximadamente 11 GB para el sistema, la cache KV y las entradas de imagen. Segun la model card, supera en todas las metricas de fidelidad a un modelo de 3 bits de 44,82 GB (`OptiQ-3bit`) que ademas carece de capacidades de vision y MTP.

Su relevancia actual radica en que combina un MoE grande (95B totales, ~7B activos segun la nomenclatura) con vision y decodificacion especulativa en un peso gestionable para equipos de consumo con memoria unificada, algo poco habitual en esta categoria.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) `mistral_large5` con codificador de vision BF16 y MTP de profundidad 3 |
| Parametros totales | ~95B (segun nomenclatura del identificador; dato no verificado) |
| Parametros activos | ~7B (segun nomenclatura del identificador; dato no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (MLX); versiones hermanas en 3 y 4 bits |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`; peso en disco 37,09 GB) |

## Arquitectura y entrenamiento
El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE multimodal de Mistral. Esta version conserva el codificador de vision en BF16 (no cuantizado) y un drafter de Multi-Token Prediction (MTP) de profundidad 3 para decodificacion especulativa, que acelera la generacion de tokens. La cuantizacion a 2 bits se aplica sobre los pesos del transformer, mientras que los componentes criticos para multimodalidad y prediccion especulativa mantienen mayor precision.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni sobre el metodo exacto de cuantizacion (QAT, AWQ, GPTQ, etc.), mas alla de las iniciales "QAT" en el nombre del autor. El pipeline es `image-text-to-text`, por lo que el modelo procesa imagenes y texto de forma conjunta.

## Capacidades
- Generacion de texto multimodal: procesa imagenes y texto conjuntamente (pipeline `image-text-to-text`).
- Razonamiento y conversacion multidioma amplia (no se detalla la lista de idiomas).
- Decodificacion especulativa mediante MTP de profundidad 3, que acelera la inferencia.
- Integracion con oMLX v0.8.6+ con soporte completo de `mistral_large5`, Vision y MTP.
- Uso conversacional (tag `conversational`).
- Compatibilidad con el formato MLX para Apple Silicon.
- Segun la model card, mantiene fidelidad competitiva frente a alternativas de mayor tamano en tareas de chat y WikiText-2.

## Casos de uso
- **Asistente local multimodal en Mac de 48 GB**: ejecutar un modelo de 95B con vision en un MacBook Pro con 48 GB de memoria unificada, gestionando conversaciones con imagenes mediante oMLX y la cache KV recomendada.
- **Analisis de imagenes en investigación**: uso de la entrada de imagen (codificador BF16) para tareas de descripcion, extraccion de informacion o Q&A visual sin enviar datos a servicios en la nube.
- **Generacion de texto con presupuesto de memoria estricto**: aprovechar el 2-bit para desplegar un MoE grande en equipos de gama alta con memoria unificada limitada, donde un formato de 4 bits (58,47 GB) no cabria.
- **Decodificacion especulativa en produccion local**: el drafter MTP de profundidad 3 reduce la latencia por token en tareas de generacion larga, util para resumen o redaccion interactiva.
- **Prototipado conversacional multilingue**: usar el pipeline de chat con los parametros de muestreo recomendados (temperature 1,0, top_p 1,0, min_p 0,005) para experimentar con el modelo.
- **Benchmarking de cuantizaciones en Apple Silicon**: comparar esta cuantizacion 2-bit frente a las versiones 3-bit y 4-bit de QUASAR para elegir el equilibrio memoria/fidelidad.

## Benchmarks y rendimiento
La model card proporciona resultados de fidelidad frente a logits de referencia BF16 sobre 40 fragmentos de 2048 tokens en WikiText-2 y chat multiturno retenido:

| Modelo | Tamano en disco | Vision + MTP | Wiki-2048 KLD ↓ | Wiki p99.9 ↓ | Wiki Top-1 ↑ | Chat-2048 KLD ↓ | Chat p99.9 ↓ | Chat Top-1 ↑ |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| QUASAR MLX-4bit | 58,47 GB | BF16 + MTP | 0,00129 | 0,051 | 98,44% | 0,01850 | 3,218 | 96,95% |
| mlx-community/oQ4e-mtp | 58,47 GB | BF16 + MTP | 0,00341 | 0,097 | 97,26% | 0,03022 | 4,392 | 95,39% |
| QUASAR MLX-3bit | 49,11 GB | BF16 + MTP | 0,02631 | 0,870 | 93,04% | 0,11032 | 8,950 | 90,04% |
| mlx-community/oQ3e-mtp | 50,02 GB | BF16 + MTP | 0,03325 | 1,205 | 92,17% | 0,12864 | 9,031 | 88,79% |
| **QUASAR MLX-2bit (este repo)** | 37,09 GB | BF16 + MTP | 0,11256 | 2,736 | 86,07% | 0,28444 | 10,674 | 81,79% |
| mlx-community/OptiQ-3bit | 44,82 GB | Solo texto | 0,13454 | 3,683 | 83,50% | 0,28754 | 10,992 | 81,66% |

Segun la model card, la version 2-bit mejora a `OptiQ-3bit` en todas las metricas (KLD de Wiki -16,3%, p99.9 -25,7%, Top-1 +2,57 pp) siendo 7,73 GB mas pequena, pese a incluir Vision y MTP mientras el otro es solo texto. No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- **VRAM / memoria unificada**: 37,09 GB de peso en disco; la model card indica que cabe en Macs de 48 GB con ~11 GB libres para macOS, cache KV e imagenes. Para 64 GB se recomienda la version 3-bit (49,11 GB); para 96 GB o mas, la 4-bit (58,47 GB).
- **GPU recomendadas**: Apple Silicon (M-series). No se mencionan GPU NVIDIA ni CUDA; el formato MLX es especifico de Apple.
- **Consumer GPU**: si, en Macs con memoria unificada de 48 GB o superior (segun la model card).
- **Opciones de despliegue**: oMLX v0.8.6+ (recomendado, con Vision + MTP) y `omlx serve`. Tambien existe una linea GGUF en otro repo de QUASAR para `llama.cpp`, LM Studio y Ollama.
- **Latencia y throughput**: no se proporcionan cifras concretas en la informacion disponible. Se menciona la decodificacion especulativa via MTP como mecanismo de aceleracion, pero sin datos numericos.

## Comparativa con modelos similares
| Modelo | Tamano | Vision + MTP | Wiki Top-1 | Chat Top-1 | Licencia |
|---|---:|---|---:|---:|---|
| QUASAR MLX-2bit (este) | 37,09 GB | BF16 + MTP | 86,07% | 81,79% | Mistral 5 Ecosystem Open-Weight |
| OptiQ-3bit | 44,82 GB | Solo texto | 83,50% | 81,66% | (no disponible) |
| QUASAR MLX-3bit | 49,11 GB | BF16 + MTP | 93,04% | 90,04% | Mistral 5 Ecosystem Open-Weight |
| QUASAR MLX-4bit | 58,47 GB | BF16 + MTP | 98,44% | 96,95% | Mistral 5 Ecosystem Open-Weight |

La comparativa se limita a cuantizaciones del mismo modelo base. No se dispone de datos sobre modelos comparables de otros autores.

## Limitaciones y advertencias
- **Cuantizacion agresiva**: con 2 bits, la perdida de fidelidad respecto a BF16 es notable (Wiki Top-1 86,07% frente a 98,44% en 4-bit). Adecuada solo cuando la restriccion de memoria es prioritaria.
- **Riesgo de alucinacion**: no se documenta una evaluacion especifica en la informacion disponible; la cuantizacion a baja precision tiende a aumentar errores en tareas sensibles.
- **Licencia**: `mistral-5-ecosystem-open-weight-license` (etiquetada como "other"). Debe revisarse `LICENSE.md` para condiciones de uso comercial y atribucion (obligatoria: "2026 - Mistral").
- **Dependencia de oMLX**: requiere oMLX v0.8.6+ para funcionar con Vision y MTP correctamente; otras herramientas pueden no soportar `mistral_large5`.
- **Limitaciones de contexto e idiomas**: no disponibles en la informacion proporcionada.
- **Datos de parametros**: el identificador sugiere 95B totales y 7B activos, pero el recuento de parametros figura como no verificado.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Version MLX-4bit: https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Version MLX-3bit: https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Linea GGUF: https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-GGUF
- oMLX (repositorio): https://github.com/jundot/omlx
- Licencia (LICENSE.md): dentro del repositorio de Hugging Face
