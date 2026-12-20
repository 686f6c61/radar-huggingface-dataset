# S0lutionTech/kafu-speech

## Resumen

Kafu speech es un paquete de ficheros ONNX para reconocimiento automatico del habla (ASR) en arabe e ingles, distribuido por S0lutionTech como dependencia fija de Kafu (كفو), una aplicacion de secretaria de voz para Android. No es un modelo entrenado por S0lutionTech: se trata de copias sin modificar de los ficheros de `csukuangfj2/sherpa-onnx-qwen3-asr-0.6B-int8-2026-03-25`, empaquetadas para garantizar que la app descarga siempre las versiones exactas con las que fue probada.

El modelo subyacente es Qwen3-ASR-0.6B de Qwen, convertido a ONNX por Wasser1462 y empaquetado para el runtime sherpa-onnx por k2-fsa. La distribucion incluye un frontend convolucional (`conv_frontend.onnx`), un encoder cuantizado a int8 y un decoder cuantizado a int8, lo que reduce el peso total a aproximadamente 1 GB y permite inferencia en dispositivo sin GPU dedicada.

Su relevancia practica es la de un artefacto de despliegue reproducible: fija versiones y hashes SHA-256 verificables para una app movil bilingue arabe-ingles, con licencia Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer para ASR, exportado a ONNX (frontend convolucional + encoder + decoder) |
| Parametros totales | 0,6B en el modelo base Qwen3-ASR-0.6B (parametros exactos del checkpoint ONNX no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (encoder y decoder); frontend convolucional sin cuantizar segun los nombres de fichero |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (conv_frontend.onnx, encoder.int8.onnx, decoder.int8.onnx) + tokenizer BPE (vocab.json, merges.txt) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-ASR-0.6B, un modelo de reconocimiento automatico del habla de tipo encoder-decoder. En esta distribucion se separa en tres componentes ONNX: un frontend convolucional de 44,1 MB que procesa la señal de audio, un encoder int8 de 182,5 MB y un decoder int8 de 755,9 MB. El tokenizer es de tipo BPE con `vocab.json` y `merges.txt`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original empleo RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas de decodificacion en la informacion proporcionada. La conversion a ONNX fue realizada por Wasser1462 y el empaquetado para sherpa-onnx por k2-fsa; S0lutionTech solo redistribuye los ficheros sin modificarlos, con hashes SHA-256 publicados para verificacion de integridad.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en arabe e ingles.
- Inferencia en dispositivo mediante el runtime sherpa-onnx, sin necesidad de GPU.
- Ejecucion en Android dentro de la aplicacion Kafu, orientada a dictado y asistencia por voz.
- Modelo cuantizado a int8 para reducir huella de memoria y almacenamiento (aproximadamente 1 GB en total).
- Verificacion de integridad mediante hashes SHA-256 de cada fichero.
- No se documentan capacidades de traduccion, diarizacion de hablantes, marcas de tiempo, tool calling ni agentes.

## Casos de uso

- Dictado de voz en Android: la app captura audio del microfono y lo transcribe localmente con sherpa-onnx, sin enviar datos a servidores externos, lo que reduce latencia y preserva la privacidad.
- Secretaria de voz bilingue arabe-ingles: Kafu puede alternar entre ambos idiomas en la misma sesion de uso, adecuado para usuarios que dictan notas mezclando arabe e ingles.
- Aplicaciones offline en entornos sin conectividad: al ejecutarse en dispositivo, el modelo funciona en aviones, zonas rurales o entornos con red restringida.
- Transcripcion de notas de reunion en movil: el modelo puede convertir grabaciones cortas en texto para su posterior procesamiento o busqueda.
- Integracion en pipelines de accesibilidad: permite dictar texto en aplicaciones Android para usuarios con dificultades motoras, con un runtime ligero y sin dependencia de la nube.
- Prototipado de asistentes de voz en arabe: al estar bajo Apache 2.0 y en formato ONNX, sirve como base para experimentar con ASR en arabe en dispositivos de recursos limitados.
- Verificacion reproducible de despliegues: los hashes SHA-256 publicados permiten fijar versiones en pipelines de distribucion de la app y detectar ficheros alterados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; el paquete ONNX int8 ocupa aproximadamente 1 GB en disco y una huella de memoria RAM del orden de 1 GB durante la inferencia (estimacion basada en el tamano de los ficheros, no confirmada por el autor).
- GPU recomendadas: no se requieren; el modelo esta disenado para inferencia en CPU via sherpa-onnx.
- Compatibilidad con GPU de consumo: no es el objetivo del paquete; puede ejecutarse en CPU de moviles Android modernos.
- Opciones de despliegue: sherpa-onnx (runtime principal), con soporte de ONNX Runtime; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kafu speech (Qwen3-ASR-0.6B int8 ONNX) | 0,6B | ar, en | ONNX (sherpa-onnx) | Apache 2.0 | Copia empaquetada para Android |
| Qwen/Qwen3-ASR-0.6B | 0,6B | no disponible en la informacion | safetensors (modelo original) | Apache 2.0 | Modelo base sin cuantizar |
| csukuangfj2/sherpa-onnx-qwen3-asr-0.6B-int8-2026-03-25 | 0,6B | ar, en | ONNX (sherpa-onnx) | Apache 2.0 | Origen exacto de los ficheros redistribuidos |
| Wasser1462/Qwen3-ASR-onnx | 0,6B | no disponible en la informacion | ONNX | no disponible | Conversion ONNX del modelo original |

## Limitaciones y advertencias

- Solo cubre arabe e ingles; no se documenta soporte para otros idiomas.
- Al ser una copia sin modificar de otro repositorio, no incorpora mejoras ni correcciones propias de S0lutionTech.
- No se publican benchmarks, por lo que el rendimiento real en arabe e ingles no esta cuantificado en esta ficha.
- La cuantizacion int8 puede degradar la precision de transcripcion respecto al modelo original en dominios ruidosos o con acentos marcados.
- No se documenta la longitud maxima de audio soportada ni el contexto del decoder.
- Riesgo de alucinacion en transcripciones con audio de baja calidad o silencios largos, comportamiento habitual en modelos ASR encoder-decoder; no cuantificado por el autor.
- La pagina no esta afiliada ni respaldada por Qwen, Wasser1462 ni k2-fsa; la responsabilidad del empaquetado recae en S0lutionTech.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion del aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/S0lutionTech/kafu-speech
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio de origen de los ficheros: https://huggingface.co/csukuangfj2/sherpa-onnx-qwen3-asr-0.6B-int8-2026-03-25
- Conversion ONNX: https://github.com/Wasser1462/Qwen3-ASR-onnx
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
