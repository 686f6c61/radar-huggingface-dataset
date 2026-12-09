# palli23/whisper-tiny-samromur-500h

## Resumen

whisper-tiny-samromur-500h es un ajuste fino (fine-tuning) del modelo Whisper-Tiny de OpenAI (39 millones de parametros) sobre un subconjunto anidado de 500 horas del corpus islandes Samrómur. Lo desarrolla Páll Rúnarsson en el HUMI Laboratory (Language and Voice Laboratory) de la Universidad de Reikiavik, y forma parte del conjunto de checkpoints de escalado del articulo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic", en revision para ICASSP 2027.

El modelo aborda un problema concreto: el reconocimiento automatico del habla (ASR) para islandes, un idioma de bajos recursos donde los modelos multilingues gigantes no siempre justifican su coste. La hipotesis del trabajo es que un modelo pequeno especializado y entrenado con suficientes datos de un solo idioma puede competir con alternativas multilingues mucho mayores.

Se trata de un checkpoint de investigacion con un proposito acotado: servir de punto de comparacion en un estudio de escalado de datos. No es un modelo de proposito general ni dispone de documentacion de uso en produccion. El repositorio ocupa 0,3 GB y acumula 35 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandes (is) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper-Tiny: un transformer encoder-decoder con 39 millones de parametros, disenado originalmente por OpenAI para transcripcion de audio multilingue. El modelo parte de los pesos preentrenados de Whisper-Tiny y se ajusta de forma supervisada sobre pares audio-transcripcion en islandes.

El entrenamiento utiliza un subconjunto anidado de 500 horas del pool de escalado principal Miljón/samromur-500h. El termino "nested subset" indica que las 500 horas forman parte de una jerarquia de tamanos de datos crecientes, lo que permite al estudio medir el efecto del volumen de datos sobre el WER y el CER. No se detalla en la model card la composicion exacta del dataset, el numero de pasos de entrenamiento, la tasa de aprendizaje ni si se aplicaron tecnicas de aumento de datos o regularizacion. Tampoco se menciona el uso de RLHF ni de DPO, algo por otra parte poco habitual en tareas de ASR.

## Capacidades

- Transcripcion de voz a texto en islandes.
- Reconocimiento de habla sobre audio de dominio general, condicionado al corpus Samrómur (lectura de textos en estudio).
- Salida de transcripcion en texto plano con puntuacion segun el formato de Whisper.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo de razonamiento, vision ni audio generativo.
- Capacidad multilingue limitada al islandes; el ajuste fino sobreescribe el comportamiento multilingue original de Whisper-Tiny.

## Casos de uso

- Transcripcion de corpus orales islandeses: el modelo puede procesar grabaciones de habla leida y generar transcripciones alineadas con el formato Samrómur, util para ampliar o anotar archivos linguisticos.
- Investigacion en ASR de bajos recursos: sirve como linea base reproducible en experimentos de escalado de datos, ya que representa el punto de 500 horas dentro de una curva de checkpoints.
- Evaluacion comparativa de modelos pequenos frente a multilingues: permite medir si un modelo de 39M especializado supera en WER a modelos multilingues de mayor tamano en islandes.
- Prototipado de subtitulado para contenido islandes: con un modelo de 0,3 GB se puede desplegar en entornos con recursos limitados para generar subtitulos preliminares que luego se revisan manualmente.
- Preservacion linguistica: util para digitalizar entrevistas, material educativo o archivos de historia oral en islandes.
- Docencia y experimentacion: por su tamano reducido se puede entrenar y evaluar en una sola GPU de consumo, lo que lo hace adecuado para cursos y practicas de ajuste fino de ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo en revision para ICASSP 2027 para consultar los valores de WER y CER.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en precision completa (fp32), en torno a 0,5 GB en fp16. Cabe en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es mas que suficiente. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, incluidas las integradas.
- Opciones de despliegue: transformers (pipeline de automatic-speech-recognition), faster-whisper, whisper.cpp, vLLM con soporte de audio si esta disponible en la version usada.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un modelo de 39M se espera un throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-samromur-500h | 37,8M | no disponible | islandes | cc-by-sa-4.0 | Hugging Face |
| Whisper-Tiny (OpenAI) | 39M | 30 s de audio | multilingue (99 idiomas) | MIT | Hugging Face, OpenAI |
| Whisper-Small (OpenAI) | 244M | 30 s de audio | multilingue (99 idiomas) | MIT | Hugging Face, OpenAI |

La comparacion con Whisper-Tiny es la mas directa: mismo tamano, pero el modelo de palli23 esta especializado en islandes y su licencia cc-by-sa-4.0 impone condiciones de comparticion. Frente a Whisper-Small, el modelo especializado ofrece un coste computacional mucho menor a cambio de cubrir un unico idioma. No hay datos publicados de WER que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente con habla leida del corpus Samrómur; el rendimiento puede degradarse con habla espontanea, acentos no representados, ruido de fondo o audio telefonico.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible que no corresponde al audio, especialmente en silencios o segmentos ininteligibles.
- Sesgos derivados del corpus: la demografia de los hablantes de Samrómur (probablemente sesgada hacia ciertas edades y regiones) condiciona el rendimiento por subgrupo.
- Limitacion de idioma: no es util para otros idiomas aunque herede la arquitectura multilingue de Whisper-Tiny.
- Licencia cc-by-sa-4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir. Conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Modelo de investigacion sin garantias de mantenimiento ni soporte; no se documentan umbrales de calidad para produccion.
- Sin datos publicados de evaluacion: no se puede verificar su calidad sin ejecutar pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/palli23/whisper-tiny-samromur-500h
- Glóð (financiador): https://glod.ai
- Whisper-Tiny de OpenAI (modelo base): https://huggingface.co/openai/whisper-tiny
- Articulo asociado: "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic", en revision para ICASSP 2027 (sin enlace disponible).
