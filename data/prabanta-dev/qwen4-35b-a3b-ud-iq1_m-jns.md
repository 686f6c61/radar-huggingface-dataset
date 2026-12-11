# prabanta-dev/Qwen4-35B-A3B-UD-IQ1_M-JNS

## Resumen

Esta ficha describe una cuantizacion extrema del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Alibaba Cloud (Qwen). El repositorio lo publica el usuario prabanta-dev como una conversion al formato propietario JNS del motor de inferencia Janas-LLM, partiendo de la cuantizacion dinamica UD-IQ1_M de unsloth sobre el modelo base en GGUF. No se trata, por tanto, de un modelo nuevo, sino de una distribucion empaquetada para un motor concreto.

El objetivo declarado es ejecutar un modelo de aproximadamente 35.000 millones de parametros totales en la CPU de un portatil convencional, con solo 10,8 GB de memoria ocupada y velocidades de 95 tokens/s en prompt y 23,4 tokens/s en generacion (hasta 32,3 con los borradores de prediccion multi-token). Esto lo convierte en una opcion interesante para inferencia local en hardware sin GPU dedicada, a costa de una perdida de fidelidad considerable respecto a cuantizaciones mayores.

La relevancia actual reside en la tendencia hacia cuantizaciones de 1-2 bits para hacer viable el despliegue local de modelos grandes, y en la existencia de formatos y motores alternativos a llama.cpp (aqui, Janas-LLM con su formato JNS). El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con bloque de prediccion multi-token (MTP) |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | 3B (aproximado, segun el nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ1_M dinamica (expertos gate/up en IQ1_M, down en IQ2_XXS) |
| Idiomas soportados | no disponible (la model card menciona pruebas en C e italiano, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato de Janas-LLM); el base esta en GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que explica su bajo coste computacional relativo. Incluye un bloque de prediccion multi-token (MTP) que permite generar borradores de tokens y acelerar la decodificacion (decodificacion especulativa). La cuantizacion UD-IQ1_M es dinamica: unsloth asigna tipos distintos por tensor (IQ1_M para gate y up de los expertos, IQ2_XXS para down).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card de esta distribucion no los detalla. La innovacion tecnica destacable de esta publicacion no es el entrenamiento, sino el empaquetado: la conversion mediante `gguf2jns` preserva el tipo elegido por unsloth para cada tensor y escribe el bloque MTP en un fichero separado que el motor localiza automaticamente. Los ficheros solo los lee Janas-LLM, en CPU, GPU (Vulkan y Metal) y NPU de Intel.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B (no verificados en esta cuantizacion).
- Decodificacion especulativa mediante bloque MTP: genera borradores que aceleran la respuesta (hasta 32,3 tokens/s en modo greedy).
- Inferencia en CPU, GPU (Vulkan, Metal) y NPU de Intel, con seleccion automatica del dispositivo mas rapido.
- Soporte multilingue probable (se documentan pruebas en ingles/C e italiano), aunque sin lista oficial.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles sin GPU: el modelo cabe en 10,8 GB de memoria y funciona en una CPU Core Ultra 9 185H, lo que permite desplegar un modelo de 35B en equipos de desarrollo convencionales.
- Asistentes de codigo offline: al ser un modelo Qwen con capacidades de programacion, puede integrarse en editores o terminales que requieran privacidad total sin conexion.
- Procesamiento por lotes en servidores sin acelerador: con 23,4 tokens/s de generacion, es viable para tareas de resumen o clasificacion de documentos en CPU.
- Prototipado rapido de agentes conversacionales: la ventana de contexto no esta documentada, pero el bajo consumo de memoria permite multiples instancias en un mismo host.
- Educacion e investigacion: permite estudiar el comportamiento de cuantizaciones de 1 bit comparando la fidelidad de tokens frente a Q8_0 (450/512 posiciones coincidentes en codigo, 373/512 en prosa italiana).
- Despliegue en dispositivos con NPU Intel: el motor Janas-LLM soporta NPU, lo que abre la puerta a equipos de bajo consumo energetico.
- Pruebas de motores alternativos: util para evaluar Janas-LLM frente a llama.cpp en terminos de velocidad y fidelidad.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones del propio autor sobre CPU (Core Ultra 9 185H, 32 GB DDR5-5600, Linux, 11 de diciembre de 2026), comparando con llama.cpp Q8_0 como referencia:

| Metrica (512 tokens, solo CPU) | UD-IQ1_M | GSQ-RCO IQ3_XXS | Janas Q4_K_M |
|---|---:|---:|---:|
| Coincidencia de token mas probable, C (dos textos) | 450, 452 | 445, 467 | 480 (primer texto) |
| Coincidencia de token mas probable, prosa italiana (dos textos) | 373, 371 | 387, 396 | 428 (primer texto) |
| janas-bench: prompt / respuesta (tokens/s) | 95,0 / 23,4 | no disponible | no disponible |
| Respuesta con borradores MTP, greedy / muestreo (tokens/s) | 32,3 / 27,5 | no disponible | no disponible |
| Tamano de fichero | 21,9 GB | 36,8 GB | 32,9 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: 10,8 GB ocupados en inferencia segun el autor; el fichero pesa 21,9 GB, por lo que se recomienda al menos 24-32 GB de RAM para cargarlo con holgura.
- CPU: probado en Intel Core Ultra 9 185H con 32 GB DDR5-5600; cualquier CPU moderna de 8 nucleos o mas deberia funcionar.
- GPU: soporte Vulkan y Metal (Apple Silicon); no se especifican modelos concretos ni VRAM requerida.
- NPU: soporte para NPU de Intel.
- Cabe en GPU de consumo: no confirmado; el tamano del fichero (21,9 GB) excede la VRAM de muchas GPU consumer, aunque la carga en memoria unificada (Apple Silicon) podria ser viable.
- Despliegue: exclusivamente mediante Janas-LLM (motor en C, GPL-3.0-or-later) o la app Brebus; no es compatible con llama.cpp, vLLM, Ollama ni TGI en su formato JNS.
- Latencia y throughput: 95 tokens/s de prompt y 23,4-32,3 tokens/s de generacion en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Esta ficha (Qwen4-35B-A3B UD-IQ1_M JNS) | 35B totales / 3B activos | no disponible | IQ1_M | Apache 2.0 | JNS |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B / 3B | no disponible | varias GGUF | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-GSQ-RCO-JNS | 35B / 3B | no disponible | IQ3_XXS | Apache 2.0 | JNS |
| Qwen4-35B-A3B-JNS (Q4_K_M) | 35B / 3B | no disponible | Q4_K_M | Apache 2.0 | JNS |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de modelos de otros fabricantes con los que contrastar.

## Limitaciones y advertencias

- Cuantizacion de 1 bit: la fidelidad es limitada; solo coincide el token mas probable en 450/512 posiciones en codigo y 373/512 en prosa italiana frente a Q8_0, lo que implica degradacion en tareas sensibles.
- Compatibilidad restringida: los ficheros solo los lee Janas-LLM, un motor propietario del autor; no funcionan en llama.cpp, Ollama, vLLM ni TGI.
- Idiomas: no se declara lista oficial; las pruebas se limitan a codigo y prosa italiana.
- Contexto: no documentado, lo que impide planificar usos con ventanas largas.
- Soporte de tool calling y agentes: no confirmado en esta distribucion.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio no esta respaldado por Alibaba Cloud ni por unsloth; el motor Janas es GPL-3.0-or-later, lo que puede afectar a la distribucion combinada.
- Madurez: cero descargas y cero likes; creado y actualizado en diciembre de 2026, sin validacion externa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y agravado por la cuantizacion extrema; no hay evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/Qwen4-35B-A3B-UD-IQ1_M-JNS
- Modelo base en GGUF (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante GSQ-RCO IQ3_XXS: https://huggingface.co/prabanta-dev/Qwen4-35B-A3B-GSQ-RCO-JNS
- Variante Q4_K_M: https://huggingface.co/prabanta-dev/Qwen4-35B-A3B-JNS
- Repositorio original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Janas-LLM: https://github.com/prabanta-dev/janas
- Releases de Janas-LLM: https://github.com/prabanta-dev/janas/releases/latest
- App Brebus: https://github.com/prabanta-dev/brebus/releases/latest
