# Phoonnx/vits-hf_community_davet2001_cave_johnson1

## Resumen

El modelo `vits-hf_community_davet2001_cave_johnson1` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por davet2001 y empaquetado por Phoonnx para su uso con la libreria ONNX `phoonnx`. Convierte texto en ingles estadounidense (`en-US`) a audio inteligible, tomando como entrada fonemas en alfabeto IPA generados mediante espeak-ng. El modelo no es un LLM: es un sistema TTS neuronal de proposito especifico, orientado a la sintesis de voz local y de baja latencia.

El modelo se distribuye en formato ONNX y esta pensado para ejecutarse en entornos Python (incluido el ecosistema OVOS) y en navegador mediante `phoonnx.js`. Su tamano de repositorio es de aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues ligeros en CPU o GPU de gama baja. La licencia es MIT, lo que permite uso comercial sin restricciones practicas.

Su relevancia actual radica en que ofrece una voz TTS concreta (cave_johnson) dentro de una coleccion de voces VITS empaquetadas para `phoonnx`, facilitando la integracion en asistentes de voz, sistemas de accesibilidad y aplicaciones de lectura en voz alta sin depender de servicios en la nube. No se dispone de informacion sobre el numero de parametros, el contexto (no aplica en TTS) ni el volumen de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | ingles estadounidense (`en-US`) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. El modelo recibe fonemas en alfabeto IPA generados por espeak-ng y produce forma de onda de audio directamente, sin necesidad de un vocoder separado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el corpus de voz utilizado para la voz cave_johnson ni si se aplicaron tecnicas de RLHF o ajuste fino especifico. El modelo upstream es `davet2001/cave_johnson1`, y esta version es un empaquetado ONNX para `phoonnx`, que actua como runtime de inferencia. La innovacion principal es la integracion con `scriptconv` para normalizacion de texto y fonemizacion via espeak-ng, y la disponibilidad de ejecucion tanto en Python como en navegador.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Ejecucion local en CPU o GPU mediante ONNX Runtime, sin dependencia de servicios externos.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante `phoonnx.js` con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- Capacidad multilingue limitada: solo `en-US`.

## Casos de uso

- Asistentes de voz locales (OVOS): el modelo se integra como plugin TTS en `mycroft.conf`, permitiendo respuestas habladas en ingles sin conexion a internet, adecuado para dispositivos de domotica y altavoces inteligentes.
- Lectura en voz alta de articulos y documentos: al aceptar texto plano y normalizarlo con `scriptconv`, puede emplearse en aplicaciones de accesibilidad para convertir contenido escrito en audio WAV.
- Sistemas de navegacion por voz: su baja huella (0,1 GB) y ejecucion ONNX permiten desplegarlo en dispositivos embebidos para anuncios de rutas e instrucciones.
- Generacion de audiolibros y podcasts automatizados: la sintesis por frases permite procesar textos largos por lotes, generando fragmentos WAV que luego se concatenan.
- Pruebas de integracion continua de pipelines TTS: al ser un modelo pequeno y deterministico, es util como voz de referencia en tests automatizados de sistemas de sintesis.
- Demos y prototipos web: mediante `phoonnx.js` puede ejecutarse en el navegador para demostraciones interactivas de TTS sin backend.
- Videojuegos y aplicaciones interactivas: para generar dialogos de personajes en tiempo real en ingles con latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) se estima un consumo de memoria muy bajo, del orden de cientos de MB incluyendo el runtime ONNX.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (A100, H100, RTX 4090, RTX 3060, etc.) puede ejecutarlo, aunque el modelo esta optimizado para CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador), ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| vits-hf_community_davet2001_cave_johnson1 | VITS | en-US | MIT | ONNX | ~0,1 GB |
| Piper (voces comunitarias) | VITS | multiidioma | MIT/GPL segun voz | ONNX | variable |
| Coqui TTS (VITS) | VITS | multiidioma | MPL 2.0 | PyTorch/ONNX | variable |
| Bark | Transformer | multiidioma | MIT | PyTorch | varios GB |

La comparativa se basa en caracteristicas generales de la categoria; no se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (`en-US`); el texto en otros idiomas producira una pronunciacion incorrecta o ininteligible.
- Depende de espeak-ng para la fonemizacion; si se usa el port espyak, algunos fonemas difieren y ciertas palabras pueden pronunciarse mal.
- Riesgo de alucinacion acustica: como todo modelo TTS neuronal, puede generar artefactos, ruidos o pronunciaciones anomalas en entradas fuera de distribucion.
- No se dispone de informacion sobre sesgos de la voz (genero, acento, edad) ni sobre la composicion del corpus de entrenamiento.
- La licencia MIT permite uso comercial, pero el autor remite a los terminos del release upstream (`davet2001/cave_johnson1`), que conviene revisar.
- El modelo no incluye capacidades de razonamiento, comprension semantica ni control de prosodia avanzado mas alla de lo que permite el texto de entrada.
- Para produccion, es recomendable validar la calidad de sintesis con el vocabulario especifico del dominio y monitorizar la latencia en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_davet2001_cave_johnson1
- Modelo upstream: https://huggingface.co/davet2001/cave_johnson1
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
