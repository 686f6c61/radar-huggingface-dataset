# Xylolabs/kanana-2-o-1.3b-QCS6490

## Resumen

kanana-2-o-1.3b-QCS6490 es una distribucion cuantizada del modelo multimodal kakaocorp/kanana-2-o-1.3b, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon (HTP v68) de la plataforma Qualcomm QCS6490 DragonWing. No es un modelo nuevo: es un empaquetado de binarios de contexto QNN (Qualcomm Neural Network) que incluye el decodificador de texto en W4A16, la torre de vision en W8A16 a resolucion 384x384 y la torre de audio en W8A16.

El modelo base es un modelo omni (texto, imagen y audio) de 1.300 millones de parametros orientado a conversacion, con soporte de coreano e ingles. El interes de esta version concreta es que permite inferencia local en hardware de borde Qualcomm sin GPU dedicada, con un decodificador de 740 MB y una ventana de contexto de 1024 tokens.

Su relevancia practica es acotada pero clara: sirve como referencia reproducible para desplegar modelos multimodales pequenos en dispositivos con NPU, con cifras de rendimiento medidas y verificadas por el autor en el propio SoC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo omni multimodal (texto + vision + audio) con decodificador transformer; empaquetado como binarios QNN para Hexagon NPU |
| Parametros totales | 1.3B (segun el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 1024 tokens (ctx_len del decodificador cuantizado) |
| Tipos de cuantizacion | Decodificador W4A16 con KV en UINT8; torres de vision y audio en W8A16 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime con onnxruntime-qnn); repositorio de 1.9 GB |
| Hardware objetivo | Qualcomm QCS6490 DragonWing, Hexagon HTP v68 |
| Tamano de binarios | Texto 740 MB (AR=1), vision 129.2 MB, audio 121.8 MB |

## Arquitectura y entrenamiento

El modelo base, kakaocorp/kanana-2-o-1.3b, es un modelo multimodal de la familia Kanana 2 de Kakao Corp. que acepta entradas de texto, imagen y audio y produce texto. La informacion disponible no detalla la arquitectura interna exacta del modelo base (tipo de encoder visual, encoder de audio o mecanismo de fusion), ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

La contribucion de esta distribucion es la cuantizacion y compilacion a binarios QNN para la NPU Hexagon. El decodificador de texto se cuantiza a W4A16 con cache KV en UINT8 y se compila con longitud de contexto fija de 1024 tokens. Las torres de vision (a 384x384) y de audio se mantienen en W8A16, presumiblemente para preservar la fidelidad numerica en las etapas sensibles de percepcion. El autor reporta paridad exacta en coreano e ingles para el decodificador y similitud coseno de 0.9860 (vision) y 0.9907 (audio) frente a la referencia.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagen (image-text-to-text) con torre de vision a 384x384.
- Comprension de audio con torre de audio dedicada (5,12 s de audio procesados en 63,9 ms en el SoC de referencia).
- Razonamiento multimodal basico dentro de una ventana de contexto de 1024 tokens.
- Ejecucion local en NPU Qualcomm Hexagon mediante ONNX Runtime con el execution provider QNN.
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido ni capacidades de agentes multi-paso.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo cabe en 740 MB para el decodificador y corre en la NPU de un SoC QCS6490, lo que permite integrar un asistente de voz y texto en equipos industriales, kioscos o dispositivos IoT sin conexion a la nube.
- Descripcion de imagenes en camaras inteligentes: con la torre de vision a 384x384 y 748 ms de latencia, es viable generar descripciones o etiquetas de fotogramas en aplicaciones de vigilancia, inspeccion visual o accesibilidad.
- Transcripcion y respuesta por voz en coreano: la torre de audio procesa 5,12 s de audio en 63,9 ms, adecuada para asistentes de voz en coreano donde se requiera baja latencia y privacidad local.
- Evaluacion de despliegues QNN: el repositorio sirve como referencia reproducible para ingenieros que quieran medir latencia y paridad de modelos multimodales en Hexagon antes de llevar sus propios modelos a produccion.
- Demos y prototipos en hardware DragonWing: util para validar pipelines image-text-to-text y audio-text-to-text en placas QCS6490 durante la fase de diseno de producto.
- Analisis de documentos escaneados con texto en coreano o ingles: la combinacion vision + texto permite extraer y resumir contenido de imagenes de documentos en un contexto de 1024 tokens, suficiente para fragmentos cortos.

