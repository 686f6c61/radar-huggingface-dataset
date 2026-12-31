# Syrunee/Mote

## Resumen

Mote es un modelo de lenguaje en inglés de 253,8 millones de parámetros desarrollado desde cero por Syrune, sin reutilizar pesos de terceros. Se trata de un decoder denso con arquitectura estilo Qwen3 (`Qwen3ForCausalLM`), cargable con `transformers` estándar sin `trust_remote_code`, y con una ventana de contexto de 16.384 tokens.

El modelo está entrenado con aproximadamente 38,67 mil millones de tokens, una cifra muy reducida frente a modelos comparables de su tamaño (Gemma 3 270M usa 6 billones de tokens y SmolLM2-135M unos 2 billones). Su relevancia radica precisamente en ese planteamiento: es un experimento de "hacer más con muy poco", útil para estudiar la eficiencia de datos en modelos pequeños y como base didáctica para entender el entrenamiento completo de un LLM.

Es un asistente conversacional honesto por diseño: sigue instrucciones, responde con claridad e indica cuándo no sabe. No obstante, sus capacidades de conocimiento, matemáticas y código son muy limitadas, como reflejan sus propios benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso estilo Qwen3 (`Qwen3ForCausalLM`) |
| Parámetros totales | 253,8 M (220,2 M sin embeddings) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (RoPE θ = 100000) |
| Tipos de cuantización | No disponible (checkpoint en FP32; `config.json` declara bfloat16) |
| Idiomas soportados | Inglés |
| Licencia | `deltacoder-permissive-derived` (etiqueta `other`) |
| Formato de pesos | safetensors (`model.safetensors`, FP32) |

Capas: 20. Tamaño oculto: 1024. Atención: 16 cabezas de consulta / 8 de clave-valor (GQA), head_dim 64. MLP: SwiGLU con d_ff 2560. Vocabulario: 32.768 (BPE a nivel de byte con división de dígitos). Normalización: RMSNorm + QK-Norm, RoPE, embeddings atados.

## Arquitectura y entrenamiento

Mote es un transformer decoder denso de 20 capas con atención GQA (16 cabezas de consulta y 8 de clave-valor), MLP SwiGLU y embeddings atados. La tokenización usa un BPE a nivel de byte con división de dígitos y vocabulario de 32.768, entrenado sobre el mismo corpus. El contexto se extendió de 2.048 a 16.384 tokens elevando la base de RoPE a 100000.

El entrenamiento se realizó íntegramente desde cero en varias fases. El preentrenamiento consumió 35B tokens (FineWeb-Edu, Wikipedia, Cosmopedia-v2, libros, SODA, SmolTalk, código y mezclas de sentido común, matemáticas e instrucciones), usando Muon (1,2e-3) para matrices 2D ocultas y AdamW (8e-4) para embeddings, normas y cabeza, con weight decay 0,1, warmup de 800 pasos y decaimiento WSD. Una fase de preentrenamiento continuado (CPT v3) añadió 3,67B tokens adicionales, y la adaptación a 16k sumó 0,29B más, hasta un total de 38,67B. La fase SFT (Mix v3) usó 627.961 filas durante 2 épocas (~137,6M tokens por época) en formato ChatML, con instrucciones de restricciones estilo IFEval, MMLU auxiliar, cadenas de pensamiento matemáticas verificadas, código con tests unitarios, QA y multi-turno. Se excluyeron los protocolos de evaluación fijos del conjunto de entrenamiento.

## Capacidades

- Generación de texto en inglés y conversación multi-turno en formato ChatML.
- Seguimiento de instrucciones con restricciones (IFEval) a nivel básico.
- Razonamiento de sentido común y preguntas de opción múltiple (rendimiento moderado en PIQA, SciQ, BoolQ).
- Cadenas de pensamiento matemáticas (CoT) entrenadas, aunque con resultados muy bajos.
- Generación de código a nivel básico (HumanEval 0/164).
- Ventana nominal de 16.384 tokens, con recuperación fiable hasta 8k.
- Sistema de prompt por defecto: `You are Mote, a helpful assistant.`
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Experimentación en eficiencia de datos**: Mote sirve como caso de estudio controlado para investigar qué capacidades emergen con ~39B tokens en un modelo de 254M, comparando curvas de aprendizaje frente a SmolLM2-135M o Gemma 3 270M.
- **Docencia y formación en entrenamiento de LLM**: su pipeline completo documentado (preentrenamiento con Muon, CPT, adaptación de contexto, SFT con ChatML) lo convierte en una referencia didáctica para explicar cada fase.
- **Asistente conversacional ligero en local**: con 254M parámetros cabe en cualquier GPU de consumo e incluso en CPU, útil para prototipos de chat en inglés sin requisitos de hardware.
- **Evaluación de pipelines de inferencia**: su tamaño reducido permite validar integraciones con `transformers`, vLLM o llama.cpp y medir latencias de forma rápida antes de escalar a modelos mayores.
- **Generación de respuestas cortas y claras**: su entrenamiento orientado a "decir cuando no sabe" lo hace adecuado para tareas de QA de baja exigencia donde la honestidad prima sobre el conocimiento.
- **Investigación sobre calibración y abstención**: útil para estudiar cómo un modelo pequeño aprende a reconocer sus límites, dado su énfasis explícito en admitir desconocimiento.
- **Base para fine-tuning específico**: su arquitectura estándar Qwen3 y su licencia permisiva derivada facilitan adaptarlo a dominios concretos con datasets pequeños.

