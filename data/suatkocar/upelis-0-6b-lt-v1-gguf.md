# suatkocar/upelis-0.6b-lt-v1-GGUF

## Resumen

Upelis v1 (lituano) en formato GGUF es una cuantización del modelo de reconocimiento automático del habla `datolabs/upelis-0.6b-lt-v1`, desarrollado por Datolabs y derivado a su vez de `nvidia/nemotron-labs-unified-asr-0.6b`. El modelo transcribe voz hablada en lituano y ha sido convertido por `suatkocar` para Talkzz, la aplicación de dictado que lo utiliza en producción.

La relevancia de esta versión concreta es práctica: el modelo base se distribuye en formato `.nemo`, y esta conversión lo empaqueta en un único fichero GGUF de 485 MB con matrices redondeadas a 4 bits (Q4_K_M), de modo que se puede ejecutar en un Mac sin conexión a internet mediante `transcribe-cli` de transcribe.cpp 0.6.0. No se ha realizado ningún entrenamiento adicional durante la conversión.

El modelo cuenta con 626.702.592 parámetros (aproximadamente 0,6 mil millones), está especializado exclusivamente en lituano (`lt`) y se publica bajo licencia OpenMDW 1.1 con obligaciones de atribución a Datolabs, NVIDIA, la Universidad Vytautas Magnus, la Universidad de Vilnius, el Instituto de la Lengua Lituana y Mozilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (descendiente de nvidia/nemotron-labs-unified-asr-0.6b; el modelo base se distribuye como .nemo) |
| Parametros totales | 626.702.592 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (matrices grandes redondeadas a 4 bits) |
| Idiomas soportados | Lituano (lt) |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (fichero unico `upelis-0.6b-lithuanian-Q4_K_M.gguf`, 485 MB) |

## Arquitectura y entrenamiento

Esta publicacion es una conversion de formato, no un entrenamiento. Segun la model card, los pesos de `upelis-0.6b-lt-v1.nemo` (commit `e1e54363`) se escribieron en formato GGUF y las matrices grandes se redondearon a 4 bits; no se entreno nada mas. El script de conversion esta disponible en el repositorio `suatkocar/Talkzz-models` (carpeta `make`).

El modelo original deriva de `nvidia/nemotron-labs-unified-asr-0.6b`, un modelo ASR de NVIDIA con licencia OpenMDW 1.1. El entrenamiento de Datolabs uso LIEPA-3 (dataset de la Universidad Vytautas Magnus, la Universidad de Vilnius y el Instituto de la Lengua Lituana, CC BY 4.0, con cambios en puntuacion, mayusculas y numeros de las transcripciones) y Mozilla Common Voice 22.0 (CC0). No se dispone de datos sobre numero total de tokens, composicion exacta del dataset ni tecnicas de alineacion o RLHF.

## Capacidades

- Reconocimiento automatico del habla (ASR) en lituano: transcribe audio hablado a texto.
- Inferencia offline en Mac mediante `transcribe-cli` de transcribe.cpp 0.6.0.
- Entrada de audio en WAV, 16 kHz, mono, segun la model card.
- Dictado en tiempo real o diferido (uso declarado en la aplicacion Talkzz).
- Formato de un solo fichero GGUF, facil de distribuir y cargar.
- Soporte de tool calling, agentes, vision, audio de salida o razonamiento multi-paso: no disponible (el modelo es exclusivamente ASR).

## Casos de uso

- Dictado de texto en lituano en aplicaciones de escritorio: integrar `transcribe-cli` o la libreria transcribe.cpp en una app tipo Talkzz para transcribir notas de voz localmente, sin enviar audio a la nube, gracias al unico fichero GGUF de 485 MB.
- Subtitulado de grabaciones en lituano: procesar ficheros WAV de 16 kHz mono por lotes desde un script de linea de comandos para generar transcripciones de entrevistas, clases o reuniones.
- Transcripcion offline en equipos sin conexion: el modelo cabe en memoria de un Mac y no requiere red, lo que lo hace adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Asistencia a la transcripcion en estudios de investigacion linguistico: uso en corpus de lituano para preanotacion manual, aprovechando que el modelo fue entrenado con LIEPA-3 y Common Voice 22.0.
- Integracion en pipelines de accesibilidad: dictado por voz para usuarios con movilidad reducida en aplicaciones lituanas, ejecutando el modelo localmente.
- Prototipado de aplicaciones de voz en lituano: validar rapidamente un flujo de ASR con un modelo ligero (0,6 B) antes de invertir en infraestructura de modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina del modelo original (`datolabs/upelis-0.6b-lt-v1`) para conocer su calidad de transcripcion.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 0,5 GB con cuantizacion Q4_K_M (el fichero ocupa 485 MB).
- GPU recomendadas: no disponible. El caso de uso declarado es un Mac sin conexion a internet; se ejecuta mediante transcribe.cpp, no se documentan GPU concretas.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; por tamano (0,6 B en 4 bits) es compatible con cualquier equipo con al menos ~1 GB de memoria libre si transcribe.cpp lo permite.
- Opciones de despliegue: transcribe.cpp 0.6.0 (`transcribe-cli -m upelis-0.6b-lithuanian-Q4_K_M.gguf recording.wav`). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Upelis v1 lt (esta publicacion, GGUF Q4_K_M) | 626.702.592 | Lituano | GGUF | OpenMDW 1.1 | Conversion de 485 MB para transcribe.cpp |
| `datolabs/upelis-0.6b-lt-v1` | 0,6 B (aproximado) | Lituano | .nemo | OpenMDW 1.1 | Modelo base sin cuantizar |
| `nvidia/nemotron-labs-unified-asr-0.6b` | 0,6 B (aproximado) | No disponible | No disponible | OpenMDW 1.1 | Modelo origen de NVIDIA del que deriva Upelis |

No se han encontrado en la informacion proporcionada otros modelos ASR lituanos comparables ni datos de rendimiento para establecer comparativas cuantitativas.

## Limitaciones y advertencias

- Es un modelo exclusivamente de reconocimiento del habla en lituano; no genera texto libre, codigo ni razonamiento.
- Al estar cuantizado a 4 bits (Q4_K_M), puede presentar perdida de precision frente al modelo base `.nemo`, especialmente en audio con ruido o acentos no vistos.
- Riesgo de alucinacion en transcripcion: los modelos ASR pueden inventar palabras en silencios, ruido de fondo o solapamientos de hablantes; no hay datos publicados sobre tasas de error.
- Formato de audio restringido: WAV, 16 kHz, mono, segun la model card.
- Uso comercial permitido bajo OpenMDW 1.1, pero con obligaciones de atribucion: deben conservarse los nombres de Datolabs, NVIDIA, la Universidad Vytautas Magnus, la Universidad de Vilnius, el Instituto de la Lengua Lituana y Mozilla, y el NOTICE del autor debe acompanar al fichero.
- La conversion ha sido realizada por un tercero (`suatkocar`), no por el autor del modelo; para cuestiones sobre la calidad del modelo original se remite a Datolabs.
- Sin soporte documentado de otras librerias de inferencia distintas de transcribe.cpp.
- Publicacion reciente con 0 descargas y 0 likes en el Hub; no hay evidencia publica de uso masivo.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/suatkocar/upelis-0.6b-lt-v1-GGUF
- Modelo base: https://huggingface.co/datolabs/upelis-0.6b-lt-v1
- Repositorio de conversion: https://github.com/suatkocar/Talkzz-models/tree/main/make
- Incidencias sobre el fichero GGUF: https://github.com/suatkocar/Talkzz-models/issues
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Aplicacion Talkzz: https://talkzz.app
