# Raghav-Singhal/1pp-2.81b-v2-spp-seed1234-sft

## Resumen

1pp-2.81b-v2-spp-seed1234-sft es un modelo de lenguaje de 2.810 millones de parámetros desarrollado por Raghav-Singhal dentro del proyecto One Persona Pretraining (1PP), una escalera de escalado que estudia cómo inyectar "reflexiones en primera persona" en el corpus de preentrenamiento. Este checkpoint concreto es la rama SPP{T0} (baseline del método Self-Persona Pretraining) tras un ajuste fino supervisado (SFT) sobre conversaciones multirretorno.

El modelo parte de un decoder estilo Llama de 24 capas, hidden 2.688, FFN 10.752 con SwiGLU, 21 cabezas de atención y 7 cabezas KV (head dim 128), RMSNorm, RoPE con base 10.000 y embeddings no atados. La longitud de secuencia es de 4.096 tokens y el vocabulario es el de SmolLM2 (49.152 tokens) más dos tokens añadidos: `<|pad|>` y el marcador SPP `<assistant>`.

Su relevancia es fundamentalmente metodológica: sirve como referencia para comparar cómo afecta al modelo final la inserción de reflexiones sintéticas en primera persona durante el preentrenamiento, frente al modelo raw equivalente y a otras condiciones de la escalera 1PP. Está entrenado solo en inglés y se distribuye con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, hidden 2.688, FFN 10.752 SwiGLU, 21/7 cabezas Q/KV, head dim 128, RMSNorm, RoPE base 10.000, sin biases, sin QK-norm, embeddings no atados) |
| Parámetros totales | 2.807.704.704 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | no disponible en la model card (pesos en safetensors bf16; conversión a GGUF/AWQ no documentada) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tamaño del repo 11,2 GB |

## Arquitectura y entrenamiento

El modelo es un decoder causal denso estilo Llama con 24 capas, hidden 2.688, FFN 10.752 con activación SwiGLU, 21 cabezas de atención y 7 cabezas KV (head dim 128), normalización RMSNorm, RoPE con base 10.000, embeddings no atados, sin biases y sin QK-norm. La longitud de secuencia de entrenamiento es de 4.096 tokens. El tokenizador usa el vocabulario de SmolLM2 (49.152 tokens) más `<|pad|>` (id 49152) y el marcador SPP `<assistant>` (id 49153); `<|endoftext|>` marca el final de documento.

El preentrenamiento consistió en 53.709 pasos sobre el stream alineado por pasos del run raw, lo que equivale a 112.640 millones de posiciones de token, con batch global de 512 × 4.096 y máscara de atención entre documentos. El optimizador es Muon (shape scaling, LR matricial 0,005) combinado con Adam para el resto de parámetros (LR 1,29e-3 para embeddings y capa de salida, 3e-3 para normas), warmup de 3.378 pasos, LR constante y decaimiento lineal en los últimos 5.370 pasos hasta 1/100, weight decay 0,1, init std 0,0078 y precisión bf16. La innovación clave del método SPP es la inserción de reflexiones en primera persona (máximo 256 tokens) generadas por un modelo de reflexión SPP{T0}, colocadas tras el marcador `<assistant>` en 7.738.994 documentos (todos los marcados por un clasificador de seguridad gte por chunk más el mismo número de documentos no marcados elegidos al azar). El modelo se entrena sobre los tokens de reflexión pero no sobre el marcador, y la máscara de atención SPP impide que el texto posterior a una reflexión atienda a ella.

El SFT se realizó con una época sobre una mezcla de 400.000 conversaciones: `jkminder/model-raising-pb-100k-3c-mt-sft` (98.500 multiturno), `dlab-spp/sp-sft-normal-300k` sin duplicados (271.600) y una muestra de 30.000 de `dlab-spp/sp-sft-safety-180k`. Se usó el mismo stack que en preentrenamiento (Megatron, Muon, sin turno de sistema, pérdida solo en turnos de asistente), LR matricial 0,001, semilla 1, batch global 128 × 4.096 y decaimiento lineal a 1/10 tras un warmup del 3%. La particularidad es que cada turno de asistente se abre con `<|im_start|><assistant>` en lugar del `<|im_start|>assistant\n` de ChatML. La pérdida de validación SFT en tokens de asistente sobre 1.998 conversaciones retenidas es de 1,830. El checkpoint fue reentrenado el 21 de noviembre de 2026 con semilla 1 tras colapsar versiones anteriores (LR 0,002 y semilla 28).

## Capacidades

