# tablinum/Moon-Beam-8B-A1B-LiteRT

## Resumen

Moon-Beam 1 · 8B-A1B · Android (LiteRT-LM) es una conversión cuantizada del modelo base `tablinum/Moon-Beam-8B-A1B`, empaquetada en un único archivo de 4,08 GB en formato `.litertlm` para ejecutarse dentro de aplicaciones Android mediante LiteRT-LM, el runtime de inferencia on-device de Google AI Edge. El modelo emplea una arquitectura híbrida de mezcla de expertos (MoE, etiquetada como `bailing_hybrid`) con 8.000 millones de parámetros totales y aproximadamente 1.000 millones activos por token.

El problema que resuelve es la ejecución local de un LLM de rango 8B en teléfonos sin conexión a la nube, con una huella de almacenamiento de 4,08 GB y soporte de backend CPU y GPU (Adreno y Mali compatibles con OpenCL). La ventana de contexto de esta build concreta está fijada en 2.048 tokens, muy inferior a los 131.072 tokens de las otras builds de Moon-Beam 1 (GGUF y pesos completos).

Es relevante porque demuestra el patrón de distribución de modelos MoE comprimidos para el ecosistema Android nativo (Kotlin/Gradle), y porque el autor publica métricas ligadas a una biblioteca de conocimiento externa ("engram"): con la biblioteca activa, SimpleQA pasa de 30 a 601 respuestas correctas sobre 1.000 preguntas, EngramBench de 12,1% a 86,5% y AA-Omniscience de 10,5% a 28,0%. Esta build LiteRT no incluye esa biblioteca.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) híbrida, etiquetada `bailing_hybrid` |
| Parámetros totales | 8B (8.000 millones) |
| Parámetros activos | ~1B por token (8B-A1B) |
| Longitud de contexto | 2.048 tokens (fijada en la conversión; otras builds: 131.072) |
| Tipos de cuantización | No disponible (build cuantizada del modelo base; no se detalla el esquema numérico) |
| Idiomas soportados | Inglés (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo único de 4,08 GB; repo de 16,7 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 8B parámetros totales con ~1B activos por token, bajo la etiqueta de arquitectura `bailing_hybrid` que el autor asigna al modelo base. La inferencia se realiza con LiteRT-LM de Google AI Edge, con backend CPU por defecto y backend GPU opcional en GPUs Adreno y Mali compatibles con OpenCL (requiere declarar `libvndksupport.so` y `libOpenCL.so` en el `AndroidManifest.xml`).

El repositorio no documenta el corpus de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO, por lo que esos datos se consideran no disponibles. Sí se documenta una innovación operativa: el modo de razonamiento ("thinking") está activado por defecto y puede consumir los 2.048 tokens de contexto; se desactiva pasando `enable_thinking` a `false` en el contexto extra del mensaje. El autor también publica una biblioteca de conocimiento externa ("engram", 6,6 GB) accesible desde el cliente terrabeam, que esta build LiteRT no incorpora.

## Capacidades

- Generación de texto en inglés, con modo de razonamiento activable o desactivable por mensaje.
- Conversaciones multi-turno gestionadas mediante `ConversationConfig` y `SamplerConfig` (top-k, top-p, temperatura).
- Ejecución completamente on-device en Android, sin llamadas a servicios externos.
- Backend CPU universal y backend GPU opcional en Adreno y Mali con OpenCL.
- Aritmética y razonamiento de dominio general (el ejemplo de la model card es el cálculo `17 * 23`).
- Integración en aplicaciones Android nativas vía Gradle (`com.google.ai.edge.litertlm:litertlm-android`).
- No se documentan capacidades de visión, audio, tool calling ni function calling en esta build.

## Casos de uso

- Asistentes integrados en aplicaciones Android sin conectividad: el modelo se carga desde `/data/local/tmp/model.litertlm` y atiende consultas de texto en local, útil en escenarios de privacidad donde los datos no deben salir del dispositivo.
- Autocompletado y resumen de campos en formularios móviles: con 2.048 tokens de contexto y ~1B parámetros activos, la latencia por token es reducida frente a un modelo denso de 8B, adecuado para respuestas cortas con el modo thinking desactivado.
- Cálculo y ayuda matemática básica en apps educativas: el modelo resuelve operaciones aritméticas simples invocadas con `sendMessage`, por ejemplo `17 * 23`.
- Clasificación y etiquetado de texto corto en pipelines de datos móviles: reseñas, tickets o notas de menos de 1.500 tokens que caben en la ventana de contexto.
- Traducción asistida y reescritura de frases en inglés dentro de apps de productividad, siempre que la entrada no supere el presupuesto de contexto restante tras el prompt de sistema.
- Pruebas de concepto de MoE on-device para investigación en eficiencia de inferencia: sirve para medir consumo de memoria, tiempos de carga y throughput en hardware Android real con 8-12 GB de RAM.
- Prototipado de experiencias conversacionales offline en dispositivos de campo (logística, inspección industrial) donde no hay cobertura de red y se requiere una ventana de contexto pequeña.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de esta build LiteRT-LM en la información disponible. Los datos publicados corresponden a la build GGUF con la biblioteca de conocimiento activa y se recogen a continuación como referencia del modelo base:

| Conjunto | Sin biblioteca | Con biblioteca |
|---|---|---|
| SimpleQA (1.000 preguntas) | 30 correctas | 601 correctas |
| EngramBench (503 preguntas) | 12,1% | 86,5% |
| AA-Omniscience (200 preguntas) | 10,5% | 28,0% |

Nota: estas cifras miden el efecto de la biblioteca externa en la build GGUF, no el rendimiento de este archivo `.litertlm`, que no incorpora la biblioteca.

## Requisitos de hardware

- Dispositivo Android con 8 a 12 GB de memoria o más, según la propia model card.
- Archivo de modelo de 4,08 GB en almacenamiento interno (el repo completo ocupa 16,7 GB).
- Backend CPU por defecto; backend GPU opcional en Adreno y Mali con soporte OpenCL.
- La carga del modelo es lenta y debe ejecutarse en un hilo en segundo plano (`engine.initialize()`).
- No cabe en GPUs de consumo de escritorio bajo el formato `.litertlm`: está pensado para el runtime LiteRT-LM en Android. Para escritorio o servidor, el autor dirige a la build GGUF y a los pesos completos.
- Opciones de despliegue: LiteRT-LM (Gradle `com.google.ai.edge.litertlm:litertlm-android`), y cliente terrabeam en Termux para la build GGUF (`terrabeam run tablinum/Moon-Beam-8B-A1B-GGUF --ctx 8K`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 8B-A1B LiteRT (esta build) | 8B totales, ~1B activos | 2.048 | `.litertlm` | Apache 2.0 | Hugging Face |
| Moon-Beam 8B-A1B GGUF | 8B totales, ~1B activos | 131.072 | GGUF | Apache 2.0 | Hugging Face |
| Moon-Beam 8B-A1B pesos completos | 8B totales, ~1B activos | 131.072 | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos sobre modelos comparables de terceros en la información proporcionada. La diferencia principal entre las tres builds es la ventana de contexto (2.048 frente a 131.072 tokens) y el runtime objetivo (LiteRT-LM en Android frente a GGUF/terrabeam).

## Limitaciones y advertencias

- La ventana de contexto está limitada a 2.048 tokens, fijada durante la conversión; no es ampliable a 131.072 como en otras builds.
- El modo de razonamiento consume parte de esos 2.048 tokens, por lo que respuestas con thinking activado pueden truncarse en conversaciones largas.
- El modelo solo está documentado en inglés; el soporte multilingüe no está verificado.
- Esta build no incluye la biblioteca de conocimiento (engram): las ganancias de SimpleQA, EngramBench y AA-Omniscience requieren inyectar pasajes en el prompt o usar la build GGUF con terrabeam.
- Riesgo de alucinación: sin la biblioteca externa, las respuestas factuales son escasas (30 aciertos de 1.000 en SimpleQA en la prueba del autor).
- Requiere dispositivos con al menos 8-12 GB de memoria; en gamas medias y bajas el modelo puede no cargar.
- El cliente terrabeam para Termux no ha sido probado en un teléfono según el propio autor; debe tratarse como experimental.
- Para uso comercial, la licencia Apache 2.0 es permisiva, pero deben verificarse las condiciones heredadas del modelo base `tablinum/Moon-Beam-8B-A1B`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente (actualizada el 26 de diciembre de 2026) sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-LiteRT
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Resultados graduados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Biblioteca de datos: https://huggingface.co/datasets/tablinum/tablinum-3
- Script de evaluación de la biblioteca: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Cliente terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Guía Android/Termux: https://github.com/chadstthomas-svg/terrabeam/blob/master/docs/guides/machines/android-termux.md
- Termux: https://termux.dev
