# Phoonnx/pipertts_pt-PT_voice3

## Resumen

`pipertts_pt-PT_voice3` es un modelo de síntesis de voz (text-to-speech) para portugués europeo, desarrollado por TigreGotico Lda y publicado en el repositorio de Hugging Face de Phoonnx. Implementa la arquitectura VITS de Piper, exportada a ONNX para inferencia en CPU, y genera audio mono a 22050 Hz con una única voz sintética. El repositorio ocupa aproximadamente 0,1 GB y el modelo se publicó en junio de 2025, con última actualización en diciembre de 2026.

El modelo resuelve la conversión de texto en portugués a audio inteligible mediante fonemas IPA generados por espeak-ng, lo que lo hace adecuado para despliegues ligeros en entornos sin GPU. Es relevante porque ofrece una voz europea de portugués dentro del ecosistema Piper/Phoonnx, con integración directa mediante la librería textual `phoonnx` y también mediante ONNX Runtime puro.

No se dispone de datos sobre número de parámetros, ni sobre el tamaño del conjunto de entrenamiento en horas de audio más allá de las 1349 clips sintéticos indicados en la model card. La licencia CC BY-NC 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada de texto variable por cláusula) |
| Tipos de cuantizacion | no disponible (pesos ONNX sin cuantización documentada) |
| Idiomas soportados | portugués (pt), concretamente portugués europeo (pt-PT) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | ONNX (`.onnx`) con configuración JSON asociada (`.onnx.json`) |
| Frecuencia de muestreo | 22050 Hz, mono |
| Locutores | 1 (voz sintética única) |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Puntuación | entrenado con puntuación de cláusula `, . ! ? : ;` |
| Tamaño del repositorio | ~0,1 GB |
| Librería | piper (phoonnx) |
| Versión de código de entrenamiento | Piper 1.0.0 (stamp) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo end-to-end que combina un codificador de texto, un codificador de variación posterior, un prior normalizado por flujo y un decodificador de voz basado en HiFi-GAN. Piper es la implementación de referencia sobre la que se entrena, y el artefacto se exporta a ONNX para ejecutarse en CPU con ONNX Runtime, sin necesidad de GPU.

El entrenamiento se realizó sobre el dataset `TigreGotico/tuga-tts-train-synthetic-voice3`, compuesto por 1349 clips sintéticos de una única voz. El texto se fonemiza con espeak-ng a través de `piper-phonemize` (versión no registrada). La entrada del modelo es una secuencia de fonemas IPA con símbolos especiales de inicio (`^`) y fin (`$`) de oración, con un símbolo en blanco (`_`) intercalado entre fonemas y en los extremos, tal como se describe en la model card. No se registra si hubo RLHF, DPO ni otras fases de alineación, ni tampoco el modelo base. La model card explícitamente indica que el checkpoint de entrenamiento no está incluido en el repositorio.

No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o cuantización. Los parámetros de inferencia por defecto del config son `noise_scale=0.667`, `length_scale=1` y `noise_w=0.8`.

## Capacidades

- Síntesis de voz (text-to-speech) en portugués europeo con una voz femenina o masculina sintética (no se especifica género en la model card).
- Entrada de texto plano en portugués con normalización opcional de números, fechas, horas, divisas, unidades y abreviaturas mediante `text2spoken`.
- Fonemización mediante espeak-ng, con soporte para alfabeto IPA y conservación de puntuación de cláusula en la síntesis.
- Generación de audio mono a 22050 Hz, con salida WAV de 16 bits.
- Ejecución en CPU mediante ONNX Runtime, sin requerir aceleración por GPU.
- Integración directa con la librería `phoonnx` (interfaz `TTSVoice`) y alternativa sin phoonnx mediante `scriptconv`, `onnxruntime` y `espeak-ng`.
- Soporte opcional de entrada de fonemas explícitos mediante bloques `[[...]]` cuando se usa `phoonnx` (no en el modo ONNX directo).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada. Es un modelo estrictamente TTS.

## Casos de uso

