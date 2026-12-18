# savealamb/Qwen2.5-1.5B-Instruct-Abliterated-L19-Q4_K_M

## Resumen

Qwen2.5-1.5B-Instruct-Abliterated-L19-Q4_K_M es una derivacion experimental del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, publicada por el usuario savealamb en Hugging Face. Se trata de una edicion "abliterated" en la que se ha aplicado una direccion estimada en la capa 19 para reducir el comportamiento de rechazo (refusal) del modelo original, seguida de una conversion a F16 y una cuantizacion final a Q4_K_M en formato GGUF para su uso con llama.cpp.

El modelo conserva la arquitectura y el tamano del original: 1.543.714.304 parametros (aproximadamente 1,5 mil millones), lo que lo situa en la gama de modelos pequenos aptos para ejecucion local en CPU o GPU de consumo. El archivo GGUF ocupa 986 MB, y el tokenizador y la plantilla de chat estan embebidos en el propio archivo.

Su relevancia radica en que ofrece una alternativa sin filtros de rechazo para investigacion sobre comportamiento de modelos, evaluacion de sesgos y experimentacion con tecnicas de edicion de pesos, todo ello con una huella de memoria muy reducida. No obstante, se trata de un modelo experimental sin evaluacion exhaustiva y con implicaciones de seguridad que deben tenerse en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-1.5B-Instruct); no se detalla mas en la informacion disponible |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el autor recomienda empezar con 2.048 tokens |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de aproximadamente 1,5 mil millones de parametros. La modificacion aplicada por el autor consiste en una edicion de pesos guiada por una unica direccion estimada en la capa 19, orientada a reducir el comportamiento de rechazo del modelo original. Segun la model card, los pesos editados se convirtieron a F16 y posteriormente se cuantizaron a Q4_K_M, sin fine-tuning adicional.

El autor verifico que la limpieza de metadatos preservo los 338 tensores, el tokenizador y la plantilla de chat byte a byte. La carga del archivo final se comprobo con validacion de tensores activada en llama.cpp build 12870 sobre CPU Linux, y se probo el formato de chat con y sin mensaje de sistema. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla embebida.
- Razonamiento basico y respuesta a preguntas; el autor reporta que paso dos pruebas cortas de aritmetica y de capitales.
- Capacidad de respuesta a preguntas de opcion multiple: 217 de 299 aciertos en ARC-Challenge con el checkpoint en precision completa (antes de cuantizar).
- Comportamiento de rechazo reducido respecto al modelo base, segun la edicion aplicada.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Investigacion sobre comportamiento de rechazo: el modelo permite estudiar como la edicion de una direccion en una capa concreta afecta a la tasa de rechazos, comparando con el Qwen2.5-1.5B-Instruct original en el mismo entorno.
- Experimentacion con tecnicas de abliteration: sirve como caso practico para reproducir y evaluar metodologias de edicion de pesos en modelos pequenos antes de aplicarlas a modelos mayores.
- Evaluacion de sesgos y seguridad: al carecer de filtros de rechazo, puede emplearse en entornos controlados para medir la probabilidad de generar contenido inapropiado y calibrar sistemas de moderacion.
- Prototipado local en CPU: con 986 MB en Q4_K_M y soporte de llama.cpp, es adecuado para pruebas rapidas de generacion de texto en maquinas sin GPU dedicada.
- Generacion de texto en aplicaciones embebidas: su tamano reducido permite integrarlo en dispositivos con recursos limitados para tareas de chat o completado simple.
- Benchmarking de cuantizacion: permite comparar el rendimiento del checkpoint en F16 frente a Q4_K_M en tareas como ARC-Challenge, ya que el autor reporta metricas antes de cuantizar.
- Educacion y demos: util para ilustrar en talleres o articulos el efecto de la cuantizacion y de la edicion de pesos en modelos de lenguaje pequenos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-Challenge (4 opciones) | 217/299 (72,6 %) | Medido en el checkpoint en precision completa, antes de cuantizar |
| Tasa de rechazo (heuristica por frases) | 20/100 respuestas marcadas como rechazo | Heuristica que puede clasificar mal algunas respuestas; medida antes de cuantizar |
| Prueba de aritmetica | Aprobada | Prueba corta tras la carga en llama.cpp |
| Prueba de capitales | Aprobada | Prueba corta tras la carga en llama.cpp |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el archivo Q4_K_M, mas memoria adicional para el runtime y la cache KV (el autor recomienda contexto de 2.048 tokens como punto de partida).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (probado en build 12870), y cualquier aplicacion compatible con GGUF; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-Abliterated-L19-Q4_K_M | 1,54 B | no disponible (recomendado 2.048) | ARC-Challenge 217/299 (pre-cuantizacion) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face (original) |
| Qwen2.5-1.5B-abliterated-mobile | no disponible | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de rendimiento de las alternativas para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La edicion "abliterated" puede debilitar las salvaguardas del modelo original y aumentar la probabilidad de generar contenido inseguro o inapropiado.
- Riesgo de alucinacion: como modelo de 1,5 B, su capacidad de razonamiento y su fiabilidad factual son limitadas; el autor advierte explicitamente de que puede generar contenido inexacto.
- La evaluacion es minima: solo se reportan dos pruebas cortas y una metrica heuristica de rechazo que puede clasificar mal las respuestas.
- Las metricas de ARC-Challenge y de rechazo se midieron antes de la cuantizacion; no hay datos del rendimiento tras Q4_K_M.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros de rechazo en produccion conlleva riesgos legales y reputacionales que deben evaluarse.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- El contexto recomendado por el autor es de 2.048 tokens; no se especifica la longitud maxima real del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/savealamb/Qwen2.5-1.5B-Instruct-Abliterated-L19-Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Version Mobile del mismo autor: https://huggingface.co/savealamb/Qwen2.5-1.5B-abliterated-mobile
- llama.cpp: https://github.com/ggml-org/llama.cpp
