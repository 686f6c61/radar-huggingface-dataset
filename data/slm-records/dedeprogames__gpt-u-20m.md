# SLM-Records/DedeProGames__GPT-U-20M

## Resumen

GPT-U-20M es un modelo de lenguaje autoregresivo de 20,5 millones de parámetros desarrollado por SLM-Records (publicado en el Hub bajo el espacio DedeProGames). Se trata de un transformer decoder-only con arquitectura Llama (`LlamaForCausalLM`), con RoPE, SwiGLU, RMSNorm y embeddings atados, entrenado desde cero sobre 2,6B de tokens de texto web, texto educativo y código en un único epoch sin repetición.

Su interés no reside en la capacidad de razonamiento, sino en su valor como referencia reproducible y de bajo coste: el entrenamiento completo se ejecutó en 2× RTX 3060 de 12 GB en 4,6 horas de cómputo activo, con un vocabulario reducido de 16.384 tokens que mantiene los embeddings en el 31% de los parámetros y permite almacenar los tokens como `uint16`. El modelo publica curvas de pérdida, pérdidas de validación por dominio en bits por byte y resultados de `lm-evaluation-harness`, lo que lo convierte en una línea base útil para investigar tokenizadores, currículos de datos y recetas de entrenamiento a escala tiny.

La longitud de contexto es de 1.024 tokens, solo soporta inglés y la licencia es Apache 2.0. A efectos prácticos, es un modelo de investigación y de pruebas de infraestructura, no un modelo de producción para tareas generativas exigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`LlamaForCausalLM`): RoPE, SwiGLU, RMSNorm, pre-norm, sin sesgos |
| Parametros totales | 20.453.760 (6.291.456 de embeddings atados + 8 bloques × 1.770.240 + 384 de norm final) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bf16/fp32, es convertible a GGUF/int8/int4 mediante herramientas externas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Detalles adicionales de arquitectura: 8 capas, dimensión oculta 384, atención multi-cabeza completa con 6 cabezas de 64 dimensiones (sin GQA) usando SDPA, MLP SwiGLU con tamaño intermedio 1.024, vocabulario de 16.384 tokens con BPE a nivel de byte y RoPE θ = 10.000. Los embeddings de entrada y salida están atados.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de la familia Llama, con normalización previa a cada subcapa, RoPE para la codificación posicional y SwiGLU en el bloque MLP. La atención es multi-cabeza completa, sin grouped-query attention, lo que a esta escala (6 cabezas) no supone un cuello de botella. La innovación más destacable es la elección del tokenizador: BPE a nivel de byte con 16.384 tokens, división de estilo cl100k que mantiene unidas las rachas de espacios en blanco (relevante para la indentación de Python), un token por dígito y uso de `<|endoftext|>` (id 0) como BOS, EOS y padding. El autor verifica la ida y vuelta `decode(encode(x)) == x` sobre 1.000 muestras retenidas (tabuladores, CRLF, emoji, CJK, RTL y caracteres de control). Las ratios medidas son 1,48 tokens/palabra en DCLM, 1,45 en FineWeb-Edu, 5,34 en código (2,01 bytes/token) y 3,78 tokens/palabra en Python puro.

El entrenamiento consume un epoch de 2,6B de tokens sin repetición, con proporciones realizadas muy cercanas a las objetivo: 45,04% de `mlfoundations/dclm-baseline-1.0` (≈1,17B tokens), 35,03% de `HuggingFaceFW/fineweb-edu` (`sample-10BT`, ≈0,91B) y 19,93% de `HuggingFaceCode/stack-v3-train` (≈0,52B). Los documentos se intercalan por documento en orden aleatorio con semilla, con proporciones fijas durante toda la ejecución (sin currículo por dominio). Stack v3 se agrupa por repositorio, se divide en ficheros individuales, se eliminan ficheros vendorizados y se mantiene Python en un 26,6% de los tokens de código frente al ~4% natural. Los documentos se separan con `<|endoftext|>` y se empaquetan en bloques contiguos de 1.025 tokens (1.024 de entrada + 1 objetivo desplazado), sin padding.

