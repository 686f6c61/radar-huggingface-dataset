# QIXIANG-259/Qmarkdownx-FIM-1.5B

## Resumen

Qmarkdownx-FIM-1.5B es un modelo de generacion de texto especializado en autocompletado de Markdown mediante la tarea FIM (fill-in-the-middle, rellenar el hueco entre un prefijo y un sufijo). Lo desarrolla el autor QIXIANG-259 como modelo derivado de Qwen/Qwen2.5-Coder-1.5B, afinado con LoRA (r=16, alpha=32) sobre el que se ha construido un corpus propio de 8.000 muestras de Markdown en chino e ingles.

El modelo esta pensado para integrarse como motor de sugerencias en el editor modular Qmarkdownx, tanto en su cliente de escritorio para Windows con inferencia GPU local como en su version web conectada a Ollama. Resuelve un problema muy concreto: que un asistente de escritura Markdown sepa donde detenerse (tablas, formulas LaTeX, listas de tareas, YAML front-matter) sin divagar, algo que los modelos base de 1,5B suelen fallar.

Su relevancia radica en que demuestra que un ajuste LoRA de bajo coste (18,4 M de parametros entrenables, 1,18 % del total) sobre un modelo pequeno de codigo puede especializarse en una tarea de edicion estructurada y ofrecer inferencia de milisegundos en GPU de consumo o incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), 28 capas, hidden_size=1536 |
| Parametros totales | 1,5B (según nombre del modelo; no verificado en la informacion disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con max_seq_len=768) |
| Tipos de cuantizacion | GGUF Q4_K_M, GGUF Q8_0, ONNX q4f16, BF16 safetensors |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B, un transformer decoder-only de 28 capas y hidden_size=1536. Sobre el se aplica un ajuste LoRA con r=16, alpha=32, sobre las 7 matrices lineales, con 18.464.768 parametros entrenables (1,182 % del total). El entrenamiento se realizo en Google Colab con una A100 en bf16, durante 2 epocas (476 pasos), con learning rate 2e-4 y decaimiento coseno, y max_seq_len=768. El mejor checkpoint de validacion se alcanzo en el paso 200 con una loss de 1,5041.

El corpus de entrenamiento es un conjunto propio de 8.000 muestras FIM de Markdown, compuesto por 226 documentos reales en chino e ingles (OI-wiki, Vite,阮一峰周刊, Vue, KaTeX, Marked), documentos sinteticos generados con DeepSeek4.1flash-1017 y 88 ejemplos de estructura cerrada con reglas fuertes. El reparto es de 7.591 muestras de entrenamiento y 409 de validacion, aisladas por documento completo. La perdida se calcula solo sobre el token de relleno y el token de fin (target-only loss masking), manteniendo el formato nativo de Qwen2.5 con los tokens especiales de FIM (prefijo, sufijo y medio) y sin contaminacion de tokens especiales adicionales.

## Capacidades

- Autocompletado FIM de Markdown: dado un prefijo y un sufijo, genera el fragmento intermedio.
- Cierre preciso en estructuras Markdown: tablas, formulas LaTeX en linea y en bloque, listas de tareas, encabezados, YAML front-matter.
- Generacion de texto en chino e ingles, con especial foco en documentacion tecnica.
- Inferencia conversacional y generacion de texto estandar, heredadas del modelo base.
- Soporte de inferencia en transformers, Ollama, ONNX Runtime y llama.cpp (via GGUF).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado en editor de Markdown local: el modelo rellena el hueco entre el texto ya escrito y la linea siguiente, con cierre limpio en tablas y formulas, lo que permite sugerencias de tipo "ghost text" en el escritorio sin enviar datos a la nube.
- Generacion de filas de tabla: dado un encabezado y una fila de ejemplo, el modelo infiere el contenido de la siguiente fila y respeta el numero de columnas y el formato de separacion.
- Escritura de YAML front-matter: a partir del titulo y el contexto del documento, completa campos como `tags:` o `date:` con formato de array YAML.
- Documentacion tecnica bilingue: redaccion y continuacion de parrafos en chino e ingles, util para mantener documentacion de proyectos open source en ambos idiomas.
- Formulacion matematica en LaTeX: completar expresiones entre delimitadores `$...$` o bloques de formula sin expandir la explicacion mas alla del cierre.
- Integracion via Ollama: servir el modelo como endpoint local con `Modelfile` incluido y consumirlo desde la version web de Qmarkdownx o desde scripts propios con `OLLAMA_ORIGINS="*"`.
- Prototipado rapido de asistentes de edicion en Python con transformers: el ejemplo oficial muestra como invocar el modelo con los tokens FIM y `max_new_tokens=48` y decodificacion greedy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica una comparativa cualitativa "Before vs After" sobre un conjunto fijo de 30 preguntas, con estos resultados destacados:

