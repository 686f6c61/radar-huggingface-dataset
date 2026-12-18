# sumedhn/saraswati-v2

## Resumen

Saraswati v2 es una familia de modelos de lenguaje de tipo Llama entrenados desde cero para el idioma tulu (codigo ISO `tcy`), una lengua dravidica de bajos recursos hablada principalmente en el suroeste de la India. El autor, sumedhn, publica tres variantes de distinto tamano (small de 17M, base de 34M y large de 83M de parametros) en formato ONNX con soporte de cache KV, pensadas para inferencia ligera en navegador.

El entrenamiento se realizo sobre un corpus limpio y deduplicado de tulu compuesto por 158 libros procesados con OCR y la Wikipedia en tulu, filtrado mediante un identificador de idioma tulu frente a kannada para eliminar contaminacion cruzada entre lenguas estrechamente relacionadas. El modelo resuelve el problema de la ausencia de modelos de lenguaje abiertos y funcionales para tulu, ofreciendo una base preentrenada que puede afinarse o usarse para generacion de texto en un idioma practicamente sin cobertura en los LLM comerciales.

La relevancia actual radica en su enfoque de bajos recursos: modelos de menos de 100M de parametros, cuantizados y exportados a ONNX, con un demo interactivo en navegador. El repositorio ocupa 0.2 GB y la licencia es CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only) |
| Parametros totales | 17M (small), 34M (base), 83M (large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX cuantizado (esquema exacto no disponible) |
| Idiomas soportados | Tulu (`tcy`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX con cache KV |
| Tamano en disco | 23.2 MB (small), 42.4 MB (base), 95.8 MB (large) |

## Arquitectura y entrenamiento

Los modelos siguen una arquitectura transformer decoder-only de estilo Llama, con atencion con cache KV. La firma de entrada de los grafos ONNX es `(input_ids [1, T], past_k [L, 1, H, P, D], past_v [L, 1, H, P, D])` y la salida `(logits [1, V], present_k, present_v)`, lo que confirma atencion multi-cabeza con dimensiones de cabeza y capas parametrizadas (L, H, P, D) y vocabulario V. No se detallan en la informacion disponible el numero de capas, dimensiones de embedding ni el mecanismo de atencion exacto (RoPE, GQA, etc.).

El preentrenamiento se realizo desde cero sobre un corpus de tulu de 158 libros digitalizados mediante OCR mas la Wikipedia en tulu, con deduplicacion y filtrado por un identificador de idioma tulu-vs-kannada para evitar mezcla con kannada. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF, DPO o SFT. La metrica reportada es bits por caracter (BPC) en test: 1.38 para small, 1.32 para base y 1.33 para large.

## Capacidades

- Generacion de texto autoregresiva en tulu con cache KV para decodificacion incremental.
- Modelo base preentrenado, no afinado para instrucciones; no se documenta soporte de chat ni de modo pensamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al tulu (`tcy`); no se reporta cobertura de otros idiomas.
- Ejecucion en navegador mediante ONNX, con demo interactivo publicado.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Generacion de texto en tulu para contenidos divulgativos: el modelo base puede completar frases y parrafos en tulu, util para redactar borradores o material educativo en una lengua con escasa presencia digital.
- Investigacion en procesamiento de lenguas de bajos recursos: sirve como linea base preentrenada para experimentos de tokenizacion, filtrado de corpus y comparacion de tecnicas de entrenamiento en tulu.
- Demo interactivo en navegador: los grafos ONNX con cache KV permiten ejecutar inferencia en el cliente sin servidor, adecuado para exhibiciones y validacion rapida del modelo.
- Punto de partida para fine-tuning: al ser modelos pequenos (17M-83M), pueden afinarse en una unica GPU consumer para tareas especificas como clasificacion de texto en tulu o generacion de respuestas cortas.
- Filtrado y limpieza de corpus: el modelo puede usarse para puntuar perplejidad o BPC sobre textos candidatos y descartar documentos mal transcritos por OCR o en kannada.
- Prototipado de autocompletado en aplicaciones de escritura en tulu: con 23-96 MB de pesos, la integracion en editores o formularios es viable incluso en dispositivos con recursos limitados.
- Educacion y preservacion linguistica: generacion de ejercicios, glosarios o textos de practica en tulu para hablantes y estudiantes.

## Benchmarks y rendimiento

Unica metrica reportada en la model card: bits por caracter (BPC) en test.

| Modelo | Parametros | Tamano | Test BPC |
|---|---:|---:|---:|
| Saraswati v2 small | 17M | 23.2 MB | 1.38 |
| Saraswati v2 base | 34M | 42.4 MB | 1.32 |
| Saraswati v2 large | 83M | 95.8 MB | 1.33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se dispone de comparativas con otros modelos en tulu.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los casos; los pesos ocupan entre 23.2 MB y 95.8 MB, por lo que la memoria necesaria la determina principalmente la longitud de contexto y el tamano del cache KV.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable la ejecucion en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (incluso integradas) y en navegador via ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web), y conversion a otros formatos si se requiere; no se documenta soporte directo de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. Al tratarse de modelos de menos de 100M de parametros, se espera latencia de milisegundos por token en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada para el idioma tulu. Como referencia estructural, los modelos de bajos recursos de tamano similar (17M-83M) suelen compararse con modelos multilingues pequenos como mT5-small o distilGPT-2, pero no hay datos de rendimiento en tulu para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saraswati v2 small/base/large | 17M / 34M / 83M | No disponible | Tulu | CC-BY-SA-4.0 | ONNX en Hugging Face |
| Alternativas comparables en tulu | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo base preentrenado: no esta afinado para instrucciones, por lo que las respuestas pueden ser incoherentes o repetitivas sin tecnicas de prompting o fine-tuning.
- Riesgo de alucinacion: al ser un modelo pequeno entrenado con un corpus limitado (158 libros y Wikipedia), la generacion de hechos puede ser incorrecta con frecuencia.
- Sesgos conocidos: no documentados, pero el corpus (OCR de libros y Wikipedia) puede introducir sesgos de dominio y errores de transcripcion.
- Limitacion de idioma: solo tulu; no se garantiza comportamiento en otros idiomas, incluido el kannada, pese a la cercania linguistica.
- Longitud de contexto: no especificada; los modelos pequenos suelen tener ventanas cortas, lo que limita tareas de contexto largo.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; para uso comercial conviene revisar las implicaciones de la clausula share-alike.
- Caveat de produccion: no hay benchmarks estandar ni evaluaciones de seguridad; el modelo no debe usarse en aplicaciones criticas sin validacion previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sumedhn/saraswati-v2
- Demo interactivo: https://tulullm.sumedhnavuda.com
- Codigo fuente y pipeline: https://github.com/sumedhnvda/saraswati-v2
