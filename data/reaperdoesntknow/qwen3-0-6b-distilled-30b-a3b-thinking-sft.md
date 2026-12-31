# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT

## Resumen
Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT es un modelo causal de 0,6 B de parámetros desarrollado por el usuario reaperdoesntknow (con atribución a Convergent Intelligence LLC, Research Division) sobre la base Qwen/Qwen3-0.6B. Su particularidad es el orden del entrenamiento: primero destila la estructura de razonamiento de un profesor MoE de 30 B totales (Qwen3-30B-A3B-Thinking-2507) y después aplica un ajuste supervisado (SFT) sobre instrucciones legales, con una ratio de compresión de 50x.

El modelo resuelve el problema del razonamiento estructurado en un presupuesto de parámetros muy reducido (0,6 B), orientado a invocación en *edge* y dispositivos móviles: el autor indica que en cuantización queda por debajo de los 500 MB. La ventana de contexto considerada en el entrenamiento es de 1024 tokens, y el interés actual está en si la destilación desde un profesor "Thinking" con trazas de deliberación largas transfiere más estructura de derivación que un profesor Instruct en un estudiante tan pequeño. La arquitectura es la de Qwen3 (causal LM con RoPE y GQA), licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal LM con RoPE y GQA (transformer denso) |
| Parametros totales | 751.632.384 (metadatos del Hub); ~0,6 B según el autor |
| Parametros activos | no aplica (modelo denso; el profesor Qwen3-30B-A3B-Thinking-2507 tiene ~3 B activos de 30 B totales) |
| Longitud de contexto | 1024 tokens (longitud de entrenamiento declarada) |
| Tipos de cuantizacion | no disponible (el autor afirma <500 MB cuantizado, sin detallar método ni bits) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3 causal LM, con atención por grupos (GQA) y embeddings rotacionales (RoPE). Se entrenó en dos fases secuenciales. La primera, destilación de conocimiento desde Qwen3-30B-A3B-Thinking-2507, emplea una función de pérdida mixta: 55% entropía cruzada ponderada por prueba (peso 2,5x en tokens de derivación, decae a 1,5x) y 45% divergencia KL de destilación con temperatura T=2,0 escalada por T². Los datos son 6.122 muestras STEM de cadena de pensamiento procedentes de 12 datasets de 0xZee (Physics 2254, Linear Algebra 667, Differential Equations 636, Electromagnetism 580, Mathematics 576, Engineering 574, Classical Mechanics 343, Theoretical Mechanics 307, Advanced Calculus 268, Modern Physics 177, Physiology 114, Molecular Biology 71), barajadas con semilla 42 y divididas 95/5 entre entrenamiento y evaluación. Hiperparámetros de la fase 1: 1 época, 5.815 muestras de entrenamiento, batch efectivo de 8, LR de 1,5e-5 a 1e-6 con decaimiento coseno y precisión bf16.

La segunda fase aplica SFT sobre Alignment-Lab-AI/Lawyer-Instruct con TRL SFTTrainer: 1 época, batch efectivo de 8, LR de 5e-6 (más bajo para preservar el *backbone*), *gradient checkpointing* activado y bf16. El formato de la fase 1 separa claramente pregunta, derivación y respuesta final; el de la fase 2 usa etiquetas de instrucción y respuesta. Como innovación metodológica, el autor destaca el uso de un profesor Thinking —con distribuciones *softmax* de mayor entropía— para exponer al estudiante a múltiples derivaciones en la ventana de destilación.

## Capacidades
- Generación de texto y razonamiento en cadena de pensamiento con derivaciones paso a paso (formato de problema, prueba y respuesta final).
- Razonamiento matemático y STEM: cálculo, álgebra lineal, ecuaciones diferenciales, física moderna y clásica, electromagnetismo, ingeniería, fisiología y biología molecular.
- Seguimiento de instrucciones en el dominio legal (ejemplo declarado: diferenciación entre delito grave y delito menor en terminología estadounidense).
- Conversación multi-turno básica en inglés, limitada por la ventana de 1024 tokens.
- Capacidades de *tool calling* / *function calling*: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible como capacidad formalmente documentada.
- Modo de razonamiento interno con etiquetas *think*: el modelo se destiló desde el profesor Thinking, pero el autor no documenta explícitamente soporte de etiquetas think en la salida.
- Capacidades de visión y audio: no disponibles.

