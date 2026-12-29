# Son-Of-Zeus/iksha-local

## Resumen

iksha-local es un modelo derivado de Sarvam-1, publicado por el usuario Son-Of-Zeus en Hugging Face, orientado a la expansion de iniciales en ingles a frases completas dentro de un flujo de escritura por seguimiento ocular (eye-gaze typing). El autor parte del modelo base sarvamai/sarvam-1, lo ajusta con ejemplos de escritura por mirada en ingles y posteriormente lo cuantiza a GGUF Q4_K_M para inferencia en navegador mediante llama.cpp.

El modelo tiene 2.525.087.744 parametros segun los metadatos del Hub y se distribuye como un unico archivo de 1,55 GB en cuantizacion Q4_K_M. Es un derivado modificado de Sarvam-1 y no un producto oficial de Sarvam AI. Su relevancia es acotada: resuelve una tarea muy especifica (autocompletado de iniciales para interfaces de accesibilidad) y su interes principal es como ejemplo de flujo completo de fine-tuning y cuantizacion para despliegue local.

La licencia es la Sarvam AI Research License, que restringe el uso a fines no comerciales y de investigacion salvo permiso escrito de Sarvam AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de sarvamai/sarvam-1) |
| Parametros totales | 2.525.087.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | sarvam-ai-research-license (uso no comercial y de investigacion) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se sabe que deriva de sarvamai/sarvam-1, que el autor ha realizado un fine-tuning sobre ejemplos de escritura por seguimiento ocular en ingles (eye-gaze typing) y que el resultado se ha cuantizado a Q4_K_M para inferencia en navegador con llama.cpp. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion practica del artefacto es el empaquetado: un unico GGUF de 1,55 GB, etiquetado con la marca "aac" y compatible con endpoints, pensado para ejecutarse en el cliente sin infraestructura de servidor. No hay informacion sobre tecnicas de decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de texto en ingles orientada a la expansion de iniciales en frases completas.
- Conversacion de un solo turno o multi-turno segun el formato de chat del modelo base (etiqueta "conversational").
- Inferencia local en navegador mediante llama.cpp y el formato GGUF.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No entrenado para hindi, tamil ni otros idiomas presentes en la aplicacion Iksha.

## Casos de uso

- Escritura asistida por seguimiento ocular: el modelo recibe iniciales o abreviaturas generadas por un sistema de eye-gaze y las expande a frases en ingles, reduciendo el numero de fijaciones necesarias para completar un mensaje.
- Interfaces de accesibilidad en navegador: al ser un GGUF Q4_K_M de 1,55 GB, puede cargarse en el cliente y ejecutarse sin enviar datos del usuario a un servidor, lo que resulta adecuado para usuarios con movilidad reducida que requieren privacidad.
- Prototipado de autocompletado predictivo: util como base para experimentos de expansion de texto abreviado en teclados virtuales y sistemas AAC (comunicacion aumentativa y alternativa).
- Investigacion en HCI: permite reproducir y comparar el comportamiento de un modelo ajustado especificamente a datos de eye-gaze typing frente al modelo base Sarvam-1.
- Evaluacion de pipelines de cuantizacion: sirve como caso practico para medir la degradacion de calidad al pasar de pesos completos a Q4_K_M en una tarea de generacion corta.
- Despliegue en entornos sin GPU: al caber en CPU y en memoria de un portatil convencional, es viable para demos locales y pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6-2 GB con Q4_K_M, incluyendo overhead de contexto.
- GPU recomendadas: no se especifican; el modelo esta pensado para inferencia en navegador y CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.), y tambien en CPU.
- Opciones de despliegue: llama.cpp, llama-cpp-python, bindings WebAssembly/WebGPU de llama.cpp para navegador, Ollama (previa conversion o importacion del GGUF) y servidores compatibles con la API de llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| iksha-local | 2.525.087.744 | no disponible | en | Sarvam AI Research License | GGUF Q4_K_M |
| sarvamai/sarvam-1 | no disponible | no disponible | no disponible | Sarvam AI Research License | no disponible |
| Modelos de autocompletado tipo T5-small/GPT-2 small | ~60-125 M | 512-1024 | multilingue | MIT/Apache-2.0 en muchos casos | safetensors, GGUF |

La comparativa con alternativas de la misma tarea (expansion de iniciales para AAC) no esta disponible en la informacion proporcionada. Frente al modelo base Sarvam-1, iksha-local anade el ajuste especifico a eye-gaze typing y el empaquetado GGUF, pero hereda su licencia restrictiva.

## Limitaciones y advertencias

- Licencia Sarvam AI Research License: uso limitado a fines no comerciales y de investigacion salvo permiso escrito de Sarvam AI. No es apta para productos comerciales sin autorizacion.
- Solo ingles: no fue entrenado para hindi, tamil ni otros idiomas de la aplicacion Iksha.
- Es un derivado no oficial: no es un producto de Sarvam AI y no cuenta con su respaldo.
- Riesgo de alucinacion: como modelo generativo de ~2,5 mil millones de parametros cuantizado a 4 bits, puede producir expansiones plausibles pero incorrectas de las iniciales.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; no se han publicado evaluaciones de esa degradacion.
- No hay informacion sobre sesgos, contexto maximo ni comportamiento en dominios fuera del eye-gaze typing.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no existe evidencia publica de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Son-Of-Zeus/iksha-local
- Modelo base: https://huggingface.co/sarvamai/sarvam-1
- Licencia (referenciada en la model card): LICENSE.md dentro del repositorio del modelo
