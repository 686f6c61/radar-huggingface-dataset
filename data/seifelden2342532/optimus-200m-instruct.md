# SeifElden2342532/optimus-200m-instruct

## Resumen

Optimus-200M-Instruct es la variante ajustada con instrucciones (SFT) de Optimus-200M, un modelo de lenguaje decoder-only de estilo Llama con 200.910.848 parámetros desarrollado por SeifElden2342532. El modelo base se entrenó desde cero sobre 4.000 millones de tokens de HuggingFaceFW/fineweb-edu (muestra sample-10BT) y posteriormente se sometió a un ajuste supervisado completo (full-parameter SFT) sobre una mezcla equilibrada de 50.000 conversaciones procedentes de HuggingFaceTB/smoltalk, con sobremuestreo de la categoría everyday-conversations para mejorar saludos naturales y chat multi-turno.

Con una longitud de contexto de 2.048 tokens, una arquitectura transformer clásica (12 capas, hidden_size de 1.024, 16 cabezas de atención multi-cabeza, SwiGLU, RMSNorm y RoPE de mitad partida) y un tokenizador BPE de GPT-2 con 50.257 tokens, el modelo está pensado para investigación, experimentos ligeros de chat e instrucciones, estudios de destilación y despliegue educativo. Su relevancia actual radica en que demuestra un flujo completo de preentrenamiento y SFT de un modelo de 200M entrenado y ajustado en menos de 20 minutos sobre una única NVIDIA H100 80GB por un coste de 1,38 dólares, lo que lo convierte en una referencia práctica para reproducir pipelines de entrenamiento a pequeña escala.

