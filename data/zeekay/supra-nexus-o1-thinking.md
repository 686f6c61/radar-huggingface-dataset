# zeekay/supra-nexus-o1-thinking

## Resumen

Supra Nexus o1 Thinking es un modelo de lenguaje de tipo transformer denso de 4.000 millones de parametros orientado a razonamiento, publicado por zeekay en Hugging Face y atribuido en su model card a Supra Foundation LLC. Su propuesta principal es exponer el proceso de razonamiento de forma transparente mediante etiquetas think, de modo que el usuario pueda inspeccionar la cadena de pensamiento antes de la respuesta final.

Segun la model card, el modelo se ha obtenido mediante ajuste fino con LoRA usando MLX, lo que sugiere un proceso de adaptacion ligero sobre una base preentrenada no identificada en la informacion disponible. El modelo esta etiquetado para generacion de texto y razonamiento, con soporte declarado unicamente para ingles y licencia Apache 2.0.

Su relevancia practica es limitada por el momento: la ficha de Hugging Face registra cero descargas y cero likes, no se publican resultados de benchmarks ni detalles del dataset de entrenamiento, y la model card contiene contenido anomalo (una salida completa del comando `import` de ImageMagick en la seccion de uso). Cualquier evaluacion en produccion deberia tratar estas carencias como factores de riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de razonamiento (4B Dense Reasoning Transformer) |
| Parametros totales | 4B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (libreria declarada: transformers) |

## Arquitectura y entrenamiento

La model card describe un transformer denso de 4.000 millones de parametros especializado en razonamiento, sin indicar el numero de capas, dimensiones de atencion, mecanismo de atencion (MHA, GQA, MQA) ni la longitud de contexto nativa. Tampoco se especifica el modelo base sobre el que se aplica el ajuste fino.

El entrenamiento declarado consiste en ajuste fino con LoRA ejecutado con MLX, el framework de Apple para Apple Silicon. No se proporcionan datos sobre el volumen de tokens, la composicion del dataset, el uso de RLHF o DPO, ni si hubo una fase de destilacion de cadenas de razonamiento. La unica innovacion tecnica mencionada es la exposicion del razonamiento mediante etiquetas think, que permite al consumidor separar el proceso interno de la respuesta final.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento explicito mediante etiquetas think.
- Razonamiento en cadena de pensamiento (chain-of-thought) con traza visible para inspeccion.
- Resolucion de problemas de varios pasos segun la model card ("advanced problem-solving capabilities").
- Procesos de decision transparentes: la salida intermedia puede registrarse y auditarse.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso autonomo: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Clasificacion y resolucion de incidencias tecnicas con traza auditable: el modelo emite su razonamiento entre etiquetas think, lo que permite a un equipo de soporte revisar por que se propuso una solucion antes de enviarla al cliente. Es adecuado porque la transparencia del proceso facilita la depuracion de respuestas erroneas.
- Generacion de explicaciones educativas paso a paso: en plataformas de aprendizaje, la traza de razonamiento sirve como material didactico para mostrar el metodo, no solo el resultado. El limite de 4B de parametros lo hace asequible para servir a muchos usuarios concurrentes en hardware modesto.
- Prototipado rapido de asistentes de analisis en ingles: al ser un modelo de 4B con licencia Apache 2.0 y formato transformers, se puede integrar en notebooks y scripts de Python sin negociar licencias comerciales.
- Filtrado y verificacion de razonamientos generados por otros modelos: la salida estructurada con etiquetas think permite construir pipelines de evaluacion donde un modelo pequeno revisa la coherencia de cadenas de pensamiento producidas por modelos mayores.
- Investigacion academica sobre fidelidad de cadenas de razonamiento: el modelo permite estudiar si la traza think refleja realmente el calculo interno, comparando respuestas con y sin la traza visible. Su tamano de 4B reduce el coste de experimentacion.
- Despliegue en entornos con restricciones de privacidad: al poder ejecutarse en local con pesos Apache 2.0, encaja en escenarios donde los datos no pueden salir de la organizacion, como analisis de documentos internos en ingles.
- Generacion de texto general en ingles como modelo base para ajustes LoRA posteriores: su tamano y licencia lo hacen un punto de partida economico para equipos que quieran especializarlo en un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-10 GB en precision de 16 bits (fp16/bf16) para 4B de parametros, sin contar la cache KV, que depende de una longitud de contexto no publicada; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB. Son estimaciones derivadas del tamano, no datos del autor.
- GPU recomendadas: para fp16, una RTX 4090 (24 GB) o una A10G (24 GB) dejan margen suficiente; para cuantizacion de 4-8 bits, una RTX 3090 o RTX 4070 Ti resultan suficientes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en precision reducida o cuantizada (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores).
- Opciones de despliegue: transformers como libreria declarada; llama.cpp, Ollama, vLLM y TGI son compatibles en principio con un transformer denso de 4B, pero no hay pesos en GGUF publicados ni confirmacion del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento visible | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Supra Nexus o1 Thinking | 4B | No disponible | Si (etiquetas think) | Apache 2.0 | No publicados |
| Alternativas de 3-4B (p. ej. familias Llama 3.2 3B, Qwen2.5 3B/7B, Phi-3.5-mini) | 3-4B | 128K en varios de ellos | No por defecto | Licencias variadas (Llama Community, Apache 2.0, MIT) | Publicados por los autores |
| Modelos de razonamiento tipo o1/open-thoughts | Variable | Variable | Si | Variadas | Publicados en algunos casos |

La comparativa detallada con nombres y cifras concretas no esta disponible en la informacion proporcionada: no hay benchmarks ni especificaciones de contexto del modelo que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia verificable de rendimiento en MMLU, HumanEval, GSM8K ni tareas equivalentes.
- Model card incompleta y con contenido anomalo: la seccion de uso contiene la salida del comando `import` de ImageMagick en lugar de instrucciones de uso, lo que sugiere un proceso de publicacion descuidado.
- Modelo base no identificado: al ser un ajuste LoRA no se especifica sobre que modelo se aplico, lo que impide conocer los sesgos heredados y las condiciones originales de entrenamiento.
- Solo ingles declarado: cualquier uso en castellano u otros idiomas no esta respaldado por el autor.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de 4B sin datos de evaluacion publicados, la fiabilidad factual no esta garantizada; la traza think visible no implica que el razonamiento sea fiel al calculo interno.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias ni soporte.
- Cero descargas y cero likes en el momento de la consulta: no existe comunidad que haya validado el modelo en produccion.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas de contexto largo sin medirla empiricamente.
- Sin pesos cuantizados publicados: el despliegue en hardware limitado exige cuantizar por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/supra-nexus-o1-thinking
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
