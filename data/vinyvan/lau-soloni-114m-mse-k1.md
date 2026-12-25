# VinyVan/lau-soloni-114m-mse-k1

## Resumen

`lau-soloni-114m-mse-k1` es un modelo de traduccion de voz a texto (speech translation) de extremo a extremo que traduce audio en bambara directamente a texto en frances, sin pasar por una transcripcion intermedia. Lo publica el usuario VinyVan en Hugging Face, sobre el checkpoint base `RobotsMali/soloni-114m-tdt-ctc-v0` de RobotsMali, y se distribuye bajo licencia CC-BY-4.0.

El modelo tiene 114 millones de parametros y se apoya en un encoder FastConformer con decodificacion hibrida RNNT/TDT y CTC. Su rasgo distintivo es la regularizacion semantica LAU (Listen, Attend, Understand): durante el entrenamiento se anade una cabeza de proyeccion que alinea las representaciones acusticas del encoder con embeddings de texto de un modelo de lenguaje congelado de altos recursos mediante una perdida MSE. El objetivo es estabilizar el encoder frente a etiquetas de traduccion "amateur" de alta varianza.

Es relevante porque aborda un problema poco cubierto: la traduccion automatica de voz para un idioma de bajos recursos como el bambara con datos ruidosos. El resultado es un artefacto de investigacion con buen comportamiento semantico pero con errores ortograficos frecuentes en la salida francesa, y con un WER alto en el conjunto de test de Jeli-ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder Conformer) con decodificacion hibrida RNNT/TDT y CTC, mas cabeza de proyeccion semantica LAU solo en entrenamiento |
| Parametros totales | 114 millones (114M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en NeMo/PyTorch; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | bambara (`bm`) como entrada de audio, frances (`fr`) como salida de texto |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Checkpoint NeMo (`.nemo`, PyTorch); tamano del repo 0,9 GB |

## Arquitectura y entrenamiento

El modelo emplea un encoder FastConformer, una variante del Conformer con atencion de ventana y subsampling agresivo, tipica de NeMo. Sobre la salida del encoder se conecta una cabeza de proyeccion que durante el entrenamiento se regulariza con una perdida MSE contra un embedding de texto semantico congelado de altos recursos; esta cabeza no interviene en la inferencia. La decodificacion es hibrida: RNNT/TDT y CTC, seleccionables en tiempo de ejecucion. Segun la model card, el checkpoint concreto funciona mejor con la rama CTC.

El entrenamiento sigue el marco LAU en tres pasos: inicializacion desde `soloni-114m-tdt-ctc-v0`, ajuste fino sobre el corpus Jeli-ASR (unas 30 horas de voz en bambara) con un doble objetivo (perdida estandar de traduccion mas perdida auxiliar semantica MSE) y optimizacion con AdamW, scheduler Noam, 1.000 pasos de warmup y learning rate maximo de 0,001. Las etiquetas de Jeli-ASR son "semi-profesionales", en buena parte producidas por hablantes nativos sin formacion linguistica formal, lo que introduce la alta varianza que LAU pretende mitigar.

## Capacidades

- Traduccion directa de voz a texto (speech translation): entrada de audio en bambara, salida de texto en frances.
- Decodificacion hibrida CTC y RNNT/TDT seleccionable; la rama CTC es la recomendada para este checkpoint.
- Reconocimiento de voz en bambara como tarea secundaria implicita, dado que el pipeline es automatic-speech-recognition.
- Regularizacion semantica LAU para preservar la intencion semantica en dominios de bajos recursos y etiquetas ruidosas.
- Integracion con el ecosistema NVIDIA NeMo (`nemo-toolkit['asr']`), previa instalacion de la clase personalizada `HybridRNNTCTCLAUModel` del repositorio de RobotsMali.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (modelo de audio a texto, no conversacional).
- Vision, audio general y capacidades multimodales adicionales: no disponibles.

## Casos de uso

- Traduccion de atencion al publico en Mali: convertir en tiempo real intervenciones habladas en bambara en texto frances para formularios, ventanillas administrativas o comunicaciones con servicios publicos, aprovechando el modelo como capa de traduccion directa sin transcripcion intermedia.
- Subtitulado de contenido audiovisual en bambara hacia frances: generar subtitulos en frances para videos, noticias locales o material educativo, con la precision semantica del modelo como prioridad sobre la ortografia.
- Asistencia a ONG y proyectos de desarrollo: traducir entrevistas, encuestas o testimonios grabados en bambara para que equipos francoparlantes los revisen, usando el modelo para obtener un borrador inicial que un traductor humano pule.
- Investigacion en IA de bajos recursos: replicar los experimentos LAU, comparar decodificacion CTC frente a TDT y medir el efecto de la regularizacion semantica sobre conjuntos de etiquetas ruidosas.
- Automatizacion de comunicaciones de salud publica: transcribir y traducir mensajes de audio de pacientes en bambara para registros clinicos en frances, con revision humana obligatoria por los errores ortograficos esperados.
- Pipeline de evaluacion de ASR/ST: incorporar el modelo como referencia en benchmarks de traduccion de voz bm-fr sobre Jeli-ASR y comparar metricas BLEU, WER y CER.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index, no verificados):

