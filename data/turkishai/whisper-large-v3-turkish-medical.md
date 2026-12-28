# turkishai/whisper-large-v3-turkish-medical

## Resumen

Whisper Large V3 - Türkçe Tıbbi ASR (M2) es un ajuste fino del modelo openai/whisper-large-v3 orientado al reconocimiento automático de voz (ASR) en turco, con enfasis en terminologia clinica, farmacos y vocabulario de origen latino/griego. Lo publica el usuario turkishai como copia del trabajo original de TurkMedSTT (turkmedstt/whisper-large-v3-turkish-medical), manteniendo los pesos del modelo base ajustado.

Parte de la arquitectura Whisper Large V3 (encoder-decoder transformer) y se adapta mediante LoRA con modulos objetivo q_proj y v_proj (r=64, alpha=128, dropout 0.05, ratio de aprendizaje 1e-4, una epoca), fusionando despues los adaptadores en el modelo base para distribuir un checkpoint estandar de transformers listo para usar sin PEFT. El entrenamiento combina alrededor de 140 horas de voz en turco de proposito general (Common Voice, ISSAI y OpenSLR) con un conjunto medico sintetico generado por TTS del dataset turkmedstt/medv3-turkish-medical-asr.

Su relevancia actual: cubre un nicho poco servido, como es la dictacion clinica en turco, con resultados declarados de terminologia medica (recall 0,918 en voz real y 0,0055 WER sintetico in-domain), aunque no es un dispositivo medico ni debe usarse sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large V3) con LoRA fusionado |
| Parametros totales | no disponible (el autor aclara que el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper Large V3) |
| Tipos de cuantizacion | no disponible (pesos safetensors fp16) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Se trata de Whisper Large V3, un modelo encoder-decoder transformer de reconocimiento de voz de OpenAI, adaptado en turco mediante LoRA sobre los modulos de proyeccion de atencion (q_proj y v_proj) con rango 64, alpha 128, dropout 0.05 y ratio de aprendizaje 1e-4 durante una epoca. Tras el entrenamiento, los adaptadores se fusionan en el modelo base, de modo que el repositorio contiene un checkpoint completo de transformers mas los archivos del procesador, sin necesidad de cargar PEFT por separado.

Datos de entrenamiento: aproximadamente 140 horas de voz turca equilibrada procedente de Common Voice, ISSAI y OpenSLR para el dominio general, mas el dataset turkmedstt/medv3-turkish-medical-asr para el dominio medico, generado sinteticamente con TTS (sin datos de pacientes reales). La receta de preparacion de datos, licencias y reproduccion esta publicada en el repositorio GitHub del proyecto TurkMedSTT.

## Capacidades

- Transcripcion de voz a texto en turco con salida en texto plano.
- Reconocimiento reforzado de terminologia clinica, farmacos y terminos medicos de origen latin/griego (recall de terminos medicos de 0,918 en voz real y 1,0 en sintetico in-domain).
- LoRA ya fusionado: carga directa con transformers sin cargar adaptadores.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No dispone de un modo de razonamiento ni de capacidades de vision, audio generativo o traduccion mas alla del ASR en turco.
- No soporta tool calling ni agentes multietapa; es un modelo puro de transcripcion.

## Casos de uso

