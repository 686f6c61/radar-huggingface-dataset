# noahqxs/qwen35-9b-paperforge-v2-mlx4

## Resumen

PaperForge v2 es un ajuste fino supervisado (SFT) combinado con ORPO sobre Qwen3.5-9B, orientado a asistencia en escritura académica y análisis de datos. Lo publica el usuario noahqxs y está empaquetado específicamente para Apple Silicon mediante la librería MLX, con el backbone del modelo de lenguaje cuantizado a 4 bits (group-size 64) y el codificador visual mantenido en bf16. El resultado ocupa unos 5,56 GB en disco y requiere aproximadamente 5,9 GB de RAM unificada en pico.

El modelo es multimodal (image-text-to-text): acepta imágenes y gráficos junto con texto, lo que lo hace útil para interpretar figuras de artículos, tablas y diagramas. Además incorpora soporte nativo de tool calling mediante etiquetas XML de Qwen3.5, pensado para análisis de Python con estado, auditoría de LaTeX y generación de gráficas. Su enfoque multilingüe cubre japonés, inglés y chino en tareas de redacción académica, traducción y preguntas y respuestas.

La relevancia de esta ficha radica en que es un ejemplo de despliegue local de un VLM de 9 mil millones de parámetros en hardware de consumo Apple, con decodificación especulativa mediante un modelo draft de 0,8B emparejado. No obstante, se trata de un modelo con cero descargas y cero likes en el momento de la consulta, con información pública muy limitada sobre su entrenamiento y sin benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5-9B; backbone LLM cuantizado a 4 bits, codificador visual en bf16 |
| Parámetros totales | 9.409.813.744 (9,41 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits group-size 64 (LLM) + bf16 (visión); formato MLX |
| Idiomas soportados | japonés, inglés, chino (según la model card); no se detalla cobertura adicional |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), ~6,0 GB de repositorio, ~5,56 GB efectivos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 con pipeline image-text-to-text. Sobre esa base se aplica un ajuste fino en dos fases: SFT y ORPO (Odd Ratio Preference Optimization, una variante de optimización de preferencias que combina el objetivo supervisado con una señal de preferencia). La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni los hiperparámetros empleados.

La innovación técnica destacable es el empaquetado para MLX: el backbone del lenguaje se cuantiza a 4 bits con group-size 64 mientras el codificador visual se conserva en bf16, una decisión habitual para preservar la calidad de la percepción visual. Además, el autor publica un modelo draft de 0,8B (noahqxs/qwen35-0.8b-paperforge-v2-draft-mlx4) que habilita decodificación especulativa de texto de alta velocidad mediante mlx-lm, mientras que la parte visual se sirve con mlx-vlm.

## Capacidades

- Generación de texto y razonamiento en el dominio académico y de análisis de datos.
- Comprensión de imágenes y gráficos: interpretación de figuras, tablas y diagramas mediante mlx-vlm.
- Escritura académica multilingüe en japonés, inglés y chino, incluyendo traducción y preguntas y respuestas.
- Tool calling nativo con etiquetas XML de Qwen3.5, orientado a análisis de Python con estado, auditoría de LaTeX y generación de gráficas.
- Decodificación especulativa de texto de alta velocidad gracias al modelo draft de 0,8B emparejado.
- Conversación multi-turno (tag conversational).
- No se documentan capacidades de audio ni un modo de razonamiento extendido explícito más allá de lo que herede de Qwen3.5.

## Casos de uso

- Revisión de artículos científicos: el modelo puede leer figuras y tablas incrustadas en un PDF convertido a imagen y contrastarlas con el texto, señalando inconsistencias entre la descripción y los datos representados.
- Auditoría de LaTeX: con tool calling puede ejecutar comprobaciones sobre el código fuente de un documento, detectar referencias cruzadas rotas o entornos mal cerrados y proponer correcciones.
- Análisis de datos reproducible: el soporte de tool calling con estado permite encadenar pasos de carga de datos, cálculo y generación de gráficas en Python dentro de una misma sesión.
- Traducción académica japonés-inglés-chino: adecuado para investigadores que necesitan trasladar resúmenes o secciones entre estos tres idiomas manteniendo terminología técnica.
- Asistencia en escritura de manuscritos: generación y reescritura de secciones con estilo académico, aprovechando el ajuste SFT/ORPO sobre la base Qwen3.5.
- Despliegue local en portátiles Apple: al ocupar ~5,9 GB de RAM en pico, puede ejecutarse en un Mac con 16 GB de memoria unificada sin conexión a servicios externos, útil para datos sensibles o entornos sin red.
- Interpretación de gráficos en informes: extracción de tendencias y valores aproximados de figuras generadas por herramientas de plotting para incorporarlas a un resumen textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~5,9 GB en pico de memoria unificada; ~5,56 GB de pesos efectivos.
- Hardware objetivo: Apple Silicon M1–M4 con 16 GB o más de memoria unificada (recomendación del autor).
- GPU dedicadas (A100, H100, RTX 4090): no aplicable directamente, ya que los pesos están en formato MLX para Apple Silicon; no se documenta conversión a otros backends.
- Cabe en GPU de consumo Apple; no se indica compatibilidad con GPU NVIDIA de consumo en el repo.
- Opciones de despliegue: mlx-vlm para la parte visual, mlx-lm para texto con decodificación especulativa, y la aplicación PaperForge Desktop (PaperForge.app) que permite descargar el modelo desde su interfaz.
- Latencia y throughput: no disponibles; la model card solo menciona "decodificación especulativa de texto de alta velocidad" sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/plataforma | Notas |
|---|---|---|---|---|---|
| PaperForge v2 (este) | 9,41 mil millones | no disponible | Apache 2.0 | MLX (Apple Silicon) | SFT + ORPO, VLM, tool calling, 3 idiomas |
| Qwen/Qwen3.5-9B (base) | ~9 mil millones | no disponible | según Qwen3.5 | safetensors originales | Modelo base sin ajuste académico; referencia de partida |
| Qwen2.5-VL-7B | ~7 mil millones | no disponible | Apache 2.0 | safetensors, GGUF | VLM generalista de referencia; no ajustado a escritura académica |
| Llama 3.1 8B Instruct | 8 mil millones | 128k (según ficha oficial) | Llama 3.1 Community | safetensors, GGUF | Solo texto; sin visión ni tool calling XML nativo |

La comparación con Qwen2.5-VL-7B y Llama 3.1 8B es orientativa por tamaño y categoría; no se dispone de benchmarks del modelo evaluado que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Modelo con cero descargas y cero likes en el momento de la consulta; madurez y soporte comunitario muy limitados.
- La model card no detalla el dataset de entrenamiento, el número de tokens ni los hiperparámetros, lo que dificulta evaluar sesgos y riesgos de sobreajuste.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en la interpretación de gráficos y en la atribución de cifras.
- Cobertura idiomática declarada limitada a japonés, inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada: no se puede garantizar el manejo de documentos largos.
- Empaquetado exclusivo para MLX y Apple Silicon: no hay pesos GGUF ni safetensors estándar para vLLM, TGI o llama.cpp en el repositorio.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5 conviene verificar las condiciones de la licencia del modelo base.
- El uso de decodificación especulativa requiere descargar y emparejar correctamente el modelo draft de 0,8B; una configuración incorrecta puede degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noahqxs/qwen35-9b-paperforge-v2-mlx4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo draft emparejado: https://huggingface.co/noahqxs/qwen35-0.8b-paperforge-v2-draft-mlx4
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- mlx-lm: https://github.com/ml-explore/mlx-lm
