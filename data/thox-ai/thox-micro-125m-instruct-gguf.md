# Thox-ai/thox-micro-125m-instruct-GGUF

## Resumen

thox-micro-125m-instruct-GGUF es la distribucion en formato GGUF del modelo Thox-ai/thox-micro-125m-instruct, un modelo de lenguaje de 123,6 millones de parametros desarrollado por THOX.ai LLC y entrenado desde cero (sin modelo base externo) como parte de su linea de investigacion de modelos pequenos. Su proposito no es actuar como asistente general, sino como "respondedor de rol de dispositivo" (device-role responder): responde a consultas sobre identidad, estado y localidad de datos dentro del ecosistema THOX de hardware propio, derivando las peticiones generales a un modelo mayor.

El repositorio contiene tres builds GGUF (Q4_0, Q4_K_M y F16) pensados para inferencia local en dispositivos de borde, con Q4_0 como objetivo principal porque la dimension FFN de 2048 se divide limpiamente en bloques Q4_0. La licencia es Apache-2.0 y el unico idioma declarado es el ingles. El modelo emplea plantilla de chat ChatML y esta disenado para ejecutarse con llama.cpp u Ollama en hardware de gama baja.

La relevancia de esta ficha es acotada: se trata de un modelo muy pequeno, especializado y con evaluacion limitada (no validado aun en el hardware objetivo y sin resultados de benchmarks publicados). Resulta util como referencia de despliegue edge-first y de integracion con llama.cpp, no como alternativa a modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (entrenado desde cero; detalles de capas y atencion no disponibles) |
| Parametros totales | 123.587.328 (123,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (Copyright (c) 2026 THOX.ai LLC) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only entrenado desde cero por THOX, sin uso de un modelo base externo, dentro de su linea de investigacion de modelos pequenos. La model card no detalla el numero de capas, cabezas de atencion, dimension de embedding ni la funcion de activacion; solo se confirma que la dimension de la capa feed-forward es 2048, dato que el autor usa para justificar la eleccion de Q4_0 como cuantizacion objetivo (2048 se divide limpiamente en bloques Q4_0). Tampoco se especifica la longitud de contexto ni la composicion exacta del corpus de entrenamiento.

El ajuste de instrucciones emplea el formato ChatML, con `<|im_start|>` y `<|im_end|>` como delimitadores. Los tokens de ChatML reutilizan filas de vocabulario no usadas, por lo que los ficheros GGUF ocupan lo mismo que los del modelo base sin ajustar. Los metadatos embebidos fijan `tokenizer.ggml.eos_token_id = 50258` (`<|im_end|>`), `padding_token_id = 50258` y la plantilla de chat ChatML; tanto `<|endoftext|>` como `<|im_end|>` actuan como tokens de fin de generacion. No se documenta el uso de RLHF, DPO ni de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Respuestas de identidad de dispositivo: que modelo se esta ejecutando y en que hardware.
- Respuestas sobre estado del dispositivo dentro del ecosistema THOX.
- Respuestas sobre localidad de datos (si la informacion sale o no del dispositivo).
- Enrutamiento implicito de peticiones generales hacia un modelo mayor (segun el uso previsto declarado).
- Ejecucion local en dispositivos de borde mediante llama.cpp y Ollama.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma documentada.
- No dispone de modo thinking, vision ni audio.
- Multilingue: no; solo ingles.

## Casos de uso

- Respuesta de identidad en dispositivos THOX: el modelo contesta preguntas del tipo "que modelo eres" o "en que hardware corro", adecuado porque su ajuste se centra en ese rol concreto y su huella de 81 MB permite tenerlo residente de forma permanente.
- Verificacion de localidad de datos: responde a consultas sobre si la informacion abandona el dispositivo, un caso de uso de privacidad local-first que encaja con su entrenamiento especifico y con el eslogan del producto.
- Enrutador de intenciones en el borde: al ser un modelo de 123 M y ~450 tok/s en decodificacion, puede clasificar rapidamente si una peticion es de rol de dispositivo o debe derivarse a un modelo mayor, reduciendo el coste de inferencia en la nube.
- Mensajes de estado en asistentes embebidos: generar respuestas cortas y deterministas (temperatura 0) sobre el estado del sistema en interfaces de voz o texto de dispositivos con poca memoria.
- Pruebas de integracion de llama.cpp: servir como modelo de referencia minimo para validar pipelines de CI que comprueban plantillas ChatML, metadatos de tokenizador y compatibilidad con `llama-server --jinja`.
- Demostraciones de IA local-first: ilustrar en talleres o articulos como se despliega un modelo desde cero en hardware de 4 GB de RAM sin dependencia de servicios externos.
- Evaluacion de cuantizacion en hardware limitado: comparar Q4_0 frente a Q4_K_M y F16 en terminos de calidad y memoria en dispositivos con presupuesto de 2 a 10 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de evaluacion aportada por el autor es de rendimiento en inferencia, medida en una maquina host (no en el hardware objetivo):

| Metrica | Valor | Condiciones |
|---|---|---|
| Memoria pico (RSS) | 191 MB | Q4_0, maquina host |
| Velocidad de decodificacion | ~450 tok/s | Q4_0, maquina host |
| Paradas limpias | 7 de 7 | Con su prompt de sistema |
| Validacion en hardware objetivo | No realizada | — |
| Resultado THOX GATE49 | No publicado | — |

## Requisitos de hardware

- VRAM/RAM estimada: Q4_0 ocupa 81.319.136 bytes (~0,08 GB) en disco; Q4_K_M 84.664.544 bytes (~0,08 GB); F16 248.988.128 bytes (~0,23 GB). Con overhead de contexto, el consumo pico medido en Q4_0 es de 191 MB de RSS.
- GPU recomendadas: no se requieren GPU; el modelo esta pensado para CPU en dispositivos de borde. Cualquier GPU consumer (por ejemplo, RTX 4090) lo ejecuta sobradamente, pero no aporta ventaja significativa frente a CPU.
- Cabe en cualquier GPU consumer y en practicamente cualquier SoC: el autor lo declara compatible con ThoxAir (presupuesto de 2 GB), ThoxMini y ThoxClip (7 GB), ThoxUltra (10 GB) y ThoxKey (host con 4 GB o mas de RAM).
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-server --jinja`), Ollama (`ollama run hf.co/Thox-ai/thox-micro-125m-instruct-GGUF:Q4_K_M`). Compatible con endpoints.
- Latencia y throughput: ~450 tok/s de decodificacion en Q4_0 sobre maquina host. No hay datos de latencia en el dispositivo objetivo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de informacion sobre modelos comparables en la documentacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, los modelos de la misma franja de parametros (aproximadamente 100-150 M) suelen emplear arquitecturas transformer con contextos de 2K a 8K tokens y licencias permisivas, pero no se confirma ninguno de estos datos para las alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| thox-micro-125m-instruct-GGUF | 123,6 M | No disponible | Apache-2.0 | Hugging Face, Ollama |
| Alternativas de ~100-150 M | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un asistente general: el autor excluye explicitamente chat general, QA factual, aritmetica, codigo y cualquier uso critico para la seguridad.
- Existe un problema conocido de condicionamiento por prompt de sistema, documentado en la model card del repositorio base; conviene revisarlo antes de desplegarlo.
- La cuantizacion intercambia precision por tamano; Q4_0 y Q4_K_M pueden degradar respuestas frente a F16.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No se ha validado en el hardware objetivo, solo en una maquina host.
- No hay resultados de benchmarks publicados, por lo que la calidad real del modelo es dificil de evaluar.
- Riesgo de alucinacion inherente a un modelo de 123 M entrenado desde cero con corpus no documentado.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero al ser un respondedor de rol de dispositivo, su utilidad comercial fuera del ecosistema THOX es muy limitada.
- La longitud de contexto no esta especificada, lo que impide planificar conversaciones multi-turno largas.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Thox-ai/thox-micro-125m-instruct-GGUF
- Modelo base: https://huggingface.co/Thox-ai/thox-micro-125m-instruct
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Sitio web de THOX: https://www.thox.ai
