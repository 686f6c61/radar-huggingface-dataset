# Saystroke/parakeet-tdt-0.6b-v3-gguf

## Resumen

Parakeet TDT 0.6B v3 en formato GGUF es una redistribución cuantizada del modelo de reconocimiento automático del habla nvidia/parakeet-tdt-0.6b-v3, publicada por Saystroke para su uso con el runtime transcribe.cpp dentro de su aplicación de transcripción local. El modelo original lo desarrolla NVIDIA y emplea una arquitectura TDT (Token-and-Duration Transducer) con 627 millones de parámetros, orientada a transcripción de audio con detección automática de idioma y marcas temporales.

Esta versión concreta se distribuye en un único archivo GGUF con cuantización Q8_0 de 739,5 MB (0,7 GB de repositorio) y cubre 25 códigos de idioma, entre ellos el español, el inglés, el francés, el alemán, el italiano, el portugués y la mayoría de lenguas oficiales de la Unión Europea. La conversión procede de la versión GGUF de handy-computer, redistribuida sin cambios.

Su relevancia radica en que permite ejecutar un modelo ASR de calidad cercana al estado del arte de forma completamente local, sin GPU dedicada necesariamente, con un peso inferior a 800 MB en disco y una licencia permisiva (CC BY 4.0) que facilita la integración en productos y flujos de trabajo propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) |
| Parámetros totales | 627.052.166 (627M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (única publicada en el repositorio) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (runtime transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo base es un Transducer con decodificación TDT (Token-and-Duration Transducer), una variante que predice conjuntamente los tokens de texto y su duración en el tiempo, lo que permite emitir varias etiquetas por paso de codificador y reducir la latencia del decodificado frente a un CTC o un transducer clásico. El repositorio no detalla la composición interna (capas del encoder, tipo de atención ni el esquema de decodificación conjunta), por lo que esos datos no están disponibles en la información proporcionada.

Tampoco se han publicado en esta ficha los volúmenes de datos de entrenamiento, la composición del dataset ni si se aplicaron fases de ajuste con feedback humano, DPO o entrenamiento supervisado adicional; todos esos extremos figuran como no disponibles. La conversión GGUF procede de handy-computer y se redistribuye sin cambios, manteniendo las huellas SHA-256 del archivo `parakeet-tdt-0.6b-v3-Q8_0.gguf` (`5859f77944efcd8eafa23a6350731960b2b55b2203df51f319665c807d802cc7`).

## Capacidades

- Transcripción automática de voz a texto con salida en 25 idiomas y detección automática de idioma.
- Generación de marcas temporales (timestamps) alineadas con el audio.
- Reconocimiento después de la grabación (transcripción de ficheros o clips ya capturados).
- Ejecución local con inferencia sobre la máquina del usuario a través de transcribe.cpp.
- Carga y uso desde la aplicación Saystroke mediante descarga del modelo desde su catálogo.
- Formato GGUF compatible con runtimes de inferencia local basados en llama.cpp/transcribe.cpp.
- No se documentan en la información proporcionada capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo.

## Casos de uso

- **Transcripción de reuniones y llamadas:** procesar grabaciones de audio de reuniones largas y obtener texto con marcas temporales, aprovechando que el modelo cubre 25 idiomas y permite auditar cada intervención en el archivo resultante.
- **Notas de voz en aplicaciones móviles o de escritorio:** la aplicación Saystroke graba localmente y, al detener la grabación, el modelo Q8_0 de 739,5 MB transcribe sin enviar el audio a la nube, reduciendo el riesgo de privacidad.
- **Subtitulado y generación de transcripciones para vídeo:** combinar la salida de texto con los timestamps para producir subtítulos SRT/VTT sincronizados en uno de los 25 idiomas soportados.
- **Accesibilidad en aplicaciones de vídeo y educación:** convertir clases grabadas o material audiovisual en texto buscable sin infraestructura cloud, dado el reducido tamaño del modelo.
- **Indexación y búsqueda de archivos de audio:** transcribir un corpus de podcasts o audios archivados para construir un índice de búsqueda por palabra clave sobre los textos generados.
- **Flujos de atención al cliente con grabación previa:** transcribir llamadas o mensajes de voz registrados y almacenar el texto para análisis posterior, siempre que la normativa aplicable lo permita.
- **Integración en pipelines de automatización de escritorio:** usar el modelo como paso previo a tareas de resumen o clasificación, alimentando el texto transcrito a otros modelos o scripts sin salir del entorno local.

## Benchmarks y rendimiento

Los datos disponibles provienen de mediciones upstream del conversor GGUF (handy-computer) y no han sido reproducidas de forma independiente por Saystroke. El único resultado publicado en la ficha es:

| Evaluación | Tasa de error de palabra (WER) |
|---|---:|
| LibriSpeech test-clean | 1,94 % |

No se han publicado resultados adicionales de benchmarks (MMLU, WER multilingüe, latencia) en la información proporcionada para esta cuantización concreta.

## Requisitos de hardware

- **VRAM estimada:** el archivo Q8_0 ocupa 739,5 MB en disco; el consumo real en memoria debe contemplar además el motor de inferencia (transcribe.cpp) y los búferes de audio, por lo que conviene reservar algo más que el tamaño del archivo.
- **GPU recomendadas:** el repositorio no especifica un listado de GPU compatibles. Al ser un runtime transcribe.cpp/llama.cpp, puede ejecutarse con CPU y, si se compila con soporte CUDA, con GPU NVIDIA; la ficha no confirma tamaños concretos como A100, H100 o RTX 4090.
- **Cabe en GPU de consumo:** por el peso del archivo (menos de 0,8 GB), es apto para tarjetas de consumo con al menos ~1-2 GB de memoria libre, aunque la información proporcionada no lo verifica explícitamente.
- **Opciones de despliegue:** runtime transcribe.cpp (el documentado en la ficha) y, en general, herramientas compatibles con GGUF que acepten este formato; no se mencionan vLLM, Ollama, TGI ni otros backends en la información disponible.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---:|---|---|---|---|---|
| Saystroke/parakeet-tdt-0.6b-v3-gguf | 627M | no disponible | 25 | cc-by-4.0 | GGUF (Q8_0) | Conversión de handy-computer del original de NVIDIA; solo ASR |
| handy-computer/parakeet-tdt-0.6b-v3-gguf | 627M | no disponible | 25 | cc-by-4.0 | GGUF | Fuente de la conversión redistribuida; mediciones WER citadas |
| nvidia/parakeet-tdt-0.6b-v3 | 627M | no disponible | 25 | cc-by-4.0 | no disponible | Modelo original en precisión completa |
| whisper de OpenAI (base/small/medium) | 74M – 769M | no disponible | ~99 idiomas en algunas versiones | MIT | GGUF, safetensors | Alternativa ASR ampliamente usada; no se dispone de comparación de WER en la información proporcionada |

## Limitaciones y advertencias

- **Verificación independiente:** Saystroke no ha reproducido los WER publicados; el dato de 1,94 % en LibriSpeech test-clean procede de mediciones upstream.
- **Cuantización única:** solo se publica Q8_0; no hay variantes Q4/Q5 para reducir aún más requisitos de memoria, por lo que la elección de memoria/pérdida de precisión es limitada.
- **Licencia separada de la aplicación:** el modelo se distribuye bajo CC BY 4.0, independiente de la licencia MIT de la aplicación Saystroke; cualquier uso comercial o redistribución debe cumplir las condiciones de atribución de CC BY 4.0.
- **Idiomas:** 25 códigos de idioma, sin cobertura declarada fuera de esa lista ni evaluación de WER por idioma en la ficha.
- **Sesgos y alucinaciones:** no se documentan sesgos conocidos ni análisis de alucinaciones en la información disponible, pero como todo modelo ASR puede producir texto incorrecto en audio ruidoso o con acentos fuera del dominio de entrenamiento.
- **Capacidades de contexto:** no se especifica longitud máxima de audio ni de ventana; para audios largos será necesario segmentar previamente.
- **Dependencia del runtime:** el formato GGUF de este repositorio está orientado a transcribe.cpp; otros motores pueden no aceptarlo tal cual.
- **Número de descargas y likes:** el repositorio consta con 0 descargas y 0 likes en el momento de la consulta, lo que refleja una versión recién publicada sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/parakeet-tdt-0.6b-v3-gguf
- Descarga del GGUF Q8_0: https://huggingface.co/Saystroke/parakeet-tdt-0.6b-v3-gguf/resolve/main/parakeet-tdt-0.6b-v3-Q8_0.gguf?download=true
- Licencia en el repositorio: https://huggingface.co/Saystroke/parakeet-tdt-0.6b-v3-gguf/blob/main/LICENSE
- Aviso de atribución (NOTICE): https://huggingface.co/Saystroke/parakeet-tdt-0.6b-v3-gguf/blob/main/NOTICE
- Perfil de Saystroke: https://huggingface.co/Saystroke
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Modelo original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión GGUF upstream (handy-computer): https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v3-gguf/blob/85ac09ea12fc4b1112fa76810059364bc6adc9de/README.md
