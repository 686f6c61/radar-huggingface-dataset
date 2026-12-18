# QIXIANG-259/Qmarkdownx-FIM-1.5B

## Resumen

Qmarkdownx-FIM-1.5B es un modelo de generacion de texto especializado en tareas de fill-in-the-middle (FIM) sobre documentos Markdown, desarrollado por QIXIANG-259 como fine-tuning LoRA del modelo base Qwen/Qwen2.5-Coder-1.5B. Su proposito es completar texto en el cursor dentro de un editor Markdown, respetando la sintaxis del documento (tablas, YAML front-matter, formulas LaTeX, listas de tareas, bloques de codigo) y deteniendose de forma precisa sin generar contenido de mas.

El modelo esta disenado para integrarse en el editor modular Qmarkdownx, tanto en su version de escritorio para Windows con motor de inferencia GPU integrado como en su variante web conectada a Ollama local. Frente a la version ligera Qmarkdownx-FIM-0.5B del mismo autor, la variante de 1.5B mejora la comprension semantica en chino e ingles, la normalizacion de YAML front-matter y la continuacion de parrafos naturales, manteniendo la capacidad de detener la generacion en el punto correcto.

El modelo se distribuye en multiples formatos (safetensors en BF16, GGUF Q4_K_M y Q8_0, y ONNX q4f16) bajo licencia Apache-2.0, lo que facilita su despliegue en entornos de escritorio, navegador y servidor. El repositorio ocupa 10.2 GB en total y acumula 864 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), 28 capas, hidden_size=1536 |
| Parametros totales | 1.5B (modelo base Qwen2.5-Coder-1.5B); parametros LoRA entrenados: 18.464.768 (1,182 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 768 tokens en entrenamiento; en inferencia se recomienda Prefix 512 + Suffix 160 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (~986 MB), GGUF Q8_0 (~1,65 GB), ONNX q4f16 (~1,34 GB), BF16 safetensors (~3,09 GB) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B, un transformer decoder-only de 28 capas con hidden_size=1536. Sobre el se aplico un fine-tuning LoRA con rango r=16, alpha=32 y adaptadores en las 7 capas lineales, lo que supone 18.464.768 parametros entrenables (1,182 % del total). El entrenamiento se realizo durante 2 epocas (476 pasos) con tasa de aprendizaje 2e-4, scheduler coseno, max_seq_len=768 y precision bf16 en una A100 de Google Colab, alcanzando una loss de validacion de 1,5041 en el paso 200.

El corpus de entrenamiento consta de 8.000 ejemplos de FIM en Markdown: 226 documentos reales en chino e ingles (OI-wiki, documentacion de Vite, semanario de Ruan Yifeng, documentacion de Vue, KaTeX y Marked), documentos sinteticos generados con DeepSeek4.1flash-1017 con casos dificiles de cursor, y 88 muestras de estructura cerrada con reglas estrictas. La division fue de 7.591 muestras de entrenamiento y 409 de validacion, con aislamiento por documento completo.

La innovacion tecnica principal es el uso estricto del formato nativo FIM de Qwen2.5 (`<|fim_prefix|>{prefix}<|fim_suffix|>{suffix}<|fim_middle|>{middle}<|endoftext|>`) combinado con Target-Only Loss Masking: solo se calcula la entropia cruzada sobre el segmento `{middle}` y el token de fin, lo que evita que el modelo aprenda a reproducir el prefijo o el sufijo y favorece un cierre limpio de la generacion.

## Capacidades

- Generacion de texto en tareas de fill-in-the-middle con etiquetas FIM (`fim_prefix`, `fim_suffix`, `fim_middle`).
- Completado de sintaxis Markdown: tablas (separadores, alineacion), encabezados, listas de tareas, bloques de codigo con vallas.
- Normalizacion de YAML front-matter, incluyendo arrays en formato estandar.
- Cierre preciso de formulas LaTeX en linea (`$...$`) y en bloque, deteniendose antes de expandir contenido no solicitado.
- Continuacion de parrafos naturales en chino e ingles sin repeticiones.
- Inferencia de significado de celdas de tabla y de atajos de teclado a partir del contexto.
- Capacidad conversacional basica heredada del modelo base.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no es el proposito del modelo).
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Autocompletado en editor Markdown de escritorio: integrado en Qmarkdownx para Windows, el modelo sugiere texto en la posicion del cursor con respuesta en milisegundos mediante GPU Vulkan, y el usuario acepta con Tab o Alt+flecha derecha. La ventana de contexto recomendada (512 de prefijo + 160 de sufijo) encaja con la longitud de parrafo tipica de un documento.
- Generacion de tablas en documentacion tecnica: el modelo infiere la estructura de columnas a partir del encabezado y completa filas y separadores correctamente, evitando filas sobrantes o mal alineadas.
- Relleno de YAML front-matter en sitios estaticos: al escribir una clave `tags:` o `date:`, el modelo propone valores coherentes con el contexto del proyecto, en formato de array estandar.
- Edicion de formulas LaTeX en articulos cientificos o apuntes: el modelo completa expresiones matematicas y se detiene justo antes del delimitador de cierre, evitando que la formula se expanda con explicaciones no deseadas.
- Asistencia en listas de tareas y checklists: dado un item previo, el modelo propone el siguiente item de forma concisa, sin generar listas repetitivas.
- Integracion en pipelines de documentacion automatizada: mediante Transformers.js con ONNX q4f16 y WebGPU, se puede ejecutar en el navegador para completar plantillas Markdown sin enviar datos a servidores externos.
- Despliegue local via Ollama: el repositorio incluye un Modelfile con los tokens de parada FIM ya configurados, lo que permite levantar el modelo con un unico comando y conectarlo a la version web de Qmarkdownx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica una comparativa cualitativa Before/After sobre un conjunto fijo de 30 tareas que muestra mejoras frente al modelo base en cierre de tablas, YAML front-matter, formulas LaTeX, listas de tareas y continuacion de parrafos en chino, pero sin metricas numericas agregadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en Q4_K_M, 1,8 GB en Q8_0, 1,5 GB en ONNX q4f16 y 3,2 GB en BF16 (pesos mas overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para Q4_K_M (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); para Q8_0 o BF16 se recomienda RTX 3060 o superior. En entornos de servidor cabe en A100, H100 o L4 sin problemas, aunque el modelo esta pensado para despliegue en cliente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 2-4 GB de VRAM; tambien puede ejecutarse en CPU con llama.cpp o en iGPU mediante Vulkan.
- Opciones de despliegue: llama.cpp (via GGUF), Ollama (Modelfile incluido), ONNX Runtime / Transformers.js con WebGPU, transformers con PyTorch (safetensors), text-generation-inference (etiqueta `text-generation-inference` presente en el repositorio).
- Latencia y throughput estimados: el autor describe respuesta en milisegundos en GPU Vulkan para el modo Q4_K_M, pero no se publican cifras concretas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qmarkdownx-FIM-1.5B | 1.5B | 768 tokens (entrenamiento) | FIM Markdown zh/en | Apache-2.0 | HF, GGUF, ONNX, Ollama |
| Qmarkdownx-FIM-0.5B | 0.5B | no disponible | FIM Markdown zh/en (version ligera) | Apache-2.0 | HF |
| Qwen2.5-Coder-1.5B | 1.5B | 32.768 tokens | Generacion de codigo general | Apache-2.0 | HF, GGUF, ONNX |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 tokens | Instrucciones y codigo | Apache-2.0 | HF, GGUF |

Frente al modelo base Qwen2.5-Coder-1.5B, Qmarkdownx-FIM-1.5B sacrifica el contexto largo nativo (32.768 tokens) para especializarse en FIM con ventana de 768 tokens y un formato de prompt especifico. Frente al Qmarkdownx-FIM-0.5B del mismo autor, la variante de 1.5B mejora la calidad semantica en chino e ingles a costa de mayor consumo de memoria y tiempo de inferencia. No se dispone de datos de benchmark cuantitativos que permitan comparar directamente con alternativas FIM como CodeLlama-7B o DeepSeek-Coder-FIM.

## Limitaciones y advertencias

- El modelo esta especializado en FIM sobre Markdown y no debe usarse como asistente conversacional general ni como modelo de conocimiento enciclopedico.
- La longitud de contexto efectiva es reducida (768 tokens de entrenamiento; se recomienda mantener prefijo y sufijo dentro de 512 + 160 tokens). Contextos mas largos degradan la precision del punto de parada.
- Solo soporta chino e ingles de forma nativa; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en contenidos tecnicos cuando el contexto es ambiguo, especialmente en tablas con muchas columnas o en YAML con claves poco frecuentes.
- Aunque el modelo se detiene correctamente en la mayoria de casos, puede generar contenido extra si el prompt no sigue exactamente el formato FIM esperado.
- Licencia Apache-2.0: uso comercial permitido, con atribucion y conservacion del aviso de licencia. El modelo hereda las condiciones del modelo base Qwen2.5-Coder-1.5B.
- El autor advierte que el recuento de parametros del repositorio no esta verificado; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de ese dato.
- El entrenamiento se realizo con LoRA r=16 sobre 8.000 ejemplos; el modelo puede presentar sesgos derivados de la distribucion del corpus (documentacion tecnica en chino e ingles).
- El repositorio ocupa 10,2 GB por la inclusion de multiples formatos y cuantizaciones; no es necesario descargar todo el contenido para usar una unica variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Version ligera 0.5B: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-0.5B
- Editor Qmarkdownx (web): https://qmarkdownx.qxtime.dev/
- Repositorio Qmarkdownx en GitHub: https://github.com/QIXIANG-258/Qmarkdownx
- Cuadernos de entrenamiento y cuantizacion: https://github.com/QIXIANG-258/Qmarkdownx/tree/main/training
- GGUF Q4_K_M: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-1.5B/blob/main/gguf/Qmarkdownx-FIM-1.5B-Q4_K_M.gguf
- GGUF Q8_0: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-1.5B/blob/main/gguf/Qmarkdownx-FIM-1.5B-Q8_0.gguf
- Modelfile para Ollama: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-1.5B/blob/main/gguf/Modelfile
- ONNX q4f16: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-1.5B/blob/main/onnx/model_q4f16.onnx
- Pesos safetensors BF16: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-1.5B/blob/main/model.safetensors
