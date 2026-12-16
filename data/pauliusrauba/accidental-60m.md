# pauliusrauba/Accidental-60M

## Resumen

Accidental-60M es un modelo de generacion de texto de tipo chat desarrollado por pauliusrauba, derivado mediante destilacion de Qwen/Qwen3-0.6B. El modelo aplica una arquitectura de transformer con pesos compartidos entre pasadas (weight-sharing) que reduce el checkpoint almacenado a 58,2 millones de parametros, aunque en inferencia ejecuta 28 pasadas completas sobre tres bancos de pesos compartidos inicializados desde las capas 5, 15 y 24 del profesor.

El modelo resuelve el problema de obtener capacidades de chat y de llamada a herramientas (tool calling) en un espacio de almacenamiento inferior a 100M de parametros. Segun la model card, obtiene un 40,4% en cinco tareas de chat y un 67,8% en llamadas a herramientas de un solo turno, los mejores resultados entre 13 modelos publicos de chat por debajo de 100M comparados por el autor. Su relevancia radica en que demuestra que la comparticion de pesos y la destilacion pueden preservar capacidades de tool calling en modelos extremadamente pequenos, aunque con perdidas notables en tareas de matematicas y codigo.

La arquitectura mantiene la forma de Qwen3-0.6B, con un vocabulario reducido a 32K tokens, y se distribuye bajo licencia Apache 2.0 con codigo personalizado que requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos entre pasadas (accidental_qwen), 28 pasadas sobre 3 bancos de pesos |
| Parametros totales | 58.233.868 almacenados (los metadatos del Hub indican 58.233.868; en memoria se expanden a aproximadamente 0,9 GB en BF16) |
| Parametros activos | No es MoE; ejecuta las 28 pasadas completas en cada token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card solo menciona BF16 en GPU y FP32 en CPU) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con codigo personalizado (custom_code) |

## Arquitectura y entrenamiento

El modelo conserva la forma de Qwen3-0.6B pero reorganiza sus capas en tres bancos de pesos compartidos: temprano, medio y tardio, inicializados desde las capas 5, 15 y 24 del profesor. Cada una de las 28 pasadas construye sus propios pesos mediante una combinacion lineal aprendida de los tres bancos para cada uno de los siete tipos de matriz, y dispone ademas de sus propias normas, ganancias de cabeza de atencion y ganancias de neuronas MLP. La mezcla reside en los pesos y cada pasada ejecuta un bloque. El vocabulario se reduce a 32K tokens, lo que baja las multiplicaciones de pesos por token de aproximadamente 596M a 451M; la comparticion reduce principalmente el tamano del checkpoint, no el coste computacional por token.

El entrenamiento se basa en destilacion desde Qwen3-0.6B, con datos de tool calling y function calling. La model card indica que no se entreno con ningun item de benchmark, aunque si se utilizaron los layouts de prompt de los benchmarks evaluados y se eligio el ultimo cambio de datos tras revisar totales por categoria de benchmark. El modelo conserva el modo de razonamiento de Qwen3 con etiquetas think antes de responder. Los valores de muestreo por defecto en `generation_config.json` son temperatura 0.6, top-p 0.95, top-k 20 y un limite de 8.192 tokens nuevos.

## Capacidades

- Generacion de texto conversacional en formato chat con plantilla de Qwen3.
- Razonamiento con etiquetas think antes de la respuesta final.
- Llamada a herramientas y function calling en un solo turno: el modelo puede escribir una llamada a herramienta, pero no fue entrenado ni probado para usar el resultado en un turno posterior.
- Capacidades multilingues limitadas al ingles.
- Generacion de codigo y matematicas muy limitada: 0,0% en LiveCodeBench y 28,4% en MATH-500 en las pruebas del autor.
- No se mencionan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Clasificacion y enrutamiento de consultas con llamada a herramientas: el modelo puede decidir que funcion invocar y con que argumentos en un unico turno, adecuado para pipelines donde la ejecucion la gestiona un orquestador externo.
- Asistentes de chat ligeros en dispositivos con recursos muy limitados: al almacenar solo 58,2M de parametros y expandirse a unos 0,9 GB en BF16, puede desplegarse en entornos con poca memoria.
- Generacion de respuestas conversacionales de dominio acotado: con un 47,7% en IFEval, es util para tareas de instrucciones simples donde no se requiera precision alta.
- Prototipado rapido de agentes con tool calling: permite validar esquemas de herramientas y flujos de function calling antes de migrar a un modelo mayor.
- Educacion e investigacion sobre comparticion de pesos: sirve como referencia reproducible para estudiar transformers con pesos compartidos y destilacion extrema.
- Filtrado o preprocesado de texto en ingles: puede usarse para tareas auxiliares de generacion corta donde el coste computacional sea critico.

