# ripram/whisper-farsi-fast-onnx-q2-compact

## Resumen

`ripram/whisper-farsi-fast-onnx-q2-compact` es una exportación ONNX cuantizada de forma agresiva a 2 bits (q2, con `block_size=128`) del modelo `openai/whisper-large-v3-turbo` de OpenAI, configurada específicamente para reconocimiento automático de voz en persa (farsi, código `fa`). No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a la inferencia en el navegador y en entornos JavaScript mediante la librería `transformers.js`.

El modelo resuelve un problema concreto: ejecutar un sistema ASR de la familia Whisper large-v3-turbo en entornos con recursos muy limitados (navegador, dispositivos de borde, aplicaciones web sin backend GPU), reduciendo el peso del repositorio a 0,7 GB gracias a la cuantización q2. La contrapartida esperable es una pérdida de precisión frente al modelo original en fp16/fp32, especialmente en un idioma de recursos medios como el persa.

Es relevante ahora porque el despliegue de ASR en cliente (on-device, in-browser) se ha convertido en una alternativa práctica a las APIs en la nube por motivos de privacidad, latencia y coste. La ficha se basa únicamente en la información pública disponible en Hugging Face; el autor no publica métricas de calidad ni detalles del proceso de cuantización más allá de la mención a `block_size=128`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), exportado a ONNX |
| Parametros totales | no disponible (el modelo base large-v3-turbo ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa audio en ventanas de 30 s; no confirmado en la model card) |
| Tipos de cuantizacion | q2 con `block_size=128` (cuantizacion por bloques a 2 bits) |
| Idiomas soportados | persa (farsi, `fa`) |
| Licencia | no disponible |
| Formato de pesos | ONNX (compatible con transformers.js) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo: un transformer encoder-decoder con atención estándar, diseñado para transcripción y traducción de voz. El modelo original fue entrenado por OpenAI sobre un corpus multilingüe débilmente supervisado de audio y texto; esta versión no reentrena ni ajusta el modelo, sino que exporta los pesos a ONNX y los cuantiza a 2 bits por bloques de 128 elementos.

La innovación técnica de esta ficha es exclusivamente la compresión: la cuantización q2 con agrupación por bloques reduce drásticamente el tamaño del repositorio (0,7 GB) para permitir la carga en entornos JavaScript mediante `transformers.js`. No hay información pública sobre el pipeline de calibración, el impacto medido de la cuantización ni si se aplicó algún ajuste específico para farsi más allá de la configuración del tokenizador/idioma.

## Capacidades

- Reconocimiento automático de voz (ASR) en persa: transcripción de audio a texto en farsi.
- Ejecución en navegador y en Node.js mediante `transformers.js` y ONNX Runtime Web.
- Inferencia en cliente sin backend GPU dedicado, gracias a la compresión q2.
- Compatible con el pipeline `automatic-speech-recognition` de la librería `transformers.js`.
- No se documentan capacidades de traducción, diarización, marcas de tiempo por palabra ni tool calling.
- Capacidad multilingüe: limitada a farsi según la model card (el modelo base es multilingüe, pero esta exportación declara solo `fa`).

## Casos de uso

- Transcripción de audio en aplicaciones web sin servidor: integrar el modelo en una SPA con `transformers.js` para transcribir notas de voz o grabaciones de reuniones en farsi directamente en el navegador, manteniendo el audio en el dispositivo.
- Privacidad en entornos sanitarios o legales: al ejecutarse en cliente, evita enviar grabaciones con datos personales a APIs externas, lo que facilita el cumplimiento de requisitos de protección de datos.
- Asistentes de voz para hablantes de persa: alimentar un pipeline de reconocimiento de comandos o dictado en aplicaciones de productividad dirigidas a usuarios iraníes o diáspora persa.
- Subtitulado offline en dispositivos de borde: desplegar el modelo en un dispositivo con recursos limitados (por ejemplo, una Raspberry Pi o un portátil modesto) para generar subtítulos de vídeos en farsi sin conexión.
- Prototipado rápido de productos ASR: al ser un repositorio ligero de 0,7 GB y cargable desde el CDN de Hugging Face, permite validar una idea de producto en horas sin infraestructura de GPU.
- Educación y accesibilidad: transcripción de clases o materiales audiovisuales en farsi para estudiantes con discapacidad auditiva, ejecutada localmente en el aula o en el dispositivo del alumno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER (word error rate) ni comparaciones con el modelo base, por lo que no es posible cuantificar la degradación introducida por la cuantización q2.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño del repositorio (0,7 GB) el modelo debería caber en menos de 1 GB de memoria en inferencia.
- GPU recomendadas: no aplica estrictamente, ya que el objetivo es la ejecución en CPU/navegador; en servidor, cualquier GPU con al menos 2 GB de VRAM sería suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (GTX 1650, RTX 3060, etc.), aunque el caso de uso principal es CPU.
- Opciones de despliegue: `transformers.js` (navegador y Node.js) con ONNX Runtime Web; también podría ejecutarse con ONNX Runtime nativo.
- Latencia y throughput: no disponibles; dependerán del hardware y del backend de ejecución (WASM, WebGPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ripram/whisper-farsi-fast-onnx-q2-compact | no disponible | no disponible | fa | no disponible | ONNX q2 |
| openai/whisper-large-v3-turbo (base) | ~809 M (no confirmado) | ventanas de 30 s | multilingue | MIT (modelo original) | safetensors |
| Otras exportaciones ONNX de Whisper | variable | ventanas de 30 s | variable | depende del autor | ONNX |

La comparación directa con el modelo base es la más relevante: esta versión sacrifica precisión a cambio de un tamaño mucho menor y ejecución en navegador. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- La cuantización q2 es extremadamente agresiva; es esperable una degradación notable de la precisión (WER) frente al modelo original, aunque no se han publicado cifras.
- Solo se declara soporte para farsi; no se garantiza un comportamiento correcto en otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Conviene verificar la licencia del modelo base (MIT en el original de OpenAI) y contactar con el autor antes de usarlo en producción.
- Riesgo de alucinación: como todo modelo Whisper, puede generar texto plausible que no corresponde al audio, especialmente con ruido o silencios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- No se documentan marcas de tiempo, detección de idioma ni otras funcionalidades del pipeline completo de Whisper.
- La fecha de creación indicada (2026-12-10) es futura respecto a la información habitual de Hugging Face; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ripram/whisper-farsi-fast-onnx-q2-compact
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Librería transformers.js: https://github.com/huggingface/transformers.js