Hiperparámetros: 131.072 tokens por paso (2 GPU × 32 secuencias × 1.024 tokens × 2 pasos de acumulación), 19.840 pasos, AdamW con β = (0,9, 0,95) y ε = 1e-8, learning rate máximo 1.8e-3, schedule WSD (500 pasos de warmup, constante hasta el paso 15.872, decaimiento lineal hasta 1.8e-4 en el paso 19.840), weight decay 0,1 solo en matrices 2D, clipping de gradiente 1,0, z-loss 1e-4, dropout 0, inicialización N(0, 0,02) con `o_proj` y `down_proj` escalados por 1/√(2·8), bf16 con autocast y pesos maestros en fp32. El cómputo se realizó en 2× RTX 3060 12 GB sin NVLink, bajo WSL2, con PyTorch DDP y `torch.compile`: 4,6 h de entrenamiento activo, 167.893 tokens/s de media, MFU ≈ 52% del throughput bf16 medido de las GPU, temperatura máxima de 76 °C, 3 reanudaciones automáticas y 0 rollbacks por picos de pérdida. No se menciona RLHF ni DPO: es un modelo exclusivamente preentrenado.

## Capacidades

- Generación de texto autoregresiva en inglés con ventana de 1.024 tokens.
- Continuación de texto y modelado de lenguaje de dominio general sobre texto web y educativo.
- Modelado de código fuente (el corpus incluye un 19,93% de tokens de código con Python sobrerrepresentado), útil para puntuación de perplejidad y experimentos de tokenización, no para generación de código fiable.
- Conocimiento léxico superficial: los resultados en `arc_easy` y `piqa` se sitúan claramente por encima del azar, lo que el autor atribuye a conocimiento léxico de superficie más que a razonamiento.
- Capacidades multilingües: no disponibles; el modelo está entrenado solo en inglés.
- Tool calling / function calling: no disponible (no hay formato ni entrenamiento específico).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponibles.
- Contexto largo: limitado a 1.024 tokens; no hay extensión por RoPE scaling documentada.

## Casos de uso

- Línea base de investigación en tokenizadores: permite comparar bits por byte frente a modelos con vocabularios de 30k–50k tokens en los mismos dominios (DCLM, FineWeb-Edu, código), gracias a las métricas publicadas por dominio y a la verificación de ida y vuelta del tokenizador.
- Pruebas de infraestructura de entrenamiento distribuido: con 8 capas y 20,5M de parámetros, el modelo cabe en una sola GPU de consumo y sirve para validar tuberías DDP, `torch.compile`, reanudación desde checkpoints y estabilidad de precisión bf16 sin consumir presupuesto de cómputo.
- Experimentos de currículo y mezcla de datos: las proporciones por documento son reproducibles y el autor documenta el método de intercalado por documento; es un punto de partida para estudiar el efecto de cambios en la mezcla DCLM/FineWeb-Edu/Stack v3.
- Evaluación comparativa con `lm-evaluation-harness`: el modelo publica resultados en arc_easy, piqa, hellaswag, lambada_openai y winogrande con `<|endoftext|>` como BOS, por lo que se puede reproducir la evaluación en pipelines CI de investigación.
- Enseñanza y demostración de preentrenamiento desde cero: la receta completa (datasets, hiperparámetros, coste horario, pérdida de validación en nats/token y bpb) permite reproducir el experimento con hardware de gama de consumo.
- Filtro de calidad de corpus por perplejidad: la pérdida de validación por dominio (DCLM 3,5044; FineWeb-Edu 3,2586; código 1,8075 nats/token) sirve para calibrar umbrales de puntuación de documentos en la misma distribución, aunque con la precisión limitada de un modelo de 20M.
- Pruebas de extremo a extremo de despliegue con `transformers`, TGI o endpoints compatibles: al ser un `LlamaForCausalLM` estándar y ligero, es apto para validar plantillas de chat, formatos de respuesta y verificación de salud de servicios antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Pérdida de validación sobre retenidos de 2M de tokens por dominio (1.600 ventanas fijas de 1.024 tokens por dominio). `bpb = loss_nats × tokens / (bytes × ln 2)`:

| Dominio | Val loss (nats/token) | Bits per byte |
|---|---:|---:|
| DCLM-baseline | 3,5044 | 1,2377 |
| FineWeb-Edu | 3,2586 | 1,1070 |
| The Stack v3 (codigo) | 1,8075 | 1,3031 |
| Agregado (media equiponderada) | 2,8568 | 1,1967 |

