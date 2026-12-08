# pauliusrauba/Accidental-60M

## Resumen

Accidental-60M es un modelo de lenguaje de 58,2 millones de parametros almacenados desarrollado por el investigador independiente pauliusrauba, derivado por destilacion del modelo base Qwen3-0.6B. Surge de forma accidental durante trabajos de destilacion de menor escala y experimentos orientados a convertir transformers estandar en transformers con bucles (looped transformers) mas eficientes. Su propuesta central es ofrecer capacidades de chat y de llamada a herramientas (tool calling) en un checkpoint por debajo de los 100 millones de parametros almacenados, un regimen donde la mayoria de modelos publicos rinden muy por debajo.

El modelo mantiene la forma de Qwen3-0.6B pero reorganiza sus pesos en tres bancos compartidos (early, middle y late) inicializados a partir de las capas 5, 15 y 24 del profesor, y ejecuta 28 pasadas sobre un unico bloque con pesos combinados de forma aprendida en cada pasada. El resultado es un checkpoint de 58,2 millones de parametros almacenados que, en inferencia, sigue ejecutando las 28 pasadas y expande los pesos por pasada en memoria (aproximadamente 0,9 GB en BF16).

Su relevancia actual radica en que demuestra que la comparticion de pesos y la destilacion agresiva pueden preservar competencias de chat y de function calling en modelos extremadamente pequenos, con licencia Apache 2.0 y un consumo de recursos que permite desplegarlo en CPU o en GPUs de consumo. El autor lo posiciona como el mejor checkpoint de chat por debajo de 100M de parametros en su comparativa de 13 modelos publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos por bancos y 28 pasadas (looped transformer), pesos por pasada generados como combinacion lineal aprendida de tres bancos |
| Parametros totales | 58.233.868 almacenados (modelo base Qwen3-0.6B, 596M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor indica BF16 en GPU y FP32 en CPU) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo personalizado, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

La arquitectura conserva la forma de Qwen3-0.6B pero sustituye la pila de capas por un esquema de comparticion de pesos en tres bancos: early, middle y late, inicializados desde las capas 5, 15 y 24 del profesor. Los tres grupos ejecutan 10, 9 y 9 pasadas respectivamente, hasta un total de 28. En cada pasada, para cada uno de los siete tipos de matriz, el modelo calcula una combinacion lineal aprendida de los tres bancos; ademas, cada pasada dispone de sus propias normas, ganancias de cabezas de atencion y ganancias de neuronas MLP. La mezcla reside en los pesos, pero cada pasada ejecuta un unico bloque.

El entrenamiento se basa en destilacion desde Qwen3-0.6B. El vocabulario se reduce a 32K, lo que rebaja las multiplicaciones de pesos por token de aproximadamente 596M a 451M; la comparticion reduce principalmente el tamano del checkpoint, no el coste computacional por token. El autor declara que no entreno de forma consciente con ningun item de los benchmarks empleados y que los datos publicos de tool calling no se verificaron contra BFCL. El modelo conserva el modo de razonamiento de Qwen3 mediante etiquetas think antes de responder.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat de Qwen3.
- Razonamiento previo a la respuesta mediante etiquetas think, heredado de Qwen3.
- Llamada a herramientas en un solo turno (single-turn tool calling / function calling), con soporte de esquemas JSON de funciones.
- Generacion de codigo basica (rendimiento muy limitado segun los benchmarks del autor).
- Razonamiento matematico basico (MATH-500: 28,4%).
- Seguimiento de instrucciones (IFEval: 47,7%).
- Capacidades multilingues: solo ingles declarado.
- No soporta vision ni audio.
- No entrenado ni evaluado para usar el resultado de una herramienta en un turno posterior.

## Casos de uso

- Enrutamiento de llamadas a herramientas en asistentes ligeros: el modelo puede emitir la llamada a funcion correcta en un solo turno (67,8% en BFCL v3 single-turn), lo que permite usarlo como clasificador de intenciones y generador de argumentos en pipelines de agentes donde el resultado lo procesa otro componente.
- Prototipado en CPU y entornos sin GPU: con 58,2M de parametros almacenados y ejecucion en FP32 sobre CPU, es adecuado para demos, tests de integracion y desarrollo local de pipelines de function calling sin infraestructura dedicada.
- Filtrado y preprocesado de conversaciones: por su bajo coste por token (451M multiplicaciones de pesos), puede emplearse para clasificar, resumir o reformatear mensajes en lote antes de pasarlos a un modelo mayor.
- Educacion e investigacion sobre comparticion de pesos: sirve como banco de pruebas reproducible para estudiar looped transformers, destilacion y combinaciones lineales de bancos de pesos, al ser un checkpoint pequeno con codigo personalizado y licencia permisiva.
- Generacion de respuestas cortas en ingles para interfaces de bajo consumo: chatbots embebidos o asistentes en dispositivos con recursos limitados donde el contexto y la profundidad de razonamiento no son criticos.
- Evaluacion comparativa de modelos sub-100M: util como referencia en estudios de escalado y destilacion, dado que el autor publica resultados en cinco tareas de chat con subconjuntos reconstruidos.
- Extraccion de parametros estructurados: dado un esquema de funcion, el modelo puede generar los argumentos en JSON en escenarios de formularios o automatizacion de tareas simples.

