# Yash03813/SmolLM2-135M-GSM8K

## Resumen
SmolLM2-135M-GSM8K es un ajuste fino del modelo base HuggingFaceTB/SmolLM2-135M, desarrollado por el usuario Yash03813, orientado a resolver problemas aritmeticos de nivel escolar del conjunto GSM8K. El modelo no responde con cadenas de razonamiento en texto libre, sino que genera un programa Python corto cuyo valor de la variable `result` contiene la respuesta final. Se trata, por tanto, de un experimento de program-of-thought y aprendizaje por refuerzo (GRPO) aplicado a un modelo de solo 134,5 millones de parametros.

El entrenamiento combina SFT, DPO y GRPO sobre el conjunto TinyGSM, con datos derivados de GSM8K, y alcanza una precision del 69,90% en el test de GSM8K, del 77,00% en SVAMP y del 78,74% en ASDiv, segun los datos de la model card. El resultado es relevante porque demuestra que un modelo muy pequeño, desplegable en portatiles y GPU de consumo, puede acercarse a modelos de mayor tamano en una tarea aritmetica acotada cuando se reformula como generacion de codigo verificable. La licencia es Apache 2.0 y el repositorio tiene un tamano de 1,1 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con arquitectura estilo Llama (campo `llama` en los tags) |
| Parametros totales | 134.515.008 (134,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la informacion proporcionada; el modelo base SmolLM2-135M tiene 2.048 tokens segun su documentacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de SmolLM2-135M, un transformer decoder-only de 134,5 millones de parametros con tokenizador y configuracion compatibles con la libreria `transformers`. El ajuste se realizo en varias rondas documentadas por el autor: las rondas 1 a 4 emplearon soluciones desarrolladas en texto sobre 6.469 preguntas de entrenamiento de GSM8K, combinando SFT, DPO y GRPO, ademas de un calculador, curriculos, datos auto-generados y recompensas con compuertas; la precision de test paso del 3,26% al 11,83% y se estanco.

La ronda 5 cambio el formato objetivo a programas Python sobre 9,74 millones de ejemplos de TinyGSM. Con SFT se alcanzo el 61,33% y con GRPO basado solo en correccion se anadieron 8,6 puntos hasta llegar al 69,90%. La ronda 6 amplio las preguntas de GRPO con 37.375 cuestiones de TinyGSM que el modelo resolvia solo en ocasiones, obteniendo resultados equivalentes en GSM8K (69,67%) y mejores en SVAMP (82,00%) y ASDiv (80,13%). La evaluacion se hizo con decodificacion codiciosa, un unico muestreo, sin verificador ni votacion, con 256 tokens maximos generados y division estricta entre train (6.469 preguntas), dev (1.000) y test.

## Capacidades
- Generacion de programas Python cortos para resolver problemas aritmeticos escolares; la respuesta reside en la variable `result`.
- Aritmetica de varios pasos y problemas de tipo palabra con operaciones encadenadas.
- Formato estricto de prompt `Question: ...\nAnswer:`; no es un modelo conversacional.
- Razonamiento program-of-thought: produce codigo que puede ejecutarse en un interprete restringido (el `pycode.py` del autor recorre el AST y no emplea `exec`).
- Entrada en ingles unicamente.
- No dispone de soporte documentado de tool calling, vision, audio, modo pensamiento ni agentes.
- No esta documentado el uso en tareas generales fuera de matematicas escolares.

## Casos de uso
- Evaluacion de tecnicas de refuerzo en modelos pequenos: util como banco de pruebas reproduccionable para medir el efecto de SFT, DPO y GRPO sobre un modelo de 135 M.
- Ensenanza y estudios academicos de program-of-thought: permite analizar como un modelo muy pequeno aprende a emitir codigo verificable para una tarea acotada.
- Revision de pipelines de evaluacion matematica: sirve como caso de referencia para comparar formatos de salida (solucion desarrollada, uso de calculadora, programa Python) en tareas GSM8K.
- Despliegue en entornos con muy pocos recursos: con 134,5 M de parametros puede ejecutarse en CPU o en GPU de consumo para resolver problemas aritmeticos simples, siempre que se use el prompt exacto y un interprete restringido del codigo generado.
- Prototipado de tutores de matematicas basicas en ingles: el modelo puede integrarse como componente de generacion de pasos intermedios en un asistente escolar, con un verificador externo que ejecute el programa.
- Validacion de seguridad de ejecucion de codigo generado: util para probar plataformas de ejecucion aislada (sandbox de AST sin `exec`) frente a salidas de un modelo pequeno de codigo.
- Investigacion sobre brechas de datos (data ceilings): la traza de rondas publicada permite reproducir experimentos sobre tamano de dataset, curacion de ejemplos y recompensas con compuertas.

## Benchmarks y rendimiento
| Prueba | Tamano | Precision |
|---|---|---|
| GSM8K test | 1.319 preguntas | 69,90% |
| SVAMP | 1.000 | 77,00% |
| ASDiv | 2.084 preguntas de respuesta numerica | 78,74% |

Otros puntos de referencia documentados en la model card (mismo protocolo, checkpoint con mejor resultado):

| Variante | Formato | GSM8K test |
|---|---|---|
| SFT texto (baseline) | steps | 3,26% |
| Mejor ronda 4 con calculadora | calc | 11,83% |
| TinyGSM SFT (9,7 M) | program | 61,33% |
| TinyGSM SFT + GRPO (1e-5) | program | 68,61% |
| TinyGSM SFT + GRPO (3e-5) | program | 69,90% |

No se han publicado comparativas con modelos de referencia en la informacion disponible. La model card indica ademas que el razonamiento general se degrada y que la evaluacion zero-shot de opcion multiple con probabilidad ajustada por longitud ofrece resultados inferiores al nivel de referencia (la tabla aparece truncada en la informacion proporcionada).

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 0,27 GB para los pesos (134,5 M parametros) mas activaciones y cache KV para 256 tokens generados; el total cabe holgadamente en cualquier GPU de consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas GTX 1650, RTX 3050, RTX 4090, A100 y H100; el modelo tambien corre en CPU.
- Cabe en GPU de consumo en cualquier formato razonable; el repositorio ocupa 1,1 GB por los artefactos adicionales, pero los pesos son muy pequenos.
- Opciones de despliegue: `transformers` nativo (probado por el autor), text-generation-inference segun el tag `text-generation-inference` y endpoints compatibles; no se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de ejecucion segura: usar el parser `pycode.py` del repositorio, que interpreta el AST y admite solo numeros, listas, control de flujo, aritmetica y operadores matematicos basicos; no ejecutar la salida con `exec` o `eval`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-GSM8K | 134,5 M | no disponible (base: 2.048) | 69,90% | Apache 2.0 | Hugging Face, repositorio con codigo y blog |
| SmolLM2-135M (base) | 135 M | 2.048 | no disponible | Apache 2.0 | Hugging Face |
| TinyGSM / modelos de program-of-thought (otros) | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de comparacion con alternativas de la misma categoria no estan publicados en la informacion proporcionada; la model card menciona que la mayoria de recetas publicas de RL se centran en modelos de 7B a 70B.

## Limitaciones y advertencias
- El modelo no es conversacional: necesita el formato exacto `Question: ...\nAnswer:` y decodificacion codiciosa para reproducir los resultados.
- El razonamiento general se degrada tras el ajuste; la model card advierte de un rendimiento inferior en tareas de opcion multiple ajustada por longitud.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- El codigo generado debe interpretarse siempre con un sandbox de AST (como `pycode.py`); ejecutarlo con `eval` o `exec` es peligroso.
- La precision depende de la ejecucion del programa generado; cualquier fallo en el interprete o en operaciones no soportadas por el parser se traduce en error.
- La model card no documenta sesgos especificos, pero al derivar de SmolLM2-135M hereda los sesgos del corpus de preentrenamiento.
- Solo se publica un checkpoint (el mejor en GSM8K); los demas no estan disponibles para reproducir el proceso completo.
- Licencia Apache 2.0 permite uso comercial, pero no se han publicado evaluaciones de robustez fuera de los tres conjuntos aritmeticos.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/Yash03813/SmolLM2-135M-GSM8K
- Blog post del autor: https://yash-kumar-tech.github.io/blog/2026-12-smol-lm-gsm8k/
- Codigo del proyecto: https://github.com/Yash-Kumar-tech/SmolLM2-135M-GSM8K
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset TinyGSM: https://huggingface.co/datasets/TinyGSM/TinyGSM
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
