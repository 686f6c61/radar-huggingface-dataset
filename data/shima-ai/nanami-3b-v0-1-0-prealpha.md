# shima-ai/Nanami-3B-v0.1.0-prealpha

## Resumen

Nanami-3B-v0.1.0-prealpha es un modelo de generacion de texto de aproximadamente 3.000 millones de parametros publicado por shima-ai bajo licencia Apache 2.0. Deriva del checkpoint alfiwillianz/Nanbeige4.3-3B-Abliterated, de la familia Nanbeige, y se distribuye en formato safetensors y GGUF con codigo personalizado (custom_code) para su carga en transformers. El modelo esta etiquetado como pre-alpha, lo que indica que se trata de una version temprana de investigacion y no de un artefacto estabilizado para produccion.

La propuesta tecnica de Nanami gira en torno a cuatro mecanismos declarados en sus etiquetas: deep equilibrium (DEQ), early-exit, looped-transformer y compresion de la cache KV. Es decir, el autor experimenta con arquitecturas de profundidad efectiva dinamica, en las que el numero de aplicaciones de los bloques puede variar por token, y con estrategias de ahorro de memoria en la cache de atencion. Esto es relevante porque permite explorar inferencia adaptativa en un modelo de tamano contenido que, en principio, cabe en GPUs de consumo.

El modelo esta orientado a generacion de texto conversacional y declara soporte para ingles y chino. Cuenta con 344 descargas y ningun "like" en el momento de la consulta, y su repositorio ocupa 11,1 GB, un tamano coherente con la presencia de multiples formatos de pesos y no con los pesos de un unico checkpoint de 3B en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped-transformer), salida temprana (early-exit) y deep equilibrium (DEQ), segun las etiquetas del autor; detalles exactos no disponibles |
| Parametros totales | Aproximadamente 3B, segun el nombre del modelo; conteo exacto no disponible |
| Parametros activos | No disponible (no se declara como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explicita; se distribuyen pesos en GGUF, lo que permite cuantizacion posterior con llama.cpp |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Las etiquetas de la model card describen un diseno de tipo looped-transformer con mecanismos de deep equilibrium (DEQ) y early-exit: en lugar de aplicar una pila fija de capas, el modelo itera sobre un conjunto de bloques compartidos y puede detener el calculo antes de agotar el numero maximo de iteraciones segun la confianza de la representacion intermedia. La etiqueta kv-cache-compression indica que el modelo incorpora alguna forma de compresion de la cache de atencion, aunque la model card no publica la tasa de compresion ni el algoritmo empleado. El checkpoint exige custom_code, por lo que la implementacion de referencia no es la de un LlamaForCausalLM estandar.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras etapas de alineacion, ni la distribucion de profundidad efectiva entre tokens. El modelo base declarado es alfiwillianz/Nanbeige4.3-3B-Abliterated, un checkpoint de la familia Nanbeige cuya variante "Abliterated" sugiere un proceso de modificacion de pesos para retirar comportamientos de rechazo; los detalles de ese proceso no estan disponibles.

## Capacidades

- Generacion de texto en ingles y chino con estilo conversacional, segun las etiquetas del modelo.
- Razonamiento multi-paso de profundidad adaptativa, derivado del mecanismo de early-exit y DEQ declarado.
- Codigo y matematicas: capacidad plausible por el modelo base Nanbeige, pero no se aportan evaluaciones que la confirmen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (thinking): no se menciona en la model card; si existe, no esta documentado.

## Casos de uso

- Generacion de respuestas conversacionales en ingles y chino: el modelo esta etiquetado como "conversational" y puede integrarse en un chatbot de dominio acotado mediante un prompt de sistema, aunque su estado pre-alpha exige validacion previa.
- Investigacion sobre early-exit y DEQ: el modelo sirve como banco de pruebas para medir el ahorro de FLOPs y VRAM que aporta la parada anticipada frente a un transformer de profundidad fija, inspeccionando el numero de iteraciones ejecutadas por token.
- Evaluacion de compresion de cache KV: al incluir compresion de cache, es adecuado para estudiar la degradacion de calidad en conversaciones largas en funcion del factor de compresion aplicado.
- Prototipado de asistentes en local: con unos 3B de parametros y versiones GGUF, puede ejecutarse en una GPU de consumo o incluso en CPU para demos de baja concurrencia en ingles o chino.
- Clasificacion y extraccion de informacion con prompt: tareas de etiquetado de texto o extraccion de entidades en documentos en ingles y chino, siempre que se valide la consistencia de las salidas en la version pre-alpha.
- Generacion de datos sinteticos para destilacion: su perfil de parametros y la licencia Apache 2.0 facilitan generar corpus en ingles y chino para entrenar modelos mas pequenos, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo de 3B, cabria esperar del orden de 6-8 GB en FP16/BF16 y 2-3 GB en cuantizaciones de 4 bits, aunque el autor no publica estas cifras y el repo de 11,1 GB incluye varios formatos.
- GPU recomendadas: no disponibles. Por tamano, una RTX 4090 o una RTX 3090 en FP16 serian suficientes en teoria; una A100 o H100 solo tendria sentido para pruebas de rendimiento o lotes grandes.
- GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas en cuantizacion de 4 bits, y con 24 GB en BF16; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y Ollama mediante los pesos GGUF publicados; transformers con trust_remote_code obligatorio por el uso de custom_code. vLLM y TGI no estan confirmados como compatibles.
- Latencia y throughput: no disponibles. El mecanismo de early-exit puede reducir el coste medio por token, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanami-3B-v0.1.0-prealpha | ~3B | no disponible | Apache 2.0 | HF, safetensors y GGUF | pre-alpha, custom_code, early-exit y DEQ |
| Nanbeige4.3-3B-Abliterated | ~3B | no disponible | no disponible | HF | modelo base declarado |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community | HF, Ollama, vLLM | referencia estable para 3B en produccion |
| Qwen2.5 3B Instruct | 3,1B | 32K | Apache 2.0 | HF, Ollama, vLLM | alternativa Apache 2.0 con muy buen soporte multilingue |

La comparativa con Llama 3.2 3B y Qwen2.5 3B es puramente estructural: Nanami no publica benchmarks, por lo que no es posible situarlo en terminos de calidad relativa frente a estas alternativas.

## Limitaciones y advertencias

- Version pre-alpha: la API, los pesos y la estabilidad numerica pueden cambiar sin aviso, y no se recomendable usarlo en produccion sin una bateria de pruebas propia.
- Requiere custom_code: hay que confiar en el codigo remoto del repositorio (trust_remote_code), lo que implica revisar manualmente el codigo antes de ejecutarlo en entornos sensibles.
- Cobertura idiomatica limitada: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad, por lo que se debe asumir un riesgo habitual o superior en un checkpoint no alineado de forma documentada.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un checkpoint "Abliterated" conviene verificar las obligaciones de atribucion y la cadena de procedencia del modelo base.
- Deep equilibrium y early-exit: sin documentacion del numero de iteraciones maximas ni de los criterios de parada, el comportamiento puede variar entre ejecuciones y complicar la reproducibilidad de los resultados.
- Sin resultados de benchmarks ni datos de contexto: es imposible estimar su calidad frente a alternativas establecidas sin evaluarlo uno mismo.
- Sesgos: no hay analisis publicado sobre sesgos linguuisticos o culturales en ingles y chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shima-ai/Nanami-3B-v0.1.0-prealpha
- Modelo base declarado: https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated
- Repositorio y paper de Nanbeige: no disponibles en la informacion proporcionada
- Demo o blog del autor: no disponibles en la informacion proporcionada
