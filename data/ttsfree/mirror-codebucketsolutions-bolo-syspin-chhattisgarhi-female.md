# ttsfree/mirror-codebucketsolutions-bolo-syspin-chhattisgarhi-female

## Resumen

`ttsfree/mirror-codebucketsolutions-bolo-syspin-chhattisgarhi-female` es un espejo de un modelo de síntesis de voz (text-to-speech) en chhattisgarhi, una lengua indoaria hablada en el estado indio de Chhattisgarh, con voz femenina. El modelo original, `syspin-hne-female`, fue desarrollado por el proyecto SYSPIN del SPIRE Lab del Instituto Indio de Ciencias (IISc, Bengaluru) y convertido al formato ONNX por el proyecto bolo (codebucketsolutions) para ejecutarse sin PyTorch mediante sherpa-onnx. Este repositorio concreto, gestionado por ttsfree, replica los ficheros de runtime sin modificar para que el servicio TTSFree4U siga funcionando si el repositorio de origen se mueve o desaparece.

El modelo resuelve la síntesis de voz en una lengua de bajos recursos (código ISO 639-3 `hne`) con un único fichero ONNX de unos 114 MB (0,1 GB). La arquitectura es VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo end-to-end que genera audio directamente desde texto sin necesidad de un modelo acústico y un vocoder separados. Es relevante para desarrolladores que despliegan TTS en entornos ligeros (sin GPU, sin PyTorch) o que necesitan una voz fuera del conjunto habitual de lenguas occidentales.

No se ha publicado ficha de pipeline en la página del espejo ni datos de parámetros, longitud de contexto o rendimiento; el único dato técnico verificable es el tamaño del fichero `model.onnx` (114.209.626 bytes) con su SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end neural TTS), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo TTS) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; no se documenta cuantizacion INT8/FP16) |
| Idiomas soportados | chhattisgarhi (codigo ISO `hne`) |
| Licencia | MIT (pesos); datos de entrenamiento CC BY 4.0 (corpus SYSPIN) |
| Formato de pesos | ONNX (`model.onnx`, 114209626 bytes) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un generador end-to-end que combina un encoder de texto, un prior y un decoder/post-net normalizadores de flujo, y un discriminador adversarial durante el entrenamiento; en inferencia produce audio a partir de texto en una sola fase. La exportación a ONNX permite ejecutar la inferencia con sherpa-onnx sin depender de PyTorch. Según la model card, los pesos fueron convertidos desde un checkpoint Coqui VITS a ONNX con la herramienta `tools/voices/export_syspin.py` del proyecto bolo y no se reentrenaron ni modificaron.

Los datos de entrenamiento son el corpus SYSPIN text-to-speech del IISc (licencia CC-BY-4.0), que contiene grabaciones en chhattisgarhi; no se especifica el número de horas, la composición exacta ni si hubo ajuste fino con RLHF/DPO (en un modelo TTS no aplica de forma directa). La model card del espejo también menciona una segunda voz, Budhiyarin, basada en Meta MMS-TTS con licencia CC BY-NC 4.0 (uso no comercial), pero este repositorio solo incluye el fichero ONNX de la voz femenina SYSPIN; no se detalla su origen exacto más allá de la atribución.

## Capacidades

- Síntesis de voz (text-to-speech) en chhattisgarhi (`hne`) con voz femenina.
- Generación de audio a partir de texto en formato ONNX, ejecutable con sherpa-onnx sin PyTorch.
- Inferencia ligera: el modelo completo cabe en un único fichero de ~114 MB.
- No soporta tool calling ni function calling (es un modelo TTS, no un LLM).
- No soporta razonamiento multi-paso ni agentes.
- No es multilingüe: está entrenado únicamente para chhattisgarhi.
- No tiene modo de razonamiento (thinking) ni capacidades de visión o audio-entrada; la salida es audio.

## Casos de uso

