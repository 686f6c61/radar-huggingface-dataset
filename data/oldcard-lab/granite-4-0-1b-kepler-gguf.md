# oldcard-lab/granite-4.0-1b-Kepler-GGUF

## Resumen

Granite-4.0-1b-Kepler-GGUF es una cuantizacion en formato GGUF del modelo base ibm-granite/granite-4.0-1b de IBM, publicada por oldcard-lab. El objetivo de esta publicacion no es ofrecer una version generica del modelo, sino una compilacion optimizada para hardware antiguo con soporte CUDA 10.2, en concreto las GPU Kepler de NVIDIA (GTX 650 Ti, GTX 680), que quedaron fuera del soporte de las versiones modernas de CUDA y de las herramientas de inferencia habituales. El autor mantiene un fork de llama.cpp (llama-cuda102) que permite ejecutar el modelo en estas tarjetas.

El modelo base es un transformer denso de aproximadamente 1.630 millones de parametros (1.631.750.144 segun los safetensors del modelo original), perteneciente a la familia Granite 4.0 de IBM, orientada a generacion de texto y tareas conversacionales con licencia Apache 2.0. La cuantizacion publicada es Q3_K_S con importance matrix, manteniendo los embeddings de tokens y la cabeza de salida en Q4_K, lo que da un fichero de 732.600.224 bytes (unos 0,7 GB).

La relevancia de esta ficha es doble: por un lado, documenta una ruta de despliegue de un modelo moderno en GPU de mas de una decada de antiguedad; por otro, sirve como ejemplo de cuantizacion agresiva con imatrix verificada tensor a tensor contra el fichero original. No se dispone de informacion sobre benchmarks de calidad del modelo base en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Granite 4.0 de IBM; detalles de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 1.631.750.144 (modelo base en safetensors) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q3_K_S con importance matrix; embeddings de tokens y cabeza de salida en Q4_K |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `granite-4.0-1b-Q3_K_S-hq4.gguf`) |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Tamano del fichero GGUF | 732.600.224 bytes (~0,7 GB) |
| SHA-256 del GGUF publicado | `2a0ea395dadc0b360e1d712f8a02b394e3b3fb1aa91a8dccaef6811fe1a28914` |
| SHA-256 del fichero de test original | `e711db97223b4a4b69aafa5dd937a26082f77d614845444c9a765e775317891c` |
| Tamano del repo | 0,7 GB |
| Descargas | 458 |
| Compatibilidad de endpoints | Si (tag `endpoints_compatible`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF/DPO) del modelo base granite-4.0-1b en la documentacion proporcionada. Lo unico verificable es que se trata de un modelo denso de 1.630 millones de parametros en formato safetensors, con pipeline de text-generation y licencia Apache 2.0, publicado por IBM bajo el identificador ibm-granite/granite-4.0-1b.

