# Xylolabs/kanana-2-o-1.3b-QC

## Resumen

kanana-2-o-1.3b-QC es una distribucion cuantizada de kakaocorp/kanana-2-o-1.3b compilada por Xylolabs como context binaries de QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de SoCs Qualcomm. El pipeline declarado es image-text-to-text, de modo que el paquete no solo incluye el decodificador de texto, sino tambien una torre de vision (384x384 en W8A16) y una torre de audio (tamano de 5.12 s en W8A16). El proyecto es comunitario e independiente, sin afiliacion ni patrocinio de Qualcomm.

La relevancia de esta publicacion esta en que traslada un modelo multimodal de 1.3B parametros al ecosistema onnxruntime-qnn, permitiendo inferencia local en hardware movil y de borde de Qualcomm (probado en QCS6490 DragonWing, Hexagon HTP v68) sin depender de una GPU dedicada. El repositorio pesa 1.9 GB, mientras que los binarios individuales miden con precision: 739 MB el decodificador de texto, 129.2 MB la torre de vision y 121.8 MB la torre de audio. La actualizacion del 29 de diciembre de 2026 rehizo el decodificador con fotos y voz en la calibracion y mejora la tasa de acierto en 96 preguntas cortas de 60 a 76.

El modelo esta sujeto a la Kanana Open License Agreement de Kakao, no a una licencia permisiva de tipo MIT o Apache, lo que condiciona su uso comercial y su redistribucion. Los idiomas declarados son coreano (ko) e ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base kanana-2-o; el paquete incluye decodificador de texto, torre de vision y torre de audio) |
| Parametros totales | 1,3B (segun el nombre del checkpoint base kanana-2-o-1.3b) |
| Parametros activos | No disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el decodificador) |
| Tipos de cuantizacion | Decodificador W4A16 con KV cache UINT8; torre de vision W8A16; torre de audio W8A16 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | Context binaries QNN (ONNX Runtime QNN / onnxruntime-qnn); no se declaran safetensors ni GGUF |
| Libreria | onnxruntime |
| Tamano del repo | 1.9 GB |
| Tamano de binarios | Texto 739 MB (AR=1), vision 129.2 MB, audio 121.8 MB |
| Entrada multimodal | Imagen 384x384, audio 5.12 s |
| Resolucion de vision | 384x384 |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo base kanana-2-o-1.3b, ni cifras de tokens de entrenamiento, composicion del dataset o fases de RLHF/DPO. Lo que si documenta la model card es la compilacion: el paquete contiene binarios QNN generados para la NPU Hexagon de Qualcomm, con un decodificador de texto cuantizado en W4A16 y cache KV en UINT8, y dos torres en W8A16. El decodificador trabaja con una longitud de contexto de 1024 tokens. La torre de vision procesa imagenes de 384x384 y la torre de audio ventanas de 5.12 segundos.

La innovacion practica de esta version es de calibracion, no de arquitectura. Segun el changelog del 29 de diciembre de 2026, el decodificador fue regenerado con fotografias y voz incluidas en la calibracion; la version anterior podia interrumpir la descripcion de una imagen y escribir asteriscos hasta agotar el limite de tokens. El resultado medido en la bateria de 96 preguntas cortas paso de 60 a 76 aciertos, mientras las torres de vision y audio permanecieron sin cambios respecto a la version previa.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagen-texto: descripcion de imagenes y respuesta a preguntas sobre una imagen, con entrada fijada a 384x384.
- Comprension de audio: la torre de audio acepta segmentos de 5.12 s, procesando voz y sonido dentro del pipeline onnxruntime-qnn.
- Inferencia ejecutable en la NPU Hexagon (HTP v68 en el equipo de pruebas QCS6490 DragonWing) en modo `burst`.
- Paquete autocontenido con script de ejemplo (`run_kanana_omni.py`) que admite `--image`, `--prompt` y `--max-new-tokens`.
- Soporte de tool calling, agentes, razonamiento multi-paso o thinking mode: no disponible / no declarado en la informacion.
- Capacidades matematicas y de generacion de codigo: no declaradas.

## Casos de uso

- Asistentes locales en dispositivos moviles y de borde con SoC Qualcomm: el paquete se ejecuta mediante onnxruntime-qnn sobre Hexagon, sin GPU dedicada, lo que permite desplegar un modelo multimodal de 1.3B en equipos con QCS6490 u otros HTP v68 y superiores.
- Descripcion de imagenes en aplicaciones de accesibilidad: la torre de vision en W8A16 ocupa 129.2 MB y resuelve en 748,3 ms en el equipo de pruebas, un coste compatible con dar salida a descripciones breves de fotos en movilidad.
- Interfaces por voz de alcance corto: con la torre de audio a 63.9 ms para segmentos de 5.12 s, el modelo encaja en utilidades que transcriben o interpretan comandos de voz cortos dentro del dispositivo, sin enviar audio a la nube.
- Modo avion o entornos sin conectividad: al ejecutarse completamente en local, sirve para aplicaciones de campo que necesitan describir fotos o interpretar audio sin red.
- Prototipado y evaluacion de NPUs Qualcomm: el repositorio incluye binarios y benchmark medido, de modo que sirve como referencia base para validar pipelines onnxruntime-qnn frente a XylolabsInc/npu-benchmarks.
- Clasificacion y filtrado multimodal en borde: para aplicaciones que deben asociar una imagen con una pregunta corta y devolver una etiqueta o respuesta, el limite de 1024 tokens de contexto es suficiente y el coste de memoria baja respecto a alternativas en FP16.
- Aplicaciones coreano-ingles en dispositivos: aprovecha el soporte nativo de ko y en del modelo base para interfaces bilingues, por ejemplo productos en el mercado surcoreano.

