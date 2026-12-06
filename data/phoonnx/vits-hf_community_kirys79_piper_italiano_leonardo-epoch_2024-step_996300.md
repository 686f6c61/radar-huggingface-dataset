# Phoonnx/vits-hf_community_kirys79_piper_italiano_leonardo-epoch_2024-step_996300

## Resumen

El modelo `Phoonnx/vits-hf_community_kirys79_piper_italiano_leonardo-epoch_2024-step_996300` es un sistema de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por el proyecto Phoonnx para su uso con su libreria de inferencia TTS. El modelo original fue entrenado por el usuario kirys79 dentro del ecosistema Piper y posteriormente convertido y publicado por Phoonnx, que mantiene una coleccion de voces VITS listas para produccion.

La funcion del modelo es convertir texto en italiano (`it-IT`) en audio inteligible, tomando como entrada fonemas en alfabeto IPA generados mediante espeak-ng. No es un modelo de lenguaje: es un sintetizador neuronal de voz de proposito especifico, con un tamano de repositorio de aproximadamente 0,1 GB, lo que lo hace muy ligero y adecuado para despliegues en entornos con recursos limitados.

Su relevancia radica en que ofrece una voz italiana empaquetada para phoonnx y OVOS (Open Voice OS), lo que facilita su integracion en asistentes de voz, sistemas de lectura y pipelines de accesibilidad sin necesidad de infraestructura GPU dedicada. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema end-to-end de sintesis de voz que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo durante el entrenamiento. VITS produce audio de forma directa a partir de fonemas, sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

El modelo original fue entrenado por kirys79 dentro del proyecto `piper_italiano`, en la carpeta `Leonardo`. El texto de entrada se procesa mediante espeak-ng para obtener fonemas en alfabeto IPA, que constituyen la entrada real del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. El checkpoint publicado corresponde al epoch 2024, step 996300, segun el nombre del identificador.

## Capacidades

- Sintesis de voz en italiano (it-IT) a partir de texto plano.
- Conversion de texto a fonemas IPA mediante espeak-ng (o espyak como alternativa).
- Generacion de audio en formato WAV a traves de la API de phoonnx.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es un modelo exclusivamente TTS.

## Casos de uso

- Asistentes de voz en italiano: el modelo se integra en OVOS seleccionando la voz `piper_community/kirys79/it-IT_Leonardo` en `mycroft.conf`, permitiendo respuestas habladas en un asistente domestico sin depender de servicios en la nube.
- Lectura de articulos y documentos: dado su tamano reducido (0,1 GB) y su inferencia en CPU, puede desplegarse en servidores modestos para convertir texto en audio en pipelines de accesibilidad.
- Sistemas de navegacion por voz: la baja latencia de VITS y la ausencia de vocoder separado lo hacen adecuado para indicaciones habladas en tiempo real en aplicaciones de movilidad.
- Audiolibros y contenido editorial: sintesis por lotes de textos largos en italiano, con la salvedad de que la calidad depende de la fonemizacion correcta mediante espeak-ng.
- Integracion en aplicaciones web: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para demos o interfaces de lectura, sin backend adicional.
- Prototipado de interfaces conversacionales: util para equipos que desarrollan productos en italiano y necesitan una voz local, sin coste por llamada a API y con licencia permisiva para uso comercial.
- Pruebas de accesibilidad y localizacion: generacion de locuciones de prueba en italiano para validar interfaces de usuario antes de contratar voces profesionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo VITS de aproximadamente 0,1 GB en ONNX, es probable que la inferencia quepa en CPU y en GPU con muy poca memoria, aunque no se confirman cifras.
- GPU recomendadas: no disponibles; por el tamano del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: si, segun el tamano del repositorio, aunque no hay confirmacion explicita del autor.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-hf_community_kirys79_piper_italiano_leonardo | no disponible (repo 0,1 GB) | no aplica | no disponible | CC-BY-4.0 | Hugging Face, via phoonnx |
| Otras voces VITS de la coleccion Phoonnx | no disponible | no aplica | no disponible | variable por voz | Hugging Face |
| Voces Piper originales (kirys79/piper_italiano) | no disponible | no aplica | no disponible | CC-BY-4.0 (segun upstream) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta italiano (it-IT); no hay evidencia de capacidades multilingues.
- La calidad de la sintesis depende de la fonemizacion con espeak-ng; el uso de espyak puede producir errores de pronunciacion en algunas palabras, segun advierte la model card.
- No se dispone de informacion sobre sesgos de generacion, alucinaciones o limitaciones de contexto (no aplica en TTS, pero si la calidad en textos largos o atipicos).
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor original (kirys79) y respetar los terminos.
- No hay benchmarks publicados que permitan evaluar objetivamente la calidad frente a otras voces.
- El modelo no incluye capacidades de razonamiento, codigo ni vision; su uso esta limitado a sintesis de voz.
- La fecha de creacion indicada (2026) y el numero de descargas (97) sugieren un modelo reciente y con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_kirys79_piper_italiano_leonardo-epoch_2024-step_996300
- Modelo upstream: https://huggingface.co/kirys79/piper_italiano/tree/main/Leonardo
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
