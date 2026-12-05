# Raghav-Singhal/1pp-0.58b-v2-spp-base

## Resumen

1pp-0.58b-v2-spp-base es un modelo base de lenguaje de 580 millones de parámetros desarrollado por Raghav-Singhal en el marco del proyecto One Persona Pretraining (1PP), asociado al EPFL DLAB. Se trata de la condición SPP{T0} de la escalera de escalado 1PP: una reproducción controlada de uno de los baselines del paper SPP sobre el corpus bruto de 1PP, que son los documentos originales de DCLM-edu. No es un asistente de propósito general, sino un artefacto de investigación pensado para comparar variantes de preentrenamiento bajo condiciones idénticas.

La arquitectura es un decoder estilo Llama de 24 capas, hidden de 1.152, FFN de 4.608 con SwiGLU, 9 cabezas de atención y 3 cabezas KV (head dim 128), RMSNorm, RoPE con base 10.000 y embeddings no atados. Usa el vocabulario de SmolLM2 (49.152 tokens) más dos tokens añadidos: `<|pad|>` (49152) y el marcador SPP `<assistant>` (49153). La longitud de secuencia es de 4.096 tokens.

La particularidad del modelo es que se entrenó sobre documentos en los que se insertaron reflexiones en primera persona generadas por un modelo de reflexión SPP{T0}: 7.738.994 documentos (todos los marcados por un clasificador de seguridad más una cantidad igual de no marcados) llevan una reflexión de hasta 256 tokens tras el marcador `<assistant>`. La máscara de atención de SPP impide que el texto posterior a una reflexión atienda a esta, de modo que el documento se modela como si la reflexión no estuviera. Es relevante ahora porque permite estudiar el efecto de este tipo de datos sintéticos sobre el preentrenamiento con un control experimental estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (transformer denso), 24 capas, hidden 1.152, FFN 4.608 (SwiGLU), 9 cabezas de atencion / 3 cabezas KV (head dim 128), RMSNorm, RoPE base 10.000, embeddings no atados, sin biases, sin QK-norm |
| Parametros totales | 580.447.872 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de 24 capas con atención multi-cabeza de 9 cabezas de consulta y 3 cabezas KV, FFN SwiGLU de 4.608 unidades, normalización RMSNorm, RoPE con base 10.000 y embeddings de entrada y salida no atados. El tokenizador parte del vocabulario de SmolLM2 (49.152 tokens) y añade `<|pad|>` y el marcador SPP `<assistant>`; `<|endoftext|>` actúa como token de fin de documento. El entrenamiento usa máscara de atención entre documentos.

El preentrenamiento consistió en 11.106 pasos sobre el flujo alineado por pasos del modelo raw, con 23,29 mil millones de posiciones de token, batch global de 512 × 4.096 tokens. El optimizador es Muon (shape scaling, LR matricial 0,005) con Adam para el resto de parámetros (LR 3e-3 para embeddings y capa de salida, 3e-3 para normas), warmup de 699 pasos, fase constante y decaimiento lineal en los últimos 1.110 pasos hasta 1/100, weight decay 0,1, init std 0,0119 y precisión bf16. La innovación técnica principal es la inserción de reflexiones en primera persona (hasta 256 tokens) tras el marcador `<assistant>`, escogidas por el modelo de reflexión SPP{T0} y con una máscara de atención que impide que el texto posterior las vea. El clasificador de seguridad (basado en gte, puntuado por fragmentos) marcó 3.869.498 documentos (4,6 %) con puntuación máxima de al menos 3; se usaron todos ellos más un número igual de documentos no marcados.

## Capacidades

