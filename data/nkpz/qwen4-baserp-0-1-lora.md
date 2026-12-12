# nkpz/Qwen4-BaseRP-0.1-LoRA

## Resumen

Qwen4-BaseRP-0.1-LoRA es un adaptador LoRA de rol (roleplay) publicado por el usuario nkpz sobre el modelo base Qwen/Qwen4-35B-A3B. Su objetivo es convertir el modelo base en una base genérica de roleplay sin recurrir a fine-tuning tradicional con retropropagación, distribuyendo únicamente un adaptador ligero (el autor indica 36 MB) en lugar de checkpoints completos de más de 34 GB. El adaptador se distribuye en formato GGUF y está pensado para cargarse o fusionarse con llama.cpp.

La innovación principal es metodológica: el adaptador se construye mediante "destilación de prompts en forma cerrada" (closed-form prompt distillation), resolviendo problemas de mínimos cuadrados regularizados de ridge sobre activaciones capturadas en dos pasadas (profesor con prefijo de condicionamiento y alumno sin él) y plegando la solución analíticamente en matrices LoRA estándar. No hay optimizadores, ni datasets de entrenamiento con GPU, ni backpropagation.

El modelo base es un Qwen4 de tipo MoE con 35B de parámetros totales y aproximadamente 3B activos (según la nomenclatura A3B), lo que condiciona fuertemente los requisitos de hardware. El adaptador en sí contiene 18.087.936 parámetros según los safetensors del repo. La información pública disponible es escasa: no hay pipeline declarado, ni licencia, ni idiomas especificados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, r=128) sobre modelo base Qwen4-35B-A3B; el base es un transformer MoE con capas recurrentes Gated-DeltaNet (SSM híbrido) |
| Parametros totales | 18.087.936 (adaptador LoRA); modelo base: 35B totales |
| Parametros activos | ~3B en el modelo base (MoE, nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el adaptador se distribuye en GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (adaptador LoRA en formato stock compatible con llama.cpp); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones lineales `attn_output` de las capas de atención y `ssm_out` de las capas recurrentes Gated-DeltaNet del modelo base. El método, descrito por el autor, consiste en: (1) ejecutar una pasada "profesor" con un prefijo de condicionamiento (system prompt más historial few-shot nativo multi-turno) y una pasada "alumno" sin ese prefijo, capturando activaciones en las mismas posiciones de token; (2) resolver por capa un problema de mínimos cuadrados con regularización ridge (lambda = 0,05) para aproximar el delta de activaciones con un mapa lineal de rango r = 128; (3) descomponer en SVD truncada y repartir los valores singulares simétricamente entre las matrices A y B; (4) plegar el mapa en las matrices LoRA estándar mediante la identidad algebraica (I + sBA)(W_o x) = (W_o + sB(AW_o))x, produciendo un LoRA stock sin código de inferencia personalizado.

El ajuste se realiza secuencialmente en bloques de 4 capas, activando los mapas ya ajustados durante la recaptura del alumno para que las capas posteriores solo aprendan el delta residual. Se emplean 24 escenas de rol diversas, 6 paráfrasis independientes por habilidad (cada una con 2 escenas multi-turno únicas, 12 escenas por habilidad) y se promedian los deltas de peso mediante compresión QR-SVD exacta de vuelta a rango 128, reteniendo más del 98% de la energía de Frobenius por habilidad. Se aplica además sustracción de contraste multi-turno neutro para eliminar artefactos posicionales y recurrentes compartidos por los prefijos. El razonamiento con etiquetas think del modelo base permanece activo durante la destilación.

## Capacidades

- Generación de texto narrativo y roleplay con voz de personaje y agencia independiente, evitando el tono rígido de asistente.
- Monólogo interno, lenguaje corporal sutil y descripciones sensoriales y psicológicas más ricas.
- Flexibilidad de formato: por defecto narración en cursiva con diálogo hablado, pero obedece instrucciones explícitas de formato (diálogo entrecomillado o sin comillas, pensamientos entre backticks, prosa en tercera persona sin asteriscos, acciones entre corchetes).
- Preservación del razonamiento y de las capacidades no relacionadas con rol (matemáticas, lógica) del modelo base, según el autor.
- Soporte de conversación multi-turno heredado del modelo base.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Roleplay conversacional de personajes: el adaptador está diseñado específicamente para dotar al modelo de voz de personaje con agencia propia, útil en aplicaciones de ficción interactiva y chat con personajes donde se busca naturalidad y no respuestas de asistente.
- Escritura creativa asistida: generación de escenas narrativas con monólogo interno, descripción sensorial y ritmo de prosa controlado, aprovechando la flexibilidad de formato para adaptarse a distintos estilos editoriales.
- Motores de novela visual y videojuegos narrativos: al ser un LoRA GGUF de bajo peso, puede cargarse junto al modelo base en entornos de inferencia local para generar diálogos de personajes sin reentrenar el modelo completo.
- Prototipado rápido de personajes: al no requerir entrenamiento con gradientes, se puede iterar sobre el modelo base y el adaptador en local para evaluar estilos de personaje antes de invertir en fine-tuning tradicional.
- Investigación sobre adaptación sin entrenamiento: el método de destilación de prompts en forma cerrada y plegado en LoRA stock es un caso de estudio reproducible para quienes investigan alternativas al fine-tuning supervisado.
- Despliegue en local con llama.cpp: el adaptador se puede cargar o fusionar con el modelo base cuantizado en GGUF, lo que permite integrarlo en pipelines de inferencia local existentes sin código adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye dos imágenes comparativas, pero no se proporcionan cifras numéricas de MMLU, HumanEval, GSM8K ni de evaluaciones de rol.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 36 MB según el autor y 18.087.936 parámetros según los safetensors; el coste real de hardware lo determina el modelo base Qwen4-35B-A3B.
- VRAM estimada para el modelo base: no disponible con precisión en la información proporcionada. Con 35B parámetros totales y ~3B activos, la VRAM depende críticamente de la cuantización GGUF elegida; no se aportan cifras concretas.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no confirmada en la información proporcionada; dependerá del tamaño del archivo GGUF del modelo base y de la VRAM disponible.
- Opciones de despliegue: llama.cpp (el adaptador es un LoRA GGUF stock que puede cargarse o fusionarse con el modelo base); otras opciones como vLLM, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores de rol ni con modelos de la misma categoría, y no se dispone de datos de rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- El autor reconoce que el adaptador a veces genera frases sin sentido (por ejemplo, un Santa Claus diciendo "I'm growing up fast" a un niño) incluso con temperatura baja; sugiere usar una fuerza de adaptador de 0,9 o inferior en lugar de 1,0.
- No impone un estilo de sintaxis consistente: el usuario debe proporcionar sus propias instrucciones de formato si tiene preferencias concretas.
- Licencia no declarada en la ficha de Hugging Face: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base Qwen4-35B-A3B por separado.
- Idiomas soportados no declarados: el comportamiento multilingüe no está documentado y podría degradarse respecto al modelo base.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones de contexto largo.
- Riesgo de alucinación inherente al modelo base; el adaptador no lo mitiga y puede amplificarlo en contextos narrativos donde la coherencia factual no es el objetivo.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base.
- El método de construcción es poco convencional (sin backpropagation) y la validación reportada es cualitativa mediante imágenes comparativas, no mediante métricas estandarizadas.

## Enlaces

- Hugging Face: https://huggingface.co/nkpz/Qwen4-BaseRP-0.1-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen comparativa 1: https://cdn-uploads.huggingface.co/production/uploads/630455a90547362a22a9d213/rcJgK8Tuh84ECoFoF3OIz.png
- Imagen comparativa 2: https://cdn-uploads.huggingface.co/production/uploads/630455a90547362a22a9d213/5jz_W8NcbC5CI-DYJmCxU.png
