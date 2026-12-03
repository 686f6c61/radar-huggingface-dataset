# Roland2531/Huihui-Qwen3.8-27B-abliterated-RDNA

## Resumen

Huihui-Qwen3.8-27B-abliterated-RDNA es una distribucion de pesos cuantizados en formato GGUF personalizado para el modelo base Huihui-Qwen3.8-27B-abliterated, una variante "abliterated" (con los rechazos de seguridad atenuados) de la familia Qwen3.8 de 27B parametros. El autor de la publicacion es el usuario Roland2531, que distribuye los pesos ya calibrados y empaquetados para su motor de inferencia propio, RDNA-QuantKit v2.15.0, orientado a GPUs AMD con arquitectura RDNA (en particular RDNA4 y RX 9070).

El interes de esta ficha no reside en un modelo nuevo, sino en el pipeline de cuantizacion: ofrece dos variantes calibradas sobre cuatro dominios (WikiText-2, multi-dominio, PyDoc y OOD-Tech) con metricas KLD explicitas frente a la referencia BF16, ademas de un sidecar de decodificacion especulativa MTP3 con FR-Spec. Esto permite ejecutar un modelo de ~27B parametros en GPUs de consumo de 8-16 GB de VRAM con perdidas de perplejidad acotadas y medibles.

Los pesos cuantizados no son compatibles con llama.cpp estandar ni con otras herramientas convencionales: requieren el motor RDNA-QuantKit, que implementa el formato de tensores propio. La licencia declarada es Apache 2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); detalles de capas y atencion no disponibles |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 64K segun la model card (ejemplo de servidor con MaxCtx 16384) |
| Tipos de cuantizacion | Q3G-PERM (3,206 bpw, 9,88 GiB) y S4-8b (2,305 bpw, 7,05 GiB); sidecar MTP-Q4I (208,9 MiB) |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF personalizado (tensores RDNA-GGUF v3, no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.8 con aproximadamente 26,9 mil millones de parametros. La model card no detalla el numero de capas, dimensiones ocultas, tipo de atencion ni el volumen o composicion de los datos de entrenamiento originales. Tampoco se documenta si el modelo upstream empleo RLHF, DPO u otras tecnicas de alineamiento. La variante "abliterated" implica que se ha modificado el comportamiento de rechazo del modelo original, pero no se especifica la metodologia exacta de esa modificacion.

La innovacion tecnica de esta publicacion esta en la cuantizacion: se emplea un codebook gaussiano con permutacion de 4 dimensiones (Q3G-PERM) para el formato de 3 bits y una cuantizacion vectorial 4D `S_4` (S4-8b) para el de 2 bits, con calibracion sobre cuatro dominios y evaluacion KLD frente a BF16. Adicionalmente se incluye un sidecar de decodificacion especulativa MTP3 con FR-Spec descrito como lossless con K=3, que acelera la generacion sin alterar la distribucion de salida.

## Capacidades

- Generacion de texto conversacional multi-turno en chino, ingles y japones.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.8.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas de forma independiente en esta distribucion).
- Decodificacion especulativa mediante el sidecar MTP-Q4I (K=3, lossless segun el autor).
- Compatibilidad con contexto largo de hasta 64K tokens en la variante S4-8b.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, lo que afecta a la utilidad pero tambien a la seguridad.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Inferencia local en GPUs AMD RDNA4: el formato S4-8b (7,05 GiB) permite ejecutar un modelo de ~27B en tarjetas de 8-12 GB de VRAM, util para laboratorios con hardware AMD y sin acceso a CUDA.
- Despliegue en estaciones de trabajo con RX 9070: el motor RDNA-QuantKit y el binario `rdna9070.exe` estan especificamente orientados a esta GPU, lo que simplifica la puesta en marcha en entornos Windows.
- Conversacion multilingue zh/en/ja: adecuado para prototipos de asistentes en esos tres idiomas, con contexto de hasta 64K tokens para conversaciones largas o documentos extensos.
- Experimentacion con decodificacion especulativa: el sidecar MTP-Q4I permite medir el impacto de MTP3 + FR-Spec sobre throughput en un modelo de 27B sin reentrenar.
- Investigacion sobre cuantizacion de bajo bit: las metricas KLD por dominio permiten comparar el impacto de 2 vs 3 bits en tareas de codigo (PyDoc) y tecnicas (OOD-Tech), util para estudiar el trade-off tamano/calidad.
- Evaluacion de modelos "abliterated": interes para estudiar el efecto de la atenuacion de rechazos en la calidad y seguridad de las respuestas, siempre en entornos controlados.
- Servicio local de generacion de texto en un equipo de desarrollo con GPU AMD: el servidor `start_rdna_server.ps1` expone el modelo por HTTP en un puerto configurable, integrable en herramientas internas.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.), que no estan disponibles.