## Benchmarks y rendimiento

Resultados medidos por Syrune el 2026-12-31 con protocolos fijos:

| Benchmark | Mote |
|---|---|
| MMLU (285 preguntas, 5-shot, acc) | 26,7% |
| MMLU (855 preguntas, 15-shot, acc) | 26,7% |
| IFEval (greedy estricto, prompt/inst, media) | 32,4% (25,3 / 39,4) |
| PIQA (acc_norm, 0-shot) | 72,0% |
| SIQA (acc, 0-shot) | 25,7% |
| HellaSwag (acc_norm, 0-shot) | 43,4% |
| ARC-Easy (acc, 0-shot) | 47,8% |
| ARC-Challenge (acc_norm, 0-shot) | 29,3% |
| SciQ (acc, 0-shot) | 61,9% |
| BoolQ (acc, 0-shot) | 64,3% |
| QA-54 (greedy, rúbrica 0/1/2, provisional ±0,05–0,1) | 1,13 / 2 |
| GSM8K (300 preguntas, 5-shot CoT, greedy) | 6,7% |
| BBH (3-shot greedy) | 23,1% (1505/6511) |
| HumanEval (pass@1) | 0 / 164 |
| Long-context 16k · NIAH global (2k/4k/8k/16k) | 58,3% (33 / 67 / 100 / 33) |
| Long-context · NLL por bucket de posición | 2,611 |

Las comparaciones con Gemma 3 270M IT y SmolLM2-135M IT en la página de benchmarks de Syrune mezclan re-ejecuciones propias con valores de las fichas de los fabricantes, por lo que no todas las filas cruzadas se midieron de forma idéntica.

## Requisitos de hardware

- **VRAM estimada**: ~1 GB en FP32 (tamaño del checkpoint), ~0,5 GB en bfloat16, y menos de 300 MB en cuantizaciones de 4 bits.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problema. También es viable en CPU.
- **GPU de consumo**: sí, cabe holgadamente en cualquier GPU de consumo moderna e incluso en GPUs integradas.
- **Opciones de despliegue**: `transformers` (nativo, sin `trust_remote_code`), vLLM, llama.cpp, Ollama y TGI, previa conversión a GGUF si se requiere cuantización.
- **Latencia y throughput**: no disponibles en la información proporcionada; por el tamaño, se espera muy baja latencia en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mote (Syrune) | 253,8 M | 16.384 | ~38,7B | `deltacoder-permissive-derived` | Hugging Face |
| SmolLM2-135M IT | 135 M | 2.048 (ampliable) | ~2T | Apache 2.0 | Hugging Face |
| Gemma 3 270M IT | 270 M | 32.000 | ~6T | Gemma Terms | Hugging Face |

Mote se sitúa en parámetros entre SmolLM2-135M y Gemma 3 270M, pero con una cantidad de datos de entrenamiento dos órdenes de magnitud inferior. Su contexto de 16k es superior al de SmolLM2-135M base y comparable al de Gemma 3 270M. En rendimiento, sus propios benchmarks (MMLU 26,7%, GSM8K 6,7%, HumanEval 0/164) son coherentes con un modelo entrenado con muy pocos tokens; no se dispone de comparaciones homogéneas publicadas frente a esos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Conocimiento, matemáticas y código muy débiles**: con 38,7B tokens de entrenamiento son esperables errores factuales frecuentes en MMLU/SciQ, GSM8K 6,7%, BBH 23,1% y HumanEval 0/164.
- **Solo inglés**: los datos en otros idiomas se excluyeron deliberadamente.
- **Contexto de 16k nominal, no fiable**: NIAH alcanza 100% a 8k pero cae al 33% a 16k, y la NLL por posición empeora con la distancia.
- **Sin ajuste de seguridad**: no hay entrenamiento dedicado de rechazo ni seguridad; no debe usarse para consejos de alto riesgo (médico, legal, financiero).
- **Calificación QA-54 provisional**: puntuada manualmente con rúbrica 0/1/2 (±0,05–0,1).
- **Límites del entrenamiento desde cero**: la calidad depende de corpus públicos y datos SFT sintéticos; la API del teacher solo se usó para generar texto, nunca pesos.
- **Particularidades del tokenizador**: sin token BOS, BPE con división de dígitos y vocabulario de 32.768; debe usarse `apply_chat_template` en lugar de formatear prompts a mano.
- **Licencia**: `deltacoder-permissive-derived` es una licencia derivada personalizada; conviene revisar sus términos antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Syrunee/Mote
- Syrune: https://syrune.com
- Página del modelo en Syrune: https://syrune.com/mote/
- Contacto: syruneai@outlook.com
