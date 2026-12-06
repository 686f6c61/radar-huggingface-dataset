# Phoonnx/vits-hf_community_vadimbelsky_arabic-emirati-female-piper

## Resumen

El modelo `vits-hf_community_vadimbelsky_arabic-emirati-female-piper` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por el proyecto Phoonnx para su uso con su biblioteca de TTS. El modelo original fue desarrollado por el usuario vadimbelsky y deriva del proyecto Piper, un conocido motor de TTS ligero y de código abierto. Este reempaquetado facilita su integración en aplicaciones Python y en el ecosistema OVOS (Open Voice OS).

La relevancia de este modelo radica en su especialización: proporciona una voz femenina en árabe emiratí (`ar-AE`), un dialecto con relativamente pocos recursos de síntesis de voz comparado con el árabe estándar moderno. Al estar basado en VITS, un modelo generativo end-to-end que combina codificación variacional con síntesis adversarial, ofrece una calidad de voz natural con un coste computacional bajo, adecuado para despliegue en dispositivos con recursos limitados.

El modelo se distribuye bajo licencia MIT, pesa aproximadamente 0,1 GB y acepta como entrada fonemas en alfabeto IPA generados mediante espeak-ng. Su integración con Phoonnx y OVOS lo hace especialmente útil para asistentes de voz, sistemas de accesibilidad y aplicaciones de lectura en árabe emiratí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX, presumiblemente float32) |
| Idiomas soportados | Árabe emiratí (`ar-AE`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | ~0,1 GB |
| Entrada de texto | Fonemas espeak-ng en alfabeto IPA |
| Autor original | vadimbelsky |
| Empaquetado por | Phoonnx |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotónico (MAS), un decodificador generativo y un discriminador adversarial entrenado con pérdidas de tipo GAN. Este diseño permite generar audio de forma directa a partir de fonemas sin necesidad de un modelo acústico y un vocoder separados, lo que reduce la latencia y simplifica el despliegue.

El modelo concreto es un reempaquetado del modelo Piper `arabic-emirati-female-piper` de vadimbelsky. No se dispone de información detallada sobre el corpus de entrenamiento (número de horas, composición del dataset, hablantes) ni sobre si se aplicaron técnicas de fine-tuning específicas. El texto de entrada se procesa mediante espeak-ng para obtener fonemas IPA, que son la entrada real del modelo. La conversión de texto a fonemas se realiza a través de la librería `scriptconv` con el fonemizador `EspeakPhonemizer`.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en árabe emiratí.
- Generación de audio en formato WAV mediante la API de Phoonnx.
- Conversión de texto a fonemas IPA mediante espeak-ng y `scriptconv`.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante `phoonnx.js` (con entrada espeak o unicode).
- Voz femenina preentrenada, sin necesidad de clonación ni ajuste adicional.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en árabe emiratí: el modelo puede integrarse en OVOS para proporcionar respuestas habladas en dialecto emiratí, cubriendo un hueco en asistentes de voz para esta variante regional.
- Lectura de textos y accesibilidad: conversión de documentos o contenido web a audio para usuarios con discapacidad visual que hablen árabe emiratí, con un coste computacional bajo que permite ejecución local.
- Sistemas de navegación y avisos por voz: generación de indicaciones habladas en árabe emiratí en dispositivos embebidos o de automoción, gracias al reducido tamaño del modelo (~0,1 GB) y su formato ONNX.
- Aplicaciones educativas de aprendizaje de idiomas: síntesis de pronunciación en árabe emiratí para herramientas de aprendizaje, con la ventaja de que la entrada por fonemas IPA permite control preciso de la pronunciación.
- Prototipado rápido de interfaces de voz: desarrolladores que necesiten una voz en árabe emiratí para demos o pruebas de concepto pueden usar el modelo con `pip install --pre phoonnx` y unas pocas líneas de código.
- Síntesis de voz en el navegador: mediante `phoonnx.js`, se puede ofrecer TTS en árabe emiratí directamente en aplicaciones web sin backend, útil para aplicaciones de lectura o chatbots con respuesta hablada.
- Integración en pipelines de accesibilidad para contenido multimedia: generación de pistas de audio descriptivas en árabe emiratí para vídeos o presentaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32, dado el tamaño del repositorio (~0,1 GB). No se dispone de datos exactos de consumo de memoria en ejecución.
- GPU recomendadas: no es necesario GPU; el modelo está diseñado para ejecución en CPU. Cualquier GPU moderna (incluso integrada) puede acelerar la inferencia.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos (Raspberry Pi, móviles) gracias a su reducido tamaño y formato ONNX.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador). Requiere espeak-ng instalado en el sistema o el extra `phoonnx[espeak]`.
- Latencia y throughput: no disponibles. Al ser un modelo VITS de tamaño reducido, se espera latencia baja (del orden de decenas o cientos de milisegundos por frase en CPU), pero no se han proporcionado cifras oficiales.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-hf_community_vadimbelsky_arabic-emirati-female-piper | VITS | Árabe emiratí (ar-AE) | ~0,1 GB | MIT | ONNX | Hugging Face (Phoonnx) |
| vadimbelsky/arabic-emirati-female-piper (original) | VITS (Piper) | Árabe emiratí (ar-AE) | no disponible | MIT | Piper/ONNX | Hugging Face |
| Otros modelos Piper para árabe | VITS | Árabe estándar (ar) | ~0,1 GB (típico) | MIT (típico) | ONNX | Hugging Face (comunidad Piper) |
| Modelos TTS multilingües grandes (p. ej. XTTS, Bark) | Varias | Multilingüe | GB | Varía | PyTorch | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta árabe emiratí (`ar-AE`); no es multilingüe y no se ha verificado su comportamiento con otras variantes del árabe.
- La calidad de la síntesis depende de la correcta fonemización mediante espeak-ng; el uso de espyak (el port de espeak-ng incluido en phoonnx) puede producir errores de pronunciación en algunas palabras, según advierte la model card.
- No se dispone de información sobre sesgos de género, dialectales o de otro tipo en el corpus de entrenamiento.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí puede haber artefactos acústicos o pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo original de vadimbelsky y del proyecto Piper subyacente.
- El modelo está empaquetado para la librería `phoonnx` (en versión preliminar, `--pre`); la API podría cambiar.
- No se han publicado métricas objetivas de calidad (MOS, WER) ni detalles del dataset de entrenamiento, lo que dificulta evaluar su robustez en producción.
- Requiere instalar espeak-ng en el sistema, lo que añade una dependencia externa.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/vits-hf_community_vadimbelsky_arabic-emirati-female-piper)
- [Modelo original de vadimbelsky](https://huggingface.co/vadimbelsky/arabic-emirati-female-piper)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Repositorio phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo en vivo](https://tigregotico.pt/demo)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
- [Paper de VITS](https://arxiv.org/abs/2106.06103)
