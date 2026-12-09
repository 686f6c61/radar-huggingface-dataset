# palli23/whisper-tiny-samromur-20h

## Resumen

whisper-tiny-samromur-20h es un ajuste fino del modelo Whisper Tiny de OpenAI (39 millones de parametros) especializado en reconocimiento automatico del habla (ASR) para islandes. Lo desarrolla Páll Rúnarsson en el laboratorio HUMI (Language and Voice Laboratory) de la Universidad de Reikiavik, y forma parte de un conjunto de checkpoints de escalado creados para el articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants", en revision para ICASSP 2027.

El modelo parte de los pesos originales de Whisper Tiny y se entrena sobre un subconjunto anidado de 20 horas del corpus Samrómur (Miljón/samromur-500h), un corpus de habla islandesa de dominio publico. El objetivo del trabajo es evaluar hasta que punto modelos ASR pequenos y especializados pueden competir con modelos multilingues mucho mayores en lenguas de bajos recursos como el islandes.

Es relevante para desarrolladores e investigadores que necesiten transcripcion de audio en islandes con requisitos de computo minimos: sus 37,7 millones de parametros y su tamano de repositorio de 0,3 GB permiten ejecutarlo en CPU o en GPUs de consumo muy modestas. La licencia CC BY-SA 4.0 permite uso comercial con atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny de OpenAI) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper: 30 s por segmento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | islandes (is) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Whisper Tiny, la variante mas pequena de la familia Whisper de OpenAI. Whisper emplea una arquitectura transformer encoder-decoder con atencion estandar, disenada para transcripcion y traduccion de voz, con entrada de audio en ventanas de 30 segundos y salida de tokens de texto. Whisper Tiny cuenta con 4 capas de encoder y 4 de decoder, con una dimension de modelo de 384.

El entrenamiento se realizo sobre un subconjunto anidado de 20 horas del corpus Samrómur (pool de escalado Miljón/samromur-500h). No se dispone de informacion detallada sobre hiperparametros, numero de pasos, composicion exacta del dataset ni sobre el uso de tecnicas de aumentacion de datos o regularizacion. La model card remite al articulo para la metodologia completa y los resultados de WER/CER, que no se incluyen en la informacion disponible.

## Capacidades

- Transcripcion de voz a texto en islandes, tarea principal del ajuste fino.
- Reconocimiento de habla sobre segmentos de audio de hasta 30 segundos (limite nativo de Whisper).
- Capacidad de transcripcion multilingue heredada de Whisper, aunque el ajuste fino esta orientado exclusivamente al islandes y el rendimiento en otros idiomas no esta documentado.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, ya que no es un modelo de lenguaje generativo de proposito general.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y entrevistas en islandes: el modelo convierte audio en texto con un coste computacional minimo, adecuado para procesar grabaciones por lotes en CPU o en una GPU de gama baja.
- Subtitulado automatico de contenido audiovisual islandes: puede generar subtitulos para videos, podcasts o material educativo, con la ventaja de su reducido tamano para despliegues en servidores modestos.
- Archivado y busqueda de material oral: transcripcion de archivos de audio historicos o institucionales en islandes para permitir busqueda por texto sobre el contenido hablado.
- Prototipado rapido de aplicaciones de voz en islandes: su tamano de 0,3 GB permite iterar y desplegar en entornos de desarrollo sin infraestructura especializada.
- Investigacion en ASR de bajos recursos: sirve como checkpoint de referencia en estudios de escalado de datos, comparando el efecto del tamano del corpus de entrenamiento en el rendimiento.
- Asistentes de voz embebidos o en el borde (edge): por su reduccion de parametros, puede integrarse en dispositivos con recursos limitados para comandos de voz en islandes.
- Evaluacion comparativa de modelos ASR: util como linea base pequena frente a modelos multilingues grandes en benchmarks de islandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de WER y CER se presentan en el articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants" (en revision para ICASSP 2027), pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp32 (37,7 millones de parametros); en fp16 aproximadamente 75 MB de pesos mas memoria de activaciones, en torno a 0,5 GB en total.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 ejecutarian el modelo con holgura. Tambien funciona en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2050 o incluso en Raspberry Pi para inferencia por lotes.
- Opciones de despliegue: transformers (biblioteca de Hugging Face), pipelines de ASR de Hugging Face, ONNX Runtime, CTranslate2 (faster-whisper) si se convierte el checkpoint, y servidores de inferencia compatibles con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-samromur-20h | 37,7 M | 30 s por segmento | islandes | CC BY-SA 4.0 | Hugging Face |
| Whisper Tiny (original) | 39 M | 30 s por segmento | multilingue (99 idiomas) | MIT | Hugging Face, OpenAI |
| Whisper Base | 74 M | 30 s por segmento | multilingue | MIT | Hugging Face, OpenAI |
| Wav2Vec2-base (islandes, si existe) | ~95 M | variable | islandes | variable | no disponible |

La comparativa con modelos especificos de islandes no esta disponible en la informacion proporcionada. Frente a Whisper Tiny original, este checkpoint sacrifica cobertura multilingue a cambio de una especializacion en islandes sobre 20 horas de datos; el rendimiento relativo no puede cuantificarse sin los resultados del articulo.

## Limitaciones y advertencias

- Entrenado sobre solo 20 horas de audio, un volumen reducido que probablemente limita la robustez ante acentos, ruido de fondo, solapamientos de habla y dominios no representados en Samrómur.
- El corpus Samrómur esta compuesto principalmente por lectura de textos, por lo que el modelo puede degradarse en habla espontanea, conversacional o con jerga.
- Sesgos demograficos y de dominio no documentados; la composicion del corpus condiciona el rendimiento por edad, sexo, region y calidad de grabacion.
- Riesgo de alucinacion en la transcripcion: como todos los modelos Whisper, puede generar texto no presente en el audio, especialmente en silencios, ruido o segmentos de baja calidad.
- Limitacion de contexto de audio a 30 segundos por segmento; audios mas largos requieren segmentacion previa.
- El ajuste fino esta orientado al islandes; el rendimiento en otros idiomas no esta documentado y probablemente sea inferior al del Whisper Tiny original.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion, pero obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No se han publicado resultados de benchmarks ni evaluaciones independientes en la informacion disponible; conviene validar el modelo en el dominio de destino antes de usarlo en produccion.
- Modelo en fase de investigacion (articulo en revision), sin garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/whisper-tiny-samromur-20h
- Whisper Tiny original (OpenAI): https://huggingface.co/openai/whisper-tiny
- Corpus Samrómur (Miljón/samromur-500h): https://huggingface.co/datasets/Miljón/samromur-500h
- Glóð (financiador): https://glod.ai
- Articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants" (ICASSP 2027, en revision): no disponible