- Dictado clinico en turco: transcribir notas de consulta donde el medico dicta terminos como ultrasonografi o tomografi; el modelo esta optimizado para conservar estos terminos compuestos en la salida, reduciendo errores en informes.
- Documentacion ambulatoria asistida: usar el modelo como capa previa a un sistema de historia clinica, transcribiendo dictados antes de una revision humana obligatoria.
- Investigacion en ASR medico turco: servir de linea base reproducible para comparar tecnicas de adaptacion de codigo en un idioma y dominio concreto.
- Sistemas de barrido de farmacos: detectar con mayor acierto nombres de farmacos en conversaciones, para experimentos de farmacovigilancia o extraccion automatica de informacion.
- Evaluacion de reconocimiento de terminologia especializada: medir el rendimiento en terminologia medica usando el split de validacion del dataset asociado, tal como recomienda la model card.
- Transcripcion en entornos asistenciales con ruido moderado: util para borradores iniciales que luego se editan, siempre con supervision humana.
- Prototipado de asistentes de voz en sanidad: integrar via transformers para sistemas de demostracion que transcriben y alimentan un LLM posterior para busqueda clinica.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Evaluacion | Metrica | Valor |
|---|---|---|
| General Turkish real-speech evaluation | WER | 0,0795 |
| General Turkish real-speech evaluation | CER | 0,0228 |
| Synthetic medical evaluation (medv3 validation, 332 clips) | WER | 0,0055 |
| Synthetic medical evaluation (medv3 validation, 332 clips) | CER | 0,0008 |
| Synthetic medical evaluation (medv3 validation, 332 clips) | Recall de terminos medicos | 1,0 |
| Real-voice medical evaluation (best-performing speaker) | WER | 0,0588 |
| Real-voice medical evaluation (best-performing speaker) | CER | 0,0103 |
| Real-voice medical evaluation (best-performing speaker) | Recall de terminos medicos | 0,918 |

Nota: los resultados sinteticos in-domain son el techo esperable y no equivalen a la voz real; la evaluacion en voz real corresponde al hablante con mejor comportamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 3,1 GB en safetensors, en linea con un checkpoint Whisper Large V3 en precision 16 (con cuantizacion en GGUF o CTranslate2 bajaria el consumo, aunque el autor no la documenta).
- GPU recomendadas: A100/H100 para produccion; L4/L40S para inferencia de coste medio; RTX 4090/3090 como alternativas de investigacion.
- Cabe en GPU consumer: previsiblemente si en GPUs con 16-24 GB en fp16, aunque el autor no ofrece mediciones.
- Despliegue: compatible con transformers, incluido el endpoint de Hugging Face; tambien puede servir con vLLM, TGI o llama.cpp si se convierte a los formatos soportados (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| whisper-large-v3-turkish-medical (este) | no verificado | no disponible | WER turco general 0,0795; WER medico voz real 0,0588 | Apache 2.0 |
| openai/whisper-large-v3 (base) | ~1550 M (dato general, no verificado aqui) | no disponible | no disponible en la informacion | Apache 2.0 |
| turkmedstt/whisper-large-v3-turkish-medical (original) | igual que este (mismos pesos) | no disponible | resultados equivalentes declarados | Apache 2.0 |
| whisper-large-v3-turbo | no disponible | no disponible | no disponible | MIT |

## Limitaciones y advertencias

- No es un dispositivo medico ni debe usarse para decisiones clinicas.
- Las transcripciones no deben incorporarse a historiales clinicos ni flujos asistenciales sin revision humana.
- El conjunto de entrenamiento medico es sintetico (TTS), sin datos reales de pacientes; los resultados in-domain son un techo optimista.
- El modelo puede degradar con acentos, ruido de fondo, solapamiento de habla o pronunciacion ambigua.
- Riesgo de alucinacion tipico de Whisper en segmentos silenciosos o de baja calidad; requiere filtros y verificacion posterior.
- Modelo mono-idioma (turco); no cubre otros idiomas ni tareas de razonamiento generico.
- Es una copia de un trabajo de terceros: la model card pide citar el estudio original, no esta copia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/whisper-large-v3-turkish-medical
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio original: https://huggingface.co/turkmedstt/whisper-large-v3-turkish-medical
- Dataset de entrenamiento: https://huggingface.co/datasets/turkmedstt/medv3-turkish-medical-asr
- Receta de datos (GitHub): https://github.com/muhammedkumcu/turkmedstt/blob/main/docs/DATA_P
- Tarjeta de experimento y blog Turkish AI: https://turkishai-blog.static.hf.space/kartlar/whisper-large-v3-turkish-medical.html
- Blog sobre datos de voz turcos: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Catalogo de modelos del proyecto: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
