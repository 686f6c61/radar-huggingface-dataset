# usyless/gemma-4-E4B-it-mt6993-npu

## Resumen
Compilacion no oficial de `google/gemma-4-E4B-it` precompilada para la NPU del SoC MediaTek MT6993 (Dimensity 9500), publicada por el usuario `usyless`. El paquete usa el runtime LiteRT-LM v2.5.0 junto con el Neuropilot SDK v9.0.3 y esta pensado para ejecucion on-device en Android, concretamente probado en un Oppo Find X9 Pro con ColorOS 17.

El objetivo es portar el modelo multimodal de Google (texto, vision y audio) al acelerador neuronal integrado en el SoC, con una mezcla de presiciones por torre: a16w4 en la torre de texto, a8w8 en la torre de vision, cuantizacion INT8/INT4 en los embedders ejecutados en CPU y FP32/FP16 para la torre de audio. Incluye un parche en el pipeline de vision para hacerlo seguro en FP16.

Su relevancia radica en que demuestra una ruta reproducible (notebook en Google Colab documentado en el repositorio `usyness/usysnap`) para desplegar un modelo any-to-any de clase 4B en NPU movil, un escenario con fuertes restricciones de memoria y consumo. La longitud de contexto queda limitada a 3072 tokens en esta compilacion. El SHA-256 del binario figura como "not yet compiled", por lo que el artefacto no tiene verificacion de integridad publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision + audio) derivado de google/gemma-4-E4B-it; no se detallan capas ni mecanismo de atencion en la informacion disponible |
| Parametros totales | No disponible (el modelo base se denomina E4B, sin desglose de parametros publicado en esta ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | 3072 tokens |
| Tipos de cuantizacion | Torre de texto (NPU): a16w4; embedder principal (CPU): INT8; embedder por capa (CPU): INT4; torre de vision (NPU): a8w8; torre de audio (CPU): FP32/FP16 oficial |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Paquete compilado para LiteRT-LM (runtime litert-lm); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo base es `google/gemma-4-E4B-it`, un modelo multimodal de tipo any-to-any que procesa texto, imagenes y audio. Esta publicacion es una recompilacion cuantizada para el SoC MediaTek MT6993, no un entrenamiento nuevo: distribuye las distintas torres entre NPU y CPU segun el tipo de operacion. La torre de texto se ejecuta en NPU con cuantizacion a16w4, la torre de vision en NPU con a8w8, los embedders en CPU (principal en INT8, por capa en INT4) y la torre de audio en CPU con los pesos FP32/FP16 oficiales.

La compilacion se realiza mediante un notebook de Google Colab referenciado en el repositorio `usyness/usysnap` (ruta `scripts/colab/gemma4_e4b_mt6993_npu.ipynb`), que aplica un parche al pipeline de vision para que sea seguro en FP16. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras) del modelo base en la informacion disponible.

## Capacidades
- Generacion de texto y razonamiento conversacional, heredados del modelo base instruido (`-it`).
- Procesamiento multimodal any-to-any: entrada de texto, imagen y audio.
- Pipeline de vision parcheado para operar en FP16 sobre la NPU.
- Torre de audio ejecutada en CPU con presiciones oficiales, lo que permite transcripcion y comprension de audio dentro del mismo paquete.
- Ejecucion completamente on-device en NPU MediaTek mediante LiteRT-LM y Neuropilot SDK.
- Integracion con la aplicacion `usysnap`, que actua como cliente litert-lm.
- No se documenta soporte explicito de tool calling, function calling, modo thinking ni uso como agente multi-paso en la informacion disponible.