## Benchmarks y rendimiento

Medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Precision | Binario | Rendimiento / latencia | Paridad |
|---|---|---|---|---|
| Decodificador de texto | W4A16 + KV UINT8 | 740 MB (AR=1) | pp128: 130,54; tg32: 6,95 | Exacta en KO/EN |
| Torre de vision | W8A16 | 129,2 MB | 748,3 ms | 0,9860 coseno |
| Torre de audio | W8A16 | 121,8 MB | 63,9 ms | 0,9907 coseno |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores miden rendimiento de inferencia y fidelidad numerica frente al modelo de referencia, no calidad de tarea.

## Requisitos de hardware

- Hardware objetivo: Qualcomm QCS6490 DragonWing con NPU Hexagon HTP v68; no esta pensado para GPU convencional.
- Memoria: los binarios suman aproximadamente 991 MB (740 + 129,2 + 121,8 MB); el repositorio completo ocupa 1,9 GB.
- VRAM en GPU: no aplica; el despliegue es via onnxruntime-qnn sobre la NPU.
- No cabe ni se distribuye para GPUs de consumo como RTX 4090; para ese escenario habria que usar el modelo base kakaocorp/kanana-2-o-1.3b con otro formato.
- Opciones de despliegue: ONNX Runtime con execution provider QNN (`onnxruntime-qnn`), script `run_kanana_omni.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en el SoC de referencia: 130,54 tokens/s en prefill de 128 tokens (pp128) y 6,95 tokens/s en generacion (tg32); vision en 748,3 ms por imagen; audio en 63,9 ms por 5,12 s de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-o-1.3b-QCS6490 | 1,3B | 1024 | NPU Hexagon QCS6490 | kanana-open-license | Hugging Face |
| kakaocorp/kanana-2-o-1.3b | 1,3B | No disponible | GPU / CPU | kanana-open-license | Hugging Face |
| Modelos multimodales de ~1-2B (p. ej. familias Qwen-VL o SmolVLM) | 1-2B | Variable, tipicamente 4K-32K | GPU / CPU | Variable | Hugging Face |

La comparativa detallada con alternativas no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base es el formato: esta version solo funciona en NPU Hexagon con contexto fijo de 1024 tokens, mientras que el base admite despliegue general.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens: insuficiente para conversaciones largas, documentos extensos o razonamiento multi-paso.
- Solo coreano e ingles; no hay soporte declarado de castellano.
- Orientado exclusivamente a NPU Qualcomm Hexagon HTP v68 (QCS6490); no es portable a GPU o CPU sin reconvertir el modelo base.
- La licencia kanana-open-license puede imponer restricciones al uso comercial; es necesario revisar el texto completo en el archivo LICENSE del repositorio antes de usarlo en produccion.
- Riesgo de alucinacion propio de un modelo de 1,3B, agravado por la cuantizacion W4A16 del decodificador.
- Paridad exacta reportada solo para el decodificador; las torres de vision y audio presentan similitud coseno inferior a 1 (0,9860 y 0,9907), lo que implica pequenas divergencias numericas.
- La cuantizacion y los benchmarks los publica un tercero (Xylolabs), no Kakao Corp.; no hay validacion independiente en la informacion disponible.
- Proyecto comunitario no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-QCS6490
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio de Hugging Face)
- LICENSE y NOTICE (dentro del repositorio de Hugging Face)
