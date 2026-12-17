# skierdu/parakeet-tdt-0.6b-v2-onnx-int8

## Resumen

`skierdu/parakeet-tdt-0.6b-v2-onnx-int8` es una copia fija y verificada del export ONNX en cuantizacion int8 del modelo de reconocimiento automatico del habla NVIDIA Parakeet TDT 0.6B v2 (`nvidia/parakeet-tdt-0.6b-v2`). El autor, skierdu, no introduce cambios: los cinco ficheros que componen el repositorio se copian byte a byte desde `istupakov/parakeet-tdt-0.6b-v2-onnx` en la revision `41d4fb3bd557d47b9d48e0af8160f2fe7d3c05b9`, y cada uno se valida mediante SHA-256 antes de su uso, pensando en dictado en dispositivo dentro del software de Stonewick Systems.

El modelo base es un NeMo Conformer-TDT (Token-and-Duration Transducer) de 0,6 mil millones de parametros, disenado para transcripcion de voz en ingles con un equilibrio entre precision y coste computacional. La version ONNX int8 reduce el peso del encoder a unos 636 MB, lo que lo hace viable en CPU y en GPUs de consumo, y permite integrarlo en aplicaciones de escritorio sin depender de PyTorch ni de NeMo en tiempo de ejecucion.

Su relevancia actual radica en que ofrece una alternativa reproducible y auditable para dictado local: el repositorio publica hashes SHA-256 de todos los artefactos y la licencia CC BY 4.0 permite uso comercial con atribucion, lo que encaja en flujos de trabajo donde la privacidad del audio y la integridad de los binarios son requisitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR por ventanas de audio; ventana estandar de Parakeet TDT, no especificada en la informacion) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder-model.int8.onnx, decoder_joint-model.int8.onnx, nemo128.onnx) |
| Tamano del repositorio | 0,7 GB |
| Pipeline | automatic-speech-recognition |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo es un Conformer-TDT: un encoder Conformer (convoluciones + atencion) seguido de un decoder y un joint network que predicen, de forma conjunta, el token y su duracion. Esta variante TDT reduce el numero de pasos de decodificacion frente a un transducer clasico y suele ofrecer buen rendimiento en transcripcion en tiempo real. El export ONNX separa el encoder (`encoder-model.int8.onnx`, 636 MB) del decoder/joint (`decoder_joint-model.int8.onnx`, 16 MB) y anade `nemo128.onnx` (probablemente el extractor de caracteristicas de audio) y `vocab.txt`.

