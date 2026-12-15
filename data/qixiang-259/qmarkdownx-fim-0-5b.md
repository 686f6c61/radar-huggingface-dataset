# QIXIANG-259/Qmarkdownx-FIM-0.5B

## Resumen

Qmarkdownx-FIM-0.5B es un modelo de lenguaje especializado en autocompletado de Markdown mediante la técnica FIM (fill-in-the-middle), desarrollado por QIXIANG-259. Se construye como un ajuste LoRA sobre el modelo base Qwen/Qwen2.5-Coder-0.5B, un transformer decoder-only de 0,5 mil millones de parámetros con soporte nativo para los tokens especiales de FIM de la familia Qwen2.5. El modelo está disenado específicamente para el editor modular de Markdown Qmarkdownx.

El problema que resuelve es el cierre sintáctico preciso en escritura Markdown bilingüe chino-inglés: tablas GFM con filas separadoras, fórmulas LaTeX en línea y en bloque, vallas de código con etiqueta de lenguaje, YAML front-matter, listas y enlaces. El ajuste se centra en que el modelo se detenga exactamente en el punto de cierre correcto, evitando la continuación excesiva y los bucles repetitivos que presenta el modelo base en estas tareas.

Es relevante porque demuestra que un ajuste LoRA muy ligero (r=16) sobre un modelo de 0,5B puede resolver un problema de usabilidad real en editores de texto, con versiones cuantizadas GGUF y ONNX que permiten ejecución local en escritorio y navegador con latencias de decenas de milisegundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA sobre Qwen2.5-Coder-0.5B |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-Coder-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con max_seq_len=768) |
| Tipos de cuantizacion | GGUF Q4_K_M (398 MB), GGUF Q8_0 (531 MB), ONNX q4f16 (475 MB), ONNX q4 (770 MB), BF16 safetensors (988 MB) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16), GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B, un transformer decoder-only con atención causal estándar y tokens especiales nativos para FIM en formato PSM (prefix-suffix-middle). El ajuste se realizó con LoRA de rango 16 y alpha 32 sobre las siete proyecciones lineales (q, k, v, o, gate, up, down), durante 2 épocas con tasa de aprendizaje 2e-4 y decaimiento coseno, en una GPU Google Colab L4 con precisión bf16.

El conjunto de entrenamiento consta de 8.000 pares FIM de alta pureza en Markdown, divididos en 7.591 muestras de entrenamiento y 409 de validación aislada por documento completo (14 fuentes independientes, sin fuga entre conjuntos). Incluye 226 documentos Markdown reales de código abierto (OI-wiki, documentación de Vite, Vue, KaTeX, Marked, entre otros) y 47 documentos sintéticos generados por destilación con 195 pares de casos difíciles de cursor. Se aplicó enmascaramiento de pérdida solo en el objetivo (target-only loss masking): las etiquetas desde el token de prefijo hasta el de inicio del relleno se fijan a -100, de modo que solo se calcula la entropía cruzada sobre el segmento de relleno y el token de fin de secuencia. Esto fuerza al modelo a aprender a detenerse en el punto de cierre estructural correcto.

## Capacidades

