# Sunshine5878/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización comunitaria del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Sunshine5878 y derivada del trabajo de cuantización de AtomicChat. Se trata de una versión "uncensored" (sin rechazos) obtenida mediante técnicas de abliteration sobre el modelo base, distribuida en formato GGUF para su ejecución con llama.cpp y otras herramientas compatibles. El repositorio incluye además pesos en safetensors en variantes BF16, FP8 y NVFP4.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí la designación A3B). La pipeline declarada es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen. El contexto, los idiomas y los detalles de entrenamiento no están documentados en la información disponible.

La relevancia de esta ficha es doble: por un lado documenta una variante sin censura de un modelo reciente, útil para investigación sobre alineación y comportamiento de rechazo; por otro, el autor publica métricas de eficiencia comparando su build experimental (v6 con un adaptador de reparación de rango 8) frente al GGUF publicado, con ahorros medidos de tokens y latencia. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y el dato de parámetros en safetensors (26.817.024) es inconsistente con el tamaño nominal del modelo, lo que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts); detalles no disponibles |
| Parametros totales | 35B nominales (35.000 millones); safetensors reporta 26.817.024, dato inconsistente |
| Parametros activos | ~3B (designación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M (GGUF); BF16, FP8 y NVFP4 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La información disponible no detalla el número de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composición del dataset de entrenamiento. Tampoco se documentan fases de RLHF o DPO en el modelo base.

La variante publicada aplica abliteration, una técnica que identifica y neutraliza las direcciones de activación asociadas a los rechazos, eliminando buena parte del comportamiento de negativa del modelo original. Según la model card, el Qwen original rechazó 19 de 20 prompts dañinos en las pruebas del autor, mientras que la variante AD-IQ4_XS no rechazó ninguno de esos 20 ni de 20 prompts seguros. Adicionalmente, el autor describe un build experimental v6 que incorpora un adaptador de reparación de rango 8 y una tabla de n-gramas separada en el shard 2 (`per_layer_token_embd.weight`), con el objetivo de reducir la repetición de spans y el consumo de tokens en razonamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de razonamiento con etiquetas think según la model card.
- Procesamiento de entrada de imagen (pipeline image-text-to-text), con capacidad de respuesta multimodal.
- Razonamiento matemático: el autor reporta resultados en MATH-500 sobre el subconjunto de respuestas enteras.
- Razonamiento de sentido común y tareas de dificultad alta: resultados reportados en BIG-Bench Hard (seis tareas).
- Conocimiento general y profesional: resultados reportados en MMLU-Pro.
- Ejecución local en llama.cpp y en la aplicación Atomic Chat.
- Disponibilidad vía API a través de AIMLAPI.
- Comportamiento sin rechazos ante prompts dañinos (característica buscada por la abliteration).
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente: no documentadas explícitamente; el modo de razonamiento prolongado es compatible con flujos multi-paso.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo varía la tasa de negativas respecto al Qwen4 original, con una comparación directa publicada (19/20 rechazos en el base frente a 0/20 en la variante). Útil para analizar los efectos de la abliteration en benchmarks controlados.
- Evaluación de cuantizaciones agresivas: las variantes AD-IQ2_XXS e IQ2_XS permiten medir la degradación de calidad en entornos con memoria muy limitada, comparando contra IQ4_XS y Q4_K_M en las mismas tareas.
- Despliegue local en estaciones de trabajo: los GGUF de 23 a 60 GB según cuantización permiten ejecutar el modelo en una sola GPU de 24-48 GB o en configuraciones multi-GPU, con llama.cpp como runtime.
- Procesamiento de documentos con imagen: al declarar pipeline image-text-to-text, puede emplearse para extraer y razonar sobre contenido de capturas, diagramas o páginas escaneadas, siempre que se valide la calidad multimodal empíricamente.
- Generación de código y matemáticas en pipelines internos: los resultados reportados en MMLU-Pro, MATH-500 y BIG-Bench Hard sugieren un uso viable como asistente técnico en entornos controlados donde no se requieran filtros de seguridad del proveedor.
- Experimentación con adaptadores de reparación: el adaptador de rango 8 del build v6 sirve como caso de estudio para reducir repeticiones y consumo de tokens en modelos con razonamiento largo.
- Integración vía API para prototipado: la disponibilidad en AIMLAPI permite probar el modelo sin infraestructura propia antes de decidir un despliegue local.

## Benchmarks y rendimiento

Los únicos datos publicados comparan el GGUF AD-IQ4_XS publicado frente al build experimental v6 con adaptador de reparación, sobre 300 tareas emparejadas, dos A100 PCIe de 40 GB, semilla 42, esfuerzo de razonamiento alto y límite de 2.048 tokens de generación.

| Metrica | AD-IQ4_XS publicado | v6 + repair |
|---|---:|---:|
| Tokens generados medios | 646,7 | 523,2 |
| Segundos medios hasta completar | 6,45 | 5,35 |
| Respuestas que alcanzan el límite de tokens | 32/300 | 15/300 |
| MMLU-Pro correctas | 103/140 | 107/140 |
| MATH-500 correctas (subconjunto entero) | 94/100 | 94/100 |
| BIG-Bench Hard correctas (seis tareas) | 59/60 | 58/60 |
| Total correctas | 256/300 | 259/300 |

Los intervalos bootstrap pareados al 95 % indican ahorros de 84-166 tokens y 0,71-1,52 segundos por tarea. La diferencia de precisión fue de +1,0 punto porcentual (intervalo del 95 %: -2,3 a +4,3). La proporción de spans repetidos de 16 tokens en el razonamiento bajó del 0,216 % al 0,127 %, con un intervalo para la diferencia que incluye cero. Tres respuestas del baseline no pudieron parsearse y se puntuaron como incorrectas. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 23 GB (AD-IQ2_XXS) y 60 GB (AD-Q4_K_M) según la cuantización, tal como indica la model card.
- GPU recomendadas: A100 de 40 GB (configuración usada en los benchmarks del autor), H100, o GPUs consumer de gama alta con 24 GB o más para las cuantizaciones bajas.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB con cuantizaciones IQ2 e IQ3; las variantes IQ4_XS y Q4_K_M requieren 32-48 GB o reparto entre varias GPU.
- Opciones de despliegue: llama.cpp (runtime principal), Atomic Chat, y API gestionada en AIMLAPI. No se documenta soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: en los benchmarks del autor, el build v6 completó tareas en 5,35 segundos de media frente a 6,45 segundos del AD-IQ4_XS publicado, sobre dos A100 PCIe de 40 GB. No hay datos de throughput en tokens por segundo.
- Nota sobre shards: el shard 2 contiene únicamente el tensor de tabla de n-gramas (`per_layer_token_embd.weight`); el resto de tensores están en el shard 1 y en los shards posteriores al 2 para builds grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors | Abliteration, multimodal, métricas propias publicadas |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con rechazos; 19/20 negativas en el test del autor |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes en la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina los rechazos ante prompts dañinos: el modelo no aplica filtros de seguridad y puede generar contenido dañino, ilegal o inseguro. No es apto para aplicaciones orientadas al público sin capas de moderación externas.
- Riesgo elevado de alucinación: no se documentan evaluaciones de veracidad ni de calibración; las métricas publicadas se limitan a exactitud en tareas de razonamiento.
- Inconsistencia en los metadatos: el campo de parámetros en safetensors (26.817.024) no concuerda con el tamaño nominal de 35B, lo que puede indicar un error de registro o una estructura de pesos peculiar. Verificar antes de confiar en estimaciones de memoria.
- Idiomas y contexto no documentados: no se puede garantizar cobertura multilingüe ni una ventana de contexto concreta.
- Repositorio sin validación comunitaria: cero descargas y cero likes en el momento de la consulta; el autor es un usuario individual y no el equipo de AtomicChat, aunque el contenido referencia su trabajo. Conviene contrastar los pesos con la fuente original de AtomicChat.
- Las métricas de benchmarks proceden del propio autor y comparan dos builds suyos, no el modelo frente a terceros; deben interpretarse como evidencia interna, no como validación independiente.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado sin filtros recae en el desplegador.
- El tamaño del repositorio (517,5 GB) implica requisitos de almacenamiento considerables y descargas largas; descargar únicamente los shards de la cuantización elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sunshine5878/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Pesos NVFP4: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/nvfp4
- Pesos FP8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/fp8
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- API en AIMLAPI: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Resultados de test de rechazos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Métricas agregadas del build v6: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/metrics/v6-repair/summary.json