| Formato | Tamano | bpw | KLD medio 4 dominios | WikiText-2 PPL (BF16 5,19) | Multi-Domain PPL (BF16 8,34) | PyDoc PPL (BF16 1,70) | OOD-Tech PPL (BF16 2,78) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q3G-PERM | 9,88 GiB | 3,206 | 0,1396 | 5,56 | 8,89 | 2,01 | 3,02 |
| S4-8b | 7,05 GiB | 2,305 | 0,3200 | 6,79 | 10,11 | 2,45 | 3,50 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q3G-PERM requiere 16 GB o mas (9,88 GiB de pesos mas overhead de contexto y KV cache); S4-8b esta pensado para GPUs de 8-12 GB (7,05 GiB de pesos) y contexto de 64K.
- GPU recomendadas: AMD RDNA4, en particular RX 9070, para la que existe binario dedicado (`rdna9070.exe`); el motor es nativo HIP/ROCm y no usa CUDA.
- GPU de consumo: si, el formato S4-8b cabe en GPUs de 8 GB o mas; Q3G-PERM encaja en el segmento de 16 GB.
- Opciones de despliegue: exclusivamente RDNA-QuantKit v2.15.0 (Windows x64). No es compatible con llama.cpp, Ollama, vLLM ni TGI en su formato actual.
- Latencia y throughput: no disponibles; el sidecar MTP-Q4I esta disenado para mejorar la velocidad de decodificacion, pero el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-RDNA (esta ficha) | ~26,9B | hasta 64K | GGUF RDNA v3 (2-3 bits) | Apache 2.0 | Hugging Face, motor propio |
| Qwen3.8-27B (upstream, referencia) | ~27B | no disponible | BF16 y formatos estandar | Apache 2.0 | Hugging Face |
| Quantizaciones GGUF convencionales de Qwen de ~27B | ~27B | segun formato | Q4_K_M, Q5_K_M, etc. | Apache 2.0 | Hugging Face, llama.cpp |

La comparativa con alternativas de cuantizacion convencional no puede completarse con datos de rendimiento porque no se dispone de benchmarks de tareas para esta distribucion. La diferencia principal frente a las cuantizaciones GGUF estandar es la incompatibilidad de formato y la dependencia del motor RDNA-QuantKit.

## Limitaciones y advertencias

- El formato de pesos es propietario y solo lo lee RDNA-QuantKit v2.15.0; no funciona con llama.cpp, Ollama, vLLM ni TGI, lo que limita la portabilidad y crea dependencia de un unico motor.
- El motor solo se distribuye para Windows x64 segun los enlaces de la model card; no se menciona soporte Linux.
- La variante "abliterated" reduce los rechazos de seguridad, lo que incrementa el riesgo de contenido inapropiado o danoso en produccion; no es recomendable para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de factualidad para esta cuantizacion.
- El modelo solo declara soporte para chino, ingles y japones; el rendimiento en castellano no esta verificado.
- La cuantizacion a 2 bits (S4-8b) degrada la perplejidad de forma notable (KLD 0,3200 frente a 0,1396 del 3 bits); para tareas sensibles a la calidad conviene Q3G-PERM.
- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base upstream y del motor RDNA-QuantKit antes de un uso comercial.
- El repositorio tiene 0 likes y 820 descargas, con actualizacion reciente; no hay evidencia de validacion independiente de las metricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Roland2531/Huihui-Qwen3.8-27B-abliterated-RDNA
- Motor RDNA-QuantKit v2.15.0: https://github.com/ruina37520198-a11y/RDNA-QuantKit/releases/tag/v2.15.0
- Repositorio RDNA-QuantKit: https://github.com/ruina37520198-a11y/RDNA-QuantKit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
