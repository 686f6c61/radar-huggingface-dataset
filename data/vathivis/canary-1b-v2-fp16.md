# Vathivis/canary-1b-v2-fp16

## Resumen

Vathivis/canary-1b-v2-fp16 es una conversion a FP16 y a formato ONNX Runtime con EPContext de QNN del modelo NVIDIA Canary 1B v2, un modelo de reconocimiento automatico del habla (ASR) multilingue. Su proposito es ejecutar la transcripcion de audio en la NPU Hexagon (HTP v79) de los SoC Snapdragon 8 Elite (SM8750) de Qualcomm, con paquetes precompilados para QAIRT 2.52 y QAIRT 2.53.

El modelo base es un encoder-decoder de tipo transformer (FastConformer + transformer decoder) de aproximadamente 1.000 millones de parametros, con alrededor de 1,98 GB por paquete compilado. Soporta 25 idiomas europeos y se exporta con ventanas de audio de 25 segundos y una cache de decodificador de 512 tokens. La validacion en dispositivo es limitada: QAIRT 2.52 completo un flujo de 29 segundos en checo en un Galaxy S25 Ultra con Android 17, mientras que QAIRT 2.53 solo paso compilacion y comprobaciones de interfaz.

Su relevancia es acotada: interesa a desarrolladores de aplicaciones Android que quieran ASR multilingue completamente en dispositivo sobre hardware Snapdragon, sin depender de la nube, y a quienes necesiten reproducir la conversion ONNX/QNN. No es un modelo de proposito general ni una alternativa a los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (FastConformer encoder + transformer decoder) |
| Parametros totales | No disponible en la ficha (denominacion comercial "1B"; aproximadamente 1.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 25 segundos; cache del decodificador de 512 tokens |
| Tipos de cuantizacion | FP16 (interfaces de grafo en FP16; IDs de token y posicion en INT32) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX con EPContext de QNN (11 grafos: front del encoder, 8 bloques del encoder, 1 cache de atencion cruzada, 1 paso del decoder) |

## Arquitectura y entrenamiento

La ficha corresponde a una conversion del checkpoint `nvidia/canary-1b-v2` (revision `d455706339a6b32e1aa40f82c713a482a0c938e2`). El modelo original es un sistema ASR encoder-decoder: un encoder FastConformer que procesa ventanas de audio de 25 segundos y un decoder autorregresivo con cache de 512 tokens. Vathivis conserva los pesos de origen y anade casts a FP16 en las interfaces del grafo; el modelo se descompone en 11 grafos independientes que Qualcomm AI Hub Workbench compila para ejecucion en FP16 en el Hexagon HTP v79.

No hay informacion en la ficha sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, ya que el autor no documenta el proceso de entrenamiento original de NVIDIA. Las innovaciones destacables de esta publicacion son de despliegue: compilacion especifica para SM8750 (QNN SoC ID 69), empaquetado en archivos ZIP con checksums SHA-256, integracion con ONNX Runtime y el QNN EP (versiones 1.29.0 y 1.32.0), y un manifiesto `hardware.json` con nombres, formas y tipos de tensores.

## Capacidades

- Reconocimiento automatico del habla multilingue en 25 idiomas europeos, con transcripcion de audio en ventanas de hasta 25 segundos.
- Deteccion y transcripcion por idioma dentro del conjunto soportado.
- Ejecucion en NPU Qualcomm Hexagon (HTP v79) sin cambio de backend, segun la validacion de QAIRT 2.52.
- Integracion en aplicaciones Android mediante la app SimpleScribe (requiere API 29 o superior y `arm64-v8a`).
- Flujo combinado con otros modelos en dispositivo: en la prueba reportada, Canary y Czech ByT5 corrieron en la NPU y Gemma 4 E4B en la GPU.
- No se documenta soporte de tool calling, agentes, vision ni audio multilingue fuera de la lista de 25 idiomas.

## Casos de uso

- Transcripcion en dispositivo en Android: aplicaciones de notas de voz que convierten grabaciones de hasta 25 segundos en texto sin enviar audio a la nube; es adecuado porque los paquetes estan compilados para la NPU del Snapdragon 8 Elite.
- Subtitulado y accesibilidad offline: generar subtitulos locales para contenido audiovisual en dispositivos moviles, aprovechando el soporte de 25 idiomas europeos.
- Dictado multilingue en apps de productividad: dictado en espanol, aleman, frances, etc. sobre hardware movil con el modelo cargado en HTP.
- Investigacion en ASR en el borde: evaluar el rendimiento de un modelo encoder-decoder de aproximadamente 1.000 millones de parametros en NPU, usando los grafos ONNX/QNN como referencia reproducible.
- Flujo de ajuste y resumen en dispositivo: combinar la salida del ASR (por ejemplo, en checo) con modelos de limpieza como ByT5 y un LLM pequeno en GPU, tal como se valido con Gemma 4 E4B.
- Prototipado con ONNX Runtime en escritorio: cargar los grafos con el QNN EP para depurar interfaces de tensores y comprobar formas antes de desplegar en telefono.
- Traduccion de reuniones europeas: transcripcion en uno de los 25 idiomas y postprocesado posterior con un modelo de traduccion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha solo reporta una prueba funcional de 29 segundos en checo (QAIRT 2.52, Galaxy S25 Ultra con Android 17), sin metricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM/NPU: cada paquete compilado ocupa aproximadamente 1,98 GB (1.987.714.403 bytes en QAIRT 2.53; 1.986.366.827 bytes en QAIRT 2.52) y el repositorio completo 4,0 GB.
- Hardware objetivo: Snapdragon 8 Elite (SM8750), QNN SoC ID 69, Hexagon HTP v79. Ejemplos de dispositivos con el mismo SoC: Galaxy S25, Galaxy S25+, Galaxy S25 Ultra y OnePlus 13 (solo el S25 Ultra ha sido probado, y solo con QAIRT 2.52).
- Consumer GPU: no aplica; los paquetes estan compilados para NPU, no para GPU de escritorio.
- Entorno de ejecucion: QAIRT 2.52 con ONNX Runtime 1.29.0 y QNN EP 2.8.0, o QAIRT 2.53 con ONNX Runtime 1.32.0 y QNN EP 2.8.0. La app SimpleScribe exige Android API 29+ y firma de dispositivo compatible.
- Latencia y throughput: no disponibles. Solo se documenta que el modelo procesa audio en ventanas de 25 segundos y que QAIRT 2.52 completo un flujo de 29 segundos en dispositivo; no se ofrece tiempo de ejecucion.
- Opciones de despliegue alternativas: vLLM, llama.cpp, Ollama y TGI no aplican a este paquete; para CPU o GPU conviene usar el modelo original `nvidia/canary-1b-v2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vathivis/canary-1b-v2-fp16 | ~1B (denominacion "1B") | Ventanas de 25 s, cache de 512 tokens | 25 idiomas europeos | CC BY 4.0 | Paquetes QNN para SM8750; ONNX Runtime |
| nvidia/canary-1b-v2 | ~1B | Ventanas de 25 s (segun la conversion) | 25 idiomas europeos | CC BY 4.0 | Pesos originales en PyTorch |
| Modelos Turbo NPU / Medium CPU de SimpleScribe | No disponible | No disponible | No disponible | No disponible | Mencionados como alternativa si Canary falla en el dispositivo |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Validacion incompleta: QAIRT 2.53 solo paso compilacion, objetivo HTP, interfaz de grafos y comprobaciones de archivo; la ejecucion en dispositivo y la calidad de transcripcion no estan verificadas. La prueba de QAIRT 2.52 es un unico caso de 29 segundos que no establece precision en grabaciones largas.
- Dispositivos sin probar: Galaxy S25, Galaxy S25+ y OnePlus 13 comparten SoC pero no se han testeado; puede ser necesario recurrir a un modelo Turbo NPU o Medium CPU en SimpleScribe.
- Dependencia estrecha de firmware y version: los paquetes dependen de QAIRT 2.52 o 2.53, ONNX Runtime 1.29.0 o 1.32.0, y firmware compatible en Android; versiones distintas pueden romper la carga.
- Restriccion de ventana: las ventanas de audio de 25 segundos y una cache de decodificador de 512 tokens limitan el tratamiento directo de audios largos; hara falta segmentacion adicional.
- Licencia CC BY 4.0: permite uso comercial con atribucion obligatoria a NVIDIA como autor original y a Vathivis por la conversion; hay que incluir el NOTICE correspondiente.
- Riesgo de alucinacion en ASR: no hay metricas de WER publicadas para esta conversion, por lo que conviene medir precision sobre datos propios antes de produccion.
- Sesgos: no se documentan sesgos conocidos del modelo base en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vathivis/canary-1b-v2-fp16
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Revision de los pesos originales: https://huggingface.co/nvidia/canary-1b-v2/tree/d455706339a6b32e1aa40f82c713a482a0c938e2
- Paquete QAIRT 2.53 (Snapdragon 8 Elite, HTP v79): https://huggingface.co/Vathivis/canary-1b-v2-fp16/resolve/main/npu/qualcomm/sm8750-htp-v79/qairt-2.53/canary-1b-v2-fp16-qnn-sm8750-htpv79-qairt2.53-v1.zip?download=true
- Paquete QAIRT 2.52: https://huggingface.co/Vathivis/canary-1b-v2-fp16/resolve/main/npu/qualcomm/sm8750-htp-v79/qairt-2.52/canary-1b-v2-fp16-qnn-sm8750-htpv79-qairt2.52-v1.zip?download=true
- Manifiesto de hardware: https://huggingface.co/Vathivis/canary-1b-v2-fp16/blob/main/hardware.json
- Atribucion y cambios de QAIRT 2.53: https://huggingface.co/Vathivis/canary-1b-v2-fp16/blob/main/npu/qualcomm/sm8750-htp-v79/qairt-2.53/NOTICE.txt
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
