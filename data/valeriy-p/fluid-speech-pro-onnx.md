# Valeriy-P/fluid-speech-pro-onnx

## Resumen

Fluid Speech Pro ONNX int8 es una exportación cuantizada del modelo de reconocimiento automático del habla FluidVoice-Labs/fluid-speech-pro, desarrollado originalmente por FluidVoice Labs y reempaquetado por el usuario Valeriy-P. Se trata de un modelo NeMo Parakeet basado en arquitectura Conformer con decodificación TDT (Token-and-Duration Transducer), orientado a reconocimiento de voz offline en ruso e inglés. El repositorio no entrena ningún modelo nuevo: convierte el checkpoint original `.nemo` a formato ONNX con cuantización int8 del encoder y del decoder/joint, siguiendo el layout de `onnx-asr` (`nemo-conformer-tdt`).

Su relevancia radica en que permite ejecutar reconocimiento de voz completamente offline en dispositivos móviles y de escritorio, sin depender de servicios en la nube. El paquete completo ocupa aproximadamente 800 MB y está pensado para su integración en aplicaciones Android, como demuestra su uso en el teclado Hex RU, que descarga el modelo en el primer arranque y dicta sin conexión. La licencia CC BY 4.0 facilita su uso comercial con atribución.

El modelo cubre dos idiomas (ruso e inglés) y se distribuye con todos los componentes necesarios para la inferencia: preprocesador mel, encoder, decoder y vocabulario. No se dispone de información sobre el número de parámetros ni la longitud de contexto en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer + TDT (Token-and-Duration Transducer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (encoder y decoder/joint) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder-model.int8.onnx, decoder_joint-model.int8.onnx, nemo128.onnx) |

## Arquitectura y entrenamiento

El modelo original es un NeMo Parakeet con arquitectura Conformer y decodificación TDT, un tipo de transducer que predice conjuntamente tokens y duraciones, lo que permite un alineamiento más eficiente que los transductores tradicionales. El repositorio exporta el checkpoint `.nemo` a ONNX siguiendo el layout `nemo-conformer-tdt` de `onnx-asr`, e incluye un preprocesador de mel-espectrograma de 128 bins (`nemo128.onnx`), un encoder Conformer cuantizado a int8 y un decoder/joint también en int8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado en la documentación proporcionada. La innovación principal de este repositorio es el reempaquetado para inferencia en dispositivo: la cuantización int8 reduce el tamaño y acelera la ejecución en hardware móvil, y el formato ONNX permite desplegar en Android y escritorio sin dependencias de Python.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés.
- Funcionamiento completamente offline, sin conexión a servicios en la nube.
- Inferencia en dispositivo (on-device) en Android y escritorio.
- Preprocesado de audio integrado mediante mel-espectrograma de 128 bins.
- Decodificación TDT con predicción conjunta de tokens y duraciones.
- No se documenta soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz en teclados móviles: el modelo se integra en la app Hex RU, que lo descarga en el primer arranque y permite dictar sin conexión; es adecuado por su tamaño contenido y su ejecución int8 en hardware móvil.
- Transcripción de notas de voz en aplicaciones Android: al funcionar offline, permite transcribir grabaciones localmente sin enviar audio a servidores, lo que protege la privacidad del usuario.
- Subtitulado local de reuniones o clases en ruso e inglés: el modelo puede procesar audio de 16 kHz mono y generar transcripciones en tiempo casi real en dispositivos de escritorio.
- Asistentes de voz para entornos sin conectividad: en escenarios rurales, industriales o aislados, el modelo permite comandos y dictado sin depender de red.
- Herramientas de accesibilidad: integración en aplicaciones de dictado para personas con movilidad reducida, aprovechando la inferencia local y la licencia permisiva.
- Procesamiento por lotes de archivos de audio en pipelines de escritorio: mediante `onnx-asr` en Python se pueden transcribir lotes de audio de forma local y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta un dato de latencia práctica: en un Huawei Nova con chip Kirin 8000, 74 segundos de habla se decodifican en aproximadamente 22 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete completo ocupa aproximadamente 800 MB, por lo que la memoria necesaria en inferencia será del orden de cientos de MB.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y aceleradores móviles (NPU/CPU del Kirin 8000 en el caso documentado).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna dada la cuantización int8 y el tamaño del paquete, aunque no se documentan requisitos concretos.
- Opciones de despliegue: `onnx-asr` (Python), runtime ONNX en Android, y cualquier runtime compatible con ONNX (ONNX Runtime, etc.).
- Latencia y throughput estimados: en Kirin 8000, aproximadamente 22 s para 74 s de audio (factor de tiempo real en torno a 0,3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Fluid Speech Pro ONNX int8 | no disponible | no disponible | ru, en | CC BY 4.0 | ONNX int8 |
| FluidVoice-Labs/fluid-speech-pro (original) | no disponible | no disponible | ru, en | CC BY 4.0 | .nemo |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no se documentan otros idiomas.
- Al ser una exportación cuantizada a int8, puede existir una degradación de precisión respecto al modelo original en float, aunque no se cuantifica en la documentación.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes; no se documentan evaluaciones al respecto.
- No se dispone de información sobre sesgos demográficos o lingüísticos del modelo original.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario citar a FluidVoice Labs y respetar los términos de la licencia.
- El repositorio es un reempaquetado de terceros, no el modelo oficial; para producción conviene validar contra el checkpoint original.
- No se documentan garantías de mantenimiento ni soporte por parte del autor del reempaquetado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valeriy-P/fluid-speech-pro-onnx
- Modelo base: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Runtime onnx-asr: https://github.com/istupakov/onnx-asr
- App Hex RU: https://github.com/pecherskiy-v/hex