## Casos de uso
- Tutoring de matemáticas y física en dispositivo: el modelo muestra derivaciones estructuradas (Problema → Prueba → Respuesta final) y cabe en un móvil con cuantización inferior a 500 MB, lo que permite ejecución sin conexión en aplicaciones educativas.
- Asistencia en cálculo y álgebra lineal embebida en cuadernos interactivos: las 667 y 636 muestras de álgebra lineal y ecuaciones diferenciales del entrenamiento lo orientan a mostrar pasos intermedios, útil para explicar soluciones en *notebooks* sin enviar datos a la nube.
- Análisis de texto legal de primera línea: el SFT sobre Lawyer-Instruct permite respuestas en formato instrucción/respuesta para explicaciones de conceptos jurídicos básicos; adecuado como primera capa antes de revisión humana, especialmente en entornos con privacidad de datos.
- Clasificación y resumen en texto técnico en entornos *edge*: al ser Apache 2.0 y de pequeño tamaño, encaja en dispositivos IoT o aplicaciones de escritorio con poca VRAM.
- Generación de razonamiento en inglés para datasets sintéticos: puede producir cadenas de pensamiento de dominio STEM para aumentación de datos en inglés, siempre que se validen manualmente por el riesgo de alucinación.
- Despliegue en entornos sin GPU: el tamaño de 0,75 B de pesos permite inferencia en CPU con llama.cpp u Ollama para tareas por lotes de baja criticidad.
- Prototipado de asistentes conversacionales en inglés con contexto corto: útil para primeras pruebas de *prompt engineering* sobre destilación de razonamiento antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~1,5 GB en bf16 (peso del repositorio 1,5 GB, 751.632.384 parámetros) y por debajo de 500 MB cuantizado según el autor, sin especificar bits.
- GPU recomendadas: cualquier GPU consumer con ≥2 GB de VRAM en bf16; para cuantizado, GPU integradas o incluso móviles.
- Cabe en GPU consumer: RTX 4090, RTX 3090, RTX 2080 Ti, GTX 1660 de 6 GB y prácticamente cualquier GPU con 2 GB o más; en cuantización cabe en segmentos integrados y dispositivos con <1 GB disponibles.
- Opciones de despliegue: transformers (uso documentado con AutoModelForCausalLM y device_map="auto"), text-generation-inference (tag del Hub), endpoints compatibles; llama.cpp y Ollama no están confirmados para esta versión pero son compatibles en principio al ser arquitectura Qwen3.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B (base) | ~0,6 B | 1024 tokens (entrenamiento) | Apache 2.0 | safetensors | Punto de partida sin destilación Thinking ni SFT legal |
| Qwen3-1.7B | ~1,7 B | no disponible en la ficha | Apache 2.0 | safetensors | Mayor presupuesto de parámetros y contexto superior, pero más coste de despliegue |
| Qwen3-4B | ~4 B | no disponible en la ficha | Apache 2.0 | safetensors | Calidad general superior, no apto para móvil |
| Qwen3-30B-A3B-Thinking-2507 (profesor) | 30 B totales / ~3 B activos | no disponible en la ficha | Apache 2.0 | safetensors | MoE con trazas de razonamiento largas; requirió destilación para llegar a 0,6 B |

Los datos de parámetros y licencias de los modelos comparados no estaban en la información proporcionada; la comparativa se apoya en la nomenclatura del ecosistema Qwen.

## Limitaciones y advertencias
- Ventana de contexto muy limitada: 1024 tokens declarados en entrenamiento. Las derivaciones largas pueden truncarse y no se garantiza generalización a contextos mayores pese a lo que publicité Qwen3-0.6B.
- Riesgo de alucinación elevado en un modelo de 0,6 B con 6.122 muestras de entrenamiento: las derivaciones pueden contener errores sutilmente formateados y parecer correctas.
- Sesgos desconocidos: el dataset legal Lawyer-Instruct está orientado a terminología jurídica estadounidense (ejemplo de felony/misdemeanor); el modelo es monolingüe en inglés y no promete soporte en español.
- El autor no reporta evaluaciones de seguridad, ni filtros, ni benchmark de alucinación; el despliegue en producción requiere evaluación propia.
- Licencia Apache 2.0 sin restricciones de uso comercial declaradas, pero sin garantías del proveedor; el modelo aplica cláusulas estándar de "as is".
- Advertencia sobre cuantización: el autor menciona <500 MB pero no publica archivos GGUF ni tablas de cuantización; el despliegue en dispositivo móvil requerirá generarlos y validar degradación.
- Posible deriva de capacidades: la fase 2 sobre datos legales puede degradar el rendimiento STEM de la fase 1 si se usan prompts fuera del formato instrucción/respuesta.
- Repositorio con 2.289 descargas y 2 likes en la fecha de consulta; sin evaluación externa independiente publicada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Datos STEM (autor 0xZee): https://huggingface.co/0xZee
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Organización Convergent Intelligence LLC: https://convergentintel.com