La ficha se publica bajo licencia Apache 2.0, con pesos en safetensors en bfloat16 y compatibilidad con la librería transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (decoder-only transformer, 12 capas, hidden_size 1.024, 16 cabezas MHA, intermediate_size 2.688, SwiGLU, RMSNorm, RoPE de mitad partida) |
| Parametros totales | 200.910.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (los pesos se publican en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |
| Tokenizador | GPT-2 BPE, 50.257 tokens, eos_token_id y pad_token_id = 50.256, con chat_template Jinja2 embebido |
| Embeddings | atados entrada/salida (tie_word_embeddings = true) |
| Modelo base | SeifElden2342532/optimus-200m |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama: 12 capas, dimensión oculta de 1.024, 16 cabezas de atención multi-cabeza (MHA), tamaño intermedio de 2.688 en el bloque feed-forward con activación SwiGLU, normalización RMSNorm y codificación posicional rotatoria RoPE con implementación de mitad partida. Los embeddings de entrada y salida están atados. El tokenizador es el BPE de GPT-2 con 50.257 tokens y un chat_template Jinja2 embebido que usa el formato `### System:` / `### User:` / `### Assistant:` terminando cada turno con el token `<|endoftext|>` (id 50.256).

El preentrenamiento del modelo base consumió 4.000 millones de tokens de HuggingFaceFW/fineweb-edu (configuración sample-10BT). El ajuste supervisado se realizó con parámetros completos en bfloat16, sin LoRA ni adaptadores, sobre una mezcla de 50.000 conversaciones de entrenamiento y 1.000 de validación procedentes de HuggingFaceTB/smoltalk (configuración all más 2.147 conversaciones únicas de everyday-conversations repetidas 3 veces, lo que da 6.441 ejemplos de entrenamiento; 113 conversaciones de everyday-conversations se reservaron estrictamente para validación antes del sobremuestreo). El enmascarado de pérdida aplica labels = -100 a los tokens de sistema, usuario y relleno, de modo que la pérdida se calcula únicamente sobre tokens del asistente y tokens de parada `<|endoftext|>`.

El entrenamiento SFT usó 2 épocas (1.562 y 1.564 pasos de optimizador, batch global de 64), AdamW fusionado con tasa de aprendizaje de 3e-5 con decaimiento coseno hasta 3e-6, 5 % de warmup, weight_decay de 0,01 y grad_clip de 1,0. Se procesaron 75.542.250 tokens totales, de los cuales 54.970.087 fueron tokens de asistente más EOS. La ejecución se llevó a cabo en una NVIDIA H100 80GB HBM3 (sm_90) en Modal durante 18,87 minutos (1.132,5 segundos), con un coste de 1,38 dólares. La pérdida de validación SFT pasó de 2,4498 (antes del ajuste) a 1,8753 (final), con una perplejidad final de 6,5226.

## Capacidades

- Generación de texto en inglés con formato conversacional de chat (roles system, user y assistant mediante el chat_template embebido).
- Instrucciones de un solo turno y conversaciones multi-turno básicas, con especial énfasis en saludos naturales y diálogo cotidiano gracias al sobremuestreo de everyday-conversations.
- Generación de respuestas cortas y medianas con control de muestreo (temperature, top_k, top_p, repetition_penalty).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés (etiqueta de idioma: en).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: el modelo puede gestionar diálogos de varios turnos dentro de su ventana de 2.048 tokens y responde de forma coherente a instrucciones simples, lo que permite validar interfaces de chat y pipelines de inferencia sin coste de GPU de gama alta.
- Investigación en ajuste supervisado y destilación: al ser un modelo de 200M entrenado desde cero con código y configuración públicos, sirve como banco de pruebas reproducible para estudiar el efecto de mezclas de datos SFT, sobremuestreo de categorías y enmascarado de pérdida.
- Educación y docencia en IA: su tamaño reducido y el coste documentado de entrenamiento (18,87 minutos y 1,38 dólares en una H100) lo hacen adecuado para demostrar en clase el ciclo completo de preentrenamiento, SFT y evaluación.
- Evaluación de infraestructura de despliegue: al ser compatible con transformers y text-generation-inference, se puede usar para probar configuraciones de servidor, plantillas de chat y parámetros de muestreo antes de migrar a modelos mayores.
- Generación de texto creativo breve y tareas de continuación de texto en inglés: con temperature baja y repetition_penalty entre 1,1 y 1,15, produce respuestas controladas para ejercicios de prompting y comparación de decodificación.
- Filtrado y clasificación conversacional sencilla: puede etiquetar o reformular entradas cortas en inglés dentro de su contexto, siempre que no se requiera precisión factual verificada.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son métricas de validación del ajuste supervisado sobre el split de validación de HuggingFaceTB/smoltalk (configuración all, 1.000 ejemplos retenidos). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Dataset | Valor | Verificado |
|---|---|---|---|
| SFT Validation Loss | HuggingFaceTB/smoltalk (all + everyday-conversations held-out, validation) | 1,8753 | No |
| SFT Validation Perplexity | HuggingFaceTB/smoltalk (all + everyday-conversations held-out, validation) | 6,5226 | No |
| Baseline SFT Val Loss (antes de SFT) | HuggingFaceTB/smoltalk (validation) | 2,4498 | No |
| Final Train Loss | HuggingFaceTB/smoltalk (train) | 1,9500 | No |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,4 GB solo para pesos (200,9M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o profesional (A100, H100) para entrenamiento o lotes grandes; para inferencia basta una GPU integrada o incluso CPU.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM; también es viable en CPU con cuantización a float32 (unos 0,8 GB).
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (etiqueta endpoints_compatible), y en principio cualquier runtime compatible con safetensors y arquitectura LlamaForCausalLM (llama.cpp, Ollama, vLLM) siempre que se conviertan los pesos; no se documentan recetas oficiales para estos últimos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada. La comparación se limita a características estructurales frente a alternativas de tamaño similar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Optimus-200M-Instruct | 200,9M | 2.048 | Apache 2.0 | Hugging Face (transformers, TGI) |
| SmolLM2-135M-Instruct | 135M | 8.192 (según documentación pública de la familia) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 (según documentación pública) | Apache 2.0 | Hugging Face |
| MobileLLM-125M | 125M | 2.048 (según documentación pública) | Apache 2.0 | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta búsqueda; verifíquelos en sus respectivas model cards antes de usarlos en producción.

## Limitaciones y advertencias

- Escala reducida: con 200M de parámetros, 4.000 millones de tokens de preentrenamiento y 50.000 conversaciones de SFT, el modelo no es fiable para razonamiento multi-paso complejo ni para preguntas factuales sin verificación.
- Alucinaciones y repeticiones: como otros modelos de ~200M, puede producir inexactitudes factuales o frases repetitivas en prompts fuera de distribución; la model card recomienda usar repetition_penalty entre 1,1 y 1,15.
- Idioma: solo está entrenado y evaluado en inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sin soporte documentado de tool calling, agentes ni razonamiento estructurado.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre fineweb-edu y smoltalk, puede heredar sesgos de esos corpus.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantías y el autor lo orienta a investigación y despliegue educativo.
- Métricas de benchmarks no verificadas: los valores de pérdida y perplejidad declarados en el model-index tienen verified: false.
- Sin cuantizaciones oficiales publicadas: usar GGUF o formatos cuantizados requiere conversión propia y validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SeifElden2342532/optimus-200m-instruct
- Modelo base: https://huggingface.co/SeifElden2342532/optimus-200m
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste supervisado: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Código fuente (preentrenamiento, SFT, evaluación y despliegue en Modal): https://github.com/SeifEldenOsama/Optimus-200M
