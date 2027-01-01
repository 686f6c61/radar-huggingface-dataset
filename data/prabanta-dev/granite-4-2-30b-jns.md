# prabanta-dev/granite-4.2-30b-JNS

## Resumen

`prabanta-dev/granite-4.2-30b-JNS` es una conversion del modelo IBM Granite 4.2 de 30.000 millones de parametros al formato JNS, el formato de pesos propio del motor de inferencia Janas-LLM, escrito en C y orientado a equipos convencionales con o sin GPU. El modelo no ha sido reentrenado ni podado: el archivo JNS es una reescritura del GGUF cuantizado Q4_K_M publicado por IBM (`ibm-granite/granite-4.2-30b-GGUF`), con los metadatos trasladados, de modo que el comportamiento numerico coincide con el de llama.cpp sobre los mismos pesos.

La relevancia de esta ficha es acotada: el artefacto solo lo lee Janas-LLM, una implementacion en C del proyecto Janas, y su interes practico esta en habilitar inferencia local en CPU, GPU o NPU (Intel Core Ultra, Arc GPU, AI Boost NPU) sin depender del ecosistema GGUF habitual. La model card documenta unicamente verificaciones de correccion numerica frente a llama.cpp, no mediciones de velocidad ni resultados de benchmarks de calidad.

El repositorio ocupa 17,7 GB, contiene un unico archivo de pesos y declara licencia Apache 2.0, heredada del modelo original de IBM. No se han publicado idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Granite (transformer; familia `granite` segun la model card) |
| Parametros totales | 30B (30000 millones, segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida; los pesos provienen del GGUF `granite-4.2-30b-Q4_K_M.gguf` de IBM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato propietario de Janas-LLM); convertible desde GGUF mediante `gguf2jns` |

## Arquitectura y entrenamiento

El artefacto es una conversion de formato, no un modelo entrenado por el autor del repositorio. La model card indica explicitamente que no se reentreno ni se podo nada: el archivo `granite-4.2-30b-q4km.jns` (17,72 GB, SHA-256 `162b38dc746f8a4e35e2b7fb53f3b558f345e9f56836edf7ab4111569486f90d`) procede de `granite-4.2-30b-Q4_K_M.gguf` (SHA-256 `f299dace85d77ee0e24ca0b6720bd211b1f4cd1f65b9c0a2111e79692e29c9be`, revision `b9528693`) y se reescribe con la herramienta `gguf2jns` en el orden de lectura de Janas-LLM, conservando los metadatos.

La arquitectura declarada es `granite`, leida por la rama `develop` de Janas a partir de la siguiente version. La model card no detalla numero de capas, dimensiones, datos de entrenamiento, volumen de tokens, composicion del dataset ni metodos de alineacion (RLHF, DPO); esos datos corresponden al modelo base `ibm-granite/granite-4.2-30b` y no se reproducen en la informacion disponible.

La innovacion tecnica documentada es de verificacion, no de arquitectura: Janas-LLM reproduce los logits de llama.cpp (commit `4ce0974e7`) sobre el mismo GGUF. Sobre una conversacion de 300 tokens, el token mas probable coincide con el de llama.cpp en 293 posiciones; en bloques de 64 tokens, 253 de 256 en CPU y GPU, y 251 de 256 con NPU en FP16. Todas las divergencias en CPU corresponden a empates en los que los dos tokens mas probables de llama.cpp estan a menos de 0,31 de logit. El tokenizador coincide en 1085 de 1085 tokens en tres pruebas: la conversacion, un texto con nueve sistemas de escritura, emoji y rachas de espacios, y otro con marcas combinantes, joiners y contracciones. El interprete de plantillas de chat reproduce el resultado de Jinja2 en 36 de 36 conversaciones.

## Capacidades

