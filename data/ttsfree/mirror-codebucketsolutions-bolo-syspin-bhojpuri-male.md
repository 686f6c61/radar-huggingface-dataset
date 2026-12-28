# ttsfree/mirror-codebucketsolutions-bolo-syspin-bhojpuri-male

## Resumen

Este repositorio es un espejo sin modificaciones de un modelo de síntesis de voz (text-to-speech) para bhojpuri, una lengua indoaria hablada principalmente en el este de la India. Los pesos originales pertenecen al proyecto SYSPIN del SPIRE Lab (Indian Institute of Science, Bengaluru) y corresponden a una voz masculina entrenada con la arquitectura VITS; la conversión a ONNX la realizó el proyecto bolo (codebucketsolutions) para ejecutarse con sherpa-onnx sin dependencias de PyTorch. El espejo lo mantiene ttsfree para garantizar que la voz siga disponible si el repositorio de origen cambia de ubicación.

El modelo se distribuye como un único fichero `model.onnx` de 114 MB (unos 0,1 GB), verificado por SHA-256 contra la revisión `bb7608eed52bdbf1f51a719317d37083bd93e4eb` del origen. Es relevante para desarrolladores que necesitan TTS ligero para lenguas de bajos recursos en entornos sin GPU y sin stack de PyTorch, integrándolo en servicios locales o aplicaciones de escritorio mediante el runtime sherpa-onnx.

El espejo no añade licencia nueva: mantiene la licencia MIT de los pesos y la atribución a la Universidad de Ciencia de la India para los datos de entrenamiento (corpus SYSPIN), con derechos reservados a los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end, forma ONNX) |
| Parametros totales | No disponible (peso del fichero ONNX: 114.188.882 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX exportado; no se documenta cuantizacion int8/fp16) |
| Idiomas soportados | Bhojpuri (`bho`) |
| Licencia | MIT (pesos); datos de entrenamiento CC BY 4.0 (corpus SYSPIN) |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es VITS, un modelo de síntesis de voz end-to-end que combina codificador de texto, vocoder y generación de formas de onda en un solo modelo. Los pesos originales se entrenaron en el proyecto SYSPIN del SPIRE Lab de IISc Bengaluru y se convirtieron a ONNX mediante `tools/voices/export_syspin.py` del proyecto bolo, para ser ejecutados por sherpa-onnx. La conversión no modifica los pesos: es un cambio de formato.

No se documentan en la información disponible detalles como número de parámetros, tokens de entrenamiento, composición exacta del dataset ni fases de RLHF/DPO. La única información de entrenamiento es el corpus SYSPIN (CC BY 4.0), que incluye locuciones en bhojpuri.

## Capacidades

- Síntesis de voz (text-to-speech) en bhojpuri, voz masculina.
- Conversión de texto a audio mediante el runtime sherpa-onnx (sin PyTorch).
- Ejecución local/offline en CPU, pensada para entornos ligeros.
- Descarga e integración mediante `bolo pull syspin-bho-male`.
- No se documentan capacidades de clonación de voz, control de prosodia, emociones ni tool calling.
- No se documentan capacidades multilingües más allá del bhojpuri.

## Casos de uso

- Aplicaciones móviles offline con síntesis de voz en bhojpuri: el modelo ONNX se integra mediante sherpa-onnx en el dispositivo, sin conexión ni servidor GPU.
- Servicios de accesibilidad: leer texto en pantalla (noticias, correo, formularios) en bhojpuri para usuarios con dificultades visuales de habla bhojpuri.
- Locución para contenido local: generación de audios para vídeos, podcasts o avisos públicos en bhojpuri de forma reproducible y bajo demanda.
- Aprendizaje de idiomas: reproducción de palabras y frases en bhojpuri para aplicaciones de estudio, con sintetizador local.
- Automatización de atención ciudadana: mensajes pregrabados dinámicamente (turnos, citas, avisos) en zonas de habla bhojpuri.
- Integración en asistentes domésticos o IVR de bajo coste: el tamaño de 114 MB permite desplegar en Raspberry Pi o mini-PC con CPU, sin GPU dedicada.
- Flujos CI/desarrollo con sherpa-onnx: verificación automática de que la síntesis de texto produce audio válido en pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; el fichero ONNX ocupa ~114 MB, por lo que caben en memoria RAM moderada.
- GPU recomendada: no disponible; el modelo está pensado para sherpa-onnx, que ejecuta en CPU.
- Cabida en GPU de consumo: no se documenta soporte GPU; no disponible.
- Opciones de despliegue: sherpa-onnx (runtime oficial) y el servidor bolo (`bolo pull syspin-bho-male`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables (mismo idioma o arquitectura) en la información proporcionada; se indica "no disponible" para la comparativa cuantitativa.

| Aspecto | Este modelo | Alternativas similares |
|---|---|---|
| Idioma | Bhojpuri | No disponible |
| Arquitectura | VITS / ONNX | No disponible |
| Licencia | MIT | No disponible |
| Formato | ONNX | No disponible |

## Limitaciones y advertencias

- Es un espejo sin cambios: no incluye documentación técnica adicional, benchmarks ni parámetros de inferencia.
- Voz limitada a una única voz masculina en bhojpuri; no se documenta multifaz, clonación ni otras variantes.
- Puede presentar alucinaciones o artefactos de audio propios de VITS en textos fuera de dominio; no se documentan tasas de error ni métricas MOS.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento (corpus SYSPIN) están bajo CC BY 4.0 y requieren atribución.
- No se garantiza calidad en bhojpuri con caracteres fuera del conjunto de entrenamiento ni en sazones dialectales.
- No se documenta soporte de cuantización ni rendimiento en GPU; el despliegue esperado es CPU/sherpa-onnx.

## Enlaces

- Repositorio espejo: https://huggingface.co/ttsfree/mirror-codebucketsolutions-bolo-syspin-bhojpuri-male
- Repositorio origen (bolo): https://huggingface.co/codebucketsolutions/bolo-syspin-bhojpuri-male
- Modelo original SYSPIN: https://huggingface.co/SYSPIN/vits_Bhojpuri_Male
- Proyecto bolo: https://github.com/cb-Sigma/bolo
- Licencia CC BY 4.0 (corpus SYSPIN): https://creativecommons.org/licenses/by/4.0/
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
- TTSFree: https://ttsfree.com/
- TTSFree India: https://ttsfree.in/
- TTSFree AI: https://ttsfree.ai/