| Benchmark | Decodificacion | WER (%) | CER (%) | BLEU |
|---|---|---|---|---|
| Jeli-ASR Test | CTC | 76,08 | 58,64 | 14,29 |
| Jeli-ASR Test | TDT | 85,27 | 69,60 | 7,45 |

La rama CTC es claramente superior a TDT en este checkpoint en las tres metricas. No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 114M parametros con pesos en FP32 ocupan aproximadamente 0,46 GB; en BF16/FP16, unos 0,23 GB. Con overhead de inferencia y buffers de NeMo, cabria en GPUs de 4 GB o incluso en CPU para lotes pequenos, aunque no se documentan cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU moderna con al menos 4-8 GB de VRAM es suficiente, desde GPUs de consumo como GTX 1650 o RTX 3060 hasta aceleradores de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, por el tamano reducido del checkpoint (114M), sin cifras de latencia documentadas.
- Opciones de despliegue: NVIDIA NeMo (libreria oficial del modelo) con la clase personalizada `HybridRNNTCTCLAUModel`; llama.cpp, Ollama y TGI no estan soportados por el formato NeMo.
- Latencia y throughput estimados: no disponible.

Compatibilidad: checkpoint creado con NeMo 2.5.0; en versiones 2.7.x puede fallar la carga por el campo `key_phrase_items_list` del esquema de decodificacion (issue NVIDIA-NeMo/Speech#15658). La model card incluye un parche de configuracion para evitar el problema.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `lau-soloni-114m-mse-k1` | 114M | Traduccion voz bm-fr | no disponible | CC-BY-4.0 | Hugging Face (VinyVan) | Requiere clase custom NeMo |
| `RobotsMali/soloni-114m-tdt-ctc-v0` | 114M | ASR bambara (base del fine-tune) | no disponible | no disponible | Hugging Face (RobotsMali) | Checkpoint base del que se parte |
| Alternativas de traduccion de voz para idiomas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

No se dispone de datos publicados de otros modelos comparables en la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo listo para produccion; el autor lo declara explicitamente.
- WER de 76,08 % y CER de 58,64 % en Jeli-ASR test con la mejor rama (CTC): la tasa de error es muito alta para uso autonomo.
- Las etiquetas de entrenamiento son "amateur" y de alta varianza; se esperan errores ortograficos y de forma en la salida francesa aunque la intencion semantica se conserve.
- Riesgo de alucinacion y de traducciones plausibles pero incorrectas en audio ruidoso, poco frecuente o fuera del dominio de Jeli-ASR.
- Sesgos conocidos: no documentados; el corpus es de unas 30 horas en bambara, lo que limita la cobertura dialectal y tematica.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero no hay informacion sobre las condiciones de los datos de origen (Jeli-ASR) ni del modelo base.
- Requiere la clase `HybridRNNTCTCLAUModel` del repositorio de RobotsMali, no incluida en NeMo estandar.
- Compatibilidad de versiones fragil: puede fallar en NeMo 2.7.x sin el parche descrito en la model card.
- No se documentan cuantizaciones ni soporte en runtimes de inferencia distintos de NeMo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VinyVan/lau-soloni-114m-mse-k1
- Modelo base: https://huggingface.co/RobotsMali/soloni-114m-tdt-ctc-v0
- Repositorio GitHub con la implementacion LAU y scripts: https://github.com/RobotsMali-AI/bambara-asr/tree/main/lau
- Issue de compatibilidad NeMo: https://github.com/NVIDIA-NeMo/Speech/issues/15658
- Dataset Jeli-ASR: https://huggingface.co/datasets/RobotsMali/jeli-asr
