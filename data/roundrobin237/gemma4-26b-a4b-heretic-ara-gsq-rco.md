# RoundRobin237/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO

## Resumen

Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO es una cuantizacion mixta en formato GGUF del modelo Google Gemma 4 26B A4B IT, un transformer de tipo mixture-of-experts (MoE) con 25.233.142.046 parametros totales y aproximadamente 4.000 millones de parametros activos por token (segun la nomenclatura A4B del modelo base). Lo publica el usuario RoundRobin237 como derivado cuantizado, no como modelo original: parte del checkpoint oficial en BF16 de Google y aplica sobre el una modificacion de comportamiento conocida como Heretic ARA antes de cuantizar.

La relevancia de esta ficha esta en el pipeline de compresion: se ofrecen dos builds de precision mixta (IQ2_S a 2,75 BPW e IQ3_S a 3,44 BPW) que reducen un modelo de 25.000 millones de parametros a ficheros de 8,7 GB y 10,9 GB respectivamente, lo que permite ejecutarlo en hardware de consumo con llama.cpp u otros motores con soporte GGUF de Gemma 4. La cuantizacion combina una adaptacion local de GSQ (busqueda con Gumbel-Softmax para bloques de expertos de bajo bit) y una asignacion inspirada en RCO que elige formatos GGUF bajo un presupuesto fijo de bytes.

El modelo base resuelve generacion de texto conversacional y razonamiento multietapa, e incluye proyector de vision y cabezas MTP (multi-token prediction) para decodificacion especulativa, aunque estos componentes no forman parte de los GGUF de texto publicados aqui. La licencia declarada es Apache 2.0, heredada del modelo base de Google. No se dispone de datos de benchmarks ni de mediciones de tasa de rechazo para estas cuantizaciones concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), modelo base Gemma 4 26B A4B IT |
| Parametros totales | 25.233.142.046 |
| Parametros activos | aproximadamente 4.000 millones (denominacion A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (2,75 BPW medio) e IQ3_S (3,44 BPW medio); mezcla de IQ2_XXS, IQ2_XS, IQ2_S, Q2_0, Q3_K, IQ3_S, Q4_0, IQ4_NL, Q5_0, Q6_K, Q8_0, BF16 y F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes IQ2_S e IQ3_S) y safetensors empaquetados con tensores cuantizados nativos (requieren lector compatible con GGML/GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Google con 25.233.142.046 parametros totales y activacion dispersa de aproximadamente 4.000 millones por token. Esta publicacion no entrena el modelo desde cero: parte del checkpoint oficial google/gemma-4-26B-A4B-it en BF16 y aplica dos transformaciones. Primero, una ejecucion de Heretic ARA de rango 16 sobre las proyecciones de salida de atencion y las proyecciones down del MLP compartido en las capas 14 a 29 (indexadas desde cero), lo que modifica 32 tensores de pesos con el objetivo de reducir rechazos preservando respuestas normales. Despues, la cuantizacion.

La cuantizacion usa una adaptacion local de GSQ con busqueda Gumbel-Softmax para optimizar bloques de expertos en bajo bit, seguida de una asignacion inspirada en RCO que selecciona formatos GGUF bajo un presupuesto fijo de bytes, priorizando las proyecciones mas sensibles segun el error de calibracion. En la variante IQ2_S, de los 30 tensores gate/up de expertos, 26 usan IQ2_XXS, uno IQ2_XS, dos IQ2_S y uno Q3_K; de las 30 proyecciones down de expertos, 26 usan Q2_0 y cuatro Q4_0. En IQ3_S, los mismos 30 gate/up usan 26 IQ2_XXS, uno IQ2_XS y tres IQ3_S, mientras que las down pasan a 27 Q4_0 y tres IQ4_NL. Ambas builds mantienen los embeddings de tokens en Q8_0, ocho proyecciones down compartidas sensibles en BF16 y 392 tensores en F32 (normalizacion y auxiliares). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo IT de Google.
- Razonamiento multietapa: las pruebas del autor cubren cuatro turnos consecutivos de razonamiento maximo sobre ESC de drones, codigo de ESC, CAN automotriz y codigo CAN.
- Soporte de vision mediante un proyector BF16 separado del repositorio ggml-org; las builds de texto identificaron correctamente el color en una prueba de humo con PNG.
- Decodificacion especulativa mediante el draft MTP en Q8_0 del repositorio ggml-org; ambas builds aceptaron tokens de draft bajo MTP4.
- Modificacion Heretic ARA orientada a reducir rechazos, integrada en los pesos de las capas 14 a 29.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta cuantizacion.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: la variante IQ2_S ocupa 8,7 GB y la IQ3_S 10,9 GB, de modo que caben en tarjetas de 12-16 GB de VRAM con llama.cpp, lo que permite desplegar un MoE de 25.000 millones de parametros en hardware asequible.
- Asistente conversacional con contexto largo: al ser un derivado del modelo IT de Gemma 4, puede gestionar dialogos multi-turno; conviene validar la longitud de contexto real en el motor GGUF antes de fijar limites de produccion.
- Razonamiento tecnico sobre documentacion de ingenieria: las pruebas del autor validan cadenas de razonamiento sobre ESC de drones y bus CAN, un escenario representativo de asistencia a ingenieros embebidos.
- Generacion y revision de codigo embebido: los turnos de prueba incluyen codigo de ESC y codigo CAN, por lo que el modelo es adecuado para tareas de C/C++ de bajo nivel en firmware, siempre con revision humana.
- Clasificacion y extraccion de imagenes simples: con el proyector de vision BF16 de ggml-org, el modelo puede procesar capturas o diagramas para tareas de identificacion visual basica.
- Servicio de chat con decodificacion especulativa: el uso del draft MTP Q8_0 permite acelerar la generacion en motores compatibles, util para endpoints de baja latencia con presupuesto de VRAM ajustado.
- Investigacion sobre cuantizacion extrema: los manifiestos de cuantizacion y el script restore_gguf.py permiten reproducir y auditar la asignacion de precision por tensor, util para estudiar el impacto de GSQ y RCO en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta pruebas de humo cualitativas (cuatro turnos de razonamiento maximo en ocho configuraciones por build, prueba de color en PNG y aceptacion de draft MTP4) y advierte de que no hay mediciones de tasa de rechazo para estas dos cuantizaciones finales.

## Requisitos de hardware

- VRAM estimada para inferencia: IQ2_S aproximadamente 8,7 GB de pesos mas overhead de contexto y cache KV; IQ3_S aproximadamente 10,9 GB mas overhead.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) para IQ3_S con contexto moderado; RTX 3060 12 GB o RTX 4070 (12 GB) para IQ2_S.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con las variantes indicadas; en 8 GB solo con contexto muy reducido y posible offload a CPU.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) con soporte GGUF de Gemma 4; el autor exige un motor con soporte de Gemma 4 GGUF. Los safetensors empaquetados no son cargables con el loader estandar de Transformers.
- Vision: requiere el proyector BF16 separado de ggml-org; MTP requiere el draft Q8_0 de ese mismo repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO (esta ficha) | 25.233.142.046 totales, aprox. 4.000 millones activos | no disponible | IQ2_S 2,75 BPW e IQ3_S 3,44 BPW | Apache 2.0 | GGUF y safetensors empaquetados en Hugging Face |
| google/gemma-4-26B-A4B-it (modelo base) | 25.233.142.046 totales, aprox. 4.000 millones activos | no disponible | BF16 original | Apache 2.0 | Pesos oficiales en Hugging Face |
| ggml-org/gemma-4-26B-A4B-it-GGUF | mismos que el base | no disponible | cuantizaciones GGUF estandar del repositorio ggml-org | Apache 2.0 | GGUF, proyector de vision BF16 y draft MTP Q8_0 |

