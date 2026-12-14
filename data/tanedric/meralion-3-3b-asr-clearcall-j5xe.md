# tanedric/meralion-3-3b-asr-clearcall-j5xe

## Resumen

MERaLiON-3-3B-ASR ClearCall J5XE es un ajuste fino del modelo de reconocimiento automatico del habla MERaLiON-3-3B-ASR, desarrollado originalmente por A*STAR (Agency for Science, Technology and Research, Singapur). Este checkpoint concreto lo publica el usuario tanedric como parte de ClearCall, un proyecto de fin de carrera universitario centrado en la monitorizacion automatizada de llamadas para cumplimiento normativo en el sector financiero. El modelo transcribe llamadas telefonicas de asesoria financiera en ingles, singlish, mandarin y alternancia de codigo ingles-mandarin.

Arquitectura y tamano: se apoya en el modelo base MERaLiON-3-3B-ASR, con 3.307.027.712 parametros totales, compuesto por un codificador de voz de estilo Whisper (32 capas), un adaptador de voz con compresion temporal 5:1 y un decodificador de texto Gemma-2 de 26 capas. El ajuste fino solo entrena el 2,17% de los parametros (71.995.904) mediante LoRA en el decodificador y el codificador, mas el entrenamiento completo del adaptador.

Relevancia: es un checkpoint de investigacion, no un modelo de produccion. Se entreno y evaluo exclusivamente con llamadas sinteticas generadas por texto-a-voz y, segun el propio autor, es peor que el modelo original en detalles financieros criticos como importes y cantidades agrupados con comas en ingles. Resulta util como referencia metodologica para ajuste fino eficiente de modelos ASR en dominios especializados y para estudiar el comportamiento en escenarios de alternancia de codigo, pero no debe emplearse para decisiones de cumplimiento sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de voz estilo Whisper (32 capas) + adaptador de voz con compresion temporal 5:1 + decodificador de texto Gemma-2 (26 capas) |
| Parametros totales | 3.307.027.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio de 30 segundos cada 15 segundos en el pipeline del worker) |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en), mandarin (zh), singlish y alternancia de codigo ingles-mandarin |
| Licencia | MERaLiON-3 Public Licence (license: other) |
| Formato de pesos | safetensors (BF16, 14 archivos, 6,6 GB); adaptador LoRA en safetensors (288 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base MERaLiON-3-3B-ASR: un codificador de voz de 32 capas inspirado en Whisper, un adaptador que comprime la secuencia temporal en factor 5:1 y un decodificador de texto Gemma-2 de 26 capas. El ajuste fino entrena tres componentes de forma conjunta: LoRA de rango 8 y alpha 16 con dropout 0,05 sobre las proyecciones q/k/v/o y gate/up/down del decodificador (182 modulos, 10.383.360 parametros), LoRA de rango 8 y alpha 16 con dropout 0,05 sobre q/k/v/out_proj/fc1/fc2 del codificador (192 modulos, 5.898.240 parametros) y entrenamiento completo del adaptador de voz con pesos maestros en FP32 y computo en BF16 (55.714.304 parametros). En total, 71.995.904 parametros entrenables, el 2,17% del modelo. Las actualizaciones LoRA se fusionaron en los pesos BF16 y se sustituyeron los cuatro tensores del adaptador; el directorio `model/` publicado es exactamente ese resultado.

La receta de entrenamiento emplea entropia cruzada de tokens sobre la transcripcion de referencia (teacher forcing), optimizador AdamW con weight decay 0,01, learning rate pico de 2,5e-5, calentamiento del 5%, recorte de gradiente 1,0, micro-lote 1 con acumulacion de gradiente 8 y semilla 42. Se realizaron 3 epocas de 418 actualizaciones y se publica el checkpoint de la epoca 2, elegido sobre las llamadas de validacion. Cada clip de entrenamiento se muestreo una vez por epoca mas 1.067 clips extra sorteados uniformemente (3.344 muestreos por epoca). El entrenamiento completo consumio 1,6 horas de GPU en una porcion de 24 GB de una NVIDIA RTX PRO 6000 Blackwell, con PyTorch 2.8.0, Transformers 4.57.6, PEFT 0.17.1, safetensors 0.8.0 y meralion-3-asr 0.1.0. Todos los datos de entrenamiento son sinteticos: llamadas de asesoria guionizadas entre un gestor de relaciones y un cliente, renderizadas con texto-a-voz, con transcripciones de referencia y valores financieros anotados. El conjunto de datos no se publica.

## Capacidades

- Reconocimiento automatico del habla en ingles, singlish, mandarin y alternancia de codigo ingles-mandarin.
- Transcripcion de llamadas telefonicas de asesoria financiera con vocabulario del dominio.
- Procesamiento de audio largo mediante el pipeline del worker ClearCall: ventanas de 30 segundos cada 15 segundos con fusion por solapamiento, reintentos acotados y formateo de numeros.
- Salida de transcripciones en JSON por trabajo (`out/transcripts/<job_name>.json`).
- Integracion con vLLM y con la libreria `meralion-3-asr` a traves del worker `stt-service/meralion`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio mas alla del ASR: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Monitorizacion de cumplimiento en llamadas de asesoria financiera: el modelo transcribe llamadas de gestores de relaciones con clientes para su revision posterior por equipos de compliance, con el pipeline de ventanas de 30 segundos que permite procesar conversaciones de larga duracion.
- Investigacion sobre alternancia de codigo en ASR: sirve como punto de partida para estudiar como se comporta un modelo ajustado con LoRA en escenarios donde ingles y mandarin se mezclan dentro de la misma conversacion.
- Generacion de datos sinteticos de entrenamiento: la receta de ajuste fino (LoRA en codificador y decodificador mas adaptador completo) es replicable para crear checkpoints especializados en otros dominios con recursos limitados (1,6 horas de GPU).
- Prototipado de transcripcion en entornos financieros de Singapur: util para demostrar flujos de transcripcion y anotacion de valores financieros en proyectos academicos o pruebas de concepto.
- Evaluacion comparativa de estrategias de ajuste eficiente: el repositorio incluye el adaptador LoRA sin fusionar (`lora/J5XE-epoch-2.safetensors`), lo que permite reproducir la fusion y comparar el efecto del ajuste frente al modelo base.
- Analisis de calidad de transcripcion en dominios regulados: permite medir la tasa de error en importes y cantidades para decidir si un modelo ASR es apto para flujos de cumplimiento con revision humana.
- Despliegue en infraestructura con GPU de 24 GB: el modelo en BF16 (6,6 GB) y el entorno fijado con vLLM permiten ejecutarlo en una unica GPU de gama profesional para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo es peor que el original en importes y cantidades agrupados con comas en ingles, pero no proporciona cifras de WER ni de otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB en BF16 para los pesos del modelo (6,6 GB) mas memoria para activaciones y cache; el entorno de referencia se ejecuto en una porcion de 24 GB de una NVIDIA RTX PRO 6000 Blackwell.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (entorno de referencia), A100, H100 o cualquier GPU con al menos 24 GB para margen comodo.
- Cabe en GPU de consumo: probablemente si en tarjetas con 16-24 GB (RTX 4090, RTX 4080, RTX 3090), aunque no se documenta una prueba en estas tarjetas.
- Opciones de despliegue: vLLM mediante el worker `stt-service/meralion` del repositorio `fyp-be` (rama `stt/meralion-release`), con entorno fijado en `requirements-vllm.lock` y `meralion-3-asr==0.1.0`; el Dockerfile del worker puede portar el modelo sin cambios. La transcripcion de una sola ventana con `transformers` o con el paquete `meralion-3-asr` no se probo para este checkpoint.
- Latencia y throughput: no disponible. El entrenamiento completo de las tres epocas consumio 1,6 horas de GPU, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tanedric/meralion-3-3b-asr-clearcall-j5xe | 3.307.027.712 | no disponible | en, zh, singlish, code-switching | MERaLiON-3 Public Licence | Hugging Face |
| MERaLiON/MERaLiON-3-3B-ASR (base) | 3.307.027.712 | no disponible | en, zh, singlish, code-switching | MERaLiON Public Licence | Hugging Face |
| Whisper large-v3 (referencia de la familia) | no disponible en la informacion | no disponible | multilingue | MIT | Hugging Face |

El modelo base es la comparacion mas directa: mismo tamano y arquitectura, pero sin el ajuste fino en llamadas de asesoria financiera y, segun el autor, mejor en importes y cantidades agrupados con comas en ingles. Whisper large-v3 se incluye como referencia de la familia arquitectonica, pero no se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion, no de produccion: no debe usarse para decisiones de cumplimiento sin revision humana.
- Entrenado y evaluado exclusivamente con llamadas sinteticas generadas por texto-a-voz; el rendimiento en audio real de llamadas telefonicas no esta validado.
- Peor que el modelo original en detalles financieros criticos: importes y cantidades agrupados con comas en ingles.
- Riesgo de alucinacion en la transcripcion de cifras y terminos financieros, con impacto potencial en flujos de compliance.
- Idiomas limitados a ingles, mandarin, singlish y alternancia de codigo; no se documenta soporte para otras lenguas.
- Licencia MERaLiON-3 Public Licence: es necesario revisar el PDF de la licencia para conocer las restricciones de uso comercial y las obligaciones de atribucion.
- El conjunto de datos de entrenamiento no se publica, lo que dificulta la reproducibilidad completa.
- La transcripcion de una sola ventana con `transformers` o `meralion-3-asr` no se probo; el uso previsto requiere el worker ClearCall con su pipeline de ventanas y fusion.
- Sin descargas ni likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanedric/meralion-3-3b-asr-clearcall-j5xe
- Modelo base: https://huggingface.co/MERaLiON/MERaLiON-3-3B-ASR
- Licencia MERaLiON-3 Public Licence: https://huggingface.co/datasets/MERaLiON/MERaLiON_Public_Licence/blob/main/MERaLiON-3-Public-Licence.pdf
- Repositorio del proyecto ClearCall (worker de speech-to-text): https://github.com/dan130602/fyp-be
- Paper de referencia citado en las etiquetas: arxiv:2412.09818