- Narración de contenido editorial en portugués europeo: el modelo permite generar locuciones para artículos, boletines o podcasts a partir de texto normalizado con `text2spoken`, con salida WAV a 22050 Hz y ejecución en CPU, lo que reduce costes de infraestructura frente a modelos basados en GPU.
- Sistemas de accesibilidad en aplicaciones web o de escritorio: al ejecutarse en CPU con ONNX Runtime y ocupar ~0,1 GB, puede integrarse en clientes ligeros para leer notificaciones, mensajes o contenido en voz alta en portugués.
- Asistentes de voz embebidos en dispositivos con recursos limitados: la naturaleza ONNX/CPU y el reducido tamaño del repositorio lo hacen apto para Raspberry Pi u otros dispositivos sin GPU, siempre que la licencia no comercial sea aceptable.
- Generación de avisos y anuncios automatizados en contextos internos o de investigación: anuncios de estaciones, mensajes de estado o locuciones de sistemas internos donde el uso no comercial está permitido.
- Prototipado de interfaces conversacionales en portugués europeo: los desarrolladores pueden validar flujos de voz sin depender de APIs externas ni de infraestructura GPU, usando `phoonnx` o el script ONNX directo.
- Investigación en TTS y evaluación de modelos Piper: el modelo sirve como referencia para experimentos de fonemización, normalización textual (comparando `text2spoken` con otras alternativas) o análisis del efecto de la puntuación de cláusula en la prosodia.
- Generación de datasets sintéticos de voz: si bien el propio modelo se entrenó con datos sintéticos, sus salidas pueden emplearse para pruebas de pipelines de ASR o de evaluación de inteligibilidad, dentro de los límites de la licencia no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas como MOS (Mean Opinion Score), MCD (Mel Cepstral Distortion), WER de reconocimiento sobre la salida, ni comparativas cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime).
- Memoria RAM: el repositorio ocupa ~0,1 GB, por lo que la huella de memoria es baja; el requisito principal es el espacio en disco de los archivos ONNX y JSON, más el consumo de ONNX Runtime (típicamente algunas decenas a cientos de MB según el hilo).
- GPU recomendadas: no aplica. El modelo no está optimizado para GPU; se puede ejecutar en CPU de forma nativa. Cualquier CPU x86-64 o ARM moderna es suficiente.
- ¿Cabe en consumer GPU? Sí, aunque no es necesario; cualquier GPU consumer podría alojarlo, pero el diseño apunta al despliegue en CPU.
- Opciones de despliegue:
  - `phoonnx` (recomendado por el autor) con `pip install --pre phoonnx`.
  - ONNX Runtime puro con `scriptconv` y `espeak-ng` instalado.
  - No se documenta soporte directo con vLLM, TGI ni llama.cpp (son herramientas para LLM, no aplicables).
  - Piper (la implementación original) es compatible a nivel de formato, aunque la model card no detalla instrucciones específicas.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones de tiempo real ni de factor de tiempo real (RTF).
- Dependencias: `espeak-ng` (programa externo) o el port `espyak` mediante `pip install --pre "phoonnx[espeak]"`. La model card advierte que algunos fonemas de espyak difieren de espeak-ng y pueden pronunciar mal algunas palabras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `Phoonnx/pipertts_pt-PT_voice3` | VITS (ONNX) | no disponible | no aplica | pt-PT | CC BY-NC 4.0 | ONNX | Hugging Face (~0,1 GB) |
| Otros modelos Piper para portugués (p. ej., voces de la colección Piper/rhasspy) | VITS | no disponible en la información proporcionada | no aplica | pt | variable (MIT en Piper; depende del modelo) | ONNX | Hugging Face / repositorios Piper |
| Sistemas comerciales TTS (p. ej., APIs de nube) | no disponible | no disponible | no aplica | multilingüe | propietaria | API/SDK | servicios en la nube |
| Modelos TTS neuronales de mayor tamaño (p. ej., XTTS, Bark) | transformer/AR | no disponible | no aplica | multilingüe | variable (a menudo no comercial) | safetensors/checkpoints | Hugging Face |

La comparativa cuantitativa no está disponible porque la model card no publica benchmarks ni comparativas. La principal diferencia frente a voces Piper estándar es que este modelo se entrenó con datos sintéticos (1349 clips) y no está listado en el índice oficial de voces de `phoonnx`. Frente a sistemas comerciales o modelos TTS de mayor tamaño, la ventaja es la ejecución en CPU con baja huella de memoria; la desventaja es la ausencia de benchmarks públicos y la licencia no comercial.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial. Cualquier despliegue en productos o servicios de pago requiere autorización explícita o una licencia distinta. El uso permitido es no comercial, con atribución.
- Entrenado sobre datos sintéticos: el dataset consta de 1349 clips de una única voz sintética, lo que puede limitar la naturalidad y la cobertura prosódica respecto a voces entrenadas con horas de habla humana real.
- Fonemización dependiente de espeak-ng: si no se instala espeak-ng y se usa espyak, algunos fonemas difieren y pueden producirse errores de pronunciación. La versión de `piper-phonemize` no está registrada.
- Normalización textual sensible: `text2spoken` y `bifonia` son necesarios para manejar números, fechas, divisas y abreviaturas, y para desambiguar homógrafos (p. ej., "sede" con acento abierto o cerrado). Sin estos pasos, el modelo puede leer incorrectamente.
- El modo ONNX directo (sin `phoonnx`) procesa el texto como una sola frase; si se le pasa texto largo, la calidad puede degradarse. Se recomienda una frase por llamada.
- Los bloques de fonemas `[[...]]` solo son interpretados por `phoonnx`, no por el script ONNX directo.
- No incluido en el índice de voces de `phoonnx`, por lo que la carga automática de voz no funciona; hay que cargar el modelo y el config manualmente.
- Sin benchmarks públicos: no hay métricas objetivas de calidad (MOS, MCD, etc.) que permitan comparar con alternativas.
- Una única voz: no hay variabilidad de hablante ni control de estilo o emoción.
- No se documenta el género ni las características demográficas de la voz.
- Riesgo de alucinación no aplica (es un modelo TTS, no generativo de texto); sin embargo, sí hay riesgo de mala prosodia, errores de pronunciación y artefactos de audio propios de los modelos VITS.
- Sin verificación de sesgos lingüísticos: al ser entrenado en portugués europeo, puede no cubrir variantes brasileñas, africanas o de Timor, y la pronunciación de extranjerismos puede ser inconsistente.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/pipertts_pt-PT_voice3
- Dataset de entrenamiento: https://huggingface.co/datasets/TigreGotico/tuga-tts-train-synthetic-voice3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- TigreGotico: https://tigregotico.pt
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Repositorio text2spoken: https://github.com/TigreGotico/text2spoken
- Repositorio bifonia: https://github.com/TigreGotico/bifonia