| Escenario | Base 1.5B (antes) | Despues del ajuste | Mejora frente a 0.5B |
|---|---|---|---|
| Fila de tabla de atajos (`Ctrl + B`) | Escribe una fila extra | `加粗` | 0.5B respondio mal y 1.5B acierta y cierra |
| Separador de tabla de 4 columnas | Anade fila de datos extra | `\|---\|---\|---\|---\|` | Cierre limpio, sin filas sobrantes |
| YAML front-matter | `tags: markdown` | `tags: [markdownx, qmarkdownx]` | Formato de array YAML correcto |
| Formula LaTeX en linea o bloque | Escribe mas alla del cierre `$` | Cierra en `c^2` o `(y_i - \hat{y}_i)^2` | Cierre exacto en el delimitador |
| Lista de tareas | Genera 5 tareas repetidas | Una sola tarea coherente | Sin repeticion |
| Parrafo en chino (principio de imagenes) | Repite la frase | Parrafo coherente | Elimina la repeticion |

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB para Q4_K_M (940,4 MB de pesos), 1,6 GB para Q8_0 (1.570,3 MB) y en torno a 3 GB para BF16 (2.944,4 MB). El ONNX q4f16 ocupa 1.274,7 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q4_K_M; el autor indica aceleracion Vulkan en GPU dedicada o integrada para el cliente de escritorio.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3050, RTX 4060 o superiores, y en iGPU con Vulkan; tambien es viable en CPU para Q4_K_M.
- Opciones de despliegue: Ollama (con `Modelfile` incluido), llama.cpp (GGUF), ONNX Runtime / WebGPU, transformers con `device_map="auto"` y text-generation-inference (etiqueta `text-generation-inference` en el repo).
- Latencia y throughput: el autor describe respuestas de "milisegundos" en el cliente de escritorio con GPU, pero no se publican cifras concretas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qmarkdownx-FIM-1.5B | 1,5B | No disponible | FIM de Markdown (zh/en) | Apache-2.0 | HF, GGUF, ONNX |
| Qwen2.5-Coder-1.5B (base) | 1,5B | No disponible | Codigo general | Apache-2.0 | HF |
| Qmarkdownx-FIM-0.5B | 0,5B | No disponible | FIM de Markdown (version ligera) | Apache-2.0 | HF |

Frente al Qwen2.5-Coder-1.5B base, el modelo afinado mejora el cierre de estructuras Markdown y elimina repeticiones en parrafos en chino, segun la comparativa cualitativa del autor. Frente a la version 0.5B de la misma familia, la 1.5B mejora la comprension semantica bilingue, la normalizacion de YAML y la inferencia de celdas de tabla, a cambio de mayor consumo de memoria (940 MB frente a un modelo mas pequeno).

## Limitaciones y advertencias

- Modelo de nicho: el ajuste FIM esta orientado a Markdown en chino e ingles; el rendimiento fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion: al ser un modelo de 1,5B, puede generar contenido plausible pero incorrecto en documentacion tecnica; conviene revisar las sugerencias antes de aceptarlas.
- Contexto maximo de entrenamiento de 768 tokens; el comportamiento con ventanas mas largas no esta documentado.
- Solo se declaran chino e ingles; no hay soporte verificado para espanol u otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda las limitaciones del Qwen2.5-Coder-1.5B base (sesgos y errores de codigo del modelo original).
- El recuento de parametros del repo no esta verificado y el tamano del repo (10,2 GB) incluye todas las variantes de pesos; no debe inferirse VRAM a partir de ese dato.
- El modelo se publico con pocas descargas (36) y sin likes, por lo que la validacion por parte de la comunidad es escasa.
- El corpus de entrenamiento incluye documentos sinteticos generados con DeepSeek4.1flash-1017, lo que puede introducir sesgos de estilo o contenido de ese generador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Version ligera 0.5B: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-0.5B
- Editor Qmarkdownx (web): https://qmarkdownx.qxtime.dev/
- Repositorio GitHub del editor: https://github.com/QIXIANG-258/Qmarkdownx
- Notebooks de entrenamiento y cuantizacion: https://github.com/QIXIANG-258/Qmarkdownx/tree/main/training