- Autocompletado FIM (fill-in-the-middle) en Markdown con formato PSM nativo de Qwen2.5.
- Cierre sintáctico de tablas GFM: inserción de filas separadoras y celdas.
- Cierre de fórmulas LaTeX en línea (`$...$`) y en bloque (`$$...$$`).
- Etiquetado de lenguaje y cierre de vallas de código (```).
- Generación y cierre de YAML front-matter.
- Continuación de listas y elementos de tareas.
- Complemento de enlaces y texto en contexto bilingüe chino-inglés.
- Detención precisa en el punto de cierre (sin bucles ni continuación excesiva, según la evaluación del autor).
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio.

## Casos de uso

- Autocompletado en editor de Markdown local: el modelo se integra en el editor Qmarkdownx como módulo FIM, sugiriendo el cierre de tablas, fórmulas y vallas de código mientras el usuario escribe, con latencias de decenas de milisegundos gracias a la cuantización GGUF Q4_K_M.
- Asistente de escritura técnica en chino-inglés: completa frases y estructuras Markdown en documentación bilingüe, manteniendo coherencia con el contexto circundante gracias al entrenamiento específico en este dominio.
- Generación de tablas en documentación: dado un encabezado de tabla, el modelo inserta la fila separadora correcta y puede continuar con filas de datos coherentes con el esquema.
- Cierre automático de bloques de código en tutoriales: al escribir una valla de código, el modelo sugiere la etiqueta de lenguaje y el cierre de la valla, reduciendo errores de formato en documentación generada.
- Edición asistida en navegador: mediante la versión ONNX q4f16 y Transformers.js con WebGPU, el modelo puede ejecutarse en el navegador para ofrecer autocompletado sin servidor.
- Corrección de formato en pipelines de documentación: el modelo puede usarse como paso de postprocesado para cerrar estructuras Markdown incompletas en documentos generados automáticamente.
- Integración con Ollama en escritorio: el Modelfile incluido permite desplegar el modelo con `ollama create` y conectarlo al editor web de Qmarkdownx mediante CORS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor presenta una evaluación cualitativa sobre un conjunto fijo de 30 casos que cubre tablas, fórmulas, vallas de código, YAML y escritura bilingüe, comparando el modelo base con el ajustado:

| Escenario | Modelo base (antes) | Modelo ajustado (después) |
|---|---|---|
| Fila separadora de tabla de 4 columnas | Continúa escribiendo 6 filas adicionales | `\| --- \| --- \| --- \| --- \|` |
| Continuación de fila de tabla | Bucle repetitivo ("博客文章、博客文章…") | `\| PDF \| \`.pdf\` \| 文档分享 \|` |
| Etiqueta de lenguaje de bloque de código | Repite el código siguiente | `python` |
| Cierre de valla de código | Repite el texto siguiente | ` ``` ` |
| Fórmula de Euler en línea | Cálculo incorrecto y escritura fuera del delimitador | `\cos x + i\sin x` |
| Fórmula de error cuadrático medio en bloque | Repite `$$` | `(y_i - \hat{y}_i)^2` |
| Elemento de lista en inglés | Bucle 9 veces | `Customizable theme and layout` |
| Relleno en frase sobre sistemas de coordenadas GIS | Contradice el contexto posterior | `先检查两个图层是否在同一个坐标系内` |

El autor indica que en el modelo base más de 20 de los 30 casos presentaron continuación excesiva, repetición o bucles, mientras que el ajustado logró 0 bucles y 0 repeticiones del texto posterior.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB con GGUF Q4_K_M, 0,5 GB con GGUF Q8_0, 0,5-0,8 GB con las variantes ONNX, y alrededor de 1 GB con safetensors BF16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en GPUs integradas y en CPU.
- Cabe en GPUs de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, GPUs integradas con Vulkan).
- Opciones de despliegue: Ollama (con el Modelfile incluido), llama.cpp, Transformers.js con ONNX Runtime y WebGPU, transformers con Python, text-generation-inference.
- Latencia y throughput estimados: el autor indica respuestas de decenas de milisegundos en escritorio con GGUF Q4_K_M y aceleración Vulkan. No se proporcionan cifras de throughput en tokens por segundo.
- El entrenamiento se realizó en una GPU Google Colab L4 con bf16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qmarkdownx-FIM-0.5B | 0,5B | No disponible | FIM para Markdown | Apache-2.0 | Hugging Face, GGUF, ONNX |
| Qwen2.5-Coder-0.5B (base) | 0,5B | No disponible | Generación de código general | Apache-2.0 | Hugging Face |
| Qmarkdownx-FIM-1.5B | 1,5B | No disponible | FIM para Markdown (mayor precisión semántica) | No disponible | Hugging Face |

El modelo base Qwen2.5-Coder-0.5B es una alternativa generalista de generación de código, pero no está ajustado para el cierre sintáctico de Markdown y, según la evaluación del autor, presenta continuación excesiva y bucles en tareas FIM. La versión Qmarkdownx-FIM-1.5B del mismo autor ofrece mayor precisión semántica y de continuación de párrafos largos, a costa de un mayor tamaño.

## Limitaciones y advertencias

- El modelo tiene solo 0,5B de parámetros; su fortaleza es el cierre sintáctico de Markdown, LaTeX y vallas de código, no la respuesta a preguntas de conocimiento general.
- El contexto de entrenamiento es de 768 tokens; no se especifica la longitud máxima de contexto soportada en inferencia.
- Solo soporta chino e inglés; no hay soporte multilingüe más allá de estos dos idiomas.
- Riesgo de alucinación en contenido semántico: el modelo está optimizado para cerrar estructuras, no para generar contenido factual preciso.
- La evaluación presentada por el autor es cualitativa sobre 30 casos, sin benchmarks estandarizados ni comparación con modelos de terceros.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda las limitaciones del base Qwen2.5-Coder-0.5B.
- No dispone de tool calling, capacidades de agente, visión ni audio.
- El recuento de parámetros no está verificado por la plataforma; el tamaño del repositorio (3,2 GB) incluye múltiples formatos de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Versión de mayor precisión: https://huggingface.co/QIXIANG-259/Qmarkdownx-FIM-1.5B
- Editor Qmarkdownx: https://qmarkdownx.qxtime.dev/
- Editor web: https://qmarkdownx.qxtime.dev/editor
- Repositorio GitHub: https://github.com/QIXIANG-258/Qmarkdownx
- Notebook de entrenamiento y empaquetado: https://github.com/QIXIANG-258/Qmarkdownx/tree/main/training
