# OneTwoWe/Saidwise-models

## Resumen

Saidwise-models es un repositorio de modelos de reconocimiento automatico del habla (ASR) basados en Whisper, cuantizados en formato GGML Q5_1 y empaquetados para transcripcion offline en dispositivos moviles. Lo mantiene el usuario OneTwoWe como catalogo curado de artefactos `.bin` compatibles con la aplicacion Android Saidwise y con el runtime whisper.cpp. No se trata de un modelo entrenado por el autor, sino de una coleccion de pesos derivados de modelos Whisper de terceros (tiny, base y small) especializados en neerlandes, aleman, frances, ingles y un modelo multilingue checo-aleman-ingles-espanol-polaco.

El problema que resuelve es la distribucion de ASR ligero y sin conexion en movil: cada artefacto pesa entre 30,7 MB y 181,3 MB, lo que permite embarcarlo en paquetes de idioma de una app Android sin depender de servicios en la nube. El autor declara que todos los modelos han sido verificados para redistribucion comercial bajo sus licencias upstream (MIT y Apache-2.0), lo que facilita su integracion en productos.

La relevancia es practica: ofrece artefactos con hash SHA-256 fijado y URL anclada a un commit concreto, lo que da reproducibilidad en pipelines de empaquetado. No hay informacion sobre benchmarks propios ni sobre el proceso de cuantizacion mas alla de la etiqueta Q5_1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) en variantes tiny, base y small; formato GGML |
| Parametros totales | no disponible (depende de la variante: tiny, base o small de Whisper) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper opera sobre ventanas de audio de 30 s) |
| Tipos de cuantizacion | Q5_1 (GGML) |
| Idiomas soportados | en, de, es, cs, pl (modelo multilingue); nl (varios modelos); de (varios); fr (un modelo de terceros) |
| Licencia | other (agregada); artefactos individuales bajo MIT o Apache-2.0 segun upstream |
| Formato de pesos | `.bin` GGML (compatible con whisper.cpp) |

## Arquitectura y entrenamiento

Cada artefacto es una cuantizacion Q5_1 de un modelo Whisper publicado por terceros. Whisper es un transformer encoder-decoder entrenado para transcripcion y traduccion de voz, que procesa audio en ventanas de 30 segundos y genera texto de forma autorregresiva. Las variantes incluidas corresponden a los tamanos tiny, base y small de la familia original.

No se dispone de informacion sobre el dataset de cuantizacion, el numero de tokens de audio empleado ni sobre procesos de ajuste fino o RLHF aplicados por el autor del repositorio. Los modelos upstream son adaptaciones de Whisper afinadas por la comunidad (por ejemplo, `flozi00/whisper-base-german-cv15-v1`, `bofenghuang/whisper-small-cv11-german`, `yuriyvnv/whisper-small-mixed-cv-nl`), presumiblemente sobre Common Voice y otros corpus, pero el repositorio no documenta esos detalles. La innovacion tecnica destacable es la propia cuantizacion Q5_1, que reduce el peso a entre 30,7 MB y 181,3 MB para permitir inferencia en CPU de movil mediante whisper.cpp.

## Capacidades

- Transcripcion de voz a texto offline en dispositivo, sin conexion a red.
- Soporte multilingue limitado a los idiomas de cada artefacto: neerlandes, aleman, frances, ingles, espanol, checo y polaco.
- Modelo multilingue `whisper-small-cs-de-en-es-pl` que cubre cinco idiomas en un solo artefacto de 181,3 MB.
- Compatibilidad con el runtime whisper.cpp y con la app Android Saidwise mediante paquetes de idioma.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta vision, audio de salida ni modo de razonamiento explicito.
- No se documenta capacidad de traduccion mas alla de la que ofrece Whisper de serie (no verificada en este repositorio).

## Casos de uso

