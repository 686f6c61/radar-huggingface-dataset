# pauliusrauba/accidental-pruned-best-60m-qwen

## Resumen

Accidental-60M es un modelo de lenguaje de tipo chat desarrollado por el usuario de Hugging Face pauliusrauba, obtenido como resultado colateral de experimentos de destilacion y de tecnicas de transformers con pesos compartidos en bucle (looped transformers). Parte del modelo base Qwen/Qwen3-0.6B y reduce el numero de parametros almacenados de unos 596M a 58,2M manteniendo 28 pasadas de computo por token, gracias a tres bancos de pesos compartidos y combinaciones lineales aprendidas por pasada.

El modelo esta disenado para tareas de conversacion y llamada a funciones (tool calling) en entornos con restricciones severas de memoria o almacenamiento. Segun la model card, obtiene 40,4% en una bateria propia de cinco tareas con formato chat y 67,8% en llamada a herramientas de un solo turno, los mejores resultados entre 13 modelos publicos de chat por debajo de 100M de parametros evaluados por el autor.

Es relevante porque demuestra que es posible conservar capacidades de tool calling y chat en un checkpoint de menos de 60M de parametros almacenados, con licencia Apache 2.0 y pesos en safetensors, aunque con limitaciones claras en razonamiento, matematicas y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 con pesos compartidos en bucle (28 pasadas, 3 bancos de pesos) y codigo personalizado |
| Parametros totales | 58.233.868 almacenados (el loader expande los pesos por pasada en memoria, unos 0,9 GB en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo usa BF16 en GPU y FP32 en CPU) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la forma de Qwen3-0.6B y organiza sus capas en tres bancos (temprano, medio y tardio) inicializados a partir de las capas 5, 15 y 24 del profesor. Cada pasada (10, 9 y 9 pasadas por banco, 28 en total) construye sus propios pesos mediante una combinacion lineal aprendida de los tres bancos para cada uno de los siete tipos de matriz, y dispone de sus propias normalizaciones, ganancias de cabezas de atencion y ganancias de neuronas MLP. El modelo ejecuta las 28 pasadas completas; la reduccion de parametros almacenados proviene principalmente del vocabulario reducido a 32K (de unos 596M a 451M multiplicaciones de pesos por token) y del peso compartido, que reduce el tamano del checkpoint.

El entrenamiento se basa en destilacion a partir de Qwen3-0.6B y en datos de tool calling publicos, sin elementos de los benchmarks segun el autor. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El modelo mantiene el modo de razonamiento de Qwen3 (etiquetas think) y usa por defecto temperatura 0,6, top-p 0,95 y top-k 20, con un limite de 8.192 tokens nuevos en las evaluaciones.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat de Qwen3.
- Razonamiento con etiquetas think antes de responder, heredado de Qwen3.
- Escritura de llamadas a herramientas (tool calling / function calling) en un solo turno.
- Capacidad de seguir instrucciones basicas (47,7% en IFEval segun la model card).
- Conocimiento de lenguaje limitado (35,4% en MMLU-Redux, frente al 32,8% de azar).
- No hay evidencia de soporte para usar el resultado de una llamada a herramienta en turnos posteriores; el autor indica que no fue entrenado ni probado para ello.
- Sin capacidades de vision, audio ni agentes multi-paso documentadas.

## Casos de uso

- Asistentes de chat ligeros en dispositivos con poca memoria: el checkpoint ocupa unos 0,1 GB en disco y unos 0,9 GB expandido en BF16, por lo que puede ejecutarse en CPU o en GPUs de gama baja para conversaciones simples en ingles.
- Enrutamiento de llamadas a funciones en pipelines: el modelo puede generar llamadas a herramientas en un solo turno (67,8% en BFCL v3 de un turno), util como primera capa de seleccion de funcion en sistemas con muchas herramientas.
- Prototipado rapido de agentes: sirve para validar plantillas de chat, esquemas de herramientas y flujos de generacion antes de pasar a un modelo mayor, gracias a su bajo coste de inferencia.
- Educacion e investigacion sobre transformers en bucle: es un caso practico de pesos compartidos y destilacion que puede estudiarse o reproducirse en entornos academicos con recursos limitados.
- Clasificacion y extraccion simple con plantilla de chat: tareas de etiquetado o extraccion de campos en ingles donde no se requiere razonamiento profundo.
- Despliegue en entornos embebidos o edge: al ejecutarse en CPU con transformers (probado en transformers 4.51 y 5.23), puede integrarse en aplicaciones locales sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (una muestra por caso, porcentaje de acierto, 2.708 casos en total; subconjuntos reconstruidos por el autor):

