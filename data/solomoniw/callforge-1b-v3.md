# solomoniw/CallForge-1B-v3

## Resumen
CallForge-1B-v3 es un modelo de 1.000 millones de parámetros especializado en tool calling y function calling, desarrollado por el usuario solomoniw como fine-tune encadenado de MiniCPM5-1B de OpenBMB (a partir de la versión anterior, CallForge-1B-v2). Su función principal es emitir llamadas a herramientas con argumentos precisos y seguir instrucciones estructuradas en conversaciones multi-turno, incluyendo el copiado literal de cadenas en los parámetros.

Lo más destacado de esta versión es la ampliación de la ventana de contexto desde 131K hasta 1.048.576 tokens, con pruebas de recuperación de hechos a longitud completa (20/20 hasta 524K y 14/20 a 1M). Además, el modelo se ha ajustado para identificarse como CallForge y para copiar literalmente valores en los argumentos de las llamadas.

El modelo se publica con licencia Apache 2.0 y está disponible en formatos safetensors y GGUF, lo que permite su despliegue en transformers, llama.cpp y servidores compatibles con text-generation-inference. Es relevante ahora porque cubre el nicho de agentes y llamadas a funciones en un modelo de tamaño reducido que puede ejecutarse en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifican detalles adicionales) |
| Parámetros totales | 1B (según la denominación del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
CallForge-1B-v3 parte de un transformer de aproximadamente 1.000 millones de parámetros derivado de MiniCPM5-1B. El entrenamiento se realizó mediante fine-tune LoRA sobre CallForge-1B-v2 (que a su vez es un fine-tune de MiniCPM5-1B), utilizando como dataset el conjunto Team-ACE/ToolACE, orientado a tool calling y function calling.

Entre las novedades técnicas del entrenamiento destaca el ajuste para que el modelo emita su nombre en distintos contextos (con y sin mensaje de sistema, y con el modo thinking activado, que llama-se/llama-server activa por defecto), así como el entrenamiento específico para copiar cadenas literalmente en los argumentos. El modo thinking se menciona como soportado mediante etiquetas think. No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset, ni si se aplicaron técnicas como RLHF o DPO.

## Capacidades
- Tool calling y function calling: el modelo selecciona herramientas, genera argumentos tipados y maneja esquemas de herramientas renombradas y anidados.
- Llamadas paralelas (parallel tool calling) y secuencias de dependencia entre llamadas (dependency first hop).
- Copiado literal de cadenas en argumentos, con mejoras notables respecto a v2 (de 0/11 a 8/11 en la categoría de literal copy de la suite privada).
- Razonamiento multietapa para agentes, incluyendo clarificación (petición de detalles faltantes) y respuesta directa dentro de la suite privada.
- Ventana de contexto de 1M tokens para tareas de recuperación de hechos en textos largos (20/20 hasta 524K y 14/20 a 1M).
- Capacidad multilingüe limitada: el idioma declarado es únicamente inglés.
- Modo thinking (etiquetas think) soportado, activado por defecto en llama-server.
- Identidad propia ajustada: el modelo responde "CallForge" como su nombre en la mayoría de los contextos de prompt.

## Casos de uso
- Agentes conversacionales con llamadas a herramientas: el modelo puede gestionar conversaciones multi-turno y emitir llamadas a funciones con argumentos correctos gracias a su entrenamiento en ToolACE y su ventana de contexto, útil en asistentes con integración de APIs.
- Automatización de tareas de búsqueda y extracción en textos largos: con 1M de tokens de contexto y 20/20 de recuperación de hechos hasta 524K, puede localizar datos concretos dentro de documentos extensos como contratos o libros completos.
- Enrutamiento de consultas a herramientas con esquemas anidados: la suite privada muestra 10/10 en nested schema, por lo que es adecuado para sistemas de despliegue con esquemas de función complejos.
- Generación de llamadas a funciones en idioma inglés con argumentos tipados: 11/12 en typed arguments en la suite privada, útil en middlewares de integración de herramientas externas.
- Sistemas de agente que gestionan peticiones paralelas: 10/12 en la categoría parallel, adecuado para flujos donde hay que invocar varias herramientas a la vez.
- Asistentes en local con poco hardware: al ser un modelo de 1B en GGUF, puede ejecutarse en llama.cpp con KV cache escalable (0,8 GB a 32K, 3,2 GB a 131K), resultando viable para portátiles o GPUs de consumo en tareas de tool calling acotadas.
- Tareas de identificación y control de comportamiento del modelo: útil en entornos donde se requiere que el asistente se identifique correctamente, con 20/20 en su propia plantilla de chat y 19/20 sin mensaje de sistema (según la evaluación con preguntas no vistas durante el entrenamiento).

## Benchmarks y rendimiento

Los datos publicados corresponden a la comparativa entre v2 y v3, con decodificación greedy y el mismo runner:

| Suite | v2 | v3 |
|---|---|---|
| Suite privada de tool calling | 95/121 (78,5%) | 104/121 (86,0%) |
| BFCL v3, casos Python | 690/1000 (69,0%) | 768/1000 (76,8%) |
| BFCL v3, Java y JavaScript | 86/150 (57,3%) | 83/150 (55,3%) |
| BFCL v3, 180 casos de la ficha v2 | 132/180 (73,3%) | 128/180 (71,1%) |
| Suite de estrés | 58/66 (87,9%) | 64/66 (97,0%) |
| Suite privada con thinking | 95/121 (78,5%) | 102/121 (84,3%) |
| BFCL v3 180 casos con thinking | 125/180 (69,4%) | 124/180 (68,9%) |

Resultados de recuperación de hechos en contexto largo (textos de dominio público):

| Tokens de prompt | Hechos encontrados | Tiempo de lectura (L4) |
|---|---|---|
| 8.128 | 20/20 | 1 s |
| 131.008 | 20/20 | 44 s |
| 262.080 | 20/20 | 238 s |
| 524.224 | 20/20 | 1.081 s |
| 1.048.512 | 14/20 | 4.491 s |

El autor advierte que las puntuaciones de estrés son optimistas porque v3 parte de los pesos de v2 y algunos ejemplos de la suite de estrés estaban en los datos de v2. No se han publicado resultados en MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para pesos: no disponible (el tamaño del repo es de 7,0 GB, que incluye varios formatos y no corresponde a un único conjunto de pesos).
- KV cache: 24,6 KB por token a 16 bits, lo que supone 0,8 GB a 32K, 3,2 GB a 131K y 25,8 GB a 1M. Es imprescindible ajustar el tamaño de contexto al uso real, ya que llama.cpp reserva toda la ventana al cargar.
- GPU recomendadas: no disponible. Las pruebas de contexto largo se ejecutaron en una NVIDIA L4, con modo de bajo consumo que mantiene el KV cache en memoria principal por encima de 131K.
- ¿Cabe en GPU de consumo? No disponible de forma explícita, aunque por tamaño (1B) y formatos GGUF cabe previsiblemente en tarjetas gráficas de gama media o consumo con cuantizaciones bajas; no hay datos confirmados.
- Opciones de despliegue: transformers, llama.cpp/llama-server, text-generation-inference y endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput: tiempos de lectura del prompt en NVIDIA L4 de 1 s a 8K, 44 s a 131K, 238 s a 262K, 1.081 s a 524K y 4.491 s a 1M. No se publican datos de generación por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CallForge-1B-v3 | 1B | 1M | Apache 2.0 | Hugging Face, safetensors y GGUF |
| CallForge-1B-v2 | 1B | 131K | no disponible | Hugging Face |
| MiniCPM5-1B (base) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparativa frente a otros modelos de tool calling de tamaño similar con datos publicados en la información proporcionada.

## Limitaciones y advertencias
- Ventana de contexto: aunque el modelo declara 1M, a 1.048.576 tokens recuperó 14/20 hechos, con errores silenciosos (códigos erróneos sin advertencia). El propio autor recomienda quedarse en 524K o menos para consultas importantes. A 1M también se dispara el consumo: 25,8 GB de KV cache y 4.491 s de lectura en L4.
- El modelo evalúa recuperación de hechos aislados, no razonamiento sobre textos largos, que según el autor un modelo de 1B hace mal.
- Sesgo de identidad: el modelo está entrenado para responder "CallForge" como su nombre, por lo que puede perder puntos en pruebas que esperan nombrar también el modelo base (MiniCPM).
- Posible sobreajuste a las suites: el autor reconoce que las debilidades detectadas en la suite privada guiaron el entrenamiento posterior, por lo que las puntuaciones de esa suite deben leerse con cautela.
- Idiomas: solo inglés; no hay soporte multilingüe contrastado.
- Riesgo de alucinación en tool calling: los errores de copia literal y de argumentos persisten en categorías como identity, renamed tool (6/8), direct answer (7/8) y literal copy (8/11).
- Licencia Apache 2.0: permisiva para uso comercial, siempre que se cumplan las condiciones de la licencia (atribución y avisos).
- Uso en producción: el KV cache de 24,6 KB/token a 16 bits obliga a dimensionar memoria cuidadosamente; con llama.cpp hay que fijar manualmente el tamaño de contexto por debajo del máximo si no se dispone de recursos sobrados.

## Enlaces
- Hugging Face: https://huggingface.co/solomoniw/CallForge-1B-v3
- Modelo anterior: https://huggingface.co/solomoniw/CallForge-1B-v2
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/Team-ACE/ToolACE