La innovacion tecnica de esta publicacion concreta esta en el proceso de cuantizacion: el autor aplico una importance matrix (imatrix) para calcular la cuantizacion Q3_K_S, pero mantuvo los embeddings de tokens y la cabeza de salida en Q4_K para preservar calidad en las capas mas sensibles. El fichero publicado omite la ruta de calibracion local, pero el autor afirma haber verificado cada payload de tensor y todos los metadatos contra el fichero de test original. El ecosistema incluye un fork de llama.cpp con soporte CUDA 10.2 (llama-cuda102) que compila y ejecuta el modelo en GPU Kepler, algo que las builds oficiales actuales no permiten.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el pipeline `text-generation` indican uso previsto para dialogos multi-turno.
- Inferencia local en hardware antiguo: el modelo esta empaquetado para ejecutarse en GPU Kepler (GTX 650 Ti de 1 GB y GTX 680 de 2 GB) mediante llama.cpp con CUDA 10.2.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el artefacto puede servirse a traves de infraestructura de endpoints compatible con GGUF.
- Ejecucion via llama-cli: el autor documenta un smoke test de generacion con `llama-cli`, incluyendo parametros concretos (`-ngl 99 -fa off -c 512 -ub 64 -n 32 --temp 0`).
- Soporte multi-plataforma: el autor reporta que el modelo paso la puerta de release completa en Linux y en Windows 11 sobre la GTX 680, y en Linux sobre la GTX 650 Ti.
- Tool calling, agentes, vision, audio y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en equipos de bajo presupuesto con GPU Kepler: permite ejecutar un modelo de 1.600 millones de parametros en tarjetas como la GTX 650 Ti (1 GB) o la GTX 680 (2 GB), que no reciben soporte en las builds actuales de llama.cpp. Es adecuado porque el fichero Q3_K_S ocupa 0,7 GB y el fork llama-cuda102 compila para CUDA 10.2.
- Prototipado offline en estaciones de trabajo antiguas: investigadores con hardware heredado pueden validar flujos de generacion de texto sin depender de la nube, usando `llama-cli` con los parametros documentados por el autor.
- Educacion y docencia sobre cuantizacion: el artefacto sirve como caso de estudio real de cuantizacion Q3_K_S con imatrix y Q4_K en capas criticas, con hashes SHA-256 publicados para verificar la integridad del fichero.
- Pruebas de regresion de toolchains de inferencia: al estar verificado tensor a tensor contra el fichero original, es util para validar builds de llama.cpp y forks (por ejemplo, llama-cuda102) en Linux y Windows 11.
- Generacion de texto conversacional embebida: con 0,7 GB de pesos, puede integrarse en aplicaciones de escritorio o entornos con memoria limitada que necesiten un asistente conversacional basico, siempre que el contexto y la calidad se validen contra el caso de uso.
- Reproducibilidad de benchmarks en hardware legacy: el autor publica resultados de benchmark y perfiles de memoria para Windows; el modelo permite reproducir esas mediciones en GTX 650 Ti y GTX 680 con los mismos ajustes.
- Inferencia en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base facilita su inclusion en productos comerciales, sujeto a las obligaciones de atribucion correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor enlaza resultados de rendimiento de ejecucion (throughput y latencia en GTX 650 Ti y GTX 680) en el repositorio llama-cuda102, pero los valores numericos no estan incluidos en la documentacion proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7 GB para los pesos en Q3_K_S; con overhead de contexto y buffers de llama.cpp, el autor reporta ejecucion correcta en 1 GB (GTX 650 Ti) y 2 GB (GTX 680).
- GPU verificadas por el autor: NVIDIA GTX 650 Ti (1 GB, Kepler) en Linux; GTX 680 (2 GB, Kepler) en Linux y Windows 11.
- GPU recomendadas: cualquier GPU Kepler compatible con CUDA 10.2; para GPUs mas modernas, se puede usar el GGUF con builds estandar de llama.cpp, aunque el autor no documenta esa ruta.
- Cabe en GPU de consumo: si, en tarjetas Kepler de 1 GB o mas; tambien en GPUs consumer modernas con suficiente VRAM.
- Opciones de despliegue: llama.cpp (builds del fork llama-cuda102 para Kepler; builds estandar para hardware moderno); el tag `endpoints_compatible` sugiere soporte en infraestructura de endpoints GGUF. vLLM, TGI y Ollama no estan documentados en la informacion proporcionada.
- Parametros de ejecucion documentados: `-ngl 99 -fa off -c 512 -ub 64 -n 32 --temp 0` para el smoke test en GTX 650 Ti.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor remite a los resultados de benchmark enlazados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| oldcard-lab/granite-4.0-1b-Kepler-GGUF | 1,63 B | No disponible | GGUF Q3_K_S/Q4_K | Apache 2.0 | Optimizado para GPU Kepler con CUDA 10.2; 0,7 GB |
| ibm-granite/granite-4.0-1b | 1,63 B | No disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar; requiere toolchain moderna |
| ibm-granite/granite-4.0-1b-GGUF | 1,63 B | No disponible | GGUF (bf16 y otras) | Apache 2.0 | GGUF oficial de IBM; no orientado a Kepler |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal frente al GGUF oficial es el soporte de CUDA 10.2 y la cuantizacion Q3_K_S con imatrix, que reduce el tamano a 0,7 GB a costa de una perdida de calidad no cuantificada en la documentacion.

## Limitaciones y advertencias

- La cuantizacion Q3_K_S es agresiva; la perdida de calidad frente al modelo base en bf16 no esta cuantificada en la informacion proporcionada.
- El modelo esta pensado para GPU Kepler con CUDA 10.2; en hardware moderno no se documenta su rendimiento ni su comportamiento con builds estandar de llama.cpp.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base ni de la cuantizacion.
- No se especifican los idiomas soportados; no se debe asumir cobertura multilingue sin validacion.
- La longitud de contexto no esta documentada; el smoke test usa `-c 512`, pero no debe interpretarse como limite del modelo.
- El fichero publicado omite la ruta de calibracion local; la verificacion se basa en la afirmacion del autor sobre hashes y metadatos.
- La licencia Apache 2.0 permite uso comercial, pero se deben cumplir las obligaciones de atribucion y conservar los avisos de licencia.
- El repositorio tiene 0 likes y 458 descargas; es un artefacto de nicho sin validacion independiente conocida.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking; no deben asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oldcard-lab/granite-4.0-1b-Kepler-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- GGUF de entrada de IBM: https://huggingface.co/ibm-granite/granite-4.0-1b-GGUF/blob/380f2f0844248fe605311f63c2346dd607a7b31d/granite-4.0-1b-bf16.gguf
- Repositorio llama-cuda102: https://github.com/oldcard-lab/llama-cuda102
- Resultados de benchmark: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md
- Perfiles de memoria para Windows: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/WINDOWS-PROFILES.md
- GTX 680 en Linux: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md#geforce-gtx-680-on-linux-2026-12-02
- GTX 680 en Windows 11: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md#geforce-gtx-680-on-windows-11-2026-12-02
