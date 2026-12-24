# turkishai/whisper-large-v3-turkish-general

## Resumen

Whisper Large V3 Turkish General es un modelo de reconocimiento automático del habla (ASR) en turco, obtenido mediante ajuste fino con LoRA de `openai/whisper-large-v3` sobre aproximadamente 140 horas de audio en turco de carácter general. Lo publica la organización TurkMedSTT (replicado en el espacio `turkishai` como espejo comunitario con fines de atribución) y está pensado para transcripción de voz en turco con una tasa de error notablemente menor que el modelo base.

El modelo pertenece a una ablación controlada de tres variantes: M0 (el `whisper-large-v3` original sin ajustar), M1 (esta versión, sólo con datos generales en turco) y M2 (`whisper-large-v3-turkish-medical`, que añade habla médica sintética). M1 se plantea como modelo de referencia para ASR general en turco y como punto de partida para modelos de dominio específico.

Su relevancia radica en que reduce el WER del modelo base del 12,13 % al 7,92 % sobre un conjunto de evaluación de 320 clips reales en turco, manteniendo la licencia Apache 2.0 y la compatibilidad con la librería `transformers`, lo que facilita su integración en pipelines existentes sin necesidad de cargar adaptadores LoRA por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con adaptacion LoRA fusionada en los pesos |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; tamano del repo: 3,1 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper large-v3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3`, un transformer encoder-decoder diseñado para ASR, y se ajusta mediante LoRA dirigido a los modulos `q_proj` y `v_proj`, con rango `r=64`, `alpha=128` y dropout `0.05`. Se entrenó 1 época con tasa de aprendizaje `1e-4` sobre aproximadamente 140 horas de habla turca equilibrada procedente de Common Voice, ISSAI y OpenSLR, con la receta de preparación documentada en el repositorio de datos del proyecto.

Los adaptadores se fusionaron posteriormente en los pesos del modelo base, de modo que el repositorio contiene un modelo `transformers` completo listo para usar sin cargar LoRA aparte. El diseño experimental compara M1 (sólo datos generales) con M2 (datos generales más habla médica sintética), lo que permite aislar el efecto de añadir datos de dominio. No se indica uso de RLHF ni de DPO, ni innovaciones de decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de voz en turco (ASR) sobre clips de audio reales de habla general.
- Evaluación y comparación de modelos de ASR en turco, con métricas WER y CER por clip.
- Punto de partida para ajuste fino adicional en dominios concretos (médico, técnico, etc.).
- Compatible con el `pipeline` de `transformers` (`automatic-speech-recognition`) y con los procesadores estándar de Whisper.
- Uso offline para transcripción de grabaciones almacenadas.
- No se declaran capacidades de traducción, diarización, marcas de tiempo, identificación de hablante ni puntuación precisa; la model card indica que estas no se han evaluado.
- No se indica soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Transcripción offline de grabaciones en turco: pasar ficheros de audio por el pipeline con `language=tr` y `task=transcribe` para obtener texto; adecuado por su reducido WER (7,92 %) frente al modelo base.
- Evaluación comparativa de sistemas ASR en turco: usar M1 como referencia para medir mejoras de otros modelos sobre el benchmark público del proyecto (`turkmedstt/turkish-asr-benchmark`, 20 modelos y 1.060 clips).
- Análisis de errores en ASR: al disponer de CER y WER por clip, se pueden identificar patrones de fallo ligados a acentos, ruido o velocidad del habla.
- Generación asistida de subtítulos con revisión humana: el modelo transcribe de forma automática y un revisor corrige el texto final, aprovechando la licencia Apache 2.0.
- Ajuste fino posterior para dominios específicos: partir de estos pesos como línea base en lugar de `whisper-large-v3` cuando el objetivo es ASR en turco.
- Preparación de corpus de texto a partir de audio: conversión de archivos de voz a texto para búsqueda, análisis o alimentación de otros sistemas.
- Investigación en tecnología del habla para turco: reproducción de la ablación M0/M1/M2 con receta de datos documentada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 320 clips reales de habla turca no médica (promedio macro por clip):

| Modelo | WER | CER |
|---|---:|---:|
| M0 `openai/whisper-large-v3` | 0,1213 | 0,0546 |
| M1 `whisper-large-v3-turkish-general` | 0,0792 | 0,0226 |
| M2 genérico + médico | 0,0795 | 0,0228 |

El WER de M1 corresponde a un 7,92 % de errores de palabra y el CER a un 2,26 % de errores de carácter. Los valores no están verificados de forma independiente. La model card advierte de que estos resultados no garantizan el mismo rendimiento en cualquier entorno de grabación: el micrófono, el acento, la velocidad de habla y el ruido de fondo alteran la distribución y pueden modificar los números.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 3,1 GB (pesos en safetensors) y el modelo deriva de `large-v3`.
- GPU recomendadas: no especificadas por el autor. La model card recomienda GPU y señala que en CPU la inferencia es posible pero lenta por el tamaño del modelo.
- Cabe en GPU de consumo: no se indica; la model card sugiere usar `float16` en CUDA.
- Opciones de despliegue: `transformers` `pipeline` de `automatic-speech-recognition` (documentado). No se enumeran otros servidores (vLLM, llama.cpp, Ollama, TGI, faster-whisper) en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER (turco) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openai/whisper-large-v3` (M0) | no disponible en la informacion | ventana de audio de Whisper large-v3 | 0,1213 | Apache 2.0 | Hugging Face |
| `whisper-large-v3-turkish-general` (M1) | no disponible | ventana de audio de Whisper large-v3 | 0,0792 | Apache 2.0 | Hugging Face (original + espejo) |
| `whisper-large-v3-turkish-medical` (M2) | no disponible | ventana de audio de Whisper large-v3 | 0,0795 | Apache 2.0 (segun model card de la familia) | Hugging Face |

El autor referencia un benchmark más amplio de 20 modelos y 1.060 clips en `turkmedstt/turkish-asr-benchmark`; los resultados de esos otros modelos no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- No está diseñado para uso clínico ni para toma de decisiones automática.
- Acentos, ruido, solapamiento de voces y terminología fuera de dominio pueden degradar el rendimiento.
- No se han evaluado identificación de hablante, marcas de tiempo, diarización ni precisión de puntuación.
- WER y CER miden corrección lingüística, no veracidad factual ni clínica del texto.
- Parte de las fuentes de entrenamiento no se redistribuye en el repositorio.
- Los benchmarks proceden del propio autor y no están verificados de forma independiente.
- Es un espejo comunitario de `turkmedstt/whisper-large-v3-turkish-general`; los pesos no se han modificado y se añadieron solo notas de atribución y licencia.
- Licencia Apache 2.0: permite uso comercial, pero requiere conservar avisos de atribución y licencia.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/turkishai/whisper-large-v3-turkish-general
- Repositorio original: https://huggingface.co/turkmedstt/whisper-large-v3-turkish-general
- Revisión de referencia: https://huggingface.co/turkmedstt/whisper-large-v3-turkish-general/tree/ec03ccfcedc0cc1c553b47a607086f2bd7a386b2
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Variante médica (M2): https://huggingface.co/turkmedstt/whisper-large-v3-turkish-medical
- Benchmark turco: https://huggingface.co/datasets/turkmedstt/turkish-asr-benchmark
- Receta de datos: https://github.com/muhammedkumcu/turkmedstt/blob/main/docs/DATA_PIPELINE.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
