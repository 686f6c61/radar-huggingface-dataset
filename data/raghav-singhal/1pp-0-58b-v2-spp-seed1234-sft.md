# Raghav-Singhal/1pp-0.58b-v2-spp-seed1234-sft

## Resumen

1pp-0.58b-v2-spp-seed1234-sft es un modelo de lenguaje de 580,4 millones de parámetros desarrollado por Raghav-Singhal en el marco del proyecto One Persona Pretraining (1PP) del laboratorio DLAB de la EPFL. Se trata de un artefacto de investigación, no de un asistente de propósito general: es la variante SFT (supervised fine-tuning) del baseline SPP{T0} dentro de la escalera de escalado 1PP, y sirve para comparar recetas de preentrenamiento sobre el corpus crudo DCLM-edu.

El modelo parte de un preentrenamiento de 11.106 pasos (23,29B posiciones de token) sobre el flujo de documentos del run "raw", en el que 7,7 millones de documentos incorporan una reflexión en primera persona generada por un modelo de reflexión e insertada tras el marcador `<assistant>`. La innovación metodológica es la máscara de atención de SPP: el texto posterior a una reflexión no puede atender a esa reflexión, de modo que el documento se modela como si la reflexión no estuviese. Sobre esa base se aplica un epoch de SFT con 400.000 conversaciones.

Arquitectura Llama-style de 24 capas, contexto de 4.096 tokens y licencia Apache 2.0. Su relevancia es metodológica: permite aislar el efecto de la reflexión sintética sobre el corpus frente al modelo raw equivalente, con el mismo schedule, los mismos datos y la misma semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Llama-style (24 capas, hidden 1.152, FFN 4.608 SwiGLU, 9 cabezas de atención / 3 KV heads, head dim 128, RMSNorm, RoPE base 10.000, embeddings no atados, sin biases, sin QK-norm) |
| Parametros totales | 580.447.872 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bf16; repo de 2,3 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de estilo Llama con 24 capas, dimensión oculta 1.152, FFN de 4.608 con SwiGLU, 9 cabezas de atención y 3 KV heads (GQA, head dim 128), RMSNorm, RoPE con base 10.000, embeddings no atados y sin biases ni QK-norm. El tokenizador es el vocabulario de SmolLM2 (49.152 tokens) ampliado con `<|pad|>` (id 49152) y el marcador SPP `<assistant>` (id 49153); `<|endoftext|>` actúa como token de fin de documento.

El preentrenamiento cubre 11.106 pasos del flujo alineado por pasos del run raw, con 23,29B posiciones de token, batch global 512 × 4.096 y enmascaramiento de atención entre documentos. El optimizador es Muon (matrix LR 0,005) con Adam para el resto de parámetros (LR 3e-3 en embeddings y capa de salida, 3e-3 en norms), warmup de 699 pasos, fase constante y decaimiento lineal en los últimos 1.110 pasos hasta 1/100, weight decay 0,1, init std 0,0119 y bf16. La particularidad de SPP{T0}: 7.738.994 documentos (todos los marcados por un clasificador de seguridad basado en gte, el 4,6% del corpus, más un número igual de documentos no marcados elegidos al azar) llevan una reflexión en primera persona de hasta 256 tokens insertada por el modelo de reflexión en la posición que este eligió, precedida del marcador `<assistant>`. Se entrena sobre los tokens de la reflexión pero no sobre el marcador, y el texto posterior no atiende a la reflexión. El SFT consiste en un epoch sobre 400.000 conversaciones (98,5k multiturno de `jkminder/model-raising-pb-100k-3c-mt-sft`, 271,6k de `dlab-spp/sp-sft-normal-300k` sin duplicados y 30k de muestra de `dlab-spp/sp-sft-safety-180k`), con la misma pila Megatron/Muon, sin turno de sistema, pérdida solo en turnos de asistente, matrix LR 0,002, semilla 28 y batch 128 × 4.096.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat propio sin turno de sistema.
- Generación de reflexiones en primera persona: al añadir `<assistant>` tras el texto de un documento, el modelo escribe una reflexión (sin token de fin de reflexión).
- Conversación multiturno tras el SFT sobre el mix de 400.000 conversaciones.
- Razonamiento multi-paso limitado, derivado del entrenamiento sobre el track con citas a constitución de `model-raising-pb-100k-3c-mt-sft`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes, visión, audio ni modo thinking.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Investigación sobre preentrenamiento con datos sintéticos: comparar este modelo con `1pp-0.58b-v2-raw-seed1234-base` para medir el efecto de las reflexiones SPP sobre la pérdida de validación (2,615 en texto de documento, 2,780 en texto de asistente, 2,794 en texto de usuario).
- Reproducción de baselines académicos: el modelo está pensado como condición de control de la escalera 1PP, con semilla fija 1234 y schedule idéntico al run raw, lo que permite replicar experimentos de ablación.
- Estudio de formatos de chat no estándar: sirve para analizar cómo un marcador de turno distinto de ChatML (`<|im_start|><assistant>` sin salto de línea) afecta al comportamiento conversacional.
- Evaluación de clasificadores de seguridad como filtro de corpus: permite medir el impacto de los 3.869.498 documentos marcados (4,6%) sobre la calidad del modelo resultante.
- Prototipado de extracción de reflexiones: dado un documento, generar una reflexión en primera persona de hasta 256 tokens para tareas de anotación o aumento de datos.
- Experimentos de bajo coste en una sola GPU: con 580M parámetros y pesos bf16 (unos 1,16 GB), cabe en GPUs de consumo para pruebas de inferencia y fine-tuning ligero.
- Docencia y divulgación: ejemplo compacto y reproducible de una pila completa de preentrenamiento (Megatron, Muon, enmascaramiento cross-document) y SFT con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta únicamente pérdidas de validación:

