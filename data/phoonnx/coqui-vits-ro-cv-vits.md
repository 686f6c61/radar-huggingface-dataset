# Phoonnx/coqui-vits-ro-cv-vits

## Resumen

Phoonnx/coqui-vits-ro-cv-vits es un modelo de síntesis de voz (text-to-speech) basado en VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx en formato ONNX para su uso con la librería phoonnx. El modelo está entrenado para rumano (ro-RO) y se distribuye como un artefacto de inferencia ligero (0,1 GB) pensado para integrarse en pipelines de TTS y en el asistente de voz OVOS.

La relevancia de este modelo es práctica: permite síntesis de voz en rumano con una arquitectura VITS consolidada (generación condicional de extremo a extremo, sin necesidad de alineamientos explícitos), empaquetada en ONNX para despliegue multiplataforma sin dependencias de PyTorch en tiempo de inferencia. Su licencia BSD-3-Clause facilita la integración comercial.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica en TTS) ni los detalles del corpus de entrenamiento más allá de la referencia a Common Voice. La ficha se limita, por tanto, a los datos verificables de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por caracteres del texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes) |
| Idiomas soportados | rumano (ro-RO) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (graphemes) mediante `GraphemePhonemizer` de scriptconv |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema de síntesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional condicionado por alineamientos monotónicos y un decoder generativo (normalmente basado en HiFi-GAN) entrenado con pérdidas adversariales. VITS produce audio directamente a partir del texto sin necesidad de un modelo acústico y un vocoder separados, lo que simplifica el despliegue.

Según la model card, el modelo procede del paquete `tts_models--ro--cv--vits.zip` publicado en las releases de Coqui TTS v0.8.0. El sufijo "cv" indica que el corpus de entrenamiento es Common Voice en rumano. No se especifican el número de horas de audio, el número de tokens ni si hubo etapas de ajuste fino adicionales. El front-end de texto utiliza normalización y conversión a grafemas mediante scriptconv, sin fonemización fonética explícita (el modelo consume caracteres).

## Capacidades

- Síntesis de voz en rumano (ro-RO) a partir de texto plano.
- Generación de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución sobre runtime ONNX, sin requerir PyTorch en inferencia.
- Normalización de texto de entrada mediante scriptconv (conversión de script y normalización).
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos generativos de texto.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en rumano: integración en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionando la voz `coqui/ro-cv-vits` en `mycroft.conf` para respuestas habladas del asistente.
- Lectura de contenido en aplicaciones rumanas: conversión de artículos, notificaciones o mensajes a audio mediante `synthesize_wav` en un servicio backend.
- Accesibilidad: generación de audio para usuarios con discapacidad visual en productos localizados en rumano, aprovechando el tamaño reducido del modelo (0,1 GB) para despliegue en servidores modestos.
- Sistemas de megafonía o avisos automatizados: síntesis de anuncios pregrabados dinámicamente en transporte, comercio o administración pública en Rumanía.
- Pruebas de integración de TTS en CI: al ser un artefacto ONNX pequeño y con licencia permisiva, sirve como voz de referencia en tests automatizados de pipelines de audio.
- Prototipado de interfaces conversacionales en rumano: generación rápida de respuestas habladas en demos y pruebas de concepto sin depender de servicios en la nube.
- Localización de videojuegos o contenidos interactivos: generación de diálogos en rumano para prototipos, con la salvedad de que la calidad y expresividad no están documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es reducida y compatible con CPU.
- GPU recomendadas: no se documentan; al ejecutarse sobre ONNX Runtime, puede usar CPU o GPU genéricas compatibles con ONNX Runtime (CUDA, DirectML, CoreML).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos cientos de MB libres, aunque no se publican cifras oficiales.
- Opciones de despliegue: phoonnx (Python) y OVOS mediante `ovos-tts-plugin-phoonnx`; también es posible cargar el ONNX con ONNX Runtime directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/coqui-vits-ro-cv-vits | VITS | rumano (ro-RO) | 0,1 GB (repo) | BSD-3-Clause | ONNX |
| Coqui TTS `tts_models--ro--cv--vits` (upstream) | VITS | rumano (ro-RO) | no disponible | BSD-3-Clause | checkpoint Coqui (PyTorch) |
| Otras voces VITS de la colección Phoonnx | VITS | varios | variable | según modelo | ONNX |

La comparación directa con modelos de la misma categoría (TTS en rumano) no está disponible en la información proporcionada. El modelo upstream de Coqui es funcionalmente equivalente, pero este empaquetado añade el formato ONNX y la integración con phoonnx/OVOS.

## Limitaciones y advertencias

- Modelo monoidioma: solo rumano (ro-RO); no soporta otros idiomas.
- Entrada basada en grafemas: no emplea fonemización fonética, lo que puede afectar a la pronunciación de palabras extranjeras, siglas o números no normalizados.
- No se documentan sesgos, pero al entrenarse con Common Voice puede heredar sesgos de acento, género y calidad de grabación del corpus.
- Riesgo de alucinación en TTS: posible generación de audio ininteligible o artefactos ante entradas atípicas o muy largas.
- No se especifican límites de longitud de texto por síntesis; conviene segmentar entradas largas.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; verificar el aviso de copyright original de Coqui.
- No hay métricas objetivas publicadas (MOS, WER) para este empaquetado concreto.
- Dependencia de la librería phoonnx (versión `--pre`) y de scriptconv para el front-end de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-ro-cv-vits
- Upstream Coqui TTS v0.8.0: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--ro--cv--vits.zip
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
