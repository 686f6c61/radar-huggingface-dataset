# Phoonnx/matcha-ghananlpcommunity_nano-twi

## Resumen

Matcha-TTS para twi (código ISO `tw`), empaquetado en formato ONNX por Phoonnx a partir del modelo original `ghananlpcommunity/nano-twi` desarrollado por GhanaNLP. Se trata de un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Matcha-TTS, un modelo de difusion condicional por pasos (flow matching) que genera mel-espectrogramas a partir de fonemas y los convierte en audio mediante un vocoder neuronal. El modelo esta orientado exclusivamente al twi, una lengua kwa hablada principalmente en Ghana por varios millones de personas.

La relevancia de esta ficha radica en que cubre una lengua de bajos recursos para la que existen muy pocos sistemas TTS publicos. El modelo se distribuye como un artefacto ONNX ligero (0,1 GB de repositorio) pensado para ejecutarse en CPU sin GPU dedicada, lo que facilita su integracion en asistentes de voz embebidos, aplicaciones moviles o plataformas de accesibilidad. La entrada de texto se realiza mediante fonemas espeak-ng en alfabeto IPA, lo que impone una dependencia externa del fonemizador.

El empaquetado corre a cargo de Phoonnx, una libreria Python de TTS sobre ONNX que integra el modelo en el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`. La licencia declarada es MIT, aunque conviene verificar la procedencia de los datos de entrenamiento originales antes de un uso comercial a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (flow matching / difusion condicional sobre mel-espectrogramas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | twi (`tw`) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Matcha-TTS es una arquitectura de sintesis de voz basada en flow matching, una variante de los modelos de difusion que aprende una transformacion continua entre ruido gaussiano y mel-espectrogramas condicionada por la secuencia de fonemas y la duracion predicha por un aligner. Frente a los modelos autorregresivos tipo Tacotron, Matcha-TTS ofrece una sintesis no autorregresiva con un numero reducido de pasos de integracion, lo que se traduce en baja latencia incluso en CPU. El modelo original `ghananlpcommunity/nano-twi` fue entrenado por GhanaNLP y posteriormente exportado a ONNX por Phoonnx para su uso con la libreria homonima.

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del corpus, el vocabulario de fonemas ni si se aplicaron tecnicas de aumento de datos o ajuste fino. La model card solo especifica que la entrada de texto se realiza en fonemas espeak-ng en alfabeto IPA, lo que implica que el front-end de texto normaliza y fonemiza el twi antes de alimentar el modelo. El vocoder utilizado para convertir mel-espectrogramas en forma de onda no se detalla en la informacion disponible.

## Capacidades

- Sintesis de voz en twi a partir de texto escrito, con salida en formato WAV.
- Generacion de audio a partir de fonemas espeak-ng en alfabeto IPA (no acepta texto crudo directamente sin fonemizacion).
- Ejecucion sobre ONNX Runtime, lo que permite inferencia en CPU sin dependencia de CUDA.
- Integracion nativa con OVOS mediante el plugin `ovos-tts-plugin-phoonnx` para asistentes de voz.
- Normalizacion y conversion de texto delegadas a la libreria `scriptconv`.
- No soporta tool calling, agentes, vision, audio de entrada ni modos de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- **Accesibilidad para hablantes de twi**: lectura en voz alta de documentos, articulos o mensajes para personas con discapacidad visual, ejecutando el modelo en CPU dentro de un navegador o dispositivo de bajo coste gracias a su tamano reducido.
- **Asistentes de voz en OVOS**: integracion como motor TTS en un asistente domestico o industrial desplegado con OVOS, seleccionando la voz `ghananlpcommunity/nano-twi` en `mycroft.conf` para respuestas habladas en twi.
- **Locucion automatizada de contenidos educativos**: generacion de narraciones para cursos de alfabetizacion o material didactico en twi, donde la disponibilidad de locutores nativos es limitada.
- **Sistemas de megafonia y avisos publicos**: sintesis de anuncios en twi para estaciones de transporte, centros de salud o servicios municipales en Ghana, con inferencia local sin conexion a Internet.
- **Aplicaciones moviles de aprendizaje de idiomas**: pronunciacion de vocabulario y frases en twi dentro de apps de aprendizaje, empaquetando el modelo ONNX en el propio dispositivo.
- **Investigacion en TTS de bajos recursos**: uso como linea base o punto de partida para experimentos de adaptacion a otras lenguas kwa o de mejora del front-end fonemico, dado su tamano manejable y su licencia permisiva.
- **Prototipado de interfaces conversacionales**: generacion rapida de respuestas habladas en pruebas de usabilidad o demos de productos dirigidos al mercado ghanes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoria de despliegues; el modelo se ejecuta sobre ONNX Runtime en CPU.
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime (por ejemplo, RTX 3060 o superior) puede acelerar la inferencia, pero no es necesaria.
- Cabe en GPU de consumo: si, aunque el caso de uso previsto es CPU.
- Tamano del repositorio: 0,1 GB, lo que permite cargarlo en dispositivos con poca memoria.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, ONNX Runtime directamente.
- Requisito adicional: espeak-ng instalado en el sistema (`apt install espeak-ng`) o el extra `phoonnx[espeak]`, que incluye el port espyak; este ultimo puede producir pronunciaciones incorrectas en algunos fonemas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/matcha-ghananlpcommunity_nano-twi | twi | Matcha-TTS | 0,1 GB (repo) | MIT | ONNX |
| ghananlpcommunity/nano-twi | twi | Matcha-TTS | no disponible | MIT | no disponible |
| Otros modelos Matcha-TTS de la coleccion Phoonnx | varias lenguas | Matcha-TTS | variable | variable | ONNX |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia obligatoria de espeak-ng para la fonemizacion; sin el, el modelo no puede procesar texto. El port espyak puede introducir errores de pronunciacion.
- Cobertura limitada a una unica lengua (twi); no es multilingue.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus limitado puede presentar peor calidad en variantes dialectales del twi no representadas.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir prosodia o fonemas inexistentes ante entradas fuera de dominio o texto con caracteres no normalizados.
- La licencia MIT se hereda del modelo original, pero no se detalla la procedencia del corpus de entrenamiento; conviene auditar los terminos del dataset original antes de un uso comercial.
- No apto para clonacion de voz ni control de estilo: no se documentan capacidades de voice cloning ni de emocion.
- Sin garantias de calidad subjetiva (MOS) ni de inteligibilidad medible; no hay evaluacion publicada.
- El modelo no incluye vocoder documentado en la informacion disponible; el pipeline completo depende de la implementacion de phoonnx.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/matcha-ghananlpcommunity_nano-twi
- Modelo original upstream: https://huggingface.co/ghananlpcommunity/nano-twi
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