## Benchmarks y rendimiento

Resultados medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|
| Decodificador de texto | W4A16 + KV UINT8 | 739 MB (AR=1) | pp128: 129.76; tg32: 6.74 | 76 de 96 preguntas acertadas |
| Torre de vision | W8A16 | 129.2 MB | 748.3 ms | coseno 0.9860 |
| Torre de audio | W8A16 | 121.8 MB | 63.9 ms | coseno 0.9907 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparacion con modelos similares. Las cifras de `pp128` y `tg32` corresponden a metricas de procesamiento de prompt y generacion de tokens del equipo de pruebas, segun el formato habitual de estas medidas.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm con backend onnxruntime-qnn (probado en QCS6490 DragonWing, HTP v68); no es un paquete para GPU NVIDIA ni para llama.cpp.
- VRAM/RAM: no se indica un requisito de memoria del sistema, pero el reparto de pesos (739 MB + 129.2 MB + 121.8 MB) sumado a la cache KV en UINT8 para 1024 tokens del decodificador determina el uso de memoria dispondria del HTP.
- GPUs: no aplica; el hardware de referencia es un SoC Qualcomm, no una GPU de servidor ni de consumidor.
- Cabe en consumer GPU: no disponible; el formato QNN no esta pensado para GPUs de consumo.
- Despliegue: onnxruntime con el paquete onnxruntime-qnn; dependencias declaradas en el quickstart: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow`, `soundfile`, `huggingface-hub`. No se documentan vLLM, TGI ni Ollama.
- Latencia: 748.3 ms la torre de vision, 63.9 ms la torre de audio; el decodificador de texto reporta `pp128` 129.76 y `tg32` 6.74 en el equipo de referencia.
- Descarga: el repositorio completo ocupa 1.9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Formato / backend | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|---|
| Xylolabs/kanana-2-o-1.3b-QC | 1,3B (base) | 1024 tokens | texto, imagen, audio | QNN context binaries (onnxruntime-qnn) | Kanana Open License | 76/96 preguntas cortas; vision 748.3 ms; audio 63.9 ms en QCS6490 |
| kakaocorp/kanana-2-o-1.3b (base) | 1,3B | no disponible | imagen-texto | no disponible (pesos originales) | Kanana Open License | no disponible |
| Alternativas multimodales de ~1-2B para borde | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion disponible es frente al checkpoint base de Kakao del que deriva; no se han publicado en la fuente modelos equivalentes de cifras comparables para esta distribucion.

## Limitaciones y advertencias

- La ventana de contexto es de solo 1024 tokens, insuficiente para conversaciones largas, documentos extensos o razonamiento multi-paso.
- La cuantizacion W4A16 del decodificador degrada la calidad: la propia model card reporta 76 aciertos de 96 en preguntas cortas, lo que implica 20 fallos, y advierte de un fallo previo en el que el modelo interrumpia descripciones de imagen y generaba asteriscos hasta el limite de tokens.
- Riesgo de alucinacion presente y agravado por la cuantizacion agresiva; la paridad de las torres se mide con similitud coseno (0.9860 y 0.9907), no con exactitud de tareas.
- El formato es exclusivo de la NPU Hexagon de Qualcomm; no se puede portar directamente a GPU, CPU generica ni a otros backends sin reconvertir desde el modelo base.
- Solo cubre coreano e ingles; el rendimiento en castellano no esta evaluado ni declarado.
- La licencia kanana-open-license no es permisiva: obliga a cumplir la legislacion aplicable y las Kakao Guidelines for Responsible AI, y esas obligaciones se extienden a cualquiera que reciba los archivos.
- La model card advierte de que es un proyecto comunitario independiente y no cuenta con respaldo ni patrocinio de Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- No hay documentacion sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad; no se han publicado resultados de benchmarks estandar para contexto de comparacion.
- El repositorio tiene pocas descargas (182) y ningun like en el momento de la consulta, por lo que la comunidad de validacion externa es muy reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revision del modelo base referenciada: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-qc/
- Repositorio de benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de utilidades BFP/GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guias de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- BENCHMARKS.md y NOTICE: referenciados en la model card como archivos dentro del repositorio de Hugging Face.
