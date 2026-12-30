# ttsfree/mirror-codebucketsolutions-bolo-syspin-magahi-female

## Resumen

`ttsfree/mirror-codebucketsolutions-bolo-syspin-magahi-female` es un espejo no modificado de un modelo de síntesis de voz (text-to-speech) en magahi, una lengua indoaria hablada en el estado de Bihar (India). El modelo original es `SYSPIN/vits_Magahi_Female`, desarrollado por el proyecto SYSPIN del SPIRE Lab (Indian Institute of Science, Bengaluru), y fue convertido a formato ONNX por el proyecto `bolo` (codebucketsolutions) para su uso en un servidor de voz sin PyTorch basado en sherpa-onnx. El espejo lo mantiene el proyecto TTSFree4U para garantizar la disponibilidad de la voz si el repositorio original se mueve.

Técnicamente se trata de un modelo VITS de Coqui convertido a ONNX, con un único fichero de pesos (`model.onnx`) de unos 114 MB, lo que corresponde a un modelo TTS compacto orientado a inferencia en CPU o GPU modesta. La arquitectura VITS combina un encoder de texto, un prior normalizing flow, un decoder generativo y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales, lo que permite generar audio de forma end-to-end sin componentes separados de duración explícita.

Su relevancia es acotada pero concreta: cubre una lengua con muy pocos recursos TTS publicados (magahi, código ISO 639-3 `mag`), con pesos bajo licencia MIT y datos de entrenamiento CC-BY-4.0, y con un formato (ONNX + sherpa-onnx) que permite desplegarlo sin stack PyTorch. No es un modelo de propósito general ni compite con los grandes sistemas TTS multilingües; su valor está en la cobertura de una lengua minorizada y en la facilidad de integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS), convertido a ONNX |
| Parametros totales | no disponible (peso del fichero ONNX: 114 215 763 bytes, ~114 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye un unico `model.onnx` sin variantes cuantizadas) |
| Idiomas soportados | magahi (`mag`) |
| Licencia | MIT (pesos); datos de entrenamiento CC-BY-4.0 (corpus SYSPIN) |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech): un encoder de texto condicionado por duraciones alineadas mediante un prior normalizing flow, un decoder generativo que produce la forma de onda y un discriminador adversarial multi-escala que se usa solo durante el entrenamiento. La inferencia es completamente end-to-end: texto de entrada, audio de salida, sin vocoder externo.

El modelo fue entrenado por el proyecto SYSPIN (SPIRE Lab, IISc Bengaluru) sobre el corpus SYSPIN de síntesis de voz, publicado bajo licencia CC-BY-4.0. No se dispone de datos sobre número de tokens, horas de audio, composición del dataset ni si hubo etapas de ajuste con RLHF o DPO (en modelos VITS no es el procedimiento habitual). La conversión a ONNX la realizó el proyecto `bolo` con su script `tools/voices/export_syspin.py`; según la model card, los pesos no se reentrenaron ni se modificaron, solo se cambiaron de formato desde el checkpoint Coqui VITS original.

## Capacidades

- Síntesis de voz (text-to-speech) en magahi a partir de texto.
- Voz femenina (la variante es `syspin-mag-female`).
- Inferencia end-to-end sin vocoder separado, gracias a la arquitectura VITS.
- Ejecución sin PyTorch mediante sherpa-onnx (runtime ONNX).
- Integración con el servidor de voz `bolo` mediante `bolo pull syspin-mag-female`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada: es exclusivamente un modelo TTS.
- Capacidades multilingües: solo magahi.

## Casos de uso