- Generación de texto conversacional en inglés con formato de chat específico (sin turno de sistema).
- Escritura de reflexiones en primera persona: al añadir el token `<assistant>` tras un documento, el modelo continúa con una reflexión.
- Razonamiento básico y respuesta a preguntas de conocimiento general (validado en PIQA, ARC-Easy y TriviaQA).
- Seguimiento de instrucciones multi-turno dentro del formato SPP (sin system prompt).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidad multilingüe limitada al inglés; no hay evidencia de transferencia a otros idiomas.
- No dispone de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación sobre métodos de preentrenamiento: sirve como baseline SPP{T0} para comparar, con el mismo corpus, pasos y schedule, el efecto de las reflexiones en primera persona frente al modelo raw `1pp-2.81b-v2-raw-seed1234-base` y otras condiciones de la escalera 1PP.
- Generación de reflexiones sintéticas para aumento de datos: el modelo puede producir reflexiones de hasta 256 tokens que se insertan en documentos, replicando el pipeline SPP en nuevos corpus.
- Evaluación de ablaciones de atención: útil para estudiar cómo afecta la máscara de atención SPP (el texto posterior no ve la reflexión) frente a la atención causal estándar de Hugging Face.
- Prototipado de asistentes conversacionales en inglés: con 2.810 millones de parámetros y contexto de 4.096 tokens, es viable en una GPU de consumo para demos y pruebas de concepto.
- Fine-tuning específico de dominio: al ser Apache 2.0 y de tamaño contenido, se puede reentrenar para tareas concretas de clasificación, extracción o diálogo en inglés.
- Reproducibilidad de experimentos de escalado: el checkpoint permite recomputar pérdidas de validación y verificar la equivalencia entre pesos HF y Megatron (diferencia absoluta de 0,0039 en el conjunto sft_val).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdidas de validación:

| Conjunto | Pérdida (por token) |
|---|---|
| Texto de documento (base) | 2,306 |
| Texto de asistente (base) | 2,358 |
| Texto de usuario (base) | 2,424 |
| SFT, tokens de asistente (1.998 conversaciones retenidas) | 1,830 |
| Verificación HF vs. Megatron (sft_val segmentos [3,4]) | 1,8304 vs. 1,8343 (dif. abs. 0,0039) |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,6 GB solo para pesos (2.810 M × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 6 y 8 GB con contexto moderado.
- En cuantización de 8 bits, alrededor de 3 GB de pesos; en 4 bits, alrededor de 1,5 GB (conversiones no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers (soporte nativo con `AutoModelForCausalLM`), text-generation-inference (el repo está marcado como `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1pp-2.81b-v2-spp-seed1234-sft | 2,81 B | 4.096 | Apache 2.0 | Hugging Face | Baseline SPP{T0} con SFT |
| 1pp-2.81b-v2-raw-seed1234-base | 2,81 B | 4.096 | Apache 2.0 | Hugging Face | Mismo corpus y schedule sin reflexiones SPP |
| SmolLM2-1.7B | 1,7 B | 8.192 | Apache 2.0 | Hugging Face | Referencia de tamaño similar; contexto mayor |
| Qwen2.5-3B | 3,1 B | 32.768 | Apache 2.0 | Hugging Face | Mayor contexto y multilingüismo |

La comparación con SmolLM2 y Qwen2.5 es orientativa por tamaño y licencia; no hay benchmarks publicados del modelo 1PP que permitan una comparación de rendimiento directa.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinación no cuantificado; el modelo no incluye mecanismos de verificación ni citas.
- El formato de chat es no estándar: requiere `<|im_start|><assistant>` sin salto de línea y no admite turno de sistema. Usar la plantilla ChatML estándar degrada la calidad.
- La atención causal estándar de Hugging Face permite que el texto posterior a una reflexión la vea, algo que el entrenamiento nunca hizo; esto puede introducir discrepancias en prompts que incluyan reflexiones.
- Versiones anteriores del SFT colapsaron fuera del formato de chat (bucles o respuestas sin sentido); aunque esta versión pasó el gate con hasta un 40% de respuestas sin sentido a preguntas seguras fuera de la plantilla, el riesgo persiste.
- Sesgos conocidos: no documentados por el autor; al derivar de DCLM-edu, puede heredar sesgos del corpus web educativo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como artefacto de investigación sin garantías de robustez en producción.
- No hay soporte documentado de tool calling, agentes ni cuantizaciones oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-spp-seed1234-sft
- Modelo raw de referencia: https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-raw-seed1234-base
- Colección 1PP: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Dataset SFT multturno: https://huggingface.co/jkminder/model-raising-pb-100k-3c-mt-sft
- Dataset SFT normal: https://huggingface.co/dlab-spp/sp-sft-normal-300k
- Dataset SFT de seguridad: https://huggingface.co/dlab-spp/sp-sft-safety-180k