## Benchmarks y rendimiento

Resultados publicados por el autor, un ejemplo por caso, porcentaje de acierto sobre 2.708 casos en subconjuntos reconstruidos:

| Modelo | Parametros almacenados | MMLU-Redux | MATH-500 | LiveCodeBench | BFCL v3 (un turno) | IFEval | Cinco tareas |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B (profesor) | 596M | 57,1 | 65,8 | 9,6 | 77,2 | 60,1 | 60,1 |
| Accidental-60M | 58,2M | 35,4 | 28,4 | 0,0 | 67,8 | 47,7 | 40,4 |
| Falcon-H1-Tiny-90M-Instruct | 91,1M | 28,5 | 12,6 | 0,0 | 17,2 | 61,7 | 28,4 |
| Falcon-H1-Tiny-Tool-Calling-90M | 91,1M | 25,1 | 6,2 | 0,0 | 41,6 | 25,1 | 23,1 |
| Falcon-H1-Tiny-R-90M | 91,1M | 17,3 | 34,0 | 0,0 | 19,8 | 3,9 | 17,1 |
| Flan-T5-Small | 77,0M | 29,6 | 0,8 | 0,0 | 20,0 | 10,9 | 17,0 |

En texto plano sin plantilla de chat, el autor reporta 35,0 en eleccion multiple por log-likelihood (azar 32,8), 54,6 en BLiMP (azar 50) y 1,6 en LAMBADA, frente a 47,9, 80,0 y 36,4 de modelos publicos de tamano similar. En una comprobacion del codigo en CPU sobre 200 casos de herramientas de BFCL (simple y multiple), el modelo obtuvo 152 frente a 149 y 148 de las ejecuciones originales en GPU.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,9 GB en BF16 al expandir los pesos por pasada en memoria; en FP32 en CPU, el doble.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (probado en CPU con transformers 4.51 y 5.23). No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo ejecuta 28 pasadas completas por token, lo que incrementa el coste frente a un transformer equivalente de una sola pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cinco tareas | Tool calling (un turno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Accidental-60M | 58,2M | No disponible | 40,4 | 67,8 | Apache 2.0 | Hugging Face |
| Falcon-H1-Tiny-90M-Instruct | 91,1M | No disponible | 28,4 | 17,2 | No disponible en la informacion | Hugging Face |
| Falcon-H1-Tiny-Tool-Calling-90M | 91,1M | No disponible | 23,1 | 41,6 | No disponible en la informacion | Hugging Face |
| Flan-T5-Small | 77,0M | No disponible | 17,0 | 20,0 | No disponible en la informacion | Hugging Face |

Accidental-60M lidera en las cinco tareas y en tool calling de un turno entre los modelos comparados por el autor, con la advertencia de que los Falcon se decodificaron de forma greedy por defecto y su modelo de razonamiento alcanzo el limite de tokens en el 67% de los casos, por lo que sus resultados podrian estar subestimados.

## Limitaciones y advertencias

- Riesgo de alucinacion alto en tareas de conocimiento y matematicas: MMLU-Redux 35,4 y MATH-500 28,4, muy por debajo del profesor.
- Codigo practicamente nulo: 0,0% en LiveCodeBench en la prueba del autor.
- El modelo fue entrenado con los layouts de prompt de los benchmarks evaluados, lo que puede inflar los resultados respecto a un uso generico.
- Los datos publicos de tool calling no se verificaron contra BFCL, y el ultimo cambio de datos se eligio tras revisar totales por categoria de benchmark.
- Dos semillas de muestreo del checkpoint difieren en 1,8 puntos en la puntuacion de cinco tareas (40,4 y 38,6).
- El modelo no fue entrenado ni probado para usar el resultado de una llamada a herramienta en un turno posterior; solo genera la llamada.
- La puntuacion de cinco tareas es un proxy de benchmark, no una medida de preferencia humana en chat.
- Soporte limitado al ingles.
- Requiere `trust_remote_code=True` para cargar el modelo y el tokenizador, lo que implica ejecutar codigo personalizado del repositorio.
- La longitud de contexto no esta documentada en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el codigo personalizado debe auditarse antes de desplegarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pauliusrauba/Accidental-60M
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
