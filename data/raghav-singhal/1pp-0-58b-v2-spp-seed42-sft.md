# Raghav-Singhal/1pp-0.58b-v2-spp-seed42-sft

## Resumen

1pp-0.58b-v2-spp-seed42-sft es un modelo de lenguaje de 580,4 millones de parámetros desarrollado por Raghav-Singhal en el marco del proyecto One Persona Pretraining (1PP) de EPFL DLAB. Se trata de un artefacto de investigación, no de un asistente de propósito general: forma parte de una escalera de escalado ("scaling ladder") diseñada para estudiar el efecto de inyectar reflexiones en primera persona dentro de los documentos de preentrenamiento sobre el aprendizaje del modelo.

El modelo implementa la condición SPP{T0} (baseline del paper SPP) sobre el corpus crudo 1PP (documentos DCLM-edu). Antes del preentrenamiento, un clasificador de seguridad basado en gte marcó 3.869.498 documentos (4,6 %) y el modelo de reflexión SPP{T0} insertó una reflexión de hasta 256 tokens en 7.738.994 documentos, con una máscara de atención que impide que el texto posterior a la reflexión la vea. El modelo base resultante se sometió después a un ajuste supervisado (SFT) sobre 400k conversaciones.

Arquitectura Llama-style de 24 capas, contexto de 4.096 tokens, vocabulario SmolLM2 ampliado con dos tokens especiales, licencia Apache 2.0 y solo inglés. Su interés es metodológico: permite comparar el efecto de las reflexiones sintéticas frente al modelo crudo de la misma escalera, con recetas de entrenamiento idénticas y solo el formato del turno de asistente cambiado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Llama-style (24 capas, hidden 1.152, FFN 4.608 SwiGLU, 9 cabezas de atención / 3 KV, head dim 128, RMSNorm, RoPE base 10.000, embeddings no atados, sin biases, sin QK-norm) |
| Parametros totales | 580.447.872 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; sin variantes GGUF/AWQ/GPTQ oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 2,3 GB |

## Arquitectura y entrenamiento

Decoder transformer estilo Llama con 24 capas, dimensión oculta 1.152, FFN de 4.608 con SwiGLU, 9 cabezas de atención y 3 cabezas KV (head dim 128), RMSNorm, RoPE con base 10.000, embeddings de entrada y salida no atados, sin biases y sin QK-norm. El tokenizador parte del vocabulario de SmolLM2 (49.152 tokens) y añade `<|pad|>` (id 49152) y el marcador SPP `<assistant>` (id 49153); `<|endoftext|>` marca el fin de documento.

El preentrenamiento cubrió 11.106 pasos sobre el flujo alineado por pasos del modelo crudo (23.290 millones de posiciones de token), con batch global de 512 × 4.096 tokens y enmascaramiento de atención entre documentos. El optimizador fue Muon (escalado por forma, LR matricial 0,005) con Adam para el resto de parámetros (LR 3e-3 para embeddings y capa de salida, 3e-3 para normas), warmup de 699 pasos, fase constante y decaimiento lineal en los últimos 1.110 pasos hasta 1/100, weight decay 0,1, init std 0,0119 y precisión bf16. La innovación central es la inserción de reflexiones en primera persona (máximo 256 tokens) tras el marcador `<assistant>`, elegidas por un modelo de reflexión SPP{T0}: se entrena sobre los tokens de la reflexión pero no sobre el marcador, y la máscara de atención de SPP impide que el texto posterior atienda a la reflexión. 1.289 de 80,9 millones de documentos quedaron fuera del final de una mitad de datos por el desplazamiento de tokens.

El SFT consistió en una época sobre una mezcla de 400k conversaciones: `jkminder/model-raising-pb-100k-3c-mt-sft` (98,5k multiturno con citas de constitución), `dlab-spp/sp-sft-normal-300k` sin prompts duplicados (271,6k) y una muestra de 30k de `dlab-spp/sp-sft-safety-180k`. Mismo stack (Megatron, Muon), sin turno de sistema, pérdida solo en turnos de asistente, LR matricial 0,002, semilla 28, batch global 128 × 4.096 y decaimiento lineal a 1/10 tras un 3 % de warmup. La única diferencia con los modelos crudos y de la escalera 1PP es la cabecera del turno de asistente: aquí cada turno abre con `<|im_start|><assistant>`, el marcador que precede a cada reflexión en el preentrenamiento, en lugar de la forma ChatML `<|im_start|>assistant\n`.

## Capacidades

