# Phoonnx/vits-eu-antton-espeak

## Resumen

vits-eu-antton-espeak es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por itzune y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en euskera (codigo de idioma `eu`) en audio, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. Su proposito es ofrecer una voz sintetica en euskera ejecutable mediante ONNX Runtime, integrable en asistentes de voz y aplicaciones de lectura.

El modelo deriva de la voz upstream itzune/antton-tts y se distribuye como un repositorio ligero de aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues en entornos con recursos limitados. Se publica bajo licencia Apache 2.0 y esta disenado para su uso a traves de la libreria phoonnx, que gestiona la fonemizacion con espeak-ng y la sintesis final.

Es relevante en el ecosistema de voces de codigo abierto para lenguas minoritarias: el euskera cuenta con pocos recursos TTS abiertos, y este modelo proporciona una via reproducible (ONNX, sin dependencias de frameworks pesados) para generar voz en dicho idioma. Cabe senalar que el propio autor indica que este repositorio queda reemplazado por la version retrenada v2 sobre los modelos base Piper 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX) |
| Idiomas soportados | euskera (`eu`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un sistema end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta. VITS produce audio de forma directa a partir de la secuencia de fonemas, sin necesidad de un modelo acustico y un vocoder separados, lo que simplifica el despliegue.

Segun la model card, la voz fue entrenada originalmente por itzune (upstream itzune/antton-tts) y posteriormente Phoonnx la empaqueto para su libreria ONNX. El autor indica que la voz fue reentrenada sobre los modelos base Piper 1.5, dando lugar a la version v2 (Phoonnx/vits-eu-antton-espeak-v2), que reemplaza a este repositorio. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, que en el caso de un modelo TTS no resultan directamente aplicables del modo habitual en modelos de lenguaje.

La innovacion practica del empaquetado reside en la conversion a ONNX y en la integracion con el ecosistema phoonnx/scriptconv: la fonemizacion se realiza con espeak-ng (o con el port espyak incluido en el extra `phoonnx[espeak]`), y la normalizacion de texto la gestiona scriptconv. La model card advierte que algunos fonemas de espyak difieren de los de espeak-ng, lo que puede provocar pronunciaciones erroneas en determinadas palabras.

## Capacidades

- Sintesis de voz (text-to-speech) en euskera a partir de texto plano.
- Conversion texto a fonemas espeak en alfabeto IPA como etapa previa a la sintesis.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), configurable en `mycroft.conf`.
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de vision, audio de entrada ni modo de razonamiento.
- Capacidad multilingue limitada al euskera (`eu`).

## Casos de uso

- Lectura de textos en euskera: el modelo convierte articulos, noticias o documentos en audio WAV, util para aplicaciones de accesibilidad y lectura asistida en euskera.
- Asistentes de voz en OVOS: se integra como plugin `ovos-tts-plugin-phoonnx` y permite dotar de voz en euskera a un asistente domestico configurado con `mycroft.conf`, sin necesidad de servicios en la nube.
- Audiolibros y contenido educativo: permite generar narraciones de material didactico en euskera de forma automatizada y reproducible, con pesos ligeros (0,1 GB) que facilitan el procesamiento por lotes.
- Sistemas de anuncios y avisos: en aplicaciones de transporte, comercio o administracion publica que requieran mensajes hablados en euskera, el modelo genera audio localmente con ONNX Runtime.
- Prototipado de interfaces de voz: desarrolladores que necesiten una voz en euskera para pruebas de UX pueden desplegarla rapidamente con phoonnx y espeak-ng, sin depender de APIs externas.
- Aplicaciones web sin backend: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para sintetizar voz en euskera en demos y aplicaciones cliente, reduciendo la latencia y la dependencia de servidores.
- Investigacion en TTS para lenguas minoritarias: sirve como referencia reproducible (ONNX, Apache 2.0) para comparar y evaluar sintesis en euskera frente a otras voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,1 GB, por lo que la huella de memoria es reducida y compatible con CPU.
- GPU recomendadas: no se especifican; al ser un modelo VITS pequeno en ONNX, puede ejecutarse en CPU y en GPU de gama baja.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de consumo moderna; no se detallan modelos concretos.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador; requiere espeak-ng instalado (o el extra `phoonnx[espeak]`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Phoonnx/vits-eu-antton-espeak | VITS | euskera (`eu`) | ONNX | Apache 2.0 | Reemplazado por v2 |
| Phoonnx/vits-eu-antton-espeak-v2 | VITS (base Piper 1.5) | euskera (`eu`) | ONNX | Apache 2.0 (upstream) | Version vigente |
| itzune/antton-tts | VITS | euskera (`eu`) | no disponible | Apache 2.0 | Upstream original |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio reemplazado: el autor indica que la version v2 (Phoonnx/vits-eu-antton-espeak-v2) sustituye a este modelo; para nuevos despliegues conviene evaluar la v2.
- Dependencia de espeak-ng: la fonemizacion requiere espeak-ng; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Cobertura linguistica limitada: solo euskera (`eu`); no admite otros idiomas.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de calidad o naturalidad de la voz.
- Riesgo de pronunciacion incorrecta ante texto no normalizado o fonemas fuera del dominio de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la model card remite a la licencia declarada por el upstream (itzune/antton-tts); conviene verificar dicha declaracion antes de un uso comercial.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling; su unica funcion es la sintesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-eu-antton-espeak
- Version v2: https://huggingface.co/Phoonnx/vits-eu-antton-espeak-v2
- Upstream: https://huggingface.co/itzune/antton-tts
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
