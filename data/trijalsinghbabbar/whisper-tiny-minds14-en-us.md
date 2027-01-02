# trijalsinghbabbar/whisper-tiny-minds14-en-US

## Resumen

`whisper-tiny-minds14-en-US` es un ajuste fino del modelo de reconocimiento automático del habla `openai/whisper-tiny`, publicado por el usuario de Hugging Face trijalsinghbabbar. El modelo se ha entrenado sobre el conjunto de datos PolyAI/minds14, orientado a transcripción de grabaciones de atención al cliente bancaria, y está especializado en la variante en inglés de Estados Unidos (en-US) de dicho corpus. Su propósito es mejorar el rendimiento del Whisper tiny original en un dominio concreto y de vocabulario restringido, a costa de un tamaño mínimo (37,7 millones de parámetros) que permite ejecutarlo en hardware muy modesto.

La relevancia de este modelo es práctica: demuestra el flujo completo de ajuste fino de un modelo ASR pequeño con `Trainer` de Transformers, y ofrece un punto de partida ligero para tareas de transcripción en dominios acotados. No obstante, la model card está prácticamente sin completar (secciones de descripción, usos previstos y limitaciones marcadas como "More information needed"), el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el resultado declarado de WER (0,2957) no está verificado por el Hub.

Se trata, por tanto, de un modelo experimental de bajo perfil, adecuado para pruebas de concepto y validación de pipelines de ASR, pero no para producción sin una evaluación adicional sobre datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) de la familia tiny de OpenAI |
| Parametros totales | 37.760.640 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; hereda la ventana de 30 segundos de audio de Whisper |
| Tipos de cuantizacion | No disponible en el repo (pesos en safetensors en precisión de entrenamiento); compatible con cuantización propia de llama.cpp/whisper.cpp si se convierte |
| Idiomas soportados | No disponible (el ajuste se ha hecho sobre la variante en-US de minds14) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB, incluye checkpoints de entrenamiento) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-tiny`, un transformer encoder-decoder diseñado para reconocimiento de voz, con 37,7 millones de parámetros en total. No se ha modificado la arquitectura: el ajuste es puramente de pesos sobre la tarea de transcripción. Whisper procesa audio en tramos de 30 segundos con una representación log-Mel de 80 canales, y predice tokens de texto (incluidos tokens especiales de idioma y de control de tarea).

El entrenamiento se realizó con el `Trainer` de Transformers (versión 4.51.3) sobre el dataset PolyAI/minds14, con los siguientes hiperparámetros declarados: tasa de aprendizaje 1e-05, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler `constant_with_warmup` con 50 pasos de calentamiento, `train_batch_size` y `eval_batch_size` de 16, semilla 42, precisión mixta nativa (Native AMP) y 500 pasos de entrenamiento en total. La evolución registrada muestra sobreajuste claro: la pérdida de entrenamiento cae de 0,2753 (paso 100) a 0,0006 (paso 500), mientras que la pérdida de validación sube de 0,5053 a 0,6797 en el mismo tramo. El mejor WER se alcanza en los últimos pasos (0,2957 en los pasos 400 y 500, con un `wer_ortho` de 0,2893 en el paso 500), lo que sugiere que el checkpoint final es el reportado como evaluación. No consta uso de RLHF ni DPO, ni decodificación especulativa u otras innovaciones técnicas.

## Capacidades

- Transcripción de voz a texto (ASR) en dominio bancario/atención al cliente, especializado en inglés de Estados Unidos.
- Salida de texto con puntuación y mayúsculas según el formato estándar de Whisper.
- Hereda las capacidades base de Whisper, como marcas de tiempo y detección de idioma, aunque no se documentan en la model card.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad de razonamiento multi-paso ni modo de pensamiento (thinking mode).
- No se documentan capacidades multimodales adicionales (audio es la única entrada; salida de texto).
- Capacidad multilingüe: no disponible; el ajuste se ha realizado sobre la variante en-US.

## Casos de uso

- Transcripción de llamadas de atención al cliente bancaria en inglés de Estados Unidos: el modelo se ha ajustado específicamente sobre minds14, un corpus de intents bancarios del Reino Unido y Estados Unidos, por lo que resulta directamente aplicable a la transcripción de consultas de clientes sobre saldos, tarjetas o transferencias en un contexto de bajo coste computacional.
- Prototipado rápido de pipelines de ASR: con solo 37,7 millones de parámetros, permite iterar sobre la integración de Transformers (pipeline `automatic-speech-recognition`) en minutos y sin GPU dedicada.
- Clasificación de intenciones downstream: las transcripciones generadas pueden alimentar un clasificador de intents o un sistema de enrutamiento de tickets, aprovechando el dominio de minds14.
- Evaluación comparativa de fine-tuning de ASR: sirve como referencia para medir el impacto de ajustar Whisper tiny frente al modelo base en un corpus concreto, con métricas de WER documentadas por pasos.
- Transcripción offline en dispositivos con recursos limitados: su tamaño reducido permite ejecutarlo en CPU o en GPUs integradas, útil en escenarios de borde (edge) donde no hay conectividad ni capacidad de cómputo alto.
- Demo educativa de fine-tuning con Transformers: la model card contiene los hiperparámetros y la curva de entrenamiento completos, lo que lo convierte en un ejemplo reproducible para formación o documentación técnica.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index del Hub (no verificados):

| Metrica | Valor | Dataset | Verificado |
|---|---|---|---|
| WER (ordenado/normalizado) | 0,2957 | PolyAI/minds14 | No |

Resultados adicionales en el conjunto de evaluación declarados en la model card:

| Metrica | Valor |
|---|---|
| Loss | 0,6605 |
| WER Ortho | 0,2899 |
| WER | 0,2957 |

Evolución durante el entrenamiento reportada por el autor:

| Training loss | Epoch | Step | Validation loss | WER Ortho | WER |
|---|---|---|---|---|---|
| 0,2753 | 3,5714 | 100 | 0,5053 | 0,2949 | 0,2999 |
| 0,0296 | 7,1429 | 200 | 0,5923 | 0,3122 | 0,3146 |
| 0,0024 | 10,7143 | 300 | 0,6367 | 0,3072 | 0,3129 |
| 0,001 | 14,2857 | 400 | 0,6605 | 0,2899 | 0,2957 |
| 0,0006 | 17,8571 | 500 | 0,6797 | 0,2893 | 0,2957 |

No hay resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; son tareas que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo completo (37,7 M de parámetros) ocupa aproximadamente 150 MB en fp32 y menos de 100 MB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; en práctica funciona en RTX 3050, GTX 1650, T4, L4 o incluso GPU integradas.
- Cabe en GPU de consumo: sí, en cualquier modelo consumer reciente y en la mayoría de portátiles con GPU discreta; también cabe en CPU con holgura.
- Opciones de despliegue: pipeline de `transformers`, `torchaudio`, `whisper.cpp` (prevía conversión), contenedores de inferencia estándar (TGI no está soportado de forma nativa para Whisper; habría que usar el servidor de inferencia de Transformers o FastAPI propio).
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo tiny, la latencia de decodificación es de milisegundos por tramo de 30 segundos en GPU, pero no hay mediciones oficiales del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Rendimiento en minds14 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-minds14-en-US | 37,7 M | 30 s por tramo | WER 0,2957 (declarado, no verificado) | Apache 2.0 | Hub, 0 descargas |
| openai/whisper-tiny | 39 M | 30 s por tramo | No disponible en esta ficha | Apache 2.0 | Hub oficial |
| openai/whisper-base | 74 M | 30 s por tramo | No disponible en esta ficha | Apache 2.0 | Hub oficial |
| wav2vec2-base-960h | 95 M | No aplica (encoder) | No disponible en esta ficha | Apache 2.0 | Hub oficial |

La comparación directa con el modelo base `openai/whisper-tiny` no es posible en términos de WER porque no consta el valor de referencia sobre minds14 en la información disponible. El ajuste fine-tune añade especialización de dominio, con el riesgo ya señalado de sobreajuste.

## Limitaciones y advertencias

- Model card incompleta: las secciones de descripción, usos previstos y limitaciones están marcadas como "More information needed", por lo que no hay documentación de riesgos.
- Sobreajuste aparente: la loss de entrenamiento cae a 0,0006 mientras la de validación sube a 0,6797; el modelo puede generalizar mal fuera de la distribución de minds14.
- Riesgo de alucinación: los modelos de la familia Whisper pueden generar texto plausible cuando el audio es ruidoso o no contiene habla; no se documenta mitigación.
- Rendimiento limitado por tamaño: el backbone tiny de Whisper tiene errores notables en audio con ruido, acento marcado o vocabulario especializado; un WER cercano al 30 % en dominio es alto.
- Alcance lingüístico restringido: el ajuste es sobre la variante en-US de minds14; no se garantiza buen comportamiento en otros idiomas o acentos.
- Licencia Apache 2.0 permisiva para uso comercial, pero el usuario debe verificar la licencia del dataset minds14 y las condiciones de los datos propios empleados en producción.
- El modelo no está verificado en el Hub (0 descargas, 0 likes) y el resultado de WER no está verificado por la plataforma; conviene revalidarlo en datos propios antes de cualquier uso real.
- Compatibilidad de versiones: se entrenó con Transformers 4.51.3 y PyTorch 2.14.1+cu130; podría requerir ajustes en entornos con versiones muy distintas.

## Enlaces

- Hugging Face: https://huggingface.co/trijalsinghbabbar/whisper-tiny-minds14-en-US
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset: https://huggingface.co/datasets/PolyAI/minds14
- No se han encontrado paper, blog, demo ni repositorio adicionales en la información proporcionada.
