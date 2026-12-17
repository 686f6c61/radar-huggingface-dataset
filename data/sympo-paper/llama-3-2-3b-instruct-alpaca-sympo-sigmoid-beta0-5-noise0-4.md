# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.5-noise0.4

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.5-noise0.4 es un fine-tune de investigación de meta-llama/Llama-3.2-3B-Instruct publicado por el grupo sympo-paper, asociado al artículo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se inicializa desde un checkpoint SFT intermedio (sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT) y se entrena con SymPO, una variante de optimización de preferencias basada en pérdidas simétricas, sobre los datos de comparación de Alpaca de GPT-4-LLM con un 40% de etiquetas de preferencia invertidas aleatoriamente.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible para evaluar cómo una pérdida simétrica (sigmoid, β=0.5) mantiene la calidad del alineamiento cuando el ruido en las etiquetas de preferencia es alto. Con 3.212.749.824 parámetros y una ventana de contexto de 128.000 tokens heredada de Llama 3.2, es un modelo pequeño, desplegable en GPU de consumo, pensado para experimentación académica y validación de técnicas robustas frente a ruido en RLHF/DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, con GQA y RoPE) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2; el entrenamiento usó max length 512) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en bfloat16; compatibles con cuantización estándar de llama.cpp/vLLM) |
| Idiomas soportados | No disponible en la información proporcionada (heredados de Llama 3.2: inglés y multilingüe oficial) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3,2 mil millones de parámetros con atención por grupos de consultas (GQA) y embeddings posicionales rotatorios (RoPE), y se inicializa desde el checkpoint sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT. Sobre ese punto de partida se aplica SymPO con pérdida sigmoid y β=0,5, con un recorte (clipping) de la recompensa implícita β·log(π/π_ref) al intervalo [−20, 20].

Los datos son los de comparación de Alpaca de GPT-4-LLM (comparison_data_v2.json): tres respuestas por instrucción puntuadas por GPT-4, formando pares con la mejor y la peor respuesta (se descartan empates), con 2.000 prompts reservados como test. El ruido se introduce invirtiendo aleatoriamente las etiquetas chosen/rejected en el 40% de los pares (semilla 0). El entrenamiento fue de 1 época, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud máxima 512 y longitud máxima de prompt 256, en precisión bfloat16 y semilla 0. La innovación técnica es el uso de una pérdida simétrica (sigmoid) que, a diferencia de DPO estándar, es robusta teóricamente a ruido en las preferencias.

## Capacidades

- Generación de texto conversacional en formato chat, con la plantilla de chat de Llama 3 que el tokenizador conserva.
- Razonamiento y respuesta a instrucciones generales, heredados del modelo base Llama-3.2-3B-Instruct.
- Generación de código y matemáticas básicas, propias del modelo base.
- Soporte de tool calling / function calling heredado de Llama 3.2 Instruct (no verificado específicamente tras el fine-tune).
- Capacidades multilingües heredadas de Llama 3.2 (oficialmente inglés y varios idiomas; el fine-tune se entrenó solo con datos en inglés de Alpaca).
- Modo de razonamiento explícito: no disponible.
- Visión, audio u otras modalidades: no disponibles (modelo solo de texto).

## Casos de uso

- Investigación en optimización de preferencias con ruido: el modelo actúa como baseline reproducible para comparar SymPO frente a DPO u otras variantes bajo un 40% de etiquetas invertidas, usando la semilla 0 y el split de test de 2.000 prompts.
- Validación de pérdidas simétricas en RLHF: permite reproducir los experimentos del artículo TMLR 2026 ejecutando `python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.5-noise0.4` con el código de nissymori/SymPO.
- Experimentos de ablación sobre β y clipping: al fijar β=0,5 y clipping [−20, 20], sirve como punto de referencia para estudiar el efecto de esos hiperparámetros en la estabilidad del entrenamiento.
- Evaluación de robustez a anotaciones ruidosas: útil en pipelines donde las preferencias provienen de anotadores humanos o jueces automáticos con tasas de error conocidas, para medir la degradación del alineamiento.
- Fine-tuning posterior en dominios específicos: al ser un checkpoint de 3,2B con contexto de 128k, puede adaptarse con LoRA/QLoRA en una sola GPU de consumo para tareas de instrucción en inglés.
- Despliegue experimental en entornos de bajo presupuesto: con cuantización de 4 bits cabe en GPUs de 8-12 GB, adecuado para demos de investigación y pruebas de concepto de chat.
- Comparación de métodos de alineamiento en benchmarks académicos: permite contrastar su rendimiento en tareas de instrucción frente a DPO/IPO bajo condiciones de ruido controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del autor no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones de win-rate frente a otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,4 GB en bfloat16/fp16 (tamaño del repo 6,4 GB), ~3,5-4 GB en cuantización de 4 bits, ~2,5 GB en 3 bits.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para entrenamiento o lotes grandes; RTX 4090 24 GB para inferencia en fp16 con margen amplio.
- GPU de consumo: cabe en RTX 4090 (24 GB) en fp16 y en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) con cuantización de 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI, etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp/Ollama mediante conversión a GGUF (no se distribuye GGUF oficial).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SymPO, β=0,5, ruido 0,4) | 3,21B | 128k | SymPO sigmoid sobre Alpaca con 40% de ruido | Llama 3.2 Community | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k | RLHF de Meta | Llama 3.2 Community | Hugging Face, ampliamente usado |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21B | 128k | SFT sobre Alpaca (checkpoint inicial) | Llama 3.2 Community | Hugging Face |
| DPO estándar sobre el mismo SFT (no publicado como checkpoint por el autor) | 3,21B | 128k | DPO con 40% de ruido | Llama 3.2 Community | No disponible |

No se dispone de comparativas de rendimiento numéricas en la información proporcionada; la comparación se limita a parámetros, contexto, método de entrenamiento y licencia.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes en el Hub: sin validación comunitaria ni evaluación publicada de calidad.
- Entrenado con el 40% de las etiquetas de preferencia invertidas de forma deliberada; el objetivo es estudiar robustez, no maximizar el rendimiento absoluto.
- Entrenamiento en una sola época con max length 512: el fine-tune no explota la ventana de 128k del modelo base.
- Datos de entrenamiento solo en inglés (Alpaca/GPT-4-LLM): el multilingüismo heredado puede degradarse tras el fine-tune.
- Riesgo de alucinación propio de un modelo de 3B; no apto para tareas de alta precisión sin verificación.
- Licencia Llama 3.2 Community con política de uso aceptable (USE_POLICY.md): restricciones para uso comercial y obligaciones de atribución ("Built with Llama").
- No se distribuyen pesos cuantizados (GGUF) oficiales; la cuantización requiere conversión manual.
- Etiquetas think: la model card no menciona modo de razonamiento explícito; no debe asumirse su disponibilidad.
- El tokenizador conserva la plantilla de chat de Llama 3; usos fuera de esa plantilla pueden degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.5-noise0.4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT inicial: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Artículo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Código: https://github.com/nissymori/SymPO
- Dataset GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