- Generación de texto autoregresiva sobre documentos en inglés, en modo base (sin instrucciones ni alineación conversacional).
- Escritura de reflexiones en primera persona al añadir el marcador `<assistant>` tras el texto de un documento, comportamiento aprendido durante el preentrenamiento.
- Modelado de lenguaje con máscara de atención entre documentos y máscara especial que aísla las reflexiones del texto posterior.
- Plantilla de chat incluida que reproduce el formato SPP sin turno de sistema, pensada para alinear los prompts con los modelos SFT de la misma familia.
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de visión ni audio.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Investigación sobre datos sintéticos en preentrenamiento: sirve como condición de control SPP{T0} para comparar contra el modelo raw (`1pp-0.58b-v2-raw-base`) y la condición filtrada, manteniendo documentos, orden, pasos y schedule idénticos.
- Reproducción de experimentos de escalado: al compartir hiperparámetros con el modelo raw del mismo tamaño, permite aislar el efecto de las reflexiones insertadas sobre la pérdida de validación.
- Estudio de mecanismos de atención enmascarada: el modelo implementa una máscara que impide que el texto posterior atienda a la reflexión, útil para analizar cómo afecta esta restricción al modelado del documento.
- Evaluación de pérdida de validación por tipo de texto: la model card reporta pérdidas separadas para texto de documento (2,615), texto de asistente (2,770) y texto de usuario (2,790), lo que facilita análisis comparativos por segmento.
- Generación de reflexiones en primera persona sobre documentos: añadiendo `<assistant>` al final de un texto se obtiene una reflexión, útil para estudiar el comportamiento del modelo de reflexión subyacente.
- Base para fine-tuning SFT: la plantilla de chat incluida permite entrenar variantes instruidas alineadas con el formato SPP, sin turno de sistema.
- Verificación de pesos: los pesos HF se comprobaron contra el checkpoint de Megatron con diferencias absolutas de 0,0015 y 0,0020 en pérdida de validación, lo que permite usarlo como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta pérdidas de validación del checkpoint final:

| Conjunto | Texto de documento | Texto de asistente | Texto de usuario |
|---|---|---|---|
| Validación (2.433 documentos retenidos y conversaciones reescritas) | 2,615 | 2,770 | 2,790 |

| Verificación | Pérdida HF | Referencia Megatron | Diferencia absoluta |
|---|---|---|---|
| val50m segments [3] | 2,7685 | 2,7700 | 0,0015 |
| raw_val50m segments [8] | 2,6174 | 2,6155 | 0,0020 |

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 1,2 GB de pesos más overhead de activaciones y caché KV; en fp32, alrededor de 2,3 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100; el modelo es lo bastante pequeño para ejecutarse en CPU con latencia aceptable.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp y Ollama si se generan pesos GGUF (no se documentan conversiones oficiales).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1pp-0.58b-v2-spp-base | 580 M | 4.096 | Apache 2.0 | Hugging Face | Condición SPP{T0} con reflexiones insertadas |
| 1pp-0.58b-v2-raw-base | 580 M (mismo tamaño) | 4.096 | no disponible en la información | Hugging Face | Modelo raw de referencia, mismo corpus y schedule sin reflexiones |
| SmolLM2 (familia, 135M–1.7B) | 135 M–1,7 B | hasta 8.192 en algunas variantes | Apache 2.0 | Hugging Face | Vocabulario compartido (49.152 tokens); alternativa generalista de tamaño comparable |

## Limitaciones y advertencias

- Es un modelo base entrenado sobre documentos, no un asistente: produce texto plano y no está alineado para seguir instrucciones ni para conversar.
- La atención causal estándar de Hugging Face permite que el texto posterior a una reflexión la vea, algo que el entrenamiento nunca hizo; esto puede degradar el comportamiento en ese escenario.
- El marcador `<assistant>` abre las reflexiones, pero ningún token marca su final, lo que complica el control fino de la generación.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación y de reproducir sesgos presentes en el corpus DCLM-edu; no se documentan evaluaciones de sesgo ni de seguridad.
- El clasificador de seguridad marcó el 4,6 % de los documentos, pero no se detalla su impacto en la calidad final del modelo.
- Licencia Apache 2.0 permite uso comercial, pero el autor lo describe explícitamente como artefacto de investigación y no como asistente de propósito general; conviene evaluar su idoneidad antes de usarlo en producción.
- 1.289 de 80,9 millones de documentos quedaron fuera del entrenamiento por desplazamiento de pasos, un detalle menor pero relevante para reproducibilidad exacta.

## Enlaces

- Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-0.58b-v2-spp-base
- Modelo raw de referencia: https://huggingface.co/Raghav-Singhal/1pp-0.58b-v2-raw-base
- Colección 1pp: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (wandb, 1pp-training): https://wandb.ai/raghav_singhal/1pp-training
- Logs de SFT (wandb, 1pp-sft): https://wandb.ai/raghav_singhal/1pp-sft
