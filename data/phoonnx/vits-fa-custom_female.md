# Phoonnx/vits-fa-custom_female

## Resumen

vits-fa-custom_female es un modelo de sintesis de voz (text-to-speech) en persa (farsi) basado en la arquitectura VITS, empaquetado en formato ONNX por Phoonnx para su uso con su libreria de inferencia TTS. El modelo original fue desarrollado por Coqui y publicado por Kamtera como `persian-tts-female-vits`; esta version es un reempaquetado que anade el front-end fonemico necesario para que la libreria phoonnx pueda ejecutarlo directamente.

El modelo resuelve el problema de generar voz femenina en persa a partir de texto escrito, aceptando fonemas en alfabeto IPA generados por espeak-ng. Su relevancia actual radica en que permite integrar sintesis de voz persa en asistentes de voz open source como OVOS/Mycroft mediante un plugin, sin necesidad de infraestructura propietaria. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace ligero y desplegable en entornos con recursos limitados.

Al tratarse de un modelo VITS, combina un codificador de texto, un predictor de duracion y un decodificador generativo en una arquitectura condicional de extremo a extremo. No se dispone de informacion sobre el numero de parametros ni sobre la longitud de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa) |
| Licencia | openrail (upstream); la model card cita tambien CC-BY-4.0 para esta voz |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Modelo upstream | Kamtera/persian-tts-female-vits |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), que integra en un unico sistema un codificador de texto, un predictor de duracion basado en alineamiento monotono y un decodificador generativo que produce la forma de onda o el espectrograma final. Esta arquitectura permite sintesis de extremo a extremo sin necesidad de un vocoder separado en la mayoria de configuraciones.

El modelo original fue entrenado por Coqui y publicado por Kamtera. No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o ajuste fino adicional. Esta version concreta es un reempaquetado para phoonnx: el texto se normaliza y convierte a fonemas IPA mediante `EspeakPhonemizer` de la libreria scriptconv, usando espeak-ng como backend. La model card advierte que el uso del port espyak (alternativa a espeak-ng) puede producir diferencias foneticas y errores de pronunciacion en algunas palabras.

## Capacidades

- Sintesis de voz femenina en persa (farsi) a partir de texto.
- Conversion texto-a-fonema mediante espeak-ng con salida en alfabeto IPA.
- Integracion como plugin TTS en OVOS/Mycroft (`ovos-tts-plugin-phoonnx`).
- Ejecucion en Python mediante la libreria phoonnx.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- Generacion de audio WAV directamente a traves de la API `synthesize_wav`.
- No soporta tool calling, agentes, vision ni audio de entrada.
- No dispone de modo de razonamiento ni capacidades multilingues mas alla del persa.

## Casos de uso

- Asistentes de voz en persa: el modelo se integra en OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo que un asistente domestico responda en farsi con voz femenina. Su tamano reducido (0,1 GB) facilita el despliegue en dispositivos de borde.
- Lectura de contenido web en persa: se puede usar para convertir articulos o noticias a audio, normalizando el texto con scriptconv antes de la sintesis y generando ficheros WAV por lotes.
- Accesibilidad para personas con discapacidad visual: sintesis de textos en persa para lectores de pantalla, con la ventaja de que el modelo es ligero y puede ejecutarse localmente sin conexion.
- Audiolibros y narracion automatizada: generacion de voz para documentos largos en farsi, dividiendo el texto en frases y sintetizando cada una con la API de phoonnx.
- Sistemas de anuncios publicos o telefonia: integracion en centralitas o sistemas de megafonia que necesiten locuciones en persa, con generacion de audio bajo demanda.
- Prototipado de interfaces conversacionales: desarrollo de demos y pruebas de concepto de asistentes en persa usando el plugin de OVOS, sin depender de servicios TTS en la nube.
- Aplicaciones web de sintesis: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para demos interactivas o aplicaciones que requieran privacidad (el texto no sale del cliente).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) se estima un consumo bajo, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible. El modelo esta empaquetado en ONNX y puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: probable en cualquier GPU moderna por el reducido tamano, pero sin datos oficiales de rendimiento.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin OVOS (`ovos-tts-plugin-phoonnx`). Requiere espeak-ng instalado en el sistema o el extra `phoonnx[espeak]`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-fa-custom_female | VITS | fa | openrail / CC-BY-4.0 | ONNX | Hugging Face |
| Kamtera/persian-tts-female-vits | VITS | fa | openrail | no disponible | Hugging Face (upstream) |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | openrail | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta persa (fa); no es multilingue.
- La calidad de pronunciacion depende de espeak-ng; el uso de espyak puede introducir errores foneticos en algunas palabras.
- No se dispone de informacion sobre sesgos de generacion, pero al ser un modelo de voz femenina entrenado con un dataset concreto, puede reflejar sesgos del corpus original.
- Riesgo de alucinacion en TTS: puede producir pronunciaciones incorrectas o artefactos en palabras fuera del vocabulario o en texto no normalizado.
- La licencia es openrail segun el upstream, pero la model card cita tambien CC-BY-4.0 para esta voz; conviene verificar los terminos exactos antes de uso comercial.
- Requiere instalar espeak-ng o el extra `phoonnx[espeak]`; sin ello el modelo no funciona.
- No se proporcionan datos sobre parametros, contexto ni cuantizacion, lo que limita la planificacion de despliegues a gran escala.
- El modelo esta empaquetado para phoonnx; su uso fuera de esa libreria puede requerir conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-fa-custom_female
- Modelo upstream: https://huggingface.co/Kamtera/persian-tts-female-vits
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