## Benchmarks y rendimiento

Resultados publicados por el autor (un ejemplo por caso, porcentaje de acierto, 2.708 casos, subconjuntos reconstruidos; LiveCodeBench especifico de esta ejecucion):

| Modelo | Parametros almacenados | MMLU-Redux | MATH-500 | LiveCodeBench | BFCL v3 (single turn) | IFEval | Cinco tareas |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B (profesor) | 596M | 57,1 | 65,8 | 9,6 | 77,2 | 60,1 | 60,1 |
| Accidental-60M | 58,2M | 35,4 | 28,4 | 0,0 | 67,8 | 47,7 | 40,4 |
| Falcon-H1-Tiny-90M-Instruct | 91,1M | 28,5 | 12,6 | 0,0 | 17,2 | 61,7 | 28,4 |
| Falcon-H1-Tiny-Tool-Calling-90M | 91,1M | 25,1 | 6,2 | 0,0 | 41,6 | 25,1 | 23,1 |
| Falcon-H1-Tiny-R-90M | 91,1M | 17,3 | 34,0 | 0,0 | 19,8 | 3,9 | 17,1 |
| Flan-T5-Small | 77,0M | 29,6 | 0,8 | 0,0 | 20,0 | 10,9 | 17,0 |

Notas del autor: en la prueba de herramientas, un modelo que nunca llama a una herramienta obtiene 20,0 porque 100 de los 500 casos no requieren llamada. Los modelos Falcon decodifican con greedy por defecto y su modelo de razonamiento alcanzo el limite de tokens en el 67% de los casos, por lo que sus filas pueden estar infravaloradas. El checkpoint previo al ultimo cambio de datos obtenia 62,4 en herramientas. Dos semillas de muestreo del checkpoint difieren en 1,8 puntos en la puntuacion de cinco tareas (40,4 y 38,6). En texto plano (sin plantilla de chat): eleccion multiple por log-verosimilitud 35,0 (azar 32,8), BLiMP 54,6 (azar 50), LAMBADA 1,6; los modelos publicos de este tamano alcanzan 47,9, 80,0 y 36,4 respectivamente.

## Requisitos de hardware

- VRAM estimada: el autor indica aproximadamente 0,9 GB en BF16 al expandir los pesos por pasada en memoria; en FP32 en CPU el consumo es proporcionalmente mayor.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers con trust_remote_code=True (probado con transformers 4.51 y 5.23 en CPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; el autor reporta ejecucion en CPU con el grader del benchmark (152 aciertos sobre 200 casos BFCL simple y multiple en CPU, frente a 149 y 148 en dos ejecuciones en GPU con el codigo original).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cinco tareas | BFCL v3 single turn | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Accidental-60M | 58,2M | No disponible | 40,4 | 67,8 | Apache 2.0 | Hugging Face |
| Falcon-H1-Tiny-90M-Instruct | 91,1M | No disponible | 28,4 | 17,2 | No disponible en la informacion | Hugging Face |
| Falcon-H1-Tiny-Tool-Calling-90M | 91,1M | No disponible | 23,1 | 41,6 | No disponible en la informacion | Hugging Face |
| Flan-T5-Small | 77,0M | No disponible | 17,0 | 20,0 | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Riesgo elevado de alucinacion y bajo rendimiento en conocimiento factual: MMLU-Redux 35,4 frente a 57,1 del profesor, y LAMBADA 1,6 frente a 36,4 de modelos publicos del mismo tamano.
- Generacion de codigo practicamente nula en la evaluacion del autor (LiveCodeBench 0,0).
- Solo ingles declarado; no hay soporte multilingue documentado.
- Longitud de contexto no especificada en la informacion disponible.
- Tool calling limitado a un solo turno: no fue entrenado ni evaluado para usar el resultado de una herramienta en un turno posterior.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3-0.6B, hereda los sesgos del profesor.
- El autor advierte que el modelo se entreno con los disenos de prompt de los benchmarks evaluados, que la ultima eleccion de datos se hizo tras revisar totales por categoria y que el diseno se eligio sobre la base de puntuaciones de benchmark; estas practicas pueden inflar los resultados.
- Variabilidad entre semillas de muestreo de 1,8 puntos en la puntuacion de cinco tareas.
- Requiere trust_remote_code=True por el codigo personalizado, lo que implica ejecutar codigo del repositorio.
- La puntuacion de cinco tareas es un proxy de benchmark, no una medida de preferencia humana en chat.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/pauliusrauba/Accidental-60M
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