| Modelo | Parametros almacenados | MMLU-Redux | MATH-500 | LiveCodeBench | BFCL v3 (un turno) | IFEval | Cinco tareas |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B (profesor) | 596M | 57,1 | 65,8 | 9,6 | 77,2 | 60,1 | 60,1 |
| Este modelo | 58,2M | 35,4 | 28,4 | 0,0 | 67,8 | 47,7 | 40,4 |
| Falcon-H1-Tiny-90M-Instruct | 91,1M | 28,5 | 12,6 | 0,0 | 17,2 | 61,7 | 28,4 |
| Falcon-H1-Tiny-Tool-Calling-90M | 91,1M | 25,1 | 6,2 | 0,0 | 41,6 | 25,1 | 23,1 |
| Falcon-H1-Tiny-R-90M | 91,1M | 17,3 | 34,0 | 0,0 | 19,8 | 3,9 | 17,1 |
| Flan-T5-Small | 77,0M | 29,6 | 0,8 | 0,0 | 20,0 | 10,9 | 17,0 |

En texto plano sin plantilla de chat, el autor reporta 35,0 en opcion multiple por verosimilitud (azar 32,8), 54,6 en BLiMP (azar 50) y 1,6 en LAMBADA, frente a 47,9, 80,0 y 36,4 en modelos publicos de tamano similar.

## Requisitos de hardware

- VRAM estimada: unos 0,9 GB en BF16 al expandir los pesos por pasada en memoria; en FP32 en CPU, aproximadamente el doble.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no requiere A100 ni H100.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y tambien en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (probado en versiones 4.51 y 5.23). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que en una comprobacion en CPU con el evaluador de BFCL obtuvo 152 aciertos en 200 casos, frente a 149 y 148 en dos ejecuciones en GPU con el codigo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento (cinco tareas) |
|---|---|---|---|---|---|
| Este modelo | 58,2M almacenados | No disponible | Apache 2.0 | Hugging Face, 213 descargas | 40,4 |
| Falcon-H1-Tiny-90M-Instruct | 91,1M | No disponible | No disponible | Hugging Face | 28,4 |
| Falcon-H1-Tiny-Tool-Calling-90M | 91,1M | No disponible | No disponible | Hugging Face | 23,1 |
| Flan-T5-Small | 77,0M | No disponible | No disponible | Hugging Face | 17,0 |

## Limitaciones y advertencias

- Riesgo de alucinacion alto: el autor advierte que la puntuacion de cinco tareas es un proxy de benchmark, no una medida de preferencia humana, y que en texto plano el rendimiento en LAMBADA es 1,6 frente a 36,4 de modelos publicos similares.
- Tool calling limitado a un solo turno: no fue entrenado ni probado para usar el resultado de una llamada en un turno posterior.
- Sesgo de evaluacion: el modelo se entreno con los formatos de prompt de los benchmarks, mientras que los modelos publicos usaron sus propias plantillas; los resultados de Falcon pueden estar infravalorados porque su decodificacion voraz agoto el limite de tokens en el 67% de los casos.
- Ultimo cambio de datos elegido tras observar totales por categoria del benchmark; la puntuacion de herramientas del checkpoint anterior era 62,4 frente a 67,8.
- Variabilidad de muestreo: dos semillas del sampler difieren en 1,8 puntos en la puntuacion de cinco tareas (40,4 y 38,6).
- Solo ingles; no hay soporte multilingue documentado.
- Requiere `trust_remote_code=True` tanto para el modelo como para el tokenizer, lo que implica ejecutar codigo personalizado del repositorio.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el codigo personalizado del repositorio debe revisarse antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pauliusrauba/accidental-pruned-best-60m-qwen
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
