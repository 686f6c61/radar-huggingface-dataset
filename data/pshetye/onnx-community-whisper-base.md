# pshetye/onnx-community-whisper-base

## Resumen

`pshetye/onnx-community-whisper-base` es una copia espejo, sin modificaciones, de los ficheros del repositorio `onnx-community/whisper-base` (revision `27a07b4b52b3a4c5886134bb4320e93e1a4bbc7c`). Se trata de la version en formato ONNX del modelo Whisper Base de OpenAI, un sistema de reconocimiento automatico del habla (ASR) basado en arquitectura encoder-decoder transformer. El autor de este repositorio, `pshetye`, no ha modificado ni reentrenado el modelo: lo replica para que la plataforma TinyBench.Tools pueda descargar los pesos de forma fiable, verificando cada fichero mediante SHA-256.

El modelo resuelve la transcripcion de audio a texto y tareas derivadas (traduccion al ingles desde otros idiomas, deteccion de idioma, marcas de tiempo). Su relevancia practica radica en que los pesos estan cuantizados en ONNX, lo que permite ejecucion en CPU y en entornos con recursos limitados mediante ONNX Runtime, sin necesidad de GPU dedicada. El tamano total del repositorio es de aproximadamente 0,1 GB, con un encoder de 23,2 MB y un decoder fusionado de 53,7 MB en sus versiones cuantizadas.

Al ser una copia byte a byte del original, todas las caracteristicas tecnicas, limitaciones y comportamiento corresponden al modelo Whisper Base de OpenAI en su exportacion ONNX de la comunidad, no a una variante propia de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base) |
| Parametros totales | no disponible (Whisper Base ronda los 74 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | pesos cuantizados en ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`); el tipo exacto de cuantizacion no se detalla |
| Idiomas soportados | no disponible en la ficha; Whisper Base original es multilingue, pero no se confirma en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder y decoder separados, decoder fusionado) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de OpenAI: un encoder transformer que procesa espectrogramas Mel de audio y un decoder autorregresivo que genera tokens de texto. En esta exportacion ONNX, el encoder y el decoder se distribuyen en dos ficheros separados, con el decoder en su variante "merged" (fusionada), lo que simplifica el grafo de inferencia al integrar las proyecciones de atencion cruzada y las claves/valores cacheadas. Los pesos estan cuantizados, lo que reduce el peso del modelo a unos 77 MB combinados.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o ajuste fino. Al ser una copia del modelo original de OpenAI, se asume el entrenamiento descrito en la publicacion de Whisper (680.000 horas de audio supervisado, multilingue y multitarea), pero este dato no se confirma en la model card de este repositorio. La unica innovacion destacable de esta copia es la verificacion por SHA-256 de cada fichero para garantizar la integridad de la descarga.

## Capacidades

- Transcripcion de audio a texto (reconocimiento automatico del habla).
- Traduccion de audio a texto en ingles desde otros idiomas (capacidad heredada de Whisper, no confirmada explicitamente en la ficha).
- Deteccion de idioma del audio de entrada (segun el comportamiento estandar de Whisper).
- Generacion de marcas de tiempo a nivel de segmento (comportamiento estandar de Whisper).
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta soporte de vision ni audio mas alla de la transcripcion.
- Capacidades multilingues: no confirmadas en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo puede convertir grabaciones de audio en texto ejecutandose en CPU mediante ONNX Runtime, lo que lo hace adecuado para aplicaciones de escritorio o servidores sin GPU.
- Subtitulado automatico de videos: genera transcripciones con marcas de tiempo que pueden convertirse en ficheros SRT o VTT, util para plataformas de contenido o archivado de material audiovisual.
- Procesamiento por lotes en entornos con recursos limitados: al ocupar menos de 100 MB en pesos cuantizados, permite desplegar pipelines de transcripcion en contenedores pequenos o dispositivos edge.
- Prototipado rapido de aplicaciones de voz: su formato ONNX y su licencia Apache-2.0 facilitan la integracion en demos y pruebas de concepto sin depender de servicios en la nube.
- Verificacion de integridad en pipelines de datos: el repositorio incluye hashes SHA-256 de cada fichero, lo que permite validar descargas en sistemas de CI/CD o en entornos con requisitos de reproducibilidad.
- Educacion e investigacion: sirve como referencia para estudiar la exportacion ONNX de modelos ASR y comparar el rendimiento de la cuantizacion frente al modelo original en FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, los pesos cuantizados ocupan menos de 100 MB, por lo que la VRAM necesaria es minima (no se proporcionan cifras exactas).
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede ejecutar el modelo, aunque su tamano reducido hace que la GPU no sea imprescindible.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (principal), integrable en aplicaciones Python, C++, C# o JavaScript mediante los bindings de ONNX Runtime; no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pshetye/onnx-community-whisper-base (este) | no disponible | no disponible | ONNX cuantizado | Apache-2.0 | Hugging Face |
| onnx-community/whisper-base (original) | no disponible | no disponible | ONNX cuantizado | Apache-2.0 | Hugging Face |
| openai/whisper-base | no disponible | no disponible | PyTorch (safetensors/bin) | Apache-2.0 | Hugging Face |
| openai/whisper-small | no disponible | no disponible | PyTorch | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La diferencia principal entre este repositorio y el original de `onnx-community` es unicamente la ubicacion y la verificacion por hash; el contenido es identico byte a byte.

## Limitaciones y advertencias

- Al ser una copia sin modificaciones, hereda todas las limitaciones del Whisper Base original: posible sesgo en la transcripcion segun acento, ruido de fondo o calidad del audio.
- Riesgo de alucinacion: Whisper puede generar texto plausible pero incorrecto en segmentos de silencio o audio poco claro; este riesgo no se mitiga en esta copia.
- No se documentan los idiomas soportados en esta ficha, aunque el modelo original es multilingue; conviene verificar el comportamiento en el idioma objetivo antes de usarlo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y los ficheros de la carpeta `original/` que acompanan al repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no cuenta con validacion de la comunidad mas alla de la verificacion SHA-256 del propio autor.
- No se proporcionan datos sobre latencia, throughput ni precision en benchmarks, por lo que no es posible garantizar un rendimiento concreto en produccion sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pshetye/onnx-community-whisper-base
- Repositorio original en Hugging Face: https://huggingface.co/onnx-community/whisper-base/tree/27a07b4b52b3a4c5886134bb4320e93e1a4bbc7c
- Plataforma TinyBench.Tools: https://tinybench.tools
- Modelo Whisper Base de OpenAI (referencia): https://huggingface.co/openai/whisper-base
