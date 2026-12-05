# Phoonnx/vits-hitz-gl_celtia

## Resumen

`vits-hitz-gl_celtia` es un modelo de síntesis de voz (text-to-speech) en gallego, empaquetado por Phoonnx a partir del modelo original `HiTZ/TTS-gl_celtia` desarrollado por el HiTZ Center (Universidad del País Vasco). Utiliza la arquitectura VITS, un modelo generativo condicional de extremo a extremo que combina un codificador de texto, un prior variacional y un decodificador basado en GAN para producir audio directamente a partir de fonemas, sin necesidad de un vocoder externo.

El modelo está orientado a la conversión de texto a voz en gallego de España (`gl-ES`), con entrada de texto basada en el alfabeto y fonemizador Cotovia. Su empaquetado para la librería phoonnx lo hace directamente desplegable en Python y en el ecosistema OVOS (Open Voice OS) como plugin de TTS, lo que reduce la fricción de integración en asistentes de voz y aplicaciones de accesibilidad.

Es relevante para desarrolladores que necesitan TTS de calidad en una lengua minoritaria como el gallego, con un modelo ligero (repo de 0,1 GB), licencia Apache 2.0 y formato ONNX, lo que facilita su ejecución en entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con prior variacional y decodificador GAN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | gallego (`gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas Cotovia, alfabeto Cotovia |
| Tamano del repositorio | 0,1 GB |
| Libreria de despliegue | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que integra en un único modelo el codificador de texto, el prior variacional, el decodificador acústico y el vocoder. Emplea entrenamiento adversarial (GAN) combinado con modelado variacional y alineamiento monotónico para aprender la correspondencia entre fonemas y formas de onda sin necesidad de alineamientos forzados previos. Esta arquitectura produce audio de forma directa y con latencia baja, sin un vocoder separado.

El modelo original fue desarrollado por el HiTZ Center y entrenado para gallego de España. La información disponible no detalla el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). El empaquetado de Phoonnx añade una capa de normalización y conversión de texto mediante `scriptconv`, que utiliza el fonemizador `CotoviaPhonemizer` para transformar el texto en la secuencia de fonemas que consume el modelo.

## Capacidades

- Síntesis de voz en gallego (`gl-ES`) a partir de texto escrito.
- Normalización y conversión de texto a fonemas Cotovia mediante `scriptconv`.
- Generación de audio en formato WAV a través de la API de phoonnx.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución en Python mediante `TTSModelManager` y carga de voces (`hitz/gl_celtia-vits`).
- No soporta tool calling, agentes, razonamiento multi-paso ni visión.
- Capacidad monolingüe: únicamente gallego.

## Casos de uso

- Asistentes de voz en gallego: integración como motor TTS en OVOS para responder a comandos de voz y leer respuestas del asistente en gallego, aprovechando el plugin nativo `ovos-tts-plugin-phoonnx`.
- Accesibilidad web y aplicaciones móviles: lectura en voz alta de contenido textual para usuarios gallegohablantes con discapacidad visual, usando la API de phoonnx en Python para generar WAV bajo demanda.
- Audiolibros y contenido editorial: conversión de textos largos en gallego a audio narrado, procesando el texto por fragmentos con el fonemizador Cotovia para mantener una pronunciación consistente.
- Sistemas de megafonía y avisos automatizados: generación de anuncios pregrabados en gallego para transporte público, aeropuertos o comercios, con despliegue en CPU gracias al formato ONNX y al reducido tamaño del modelo.
- Localización de videojuegos y aplicaciones: doblaje de diálogos y textos de interfaz al gallego en producciones que necesitan voces sintéticas sin coste de licencia, al ser Apache 2.0.
- Investigación en lenguas minoritarias: uso como línea base o componente en estudios de TTS para gallego, comparando con otros sistemas y contribuyendo a la preservación digital del idioma.
- Kioscos interactivos y tótems informativos: síntesis dinámica de respuestas en gallego en entornos públicos, donde el bajo consumo de recursos permite ejecución en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) y el formato ONNX, el modelo es muy ligero y cabe holgadamente en GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no requiere A100 ni H100. Una RTX 4090 o superior es sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (incluso integradas) y en CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput: no disponibles en la información proporcionada; por la arquitectura VITS y el tamaño del modelo, se espera latencia baja en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-hitz-gl_celtia (este) | VITS | gallego (gl-ES) | Apache 2.0 | ONNX | Hugging Face, phoonnx, OVOS |
| HiTZ/TTS-gl_celtia (upstream) | VITS | gallego (gl-ES) | Apache 2.0 | no disponible | Hugging Face |
| Otros modelos VITS de la colección Phoonnx | VITS | varias lenguas | según modelo | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo sintetiza gallego (`gl-ES`); no admite otros idiomas.
- Dependencia del fonemizador Cotovia: la calidad de la síntesis depende de la correcta normalización y fonemización del texto de entrada; texto mal normalizado puede producir pronunciaciones erróneas.
- No se han publicado métricas objetivas (MOS, WER, etc.) en la información disponible, por lo que la calidad percibida no está cuantificada.
- Riesgo de artefactos acústicos y prosodia limitada inherente a modelos VITS entrenados con datasets acotados; no se detalla el tamaño ni la diversidad del corpus de entrenamiento.
- Sesgos de voz: al no documentarse la composición del dataset, se desconoce la diversidad de hablantes, acentos y registros cubiertos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream `HiTZ/TTS-gl_celtia` y de las dependencias (`scriptconv`, fonemizador Cotovia) antes de producción.
- El modelo está empaquetado para phoonnx; su uso fuera de esa librería requiere cargar el ONNX directamente y replicar el pipeline de fonemización.
- No apto para tareas de texto, razonamiento, código ni visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hitz-gl_celtia
- Modelo upstream: https://huggingface.co/HiTZ/TTS-gl_celtia
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
