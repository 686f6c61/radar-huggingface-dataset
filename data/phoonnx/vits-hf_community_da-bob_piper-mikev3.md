# Phoonnx/vits-hf_community_Da-Bob_piper-mikev3

## Resumen

vits-hf_community_Da-Bob_piper-mikev3 es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el usuario Da-Bob como piper-mikev3 y reempaquetado por Phoonnx en formato ONNX para su uso con la librería phoonnx. El modelo convierte texto en inglés estadounidense (en-US) en audio, tomando como entrada fonemas espeak en alfabeto IPA en lugar de texto plano, lo que exige un front-end de fonemización previo.

El modelo resuelve el problema de la síntesis de voz local y ligera: con un tamaño de repositorio de 0,1 GB y pesos ONNX, está pensado para ejecutarse en entornos con recursos limitados, incluyendo navegador mediante phoonnx.js, y para integrarse en asistentes de voz como OVOS a través del plugin ovos-tts-plugin-phoonnx. Es relevante para proyectos que necesitan TTS offline, de baja latencia y con licencia permisiva (Apache 2.0), sin depender de servicios en la nube.

La información disponible no detalla el número de parámetros, la longitud de contexto (no aplica en el mismo sentido que en modelos de lenguaje) ni los datos de entrenamiento. Se trata de un modelo de una sola voz (en-US_mikev3), no de un sistema multilingüe ni multi-hablante según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo indica formato ONNX) |
| Idiomas soportados | en-US (inglés estadounidense) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con aprendizaje adversarial, junto con alineamiento monotónico para mapear fonemas a frames de audio. VITS produce audio de forma directa desde fonemas sin necesidad de un vocoder separado en tiempo de inferencia, lo que reduce la latencia y simplifica el despliegue.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el hablante de origen ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La model card indica que el modelo upstream es Da-Bob/piper-mikev3 y que la entrada son fonemas espeak-ng en IPA; el front-end de normalización y fonemización lo aporta la librería scriptconv (EspeakPhonemizer). El empaquetado en ONNX por parte de Phoonnx es la innovación práctica principal: permite ejecución en Python, en OVOS y en navegador vía phoonnx.js.

## Capacidades

- Síntesis de voz en inglés estadounidense (en-US) a partir de fonemas espeak en IPA.
- Generación de audio WAV mediante la API synthesize_wav de phoonnx.
- Ejecución local en CPU o GPU a través de ONNX Runtime (según el runtime que use phoonnx).
- Integración con asistentes de voz OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecución en navegador mediante phoonnx.js (demo en tigregotico.pt/demo).
- Una única voz (en-US_mikev3); no se documenta soporte multi-hablante ni cambio de estilo.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz locales (OVOS): el modelo se selecciona en mycroft.conf con el plugin ovos-tts-plugin-phoonnx y la voz piper_community/Da-Bob/en-US_mikev3, permitiendo respuestas habladas sin conexión a Internet.
- Síntesis en navegador: mediante phoonnx.js se puede generar voz en el cliente sin enviar texto a un servidor, útil para aplicaciones web de accesibilidad o lectura de contenido.
- Lectura de notificaciones y alertas en sistemas embebidos: el tamaño de 0,1 GB y el formato ONNX permiten desplegarlo en dispositivos con almacenamiento y cómputo limitados.
- Generación de audiolibros o podcasts automatizados en inglés: se puede procesar texto por frases y sintetizar cada una a WAV para su posterior concatenación.
- Pruebas de integración continua de pipelines TTS: al ser un modelo pequeño y con licencia Apache 2.0, sirve como voz de referencia en tests automatizados de sistemas de voz.
- Prototipado de interfaces conversacionales: permite validar flujos de diálogo con salida de voz real antes de invertir en voces comerciales o modelos mayores.
- Sistemas de lectura de pantalla offline: integrable en aplicaciones de accesibilidad que requieran síntesis en inglés sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repo (0,1 GB) es previsible que quepa en GPUs de gama baja, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo, aunque no se documenta oficialmente.
- Opciones de despliegue: phoonnx (Python), OVOS mediante ovos-tts-plugin-phoonnx, phoonnx.js en navegador; requiere espeak-ng instalado (o el extra phoonnx[espeak] con espyak).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-hf_community_Da-Bob_piper-mikev3 | VITS | en-US | Apache 2.0 | ONNX | Una voz; entrada por fonemas espeak |
| Da-Bob/piper-mikev3 (upstream) | VITS | en-US | Apache 2.0 | Piper | Modelo original del que deriva este empaquetado |
| Otros modelos de la colección VITS de Phoonnx | VITS | variable | variable | ONNX | Empaquetados para phoonnx; comparación detallada no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola voz y un solo idioma (en-US); no soporta cambio de hablante ni otros idiomas.
- La entrada debe ser fonemas espeak en IPA; sin espeak-ng instalado, el fallback espyak puede pronunciar mal algunas palabras, según advierte la model card.
- No se documentan sesgos concretos, pero al ser una voz entrenada con datos no especificados puede presentar sesgos de pronunciación o prosodia.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí puede producir pronunciaciones incorrectas o artefactos en texto fuera de dominio.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream (Da-Bob/piper-mikev3) antes de producción.
- No hay información sobre calidad objetiva (MOS) ni sobre robustez ante texto con abreviaturas, números o símbolos; la normalización depende de scriptconv.
- El repo tiene pocas descargas (107) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_Da-Bob_piper-mikev3
- Modelo upstream: https://huggingface.co/Da-Bob/piper-mikev3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
