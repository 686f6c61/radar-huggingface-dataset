# Untitled-Story/KotoLite

## Resumen

KotoLite (`G_0_lite`) es un checkpoint base de síntesis de voz (text-to-speech) en japonés a 44,1 kHz desarrollado por Untitled-Story. Se construye sobre la arquitectura Style-Bert-VITS2 (variante JP-Extra) y sustituye en tiempo de inferencia el codificador de texto DeBERTa-v2-large por una red propia denominada `KotoContextNet`, de 5,27 millones de parámetros, lo que elimina la dependencia de un modelo BERT externo durante la generación.

El repositorio publica únicamente los pesos base soldados (`G_0_lite.safetensors`, 298,7 MiB) junto con un vocabulario japonés bloqueado de 6.000 caracteres (`char_vocab.json`) y un registro de convergencia de destilación con un `best_val_cos` de 0,8438. El modelo está pensado como punto de partida para ajuste fino completo o para el entrenamiento de cartuchos LoRA de voces personalizadas, y admite exportación a ONNX de un solo archivo (73,02 MiB por niveles y 84,19 MiB en fp16).

Su relevancia reside en la combinación de licencia AGPL-3.0, tamaño reducido y ausencia de dependencia de BERT, lo que simplifica el despliegue en entornos sin PyTorch y permite exportar el motor a un único archivo ONNX. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye pesos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Style-Bert-VITS2 (JP-Extra) con `KotoContextNet` en lugar de DeBERTa-v2-large en inferencia |
| Parametros totales | 5,27 M en `KotoContextNet`; pesos publicados de 298,7 MiB en `G_0_lite.safetensors` (total del sintetizador no disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada basada en secuencias de caracteres de un vocabulario fijo de 6.000 caracteres) |
| Tipos de cuantizacion | no disponible (se mencionan exportaciones ONNX en fp16 y por niveles; no se detallan esquemas de cuantización) |
| Idiomas soportados | japonés (`ja`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (`G_0_lite.safetensors`); exportación a ONNX de un solo archivo |

## Arquitectura y entrenamiento

KotoLite se apoya en el sintetizador `SynthesizerTrn` de Style-Bert-VITS2 en su variante JP-Extra, con los pesos de `enc_p.koto_context.*` soldados dentro del checkpoint base. La innovación principal es `KotoContextNet`, una red de 5,27 M de parámetros que sustituye al codificador DeBERTa-v2-large que el pipeline original ejecuta en inferencia. Esto convierte al modelo en "bert-free": el texto japonés se procesa mediante un vocabulario cerrado de 6.000 caracteres en escritura `新字新仮名`, y no se necesita descargar ni ejecutar ningún transformer de contexto en producción.

Los datos de destilación de `KotoContextNet` proceden exclusivamente de Aozora Bunko (`新字新仮名`, CC-BY-4.0) y de Wikipedia en japonés (CC-BY-SA-3.0). El registro de convergencia incluido (`distill_g0_lite_v3_metrics.json`) reporta un `best_val_cos` de 0,8438, que mide la similitud coseno entre las representaciones del estudiante y las del profesor durante la destilación; no hay más métricas de entrenamiento publicadas. El ajuste fino completo requiere pesos de entrenamiento adicionales no incluidos en este repositorio: `D_0.safetensors` y `WD_0.safetensors` de `litagin/Style-Bert-VITS2-2.0-base-JP-Extra`, y `wavlm-base-plus` de `microsoft/wavlm-base-plus`.

## Capacidades

- Síntesis de voz en japonés a 44,1 kHz a partir de texto.
- Generación de audio mediante un único archivo ONNX, sin dependencia de PyTorch en inferencia.
- Procesado de texto sin BERT: `KotoContextNet` sustituye a DeBERTa-v2-large en tiempo de ejecución.
- Vocabulario japonés cerrado de 6.000 caracteres en `新字新仮名`.
- Punto de partida para ajuste fino completo (`kotolite_full`) y para entrenamiento de cartuchos LoRA (`kotolite_lora`) de voces personalizadas.
- Interfaz web Gradio sin `torch` asociada al repositorio del proyecto (no incluida en este repositorio de pesos).
- No se declaran capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni otros idiomas distintos del japonés.

## Casos de uso

- Lectura de textos en japonés en entornos sin GPU dedicada: la exportación ONNX de 73,02 MiB por niveles o 84,19 MiB en fp16 permite generar voz en CPU o en equipos modestos, y la ausencia de BERT elimina la carga de un codificador adicional.
- Ajuste fino de voces personalizadas: el checkpoint base `G_0_lite` sirve como inicialización para entrenar cartuchos LoRA con las voces y estilos de un cliente concreto, sin partir de cero ni depender de un DeBERTa externo.
- Asistentes de voz para contenidos nipones: locución de artículos, blogs o guiones en japonés a 44,1 kHz, con la calidad de muestreo que exige la reproducción en auriculares o en vídeo.
- Integración en pipelines de generación de audio por lotes: al exportarse a ONNX de un solo archivo, el motor se puede empaquetar en contenedores ligeros y ejecutar sin el stack de PyTorch, lo que reduce el tamaño de la imagen y las dependencias.
- Prototipado de interfaces de accesibilidad en japonés: lectura de avisos, menús o notificaciones con una ventana de texto corta, donde el vocabulario fijo de 6.000 caracteres cubre el japonés estándar en `新字新仮名`.
- Investigación en destilación de codificadores de texto para TTS: el par `KotoContextNet` más el registro de convergencia (`best_val_cos = 0.8438`) sirven como referencia reproducible para estudiar la sustitución de BERT por una red ligera en arquitecturas VITS.
- Evaluación de la arquitectura Style-Bert-VITS2 en entornos con requisitos de licencia copyleft: equipos que ya operan bajo AGPL-3.0 pueden integrar este checkpoint sin cambiar de marco legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico de evaluación es el `best_val_cos = 0.8438` del registro de convergencia de destilación; el autor indica que los pesos ONNX de NISQA (`CC BY-NC-SA 4.0`) se usaron solo para benchmarking offline y no se distribuyen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de tamaño, los pesos publicados ocupan 298,7 MiB en `G_0_lite.safetensors`, y las exportaciones ONNX declaradas pesan 73,02 MiB (por niveles) y 84,19 MiB (fp16).
- GPU recomendadas: no disponible. El tamaño del checkpoint es compatible con cualquier GPU consumer con al menos unos pocos GB de VRAM, pero el autor no publica requisitos ni pruebas de rendimiento.
- Compatibilidad con GPU consumer: previsiblemente sí en modelos como RTX 3060 o superiores por el tamaño de los pesos; no confirmado por el autor.
- Opciones de despliegue: exportación a ONNX de un solo archivo; interfaz web Gradio sin `torch` (según el repositorio del proyecto). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| KotoLite (`G_0_lite`) | 5,27 M en `KotoContextNet`; checkpoint de 298,7 MiB | Vocabulario fijo de 6.000 caracteres | Japonés | AGPL-3.0 | safetensors, ONNX | Sin BERT en inferencia |
| Style-Bert-VITS2 (JP-Extra) | no disponible | Depende de DeBERTa-v2-large | Japonés | AGPL-3.0 (según el autor) | safetensors | Requiere codificador BERT en inferencia |
| Bert-VITS2 | no disponible | Depende de codificador BERT | Multilingüe (según versión) | AGPL-3.0 (según el autor) | safetensors | Arquitectura base de la que deriva KotoLite |

Los datos de los modelos comparables no están detallados en la información proporcionada; las filas de Style-Bert-VITS2 y Bert-VITS2 reflejan únicamente la relación de linaje declarada por el autor.

## Limitaciones y advertencias

- Solo soporta japonés; no hay evidencias de funcionamiento en otros idiomas.
- El vocabulario está bloqueado a 6.000 caracteres en `新字新仮名`: caracteres fuera de ese conjunto, variantes ortográficas antiguas o texto mezclado con otros alfabetos pueden degradar la síntesis.
- Licencia AGPL-3.0 heredada de Style-Bert-VITS2 y Bert-VITS2: impone obligaciones de copyleft sobre el código y el modelo, lo que debe revisarse antes de un uso comercial o de integrarlo en productos propietarios.
- Los pesos de entrenamiento (`D_0.safetensors`, `WD_0.safetensors`) y `wavlm-base-plus` no están incluidos; el ajuste fino requiere descargarlos de sus repositorios oficiales y respetar sus términos.
- Los derechos de las voces de origen deben respetarse al hacer ajuste fino con hablantes personalizados, según advierte el autor.
- No hay benchmarks publicados ni métricas de calidad de audio del modelo final, por lo que el rendimiento perceptual no está documentado.
- Riesgo de alucinación en el sentido de pronunciaciones o lecturas incorrectas de kanji ambiguos: no se documenta ningún mecanismo de control de lectura (furigana o etiquetas de pronunciación) en la información disponible.
- Modelo con 0 descargas y 0 likes en Hugging Face y creado el 25 de diciembre de 2026: no hay validación de la comunidad ni historial de uso en producción.
- Los pesos ONNX de NISQA empleados en la evaluación offline tienen licencia `CC BY-NC-SA 4.0` y no se distribuyen con el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Untitled-Story/KotoLite
- Pesos de entrenamiento (sintetizador): https://huggingface.co/litagin/Style-Bert-VITS2-2.0-base-JP-Extra
- Codificador WavLM: https://huggingface.co/microsoft/wavlm-base-plus
- Aozora Bunko (datos de destilación, CC-BY-4.0): no disponible
- Wikipedia en japonés (datos de destilación, CC-BY-SA-3.0): no disponible
- Repositorio del proyecto KotoLite (exportación ONNX, WebUI Gradio): mencionado en la model card sin URL
