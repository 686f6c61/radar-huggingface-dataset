# Xylolabs/kanana-2-o-1.3b-QC

## Resumen

kanana-2-o-1.3b-QC es una distribucion cuantizada del modelo multimodal kakaocorp/kanana-2-o-1.3b, publicada por Xylolabs como binarios de contexto QNN listos para ejecutarse sobre la NPU Hexagon de Qualcomm. El paquete incluye tres componentes empaquetados en formato ONNX/QNN: un tower de vision a 384x384 en W8A16, un tower de audio en W8A16 y un decoder de texto en W4A16 con KV cache en UINT8 y longitud de contexto de 1024 tokens.

El modelo base es un modelo omni (texto, imagen y audio) de 1.3 mil millones de parametros orientado a conversacion, con soporte de coreano e ingles. Su relevancia radica en que demuestra la ejecucion local de un modelo multimodal sobre hardware de borde (Qualcomm QCS6490 DragonWing, Hexagon HTP v68), con un decoder de texto de solo 740 MB y latencias de milisegundos para los towers de vision y audio.

La distribucion esta pensada para desarrolladores que quieran desplegar inferencia multimodal en dispositivos con NPU Qualcomm sin depender de GPU ni de la nube, usando el stack onnxruntime-qnn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base omni con tower de vision, tower de audio y decoder de texto; empaquetado como binarios QNN) |
| Parametros totales | 1.3B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el decoder de texto) |
| Tipos de cuantizacion | W4A16 (decoder de texto) y W8A16 (towers de vision y audio); KV cache en UINT8 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | Binarios de contexto QNN / ONNX (libreria onnxruntime, backend onnxruntime-qnn) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su caracter omni: un tower de vision que procesa imagenes a 384x384, un tower de audio y un decoder de texto autorregresivo. El paquete de Xylolabs no reentrena el modelo, sino que lo compila y cuantiza para el backend QNN de Qualcomm: el decoder de texto usa cuantizacion de pesos W4A16 con KV cache en UINT8, y los towers de vision y audio usan W8A16.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. Tampoco hay informacion sobre innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.) en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagenes (image-text-to-text) mediante el tower de vision a 384x384.
- Comprension de audio mediante el tower de audio (entrada de audio en el pipeline omni).
- Razonamiento multimodal combinando texto, imagen y audio en una misma conversacion.
- Capacidad conversacional multi-turno limitada por la ventana de contexto de 1024 tokens.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de generacion de codigo o matematicas especificas.

## Casos de uso

- Asistente multimodal en dispositivos de borde: ejecutar un asistente que responde a preguntas sobre imagenes o audio directamente en un dispositivo con NPU Qualcomm, sin conexion a la nube, aprovechando los binarios QNN precompilados y el bajo consumo del Hexagon HTP.
- Descripcion de imagenes en coreano e ingles: el tower de vision a 384x384 permite generar descripciones o responder preguntas sobre fotos en aplicaciones de accesibilidad o catalogacion, con una latencia medida de 748.3 ms en QCS6490.
- Transcripcion y analisis de audio local: el tower de audio (63.9 ms de latencia en QCS6490) habilita casos como notas de voz, comandos por voz o analisis de clips cortos en dispositivos empotrados.
- Prototipado de inferencia en NPU: usar el paquete como referencia para validar pipelines onnxruntime-qnn y medir rendimiento en hardware Qualcomm antes de integrar un modelo propio.
- Aplicaciones de kiosco o electrodomestico inteligente: conversaciones cortas con contexto de 1024 tokens para interacciones de voz e imagen en pantallas empotradas, donde no cabe un modelo mayor.
- Evaluacion comparativa de cuantizacion: comparar la paridad del decoder W4A16 (exacta en KO/EN segun el autor) y de los towers W8A16 (coseno 0.9860 en vision, 0.9907 en audio) frente al modelo base en FP para decidir si la perdida de precision es aceptable en produccion.
- Investigacion en modelos omni de borde: estudiar el compromiso entre tamano (740 MB de decoder), contexto (1024 tokens) y capacidades multimodales en un dispositivo de bajo consumo.

## Benchmarks y rendimiento

Medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Velocidad / latencia | Paridad |
|---|---|---|---|---|---|
| Decoder de texto | QCS6490 DragonWing | W4A16 + UINT8 KV | 740 MB (AR=1) | pp128 130.54 / tg32 6.95 | exacta KO/EN |
| Tower de vision | QCS6490 DragonWing | W8A16 | 129.2 MB | 748.3 ms | 0.9860 cos |
| Tower de audio | QCS6490 DragonWing | W8A16 | 121.8 MB | 63.9 ms | 0.9907 cos |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete completo ocupa 1.9 GB en disco; el decoder de texto pesa 740 MB, el tower de vision 129.2 MB y el tower de audio 121.8 MB.
- GPU recomendadas: no aplica; el paquete esta compilado para NPU Qualcomm Hexagon (QNN), no para GPU.
- Hardware objetivo verificado: Qualcomm QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`.
- Cabe en hardware de borde con NPU Qualcomm; no esta pensado para GPU de consumo ni para ejecucion en CPU con el stack indicado.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, script `run_kanana_omni.py` incluido en el repo; dependencias: onnxruntime, onnxruntime-qnn, numpy, tokenizers<1, pillow, soundfile, huggingface-hub.
- Latencia y throughput medidos en QCS6490: decoder de texto con pp128 a 130.54 y tg32 a 6.95 (unidades segun BENCHMARKS.md del repo); vision 748.3 ms; audio 63.9 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia |
|---|---|---|---|---|
| kanana-2-o-1.3b-QC | 1.3B | 1024 | QNN / onnxruntime-qnn (NPU Qualcomm) | Kanana Open License |
| kakaocorp/kanana-2-o-1.3b | 1.3B | No disponible | Pesos originales del modelo base | Kanana Open License |
| Alternativas omni de borde de ~1-2B | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos omni de tamano similar no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base sin cuantizar, del que este paquete es una version cuantizada para NPU.

## Limitaciones y advertencias

- Ventana de contexto muy corta (1024 tokens), lo que limita conversaciones largas y documentos extensos.
- Solo soporta coreano e ingles; no hay soporte documentado de espanol.
- La cuantizacion W4A16 del decoder y W8A16 de los towers introduce perdida de precision (paridad coseno 0.9860 en vision y 0.9907 en audio); la paridad del texto se declara exacta en KO/EN, pero no se detalla el metodo de evaluacion.
- Riesgo de alucinacion no evaluado en la documentacion disponible.
- Restricciones de licencia: Kanana Open License Agreement; es necesario revisar el archivo LICENSE y NOTICE antes de cualquier uso comercial.
- Dependencia fuerte de hardware Qualcomm Hexagon; no es portable a GPU o CPU sin recompilar o usar el modelo base.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm Incorporated.
- El modelo base tiene 1.3B parametros, por lo que su capacidad de razonamiento complejo, codigo y matematicas es limitada en comparacion con modelos mayores.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets/quantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia y avisos: archivos LICENSE y NOTICE en el repositorio de Hugging Face.