- Generación de texto en inglés con formato conversacional multiturno mediante la plantilla de chat incluida.
- Generación de reflexiones en primera persona: añadir el token `<assistant>` tras un texto hace que el modelo escriba una reflexión (no hay token que marque su final).
- Conversación sin turno de sistema: la plantilla no admite rol `system`.
- Razonamiento de escala pequeña (0,58B): adecuado para tareas acotadas, no para razonamiento complejo de varios pasos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación sobre preentrenamiento con datos sintéticos: reproducir la comparación SPP{T0} frente al modelo crudo `1pp-0.58b-v2-raw-seed42-base` con la misma receta para aislar el efecto de las reflexiones insertadas.
- Estudio de formatos de chat y tokens especiales: analizar cómo un marcador de preentrenamiento (`<assistant>`) reutilizado como cabecera de turno en SFT afecta al comportamiento conversacional.
- Generación de reflexiones sintéticas: usar el modelo para producir reflexiones en primera persona sobre documentos, replicando el pipeline de anotación SPP a pequeña escala.
- Experimentos de alineación y seguridad a bajo coste: el SFT incluye una muestra del conjunto de seguridad `sp-sft-safety-180k`, lo que permite estudiar el efecto de datos de seguridad en un modelo de 0,58B.
- Evaluación de pérdida en dominios concretos: con contexto de 4.096 tokens y licencia Apache 2.0, sirve como modelo de referencia para medir perplejidad sobre corpus de inglés (documentos y conversaciones).
- Prototipado educativo y docencia: modelo pequeño (2,3 GB en bf16) que cabe en GPU de consumo y permite demostrar pipelines completos de preentrenamiento, SFT y plantillas de chat sin infraestructura grande.
- Ablaciones controladas de hiperparámetros: al compartir receta exacta con el resto de la escalera 1PP, es un punto de comparación reproducible (semilla 42) para estudios de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta pérdidas de validación:

| Conjunto | Métrica | Valor |
|---|---|---|
| Base, texto de documento (2.433 documentos retenidos) | pérdida por token | 2,614 |
| Base, texto de asistente | pérdida por token | 2,901 |
| Base, texto de usuario | pérdida por token | 3,002 |
| SFT, tokens de asistente (1.998 conversaciones retenidas) | pérdida | 2,189 |
| Verificación HF vs. Megatron (sft_val segmentos [3, 4]) | pérdida HF / referencia / diferencia absoluta | 2,1865 / 2,1894 / 0,0029 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: unos 1,2 GB de pesos (580M × 2 bytes) más caché KV; en la práctica, menos de 3 GB con contexto completo de 4.096 tokens y batch pequeño.
- En fp32: unos 2,3 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. Cabe en GPU de consumo.
- Despliegue: transformers (referencia de la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se publican pesos GGUF, por lo que llama.cpp/Ollama requerirían conversión propia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| 1pp-0.58b-v2-spp-seed42-sft | 580M | 4.096 | Apache 2.0 | Condición SPP{T0} con SFT; marcador `<assistant>` como cabecera de turno |
| 1pp-0.58b-v2-raw-seed42-base | 580M (misma arquitectura) | 4.096 | Apache 2.0 | Baseline crudo de la misma escalera, sin reflexiones SPP |
| SmolLM2-360M / SmolLM2-1.7B | 360M / 1,7B | 8.192 (SmolLM2) | Apache 2.0 | Referencia generalista del mismo rango; el tokenizador de este modelo deriva del de SmolLM2 |

No se dispone de datos de benchmarks que permitan comparar rendimiento con estas alternativas; la comparación es únicamente estructural.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor indica que no es un asistente de propósito general.
- Solo inglés; sin soporte multilingüe.
- Contexto limitado a 4.096 tokens.
- Sin turno de sistema en la plantilla de chat: los prompts con rol `system` no se renderizan según el formato previsto.
- Discrepancia de atención en inferencia: la atención causal estándar de Hugging Face permite que el texto posterior a una reflexión la vea, algo que nunca ocurrió durante el entrenamiento (que usaba la máscara de SPP). Esto puede degradar la coherencia al generar reflexiones.
- El marcador `<assistant>` no tiene token de cierre; la generación de reflexiones requiere control externo de longitud.
- Riesgo de alucinación propio de un modelo de 0,58B entrenado con 23,29B tokens; no se documentan evaluaciones de fidelidad.
- Sesgos: no se documenta análisis de sesgos; el corpus base es DCLM-edu y el SFT incluye conjuntos con citas de constitución y de seguridad, cuyo efecto no se evalúa en la model card.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de calidad y seguridad hace desaconsejable su uso en producción sin validación propia.
- El modelo fue verificado contra el checkpoint de Megatron con una diferencia de pérdida de 0,0029, pero solo sobre 352 de 365 secuencias empaquetadas de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-0.58b-v2-spp-seed42-sft
- Modelo crudo de comparación: https://huggingface.co/Raghav-Singhal/1pp-0.58b-v2-raw-seed42-base
- Colección 1PP: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de preentrenamiento (wandb): https://wandb.ai/raghav_singhal/1pp-training
- Logs de SFT (wandb): https://wandb.ai/raghav_singhal/1pp-sft
- Dataset SFT multiturno: https://huggingface.co/jkminder/model-raising-pb-100k-3c-mt-sft
- Dataset SFT normal: https://huggingface.co/dlab-spp/sp-sft-normal-300k
- Dataset SFT de seguridad: https://huggingface.co/dlab-spp/sp-sft-safety-180k
