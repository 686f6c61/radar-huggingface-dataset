# Sentovara/Sentinel-214M-Instruct

## Resumen

Sentinel-214M-Instruct es un modelo de lenguaje de 213,9 millones de parametros desarrollado por Sentovara, entrenado desde inicializacion aleatoria (sin reutilizar pesos de otros modelos) y posteriormente ajustado con instrucciones para responder preguntas paso a paso. Sigue la arquitectura Qwen3 con embeddings atados (tied embeddings), una ventana de contexto de 2.048 tokens y un tokenizador propio de 32.000 entradas de vocabulario. Se distribuye bajo licencia CC-BY-4.0 y esta disponible en formatos safetensors y GGUF.

El modelo se posiciona como un "small language model" de codigo abierto orientado a experimentacion, investigacion sobre entrenamiento desde cero y despliegue en entornos con recursos muy limitados. Su preentrenamiento consumio 58.000 millones de tokens procedentes de FineWeb-Edu, DCLM-baseline, Cosmopedia v2, FineMath-4plus, problemas aritmeticos generados internamente y texto sintetico producido por Qwen3-30B-A3B-Instruct-2507. El ajuste fino utilizo 25 millones de tokens del dataset OpenThink, enfocado en respuestas paso a paso.

Su relevancia radica en que documenta de forma transparente todo el proceso de entrenamiento (composicion del dataset, deduplicacion frente a benchmarks, licencias de cada fuente) y en que su tamano permite ejecutarlo en CPU o en GPU de consumo. No obstante, el propio autor advierte de que es un modelo pequeno que comete errores factuales con frecuencia y que solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (carga con `transformers` estandar) |
| Parametros totales | 213.945.344 (213,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | BF16 (GGUF full precision) y Q8_0 (GGUF); safetensors en precision nativa |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa basada en Qwen3, con embeddings atados (tied embeddings) y un tokenizador propio de 32.000 entradas. Los pesos se inicializaron de forma aleatoria, sin adaptar ni reutilizar pesos de ningun otro modelo. El preentrenamiento se realizo en dos fases (8.000 millones de tokens y despues 50.000 millones de tokens adicionales), cada una terminada con un cool-down de la tasa de aprendizaje, sumando 58.000 millones de tokens en total.

La composicion del dataset de preentrenamiento es: FineWeb-Edu (~58%, ODC-BY), DCLM-baseline (20%, CC-BY-4.0), Cosmopedia v2 (10%, ODC-BY), FineMath-4plus (7,5%, ODC-BY), problemas aritmeticos generados internamente (~2-5%) y texto sintetico de Qwen3-30B-A3B-Instruct-2507 (~0,45 B de tokens, ~2-4,5%). Aproximadamente el 12% del texto de preentrenamiento fue generado por otros modelos de IA. Se eliminaron los documentos que compartian cualquier secuencia de 13 palabras con HellaSwag, ARC, PIQA o ArithMark, asi como cualquier linea aritmetica que contuviera una expresion exacta de ArithMark, para evitar contaminacion de benchmarks.

El ajuste fino se hizo con 25 millones de tokens de respuestas paso a paso del dataset OpenThink (Apache-2.0), mezclados con una pequena proporcion de texto de preentrenamiento para preservar capacidades generales. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con formato conversacional de un solo turno (una pregunta, una respuesta).
- Resolucion de preguntas paso a paso gracias al ajuste fino con OpenThink.
- Aritmetica basica y problemas matematicos elementales (el dataset incluye problemas aritmeticos generados internamente).
- Razonamiento de sentido comun a nivel basico, medido con HellaSwag, ARC y PIQA.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del formato paso a paso.
- Capacidades multilingues limitadas al ingles.
- No dispone de vision, audio ni modo de razonamiento extendido (etiquetas think).
- Compatible con `text-generation-inference` y `endpoints_compatible` segun los tags del Hub.

## Casos de uso

- Experimentacion academica sobre entrenamiento desde cero: el modelo sirve como referencia reproducible para estudiar el efecto de la composicion del dataset (FineWeb-Edu, Cosmopedia, texto sintetico) en un presupuesto de 58.000 millones de tokens, ya que el autor documenta cada fuente y su licencia.
- Despliegue en CPU o dispositivos de borde: con 213,9 M de parametros y una version GGUF Q8_0, cabe en memoria de un portatil o de un mini-PC y permite generar texto en local sin GPU dedicada mediante llama.cpp, LM Studio u Ollama.
- Evaluacion de pipelines de inferencia: al estar disponible en safetensors y GGUF con salida greedy verificada como identica entre `transformers` y llama.cpp, es util para validar cadenas de tokenizacion, cuantizacion y decodificacion en proyectos de infraestructura.
- Educacion y demostraciones de LLM: su tamano reducido y su formato de chat de un solo turno lo hacen adecuado para talleres donde se ensena como funciona un transformer y como se aplica un chat template.
- Pruebas de concepto de asistentes de preguntas basicas en ingles: para preguntas de conocimiento general o aritmetica sencilla en entornos sin requisitos de exactitud, siempre que se asuma que puede alucinar.
- Generacion de texto sintetico a pequena escala para tareas de aumento de datos en ingles, con revision humana obligatoria dado el riesgo de errores factuales.
- Benchmarking de tecnicas de cuantizacion: comparar BF16 frente a Q8_0 en un modelo pequeno permite medir degradacion de calidad con coste computacional bajo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (zero-shot, precision normalizada, lm-evaluation-harness 0.4.13):

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 |
|---|---|---|---|---|---|
| Sentinel-214M-Instruct | 45,5 | 59,3 | 32,9 | 69,9 | 45,5 |
| Sentinel-214M-Base | 44,9 | 53,9 | 28,6 | 68,4 | 44,9 |

El ajuste fino con instrucciones mejora principalmente ARC-Easy (+5,4 puntos) y ARC-Challenge (+4,3 puntos) respecto a la version base, con ganancias menores en HellaSwag, PIQA y ArithMark-3.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 0,43 GB solo para pesos (213,9 M x 2 bytes), mas overhead de activaciones y KV cache; en GGUF Q8_0, alrededor de 0,21-0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: `transformers` (Python), llama.cpp (`llama-completion`), LM Studio, Ollama y `text-generation-inference` (segun los tags del Hub).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, se espera inferencia en tiempo real en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-214M-Instruct | 213,9 M | 2.048 | CC-BY-4.0 | Ingles | Hugging Face (safetensors, GGUF) |
| Qwen3 (variantes pequenas) | no disponible en la informacion | no disponible | Apache-2.0 (segun referencia del autor) | no disponible | Hugging Face |
| SmolLM2-135M-Instruct | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento. La comparativa se limita a los datos conocidos de Sentinel-214M-Instruct; para el resto de modelos habria que consultar sus respectivas fichas.

## Limitaciones y advertencias

- Modelo pequeno: el autor advierte explicitamente de que "a menudo afirma cosas incorrectas, incluso cuando suenan con seguridad".
- No debe usarse para hechos, consejos ni decisiones importantes; riesgo alto de alucinacion.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Formato de chat de un solo turno (una pregunta, una respuesta); no esta disenado para dialogos multi-turno.
- Licencia CC-BY-4.0: permite uso comercial, redistribucion y adaptacion, pero exige atribucion a Sentovara (por ejemplo, "Sentinel-214M by Sentovara") y enlace a la pagina del modelo.
- El 12% del texto de preentrenamiento fue generado por otros modelos de IA, lo que puede introducir sesgos y errores heredados de esos modelos.
- No se documenta soporte de tool calling, agentes ni razonamiento extendido.
- El modelo fue desarrollado con asistencia de Claude (Anthropic) bajo la direccion de Jonathan Harriss; no se detallan procesos de evaluacion de seguridad o red-teaming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Sentinel-214M-Instruct
- Modelo base: https://huggingface.co/Sentovara/Sentinel-214M-Base
- Dataset de ajuste fino (OpenThink): https://huggingface.co/datasets/slmconsortium/OpenThink