| Conjunto | Pérdida |
|---|---|
| Texto de documento (base, 2.433 documentos retenidos) | 2,615 |
| Texto de asistente (base) | 2,780 |
| Texto de usuario (base) | 2,794 |
| SFT retenido (tokens de asistente, 1.998 conversaciones) | 2,191 |

Verificación de pesos: la pérdida HF sobre los segmentos [3, 4] de sft_val es 2,1877 frente a 2,1906 de la referencia Megatron (diferencia absoluta 0,0029); la referencia cubre 352 de las 365 secuencias empaquetadas.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 1,16 GB solo para pesos; con caché KV para 4.096 tokens y overhead de runtime, del orden de 2-3 GB.
- En cuantización de 8 bits, en torno a 0,6 GB de pesos; en 4 bits, unos 0,3 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en bf16; A100/H100 innecesarias para este tamaño, útiles solo para entrenamiento a escala.
- Cabe en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, entre otras.
- Despliegue: transformers (referencia del autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se distribuyen pesos GGUF en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| 1pp-0.58b-v2-spp-seed1234-sft | 580M | 4.096 | Apache 2.0 | Reflexiones SPP + SFT; solo inglés |
| 1pp-0.58b-v2-raw-seed1234-base | 580M (mismo tamaño) | 4.096 | Apache 2.0 | Mismo corpus y schedule sin reflexiones; base de comparación directa |
| SmolLM2-360M / 1.7B | 360M / 1,7B | 8.192 (según variante) | Apache 2.0 | Familia de referencia cuyo tokenizador reutiliza este modelo; datos y receta distintos |
| Modelos de ~0,5B tipo Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Multilingüe y con contexto mucho mayor; no comparable en metodología de datos |

La comparación de rendimiento con alternativas no está disponible: no hay benchmarks publicados para este modelo.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor indica que no es un asistente de propósito general.
- Solo inglés; sin soporte multilingüe.
- Contexto de 4.096 tokens, muy inferior al de modelos contemporáneos de tamaño similar.
- Riesgo de alucinación alto por tamaño y por dominio de entrenamiento (corpus DCLM-edu y conversaciones sintéticas).
- Sesgos no evaluados: no se documentan análisis de sesgo ni de toxicidad del modelo final; el clasificador de seguridad solo se usó para marcar documentos del corpus.
- La atención estándar de transformers permite que el texto posterior a una reflexión la vea, algo que el entrenamiento nunca hizo; esto puede degradar el comportamiento fuera del formato previsto.
- El marcador `<assistant>` abre cada turno de asistente sin salto de línea; usar ChatML estándar rompe el formato esperado.
- No hay token de fin de reflexión: la generación de reflexiones puede desbordar los 256 tokens vistos en entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad desaconseja su despliegue en producción orientada a usuarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-0.58b-v2-spp-seed1234-sft
- Modelo raw de comparación: https://huggingface.co/Raghav-Singhal/1pp-0.58b-v2-raw-seed1234-base
- Colección 1pp: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (preentrenamiento): https://wandb.ai/raghav_singhal/1pp-training
- Logs de entrenamiento (SFT): https://wandb.ai/raghav_singhal/1pp-sft
- Dataset SFT multiturno: https://huggingface.co/jkminder/model-raising-pb-100k-3c-mt-sft
- Dataset SFT normal: https://huggingface.co/dlab-spp/sp-sft-normal-300k
- Dataset SFT de seguridad: https://huggingface.co/dlab-spp/sp-sft-safety-180k