## Casos de uso
- Asistentes on-device en Android: integrar el paquete en una aplicacion mediante `usysnap` y LiteRT-LM para tareas de comprension y generacion de texto sin salida a red, con un contexto de 3072 tokens adecuado para conversaciones cortas.
- Descripcion y analisis de imagenes en movil: la torre de vision en NPU (a8w8) permite clasificar, resumir o responder preguntas sobre capturas y fotografias tomadas por el dispositivo.
- Notas de voz y transcripcion: la torre de audio en CPU con FP32/FP16 oficial permite convertir audio a texto y resumirlo localmente, sin subir grabaciones a servidores.
- Accesibilidad: lectura de documentos o pantallas para usuarios con discapacidad visual, combinando vision y generacion de texto en el propio telefono.
- Clasificacion y enrutado de contenido en el dispositivo: etiquetado de imagenes o audio en galerias y aplicaciones de mensajeria antes de cualquier procesamiento en la nube, reduciendo datos enviados.
- Evaluacion de despliegues en NPU Dimensity 9500: banco de pruebas para medir latencia, consumo y comportamiento de cuantizaciones mixtas (a16w4, a8w8, INT8, INT4) sobre hardware movil real.
- Prototipado academico de inferencia multimodal en Android: base para experimentos de investigacion sobre modelos any-to-any en dispositivos de consumo, con una ruta de compilacion reproducible en Colab.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: SoC MediaTek MT6993 (Dimensity 9500) con NPU; el paquete esta compilado especificamente para esta NPU y no es portable a otras plataformas sin recompilar.
- Dispositivo de referencia probado: Oppo Find X9 Pro con ColorOS 17.
- VRAM/GPU dedicada: no aplica; el despliegue es on-device en Android con LiteRT-LM v2.5.0 y Neuropilot SDK v9.0.3.
- No se indica huella de memoria en RAM, latencia ni throughput en la informacion disponible.
- Opciones de despliegue: LiteRT-LM y la aplicacion `usysnap`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- La cuantizacion mixta (a16w4 en texto, a8w8 en vision, INT4/INT8 en embedders) esta orientada a reducir el consumo de memoria frente a pesos FP32/FP16 completos, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalididades | Licencia | Despliegue |
|---|---|---|---|---|---|
| usyless/gemma-4-E4B-it-mt6993-npu | No disponible | 3072 | Texto + vision + audio | apache-2.0 | NPU MediaTek MT6993, LiteRT-LM, Android |
| google/gemma-4-E4B-it | No disponible | No disponible en esta ficha | Texto + vision + audio | No disponible en esta ficha | Runtime generico (no especificado) |
| Otras recompilaciones para NPU movil | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica alternativa documentada en la informacion proporcionada es el modelo base `google/gemma-4-E4B-it`, del que esta publicacion es una cuantizacion compilada; no se dispone de datos de rendimiento ni de contexto del base para comparar en igualdad de condiciones.

## Limitaciones y advertencias
- Publicacion no oficial: es una recompilacion de terceros (`usyless`), no avalada por Google ni por MediaTek.
- Contexto reducido a 3072 tokens, inferior al habitual en modelos de su clase; limita conversaciones largas y documentos extensos.
- Integridad sin verificar: el campo SHA-256 figura como "not yet compiled", por lo que no hay checksum publicado del artefacto.
- Dependencia estricta del SoC MT6993: no funcionara en otras NPU (otros Dimensity, Snapdragon, Exynos) ni en GPU/CPU sin recompilacion.
- Dependencia de versiones concretas de runtime: LiteRT-LM v2.5.0 y Neuropilot SDK v9.0.3; cambios de version pueden romper la compatibilidad.
- Sin descargas ni likes en el momento de la consulta: ausencia de validacion comunitaria y de informes de funcionamiento independientes.
- La torre de audio se ejecuta en CPU con pesos FP32/FP16, lo que puede dominar el consumo de memoria y la latencia en audio respecto a las torres aceleradas en NPU.
- No se documentan sesgos, tasas de alucinacion ni cobertura de idiomas en la informacion disponible.
- Licencia apache-2.0 declarada en la ficha y en la model card; conviene verificar las condiciones de uso del modelo base de Google antes de un despliegue comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/usyless/gemma-4-E4B-it-mt6993-npu
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio del autor: https://github.com/usyless/usysnap
- Notebook de compilacion: https://github.com/usyless/usysnap/blob/main/scripts/colab/gemma4_e4b_mt6993_npu.ipynb
