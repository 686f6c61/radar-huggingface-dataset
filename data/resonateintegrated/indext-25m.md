# ResonateIntegrated/InDEXt-25M

## Resumen

InDEXt-25M es un modelo de lenguaje compacto de 25 millones de parametros desarrollado por ResonateIntegrated, disenado especificamente para ejecutarse de forma local en telefonos moviles y dispositivos con recursos limitados, sin necesidad de conexion a internet. Forma parte de la familia InDEX Transformer y se apoya en el motor de inferencia propio InDEX-Transformer.C, una implementacion en C99 con aceleracion SIMD mediante ARM NEON.

El modelo se distribuye en formatos nativos IDXT (IDX2 mas un tokenizer.json externo) y GGUF, con multiples niveles de cuantizacion que van desde 4 bits hasta 16 bits en coma flotante, lo que permite ajustar el equilibrio entre calidad, velocidad y consumo de RAM segun el dispositivo. Su enfoque es claramente mobile-first: prioriza el despliegue offline en Android sobre el rendimiento en tareas complejas de razonamiento.

Por su tamano (25M de parametros), se situa en la categoria de modelos ultraligeros, muy por debajo de los modelos de miles de millones de parametros. Esto lo hace adecuado para tareas acotadas de generacion de texto y experimentacion embebida, pero no para razonamiento complejo, codigo o matemáticas avanzadas. La licencia es unlicense (dominio publico), lo que elimina restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia InDEX Transformer) |
| Parametros totales | 25M (segun el identificador del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_1, Q5_0, Q5_1, Q8_0, F16, BF16; el motor soporta ademas Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, F32 |
| Idiomas soportados | no disponible |
| Licencia | unlicense (dominio publico) |
| Formato de pesos | IDXT (IDX2 + tokenizer.json externo) y GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que InDEXt-25M pertenece a la familia InDEX Transformer, con una arquitectura de tipo transformer. El motor de inferencia asociado, InDEX-Transformer.C, es una implementacion pura en C99 con aceleracion ARM NEON SIMD, compatible con las ABI armeabi-v7a y armeabi. El motor soporta un amplio conjunto de tipos de datos para pesos (F32, F16, BF16, Q4_0, Q4_1, Q5_0, Q5_1, Q8_0, Q2_K, Q3_K, Q4_K, Q5_K, Q6_K) y permite configurar la cache KV en FP32, FP16, Q8_0 o Q4_0.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas mas alla del motor de inferencia. El motor destaca por su ejecucion multihilo persistente y por soportar carga mediante mmap de copia cero o mediante buffer en RAM, lo que reduce el consumo de memoria en dispositivos moviles.

## Capacidades

- Generacion de texto offline en dispositivos moviles, sin conexion a internet.
- Ejecucion local en Android mediante la aplicacion InDEXt Loader.
- Soporte de multiples niveles de cuantizacion para adaptarse a la RAM y CPU del dispositivo.
- Cache KV configurable (FP32, FP16, Q8_0, Q4_0) para gestionar el consumo de memoria.
- Carga mediante mmap de copia cero o buffer en RAM.
- Aceleracion SIMD ARM NEON en arquitecturas de 32 y 64 bits.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Asistentes de texto embebidos en aplicaciones Android: el modelo puede generar respuestas de texto cortas de forma completamente offline, sin depender de servicios en la nube, gracias a su tamano de 25M de parametros y a la integracion con el motor InDEX-Transformer.C.
- Prototipado de aplicaciones LLM en moviles: desarrolladores que quieran experimentar con inferencia local pueden usar el modelo con la aplicacion InDEXt Loader para validar flujos de generacion de texto antes de escalar a modelos mayores.
- Autocompletado y sugerencias de texto en teclados o formularios: con cuantizacion Q4_0 o Q4_1, el modelo cabe en dispositivos de 32 bits con poca RAM, lo que lo hace apto para sugerencias de texto de baja latencia.
- Demos educativas de inferencia LLM en el dispositivo: util para ensenar como funciona un transformer cuantizado y como se ejecuta en hardware movil sin conexion.
- Procesamiento de texto en entornos sin conectividad: escenarios de campo, entornos aislados o dispositivos sin red donde se requiera generar o transformar texto de forma local.
- Pruebas de integracion del motor InDEX-Transformer.C: el modelo sirve como referencia para validar el soporte de los distintos formatos de cuantizacion y de la cache KV en el motor.
- Aplicaciones de bajo consumo en segundo plano: la ejecucion multihilo persistente y la carga por mmap permiten mantener el modelo cargado con un consumo de memoria controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,2 GB; con cuantizacion Q4_0 o Q4_1 el modelo es apto para telefonos de 32 bits con poca RAM. El consumo exacto depende de la cuantizacion y del modo de cache KV elegido.
- GPU recomendadas: no aplica; el motor esta disenado para CPU con aceleracion ARM NEON (armeabi-v7a y armeabi).
- Cabe en GPU consumer: no disponible (el objetivo es CPU movil, no GPU de escritorio).
- Opciones de despliegue: aplicacion InDEXt Loader para Android; motor InDEX-Transformer.C. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables de otros modelos de 25M de parametros en la informacion proporcionada. Se indica "no disponible" para los campos de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| InDEXt-25M | 25M | no disponible | unlicense | IDXT, GGUF | Movil/offline |
| Alternativas de 25M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Con 25M de parametros, la capacidad de razonamiento, codigo y matematicas es muy limitada; no es adecuado para tareas complejas.
- No se ha publicado informacion sobre sesgos, datos de entrenamiento ni evaluaciones de calidad, por lo que el riesgo de alucinacion y de respuestas incorrectas es alto y no esta caracterizado.
- La longitud de contexto no esta documentada; no se debe asumir una ventana amplia.
- Los idiomas soportados no estan documentados; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Aunque la licencia es unlicense (dominio publico), conviene verificar la procedencia de los datos de entrenamiento antes de un uso comercial.
- El modelo depende del motor InDEX-Transformer.C y de la aplicacion InDEXt Loader; el ecosistema es muy reciente (repo creado en 2026) y con pocas descargas (8) y likes (0), lo que implica poca validacion por parte de la comunidad.
- No hay soporte documentado para tool calling, agentes ni despliegue en servidores con vLLM o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ResonateIntegrated/InDEXt-25M
- Aplicacion Android y motor: https://github.com/Workstation5495/InDEXt-Loader-Android-App/