- **Lectura de textos en chhattisgarhi**: convertir noticias, artículos o documentación local al audio mediante la API de sherpa-onnx o el servidor bolo, útil para alfabetización y accesibilidad en una lengua de bajos recursos.
- **Locución para contenidos educativos**: generar narraciones para materiales escolares en chhattisgarhi, donde no hay grabaciones profesionales disponibles, usando la voz femenina del modelo.
- **Avisos y mensajes de voz automatizados**: integrar el ONNX en un servicio que convierta alertas o comunicaciones administrativas a audio para poblaciones que prefieren escuchar antes que leer.
- **Asistentes de voz locales sin GPU**: desplegar el modelo en dispositivos de borde (Raspberry Pi, portátiles sin CUDA) mediante sherpa-onnx, gracias a que no requiere PyTorch ni aceleración gráfica.
- **Aplicaciones de preservación lingüística**: generar corpus de audio sintético en chhattisgarhi para investigación o herramientas de aprendizaje de la lengua.
- **Pruebas de integración en pipelines TTS**: usar el espejo como fuente estable de pesos para CI/CD de sistemas que dependen de TTSFree4U o bolo, ya que los ficheros están verificados por SHA-256 contra el origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas MOS, latencia ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el fichero ONNX ocupa 0,1 GB y el modelo VITS completo puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier modelo consumer (por ejemplo RTX 3060 o superior) aceleraría la inferencia, pero no es necesario.
- Cabe en GPU consumer y en dispositivos de borde: sí, al no necesitar PyTorch ni VRAM dedicada.
- Opciones de despliegue: sherpa-onnx (runtime oficial del formato), servidor `bolo` (https://github.com/cb-Sigma/bolo) mediante `bolo pull syspin-hne-female`, o cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no de TTS).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| syspin-hne-female (este espejo) | VITS | chhattisgarhi (`hne`) | MIT (pesos), CC BY 4.0 (datos) | ONNX | Hugging Face |
| SYSPIN/vits_Chhattisgarhi_Female (origen) | VITS (Coqui) | chhattisgarhi (`hne`) | MIT | Checkpoint Coqui (convertido a ONNX en este espejo) | Hugging Face |
| Budhiyarin (Meta MMS-TTS, mencionada en la card) | MMS-TTS | chhattisgarhi (`hne`) | CC BY-NC 4.0 (no comercial) | ONNX (willwade/mms-tts-multilingual-models-onnx) | Hugging Face |
| Otros TTS multilingües (no disponibles) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de parámetros ni de benchmarks para comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- **Licencia y derechos**: este repositorio es un espejo sin cambios; todos los derechos pertenecen a los autores originales (SYSPIN, IISc). Aunque los pesos son MIT, los datos de entrenamiento (corpus SYSPIN) son CC BY 4.0, lo que exige atribución. La voz Budhiyarin mencionada en la card usa Meta MMS-TTS con licencia CC BY-NC 4.0 (solo uso no comercial); hay que eliminarla antes de monetizar o incluir anuncios, según indica la propia card.
- **Alcance idiomático**: el modelo solo está entrenado para chhattisgarhi; no es multilingüe y no se garantiza calidad fuera de ese idioma.
- **Sin benchmarks públicos**: no hay métricas de calidad (MOS), latencia ni comparativas, por lo que el rendimiento en producción no está verificado.
- **Riesgo de artefactos y pronunciación**: como cualquier TTS VITS en una lengua de bajos recursos, puede producir errores de prosodia o pronunciación en nombres propios y palabras poco frecuentes; no hay datos de evaluación.
- **Sesgos**: no se documenta el perfil demográfico de las hablantes del corpus; la voz es femenina y no hay variantes masculinas en este repositorio.
- **Restricciones de producción**: el modelo no es un LLM; no admite tool calling ni razonamiento. Para usarlo hay que integrar un motor sherpa-onnx o el servidor bolo, y verificar la licencia del corpus (CC BY 4.0) en la atribución.
- **Repositorio espejo**: el número de descargas y likes es 0 y la pipeline no está declarada; la estabilidad del servicio depende de TTSFree4U y del repositorio de origen.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-codebucketsolutions-bolo-syspin-chhattisgarhi-female
- Modelo de origen (bolo): https://huggingface.co/codebucketsolutions/bolo-syspin-chhattisgarhi-female
- Modelo original SYSPIN: https://huggingface.co/SYSPIN/vits_Chhattisgarhi_Female (revisión `0c0fffe07b43a09bab5506485de9db1884bcc19e`)
- Proyecto bolo: https://github.com/cb-Sigma/bolo
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
- Licencia CC BY 4.0 (corpus SYSPIN): https://creativecommons.org/licenses/by/4.0/