- Síntesis de voz para contenidos en magahi: lectura de noticias, artículos o textos educativos en una lengua con escasa cobertura TTS, usando el fichero `model.onnx` directamente con sherpa-onnx.
- Accesibilidad para personas con discapacidad visual que hablan magahi: conversión de texto a audio en aplicaciones de lectura de pantalla o lectores de documentos.
- Integración en el servidor `bolo`: despliegue de la voz con `bolo pull syspin-mag-female` para servir TTS sin dependencias de PyTorch, lo que simplifica el empaquetado en contenedores.
- Aplicaciones educativas en Bihar: generación de audio para materiales de alfabetización o aprendizaje de la lengua, con coste de inferencia bajo al ser un modelo de ~114 MB ejecutable en CPU.
- Preservación lingüística y archivo sonoro: generación de locuciones de referencia en magahi para diccionarios, corpus orales o proyectos de documentación lingüística.
- Prototipado de asistentes de voz locales: al ser ONNX y no requerir GPU, permite ejecutar un pipeline TTS completo en dispositivos modestos o en el navegador mediante runtimes ONNX.
- Doblaje o locución de bajo coste para vídeos en magahi, siempre que el uso respete las condiciones de licencia (MIT en pesos, CC-BY-4.0 en datos, con atribución al proyecto SYSPIN).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con un fichero ONNX de ~114 MB, la huella de memoria en inferencia es del orden de cientos de MB, ejecutable en CPU.
- GPU recomendadas: no disponible; al ser un modelo VITS/ONNX de tamano reducido, funciona en CPU y en GPUs consumer modestas.
- Compatibilidad con GPU consumer: previsiblemente sí (cualquier GPU con soporte ONNX Runtime), aunque no hay datos oficiales de latencia.
- Opciones de despliegue: sherpa-onnx (runtime previsto por el autor), servidor `bolo` (`bolo pull syspin-mag-female`), ONNX Runtime en Python/C++/JS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| `SYSPIN/vits_Magahi_Female` (origen) | VITS Coqui | magahi | no disponible | MIT (pesos) | checkpoint Coqui |
| `ttsfree/mirror-...-syspin-magahi-female` (este) | VITS convertido | magahi | ~114 MB (ONNX) | MIT (pesos) | ONNX |
| Meta MMS-TTS (magahi) | VITS (MMS) | magahi y otros | no disponible | CC-BY-NC 4.0 | PyTorch/ONNX (comunidad) |
| Otros modelos del catalogo SYSPIN (bhojpuri, maithili, etc.) | VITS | lenguas indoarias | no disponible | MIT (pesos) | Coqui/ONNX |

Nota: la model card del espejo menciona que en el catalogo de TTSFree4U conviven voces SYSPIN (MIT) y voces Meta MMS-TTS (CC-BY-NC 4.0, no comercial); esta ficha corresponde a una voz SYSPIN, por lo que su licencia es MIT. No se dispone de datos comparativos de calidad (MOS) entre estas opciones.

## Limitaciones y advertencias

- Cobertura lingüística restringida a magahi; no es un modelo multilingüe.
- Calidad y naturalidad no documentadas con metricas (MOS, CER, WER) en la informacion disponible.
- El texto de entrada debe estar en magahi y en la escritura adecuada; no hay datos sobre normalizacion de texto, manejo de numeros o puntuacion.
- Riesgo de alucinacion en el sentido de pronunciacion incorrecta de palabras fuera del dominio del corpus de entrenamiento (nombres propios, prestamos, siglas).
- Licencia de pesos MIT, pero los datos de entrenamiento son CC-BY-4.0: cualquier uso debe mantener la atribucion al proyecto SYSPIN y al SPIRE Lab (IISc).
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; usarlo para esas tareas es un error de categoria.
- El espejo no anade garantias propias: la model card indica que todos los derechos permanecen en los autores originales.
- Hay que distinguir esta voz de las voces Meta MMS-TTS del mismo catalogo, que son CC-BY-NC 4.0 y no admiten uso comercial; mezclarlas en un producto puede introducir restricciones no deseadas.

## Enlaces

- Repositorio del espejo: https://huggingface.co/ttsfree/mirror-codebucketsolutions-bolo-syspin-magahi-female
- Repositorio original (bolo): https://huggingface.co/codebucketsolutions/bolo-syspin-magahi-female
- Modelo SYSPIN original: https://huggingface.co/SYSPIN/vits_Magahi_Female
- Proyecto bolo (servidor de voz sherpa-onnx): https://github.com/cb-Sigma/bolo
- TTSFree4U (proyecto que mantiene el espejo): https://ttsfree4u.vercel.app
- Licencia CC-BY-4.0 del corpus SYSPIN: https://creativecommons.org/licenses/by/4.0/