La diferencia practica frente al base y a la build de ggml-org esta en el sesgo hacia menos rechazos (Heretic ARA) y en la asignacion de precision por tensor optimizada con GSQ y RCO, no en una mejora de capacidad bruta. No hay datos de benchmarks que permitan comparar rendimiento entre las tres opciones.

## Limitaciones y advertencias

- La modificacion Heretic ARA reduce rechazos de forma deliberada; puede aumentar la probabilidad de respuestas no filtradas en dominios sensibles y debe evaluarse antes de uso en produccion.
- No hay mediciones de tasa de rechazo ni de calidad para estas cuantizaciones finales; el autor lo indica explicitamente.
- Las cuantizaciones de 2,75 y 3,44 BPW implican perdida de precision en los expertos (mayoria en IQ2_XXS y Q2_0 en IQ2_S); es esperable degradacion en tareas de razonamiento complejo y matematicas frente al BF16.
- Los safetensors empaquetados almacenan bloques cuantizados como buffers U8 y no cargan con el loader estandar de Transformers; requieren restore_gguf.py y un lector GGML/GGUF.
- La vision y la decodificacion especulativa dependen de ficheros externos del repositorio ggml-org; sin ellos el modelo es solo de texto.
- La longitud de contexto e idiomas soportados no estan documentados en esta publicacion.
- Licencia Apache 2.0 heredada del base; verificar las condiciones de uso de Google para el modelo original antes de despliegues comerciales.
- La actualizacion del 7 de diciembre de 2026 corrige una subida previa en la que faltaban los cambios Heretic previstos; conviene usar los ficheros corregidos y verificar los checksums SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoundRobin237/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GGUF de referencia (proyector de vision y draft MTP): https://huggingface.co/ggml-org/gemma-4-26B-A4B-it-GGUF
- Heretic ARA: https://github.com/p-e-w/heretic
- GSQ: https://github.com/IST-DASLab/GSQ
- RCO: https://github.com/IST-DASLab/RCO