- Transcripcion offline en Android: integrar el artefacto `.bin` en un paquete de idioma de Saidwise para dictado y notas de voz sin conexion, usando whisper.cpp sobre CPU del dispositivo.
- Subtitulado local de reuniones o entrevistas en neerlandes: el modelo `whisper-small-nl-yuriyvnv-q5_1.bin` (181,3 MB) permite transcribir audio grabado en el propio portatil o telefono sin enviar datos a la nube.
- Atencion al cliente en aleman: desplegar `whisper-small-de-bofenghuang-q5_1.bin` en un servidor ligero para transcribir llamadas o mensajes de voz antes de pasarlos a un sistema de tickets.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de conversaciones presenciales en frances o neerlandes usando el artefacto base (56,9 MB) para minimizar consumo de bateria y memoria.
- Investigacion de campo multilingue: usar el modelo `whisper-small-cs-de-en-es-pl-q5_1.bin` para transcribir entrevistas en checo, aleman, ingles, espanol o polaco con un unico artefacto, simplificando el empaquetado.
- Pipelines de datos con requisitos de reproducibilidad: descargar artefactos anclados a un commit y verificar su SHA-256 antes de incorporarlos a un proceso de etiquetado o evaluacion interna.
- Prototipado rapido en entornos sin GPU: ejecutar whisper.cpp con los artefactos Q5_1 en CPU para validar flujos de ASR antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de WER, latencia ni throughput para ninguno de los artefactos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso movil; la inferencia se realiza en CPU mediante whisper.cpp. En GPU, los artefactos Q5_1 de 30,7 MB a 181,3 MB caben en cualquier GPU consumer con al menos 1-2 GB de memoria libre, aunque no se documentan requisitos oficiales.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU moderna (RTX 3060 en adelante, A100, H100) puede ejecutar estos modelos, pero el repositorio esta orientado a CPU movil.
- Cabe en GPU consumer: si, en todas las GPU consumer actuales por el reducido tamano de los pesos.
- Opciones de despliegue: whisper.cpp y la aplicacion Android Saidwise son los entornos documentados. No se mencionan vLLM, TGI, Ollama ni llama.cpp para estos artefactos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Saidwise-models (este repo) | tiny/base/small de Whisper | ventana de audio de 30 s | nl, de, fr, en, es, cs, pl | other (artefactos MIT/Apache-2.0) | GGML Q5_1 |
| Whisper original (OpenAI) | tiny a large | ventana de audio de 30 s | multilingue amplio | MIT | PyTorch, GGML via whisper.cpp |
| faster-whisper (CTranslate2) | tiny a large | ventana de audio de 30 s | multilingue amplio | MIT | CTranslate2 |
| whisper.cpp (runtime) | no aplica (runtime) | no aplica | depende del modelo | MIT | GGML |

La comparativa se limita a la familia Whisper porque el repositorio no incluye modelos de otras arquitecturas. No se dispone de datos de rendimiento comparativo entre estos artefactos y los originales de OpenAI.

## Limitaciones y advertencias

- No hay benchmarks publicados: no es posible verificar la calidad de transcripcion (WER) de cada artefacto frente a su modelo upstream.
- La cuantizacion Q5_1 puede degradar ligeramente la precision respecto a los pesos originales en FP16; el repositorio no cuantifica esa perdida.
- La licencia agregada es "other", aunque los artefactos individuales declaran MIT o Apache-2.0. Es necesario revisar la licencia de cada modelo upstream antes de uso comercial.
- El modelo multilingue cubre solo cinco idiomas (cs, de, en, es, pl); no es un modelo multilingue general.
- No se documentan sesgos conocidos, pero al derivar de Whisper y de ajustes comunitarios sobre Common Voice, es previsible un sesgo hacia las variedades y acentos presentes en esos corpus.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios largos o habla no cubierta por el idioma del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La fecha de creacion indicada (2026-11-30) es futura respecto a la redaccion de esta ficha; conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OneTwoWe/Saidwise-models
- Aplicacion Saidwise (GitHub): https://github.com/nielswillems84/Saidwise
- Modelo upstream multilingue: https://huggingface.co/Jevvellabs/whisper-small-cs-de-en-es-pl
- Modelo upstream neerlandes (small): https://huggingface.co/yuriyvnv/whisper-small-mixed-cv-nl
- Modelo upstream neerlandes (base): https://huggingface.co/GerwinVanGiessen/whisper-base-nl-1
- Modelo upstream neerlandes (tiny): https://huggingface.co/yuriyvnv/whisper-tiny-mixed-nl
- Modelo upstream aleman (base): https://huggingface.co/flozi00/whisper-base-german-cv15-v1
- Modelo upstream aleman (small): https://huggingface.co/bofenghuang/whisper-small-cv11-german
- Modelo de terceros frances: https://huggingface.co/destitech/whisper-base-fr-ggml-quants
- Runtime whisper.cpp: no disponible en la informacion proporcionada