Benchmarks zero-shot con `lm-evaluation-harness` (prependiendo `<|endoftext|>` como BOS). El autor advierte de que hellaswag y winogrande están en el nivel del azar, como se espera a 20M de parámetros, y que los resultados se publican por transparencia, no como señal de calidad:

| Tarea | Metrica | GPT-U-20M | Azar |
|---|---|---:|---:|
| arc_easy | acc | 40,03 | 25 |
| arc_easy | acc_norm | 37,42 | 25 |
| piqa | acc | 58,60 | 50 |
| piqa | acc_norm | 58,54 | 50 |
| hellaswag | acc | 26,64 | 25 |
| hellaswag | acc_norm | 27,85 | 25 |
| lambada_openai | acc | 21,79 | 0 |
| lambada_openai | perplexity | 138,45 | — |
| winogrande | acc | 51,78 | 50 |

No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa unos 20,5M de parámetros. En fp32 serían ~82 MB de pesos; en bf16/fp16, ~41 MB. La memoria real la domina la caché KV: con 8 capas, 6 cabezas de 64 dimensiones y 1.024 tokens, la caché en fp16 es de ~6,3 MB por secuencia, más los estados de activación.
- GPU recomendadas: cualquier GPU con soporte bf16 o fp16, desde una GTX 1660 o RTX 3050 en adelante; también es viable en CPU.
- Cabe holgadamente en GPU de consumo (RTX 3060 12 GB, RTX 4060, RTX 4090) y en iGPU modernas; el entrenamiento original se hizo en 2× RTX 3060 12 GB.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y conversión a GGUF para llama.cpp/Ollama mediante herramientas externas, ya que el repo solo publica safetensors.
- Latencia y throughput: no hay mediciones de inferencia publicadas. Como referencia de cómputo de entrenamiento, el autor reporta 167.893 tokens/s de media en 2× RTX 3060 12 GB con `torch.compile` y DDP; la inferencia en una sola GPU de ese tipo será sensiblemente más rápida en tokens/s, aunque no se da cifra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| GPT-U-20M | 20,5M | 1.024 | Ingles | Apache 2.0 | arc_easy 40,03; piqa 58,60; hellaswag 26,64 (acc) |
| Alternativas tiny-LM de la misma escala | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de la familia Llama a mayor escala | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de cifras de modelos comparables de la misma categoría (tiny language models de ~20M de parámetros) para contrastar parámetros, contexto y resultados con rigor. La comparación fiable debe hacerse por bits por byte frente a modelos de tamaño similar, métrica que el autor incluye precisamente para permitir la comparación entre tokenizadores distintos.

## Limitaciones y advertencias

- Escala muy reducida: con 20,5M de parámetros, hellaswag y winogrande están en el nivel del azar y lambada_openai obtiene 21,79 de accuracy con perplejidad 138,45. No es apto para tareas de razonamiento, matemáticas ni generación de código en producción.
- Riesgo alto de alucinación y de texto incoherente en generaciones largas; el autor no reporta RLHF ni DPO, solo preentrenamiento.
- Idioma: solo inglés. No hay soporte documentado de castellano ni de otros idiomas, aunque el tokenizador a nivel de byte evite fallos de codificación en caracteres no latinos.
- Ventana de contexto de 1.024 tokens: no sirve para conversaciones multi-turno largas, resúmenes de documentos extensos ni recuperación aumentada con muchos fragmentos.
- Sin soporte de tool calling, agentes ni modo de razonamiento; no se ha entrenado con formato de chat ni plantilla de instrucciones, por lo que el ajuste por instrucciones requerirá fine-tuning adicional.
- Cuantización: no hay ficheros GGUF ni versiones cuantizadas publicadas en el repositorio; cualquier conversión es responsabilidad del usuario.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el modelo se publica con 0 descargas y 0 likes y el tamaño del repo figura como 0.0 GB en los metadatos del Hub, lo que conviene verificar antes de depender de él en un pipeline.
- Reproducibilidad de la evaluación: los resultados zero-shot dependen de prepender `<|endoftext|>` como BOS; los pipelines que usen otra convención obtendrán cifras distintas.
- El autor advierte explícitamente de que los resultados de benchmarks se publican por transparencia y no deben interpretarse como señal de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/DedeProGames__GPT-U-20M
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset The Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Muestras de generación: `out/samples.md` (referenciado en la model card, ruta relativa al repositorio)
- Curva de pérdida: `out/loss.png` (referenciado en la model card, ruta relativa al repositorio)
