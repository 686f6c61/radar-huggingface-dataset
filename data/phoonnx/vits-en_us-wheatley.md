# Phoonnx/vits-en_us-wheatley

## Resumen

Phoonnx/vits-en_us-wheatley es un modelo de síntesis de voz (text-to-speech) de tipo VITS, empaquetado en formato ONNX por el proyecto Phoonnx para su uso con su librería de TTS. El modelo original, denominado wheatley1, fue entrenado por davet2001 y este repositorio constituye una redistribución optimizada para inferencia en ONNX, no un entrenamiento nuevo. Su propósito es convertir texto en inglés estadounidense en audio inteligible mediante un front-end fonémico basado en espeak-ng.

La relevancia de este modelo radica en su ligereza (el repositorio ocupa aproximadamente 0,1 GB) y en su integración con el ecosistema phoonnx, que permite ejecutarlo tanto en Python como en el asistente de voz OVOS y en el navegador mediante phoonnx.js. Está pensado para aplicaciones de voz embebida, asistentes locales y prototipado rápido donde el coste computacional y la latencia importan más que la naturalidad expresiva de modelos neuronales de mayor tamaño.

Se trata de un modelo de una sola voz (single-speaker), especializado exclusivamente en inglés estadounidense y con licencia MIT, lo que facilita su incorporación en productos comerciales. No es un modelo de propósito general ni un LLM: es un sintetizador acústico VITS condicionado por fonemas IPA generados por espeak-ng.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial multiperiodo durante el entrenamiento. VITS genera audio de forma directa desde fonemas, sin necesidad de un vocoder separado en tiempo de inferencia, lo que reduce la latencia y simplifica el despliegue.

El entrenamiento original corresponde a davet2001 (repositorio davet2001/wheatley1); este repositorio de Phoonnx no aporta información sobre el corpus utilizado, el número de pasos de entrenamiento ni la composición del dataset. La entrada de texto no es texto crudo, sino fonemas en alfabeto IPA generados por espeak-ng a través de la librería scriptconv, que realiza normalización de texto y conversión a fonemas antes de alimentar el modelo.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (en-US).
- Generación de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Entrada basada en fonemas IPA (espeak-ng), lo que permite un control fonético preciso.
- Integración con el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- Voz única (single-speaker); no soporta cambio de hablante ni clonación.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de LLM.
- No soporta visión, audio de entrada ni otras modalidades.

## Casos de uso

- Asistentes de voz locales: integración en OVOS mediante el plugin oficial para leer respuestas del asistente en inglés, con latencia baja gracias al formato ONNX y a la ausencia de vocoder separado.
- Lectura de notificaciones y alertas: síntesis de mensajes cortos en aplicaciones de escritorio o domótica donde se requiere una voz inglesa ligera y sin dependencia de servicios en la nube.
- Prototipado de interfaces conversacionales: generación rápida de audio de prueba en pipelines de desarrollo de chatbots antes de invertir en voces más naturales.
- Aplicaciones web con TTS en el navegador: uso de phoonnx.js para sintetizar texto en el cliente sin enviar datos a servidores externos, útil por privacidad.
- Accesibilidad: lectura en voz alta de contenido en inglés en aplicaciones de lectura o navegadores para usuarios con discapacidad visual.
- Sistemas embebidos y de bajo consumo: despliegue en dispositivos con recursos limitados gracias al tamaño reducido del repositorio (0,1 GB) y a la inferencia ONNX.
- Generación de audiolibros o pódcasts de prueba: síntesis por lotes de textos largos en inglés para validar guiones antes de una producción con voces más expresivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) se espera un consumo muy bajo, apto para CPU.
- GPU recomendadas: no disponible; el modelo está empaquetado en ONNX y puede ejecutarse en CPU sin GPU dedicada.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier GPU moderna (RTX 3060 o superior) e incluso en CPU, aunque no se aportan cifras oficiales.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador; requiere espeak-ng instalado en el sistema (o el extra `phoonnx[espeak]`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-en_us-wheatley | VITS | en-US | MIT | ONNX | Hugging Face, phoonnx, OVOS, navegador |
| davet2001/wheatley1 (upstream) | VITS | en-US | no disponible en esta ficha | no disponible | Hugging Face |
| Otros modelos de la colección VITS de Phoonnx | VITS | varios | según modelo | ONNX | Hugging Face, phoonnx |

No se dispone de datos de rendimiento comparativo (MOS, latencia, throughput) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola voz y un solo idioma (en-US); no soporta multilingüismo ni cambio de hablante.
- La calidad depende de espeak-ng: si se usa la implementación espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Requiere instalar espeak-ng en el sistema; sin él, la síntesis no funciona correctamente.
- No es un modelo de lenguaje: no razona, no responde preguntas ni mantiene conversaciones; solo sintetiza audio.
- Riesgo de pronunciación incorrecta en palabras fuera de vocabulario, acrónimos o nombres propios no cubiertos por el fonemizador.
- No se han publicado métricas objetivas de calidad (MOS, WER) ni benchmarks en la información disponible.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los términos del modelo upstream (davet2001/wheatley1), ya que la model card indica que "the upstream release states its terms".
- Alucinación en sentido estricto no aplica, pero puede generar audio ininteligible o artefactos ante entradas fonéticas anómalas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-wheatley
- Modelo upstream: https://huggingface.co/davet2001/wheatley1
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