- Generacion de texto en formato de chat, con plantilla de chat propia emulada por el interprete de Janas.
- Razonamiento bajo peticion, con etiquetas think.
- Llamada a herramientas mediante notacion XML propia de Granite.
- Conversaciones multi-turno (se validaron conversaciones de 300 tokens como referencia; la longitud maxima de contexto no se indica).
- Tokenizacion robusta en multiples sistemas de escritura, emoji, marcas combinantes, joiners y contracciones.
- Ejecucion en CPU, GPU (productos de bloques) y NPU (FP16), incluyendo GPU y NPU combinados.
- No se documentan capacidades de vision, audio, agentes de multiples pasos ni generacion de codigo en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles sin GPU dedicada: el formato JNS esta pensado para CPU y la verificacion se realizo en un Intel Core Ultra 9 185H con 16500 MiB de cache y 32 GB de memoria, perfil habitual en equipos de desarrollo.
- Ejecucion hibrida CPU, Arc GPU y AI Boost NPU: la model card valida las tres rutas y la combinacion GPU mas NPU, util para repartir capas de los feed-forward entre aceleradores.
- Despliegue dentro del proyecto Janas: unica aplicacion posible del archivo tal cual, ya que solo Janas-LLM lee el formato JNS.
- Canalizacion de llamadas a herramientas en notacion XML: util para integrar el modelo en un orquestador que ya consuma la salida de Granite sin adaptador adicional.
- Asistentes conversacionales con paso a razonamiento opcional: las etiquetas think permiten activar modos de razonamiento bajo peticion dentro del mismo peso cuantizado.
- Referencia numerica para desarrollo de motores: el mismo artefacto sirve para comparar logits de una implementacion nueva (JNS) contra llama.cpp, con criterios de empate ya documentados.
- Prototipado sobre\\sistemas de escritura no latina: el tokenizador validado con nueve sistemas de escritura, emoji y marcas combinantes reduce el riesgo de errores de segmentacion en textos heterogeneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo informa de coincidencias de tokens y logits frente a llama.cpp (293 de 300 tokens y 253 de 256 en bloques de 64), sin metricas de velocidad, latencia ni throughput.

## Requisitos de hardware

- Peso del archivo: 17,72 GB en cuantizacion Q4_K_M (JNS).
- Feed-forwards en memoria: 15,6 GB segun la model card; la verificacion se ejecuto con una cache de 16500 MiB en una maquina de 32 GB.
- GPU recomendadas: la model card solo cita la Arc GPU integrada en Intel Core Ultra 9 185H. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: encaja en tarjetas con al menos 18-20 GB de VRAM (RTX 4090, RTX 3090), segun el peso del archivo; no hay confirmacion en la informacion disponible.
- Aceleracion: CPU, GPU y NPU (FP16) validadas, bajo control de Janas-LLM.
- Opciones de despliegue: exclusivamente Janas-LLM (rama `develop` requerida); no compatible con la version actual de Janas y Brebus (2026-12-28) ni anteriores.
- Latencia y throughput: no se han medido; la model card lo declara explicitamente.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Tamano | Licencia | Motor de ejecucion |
|---|---|---|---|---|---|
| prabanta-dev/granite-4.2-30b-JNS | JNS | Q4_K_M | 17,72 GB | Apache 2.0 | Janas-LLM |
| ibm-granite/granite-4.2-30b-GGUF | GGUF | Q4_K_M | equivalente | Apache 2.0 | llama.cpp, Ollama, vLLM |
| ibm-granite/granite-4.2-30b | safetensors (presumible) | pesos originales | no disponible | Apache 2.0 | transformers, vLLM, TGI |
| Granite 4.2 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de rendimiento ni de contexto en la informacion disponible para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Incompatibilidad de version: el formato de arquitectura `granite` solo se lee desde la siguiente version de Janas; hasta entonces exige compilar la rama `develop`.
- Exclusividad de motor: el archivo JNS solo lo lee Janas-LLM y no es intercambiable con llama.cpp, Ollama, vLLM ni TGI.
- Sin mediciones de rendimiento: no existen cifras de latencia ni de throughput; la model card solo verifica correccion numerica.
- Alucinacion y sesgo: no se aporta informacion sobre sesgos ni tasas de alucinacion del modelo base.
- Idiomas y contexto: no disponibles; no se puede confirmar cobertura multilingue ni longitud maxima de entrada.
- Restriccion de memoria: con los feed-forwards completos el modelo requiere unos 15,6 GB de cache en RAM o VRAM, por encima de muchas configuraciones domesticas.
- Licencias: los pesos son Apache 2.0, pero el motor Janas-LLM es GPL-3.0-or-later; la model card aclara que esa licencia no se aplica a los archivos de pesos, aunque el uso del binario si queda sujeto a GPL.
- Empates numericos: las divergencias frente a llama.cpp documentadas son empates de logit, no errores; cualquier evaluacion comparativa debe tenerlo en cuenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/granite-4.2-30b-JNS
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- GGUF original: https://huggingface.co/ibm-granite/granite-4.2-30b-GGUF
- Repositorio Janas: https://github.com/prabanta-dev/janas
- Rama develop de Janas: https://github.com/prabanta-dev/janas/tree/develop