No se dispone de detalles sobre el dataset de entrenamiento, el numero de tokens de audio, ni sobre si se aplico RLHF/DPO (en ASR no es habitual). La model card del repositorio no documenta innovaciones adicionales mas alla de la propia arquitectura TDT y de la cuantizacion int8 aplicada al export. Toda la informacion de entrenamiento debe consultarse en la model card original de NVIDIA, no incluida en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion de audio a texto).
- Decodificacion TDT (token y duracion conjuntos), adecuada para transcripcion en tiempo real y por lotes.
- Ejecucion en ONNX Runtime, sin dependencia de PyTorch/NeMo en inferencia.
- Cuantizacion int8 para reducir huella de memoria y latencia en CPU y GPU de consumo.
- Integracion en aplicaciones de escritorio y moviles mediante ONNX Runtime (C++, C#, Python, Java, etc.).
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Dictado en dispositivo en aplicaciones de escritorio: el modelo se carga con ONNX Runtime y transcribe microfono en local sin enviar audio a la nube, cumpliendo requisitos de privacidad. El encoder int8 de 636 MB cabe en RAM de un portatil moderno.
- Subtitulado y transcripcion de reuniones en ingles: se procesa audio por ventanas y se obtienen transcripciones con marcas temporales; la decodificacion TDT reduce la latencia frente a transducers clasicos.
- Sistemas de atencion al cliente con voz en ingles: integrado en un pipeline de telefonia (por ejemplo, con un VAD previo), transcribe la llamada en tiempo real y alimenta un modulo de NLU posterior.
- Accesibilidad y control por voz: dictado para usuarios con movilidad reducida en software de escritorio, donde la verificacion SHA-256 del repositorio garantiza que los binarios no han sido manipulados.
- Analisis de grabaciones archivadas: transcripcion por lotes de horas de audio en ingles con CPU, usando ONNX Runtime con cuantizacion int8 para maximizar el rendimiento por nucleo.
- Integracion en pipelines CI/CD de evaluacion de ASR: al ser un export ONNX fijo y verificado por hash, sirve como referencia reproducible en tests de regresion de calidad de transcripcion.
- Prototipado de asistentes de voz locales: combinado con un LLM pequeno en ONNX, permite construir un asistente de voz completamente offline en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio solo documenta los hashes SHA-256 de los ficheros y la procedencia del export; no incluye WER, latencia ni comparativas. Para cifras de referencia del modelo base debe consultarse la model card de `nvidia/parakeet-tdt-0.6b-v2`, que no forma parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,7 GB para los pesos int8 (636 MB encoder + 16 MB decoder/joint + 139 KB extractor), mas el overhead de ONNX Runtime y los buffers de activacion; en la practica, entre 1 y 2 GB de RAM/VRAM.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime CUDA o DirectML; para este tamano son suficientes GTX 1650, RTX 3050, RTX 4060 o superiores. En entornos de servidor, A100/H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU (x86 con AVX2 o ARM64).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, JavaScript), con execution providers CPU, CUDA, DirectML, CoreML o TensorRT. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen del hardware, del execution provider y de la duracion del audio; la decodificacion TDT y la cuantizacion int8 estan orientadas a reducir ambos respecto al modelo en fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| skierdu/parakeet-tdt-0.6b-v2-onnx-int8 | 0,6 B | no disponible | en | CC BY 4.0 | ONNX int8 | Copia verificada por SHA-256 del export de istupakov |
| nvidia/parakeet-tdt-0.6b-v2 | 0,6 B | no disponible | en | CC BY 4.0 | NeMo (.nemo) | Modelo original de NVIDIA |
| istupakov/parakeet-tdt-0.6b-v2-onnx | 0,6 B | no disponible | en | CC BY 4.0 | ONNX (fp32/int8) | Export ONNX de referencia del que deriva este repositorio |
| Whisper large-v3 | 1,55 B | 30 s por ventana | multilingue | MIT | PyTorch, ONNX, GGUF | Alternativa multilingue; mayor tamano y coste |

La comparativa se limita a los modelos mencionados en la informacion; no se dispone de datos de rendimiento (WER) para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Solo soporta ingles; no transcribe otros idiomas.
- Es un modelo de ASR puro: no genera texto libre, no razona ni soporta tool calling.
- Riesgo de alucinacion en audio ruidoso o con voces superpuestas, comun en modelos TDT; conviene acompanarlo de un VAD y de filtros de calidad.
- La cuantizacion int8 puede degradar ligeramente el WER frente al modelo en fp32; no se publican cifras en la informacion disponible.
- Licencia CC BY 4.0: permite uso comercial con atribucion a NVIDIA y al autor del export; es obligatorio conservar el aviso de licencia y la atribucion.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es una copia personal de un tercero, no un release oficial de NVIDIA. La integridad depende de verificar los SHA-256 publicados.
- No se documentan sesgos especificos ni composicion del dataset de entrenamiento en la informacion proporcionada.
- Para produccion, conviene fijar la revision del repositorio y validar los hashes en el arranque de la aplicacion, tal como hace el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/skierdu/parakeet-tdt-0.6b-v2-onnx-int8
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Export ONNX de origen: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx (revision `41d4fb3bd557d47b9d48e0af8160f2fe7d3c05b9`)
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
