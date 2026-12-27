# rvaswani/whisper-tiny-minds14

## Resumen

`whisper-tiny-minds14` es un ajuste fino (fine-tuning) de `openai/whisper-tiny`, el modelo de reconocimiento automatico del habla (ASR) de codigo abierto de OpenAI, publicado por el usuario `rvaswani` en Hugging Face. El ajuste se ha realizado sobre el dataset `PolyAI/minds14`, un corpus de grabaciones de dominio especifico orientado a intenciones en llamadas de atencion al cliente y servicios financieros.

El modelo conserva la arquitectura original de Whisper Tiny (encoder-decoder transformer con 37,76 millones de parametros) y la licencia Apache 2.0, por lo que es reutilizable en productos comerciales. Su relevancia practica reside en que ejemplifica el flujo tipico de especializacion de un ASR generico a un dominio concreto con un coste de entrenamiento muy bajo (500 pasos, batch 32, LR 1e-5), lo que permite obtener un modelo ligero de menos de 0,2 GB de pesos para despliegues en CPU o GPUs de gama baja.

Los resultados publicados por el autor en el conjunto de evaluacion son un WER de 0,3341 y una perdida de validacion de 0,6506. No obstante, se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin model card completada mas alla del bloque autogenerado por el Trainer, por lo que debe considerarse un experimento reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper estandar; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion dinamica via transformers, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-tiny`: un transformer encoder-decoder con espectrogramas log-Mel como entrada y decodificacion autorregresiva de tokens de texto. El ajuste fino se realizo con la libreria `transformers` (version 5.25.0), PyTorch 2.15.0+cu132, Datasets 5.2.0 y Tokenizers 0.23.3, y el modelo se genero con el flujo `generated_from_trainer`.

Los hiperparametros declarados son: learning rate de 1e-05, batch de entrenamiento y evaluacion de 32, semilla 42, optimizador AdamW con `fused` y betas (0.9, 0.999), epsilon 1e-08, scheduler `constant_with_warmup` con 50 pasos de calentamiento, 500 pasos totales de entrenamiento (equivalente a 35,7143 epocas segun la tabla del Trainer) y precision mixta con AMP nativo. No se documenta el numero de tokens de audio procesados, la composicion exacta del subset de `PolyAI/minds14` utilizado, ni si hubo etapas de RLHF o DPO (en un modelo ASR no es lo habitual).

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre grabaciones de audio en el dominio del dataset `PolyAI/minds14`.
- Transcripcion de audio en formato compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- Salida de texto con metrica WER evaluada sobre el conjunto de evaluacion del dataset.
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles (ASR puro).
- Vision, audio multimodal generativo o modo de pensamiento: no disponibles.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente: el modelo esta ajustado sobre `PolyAI/minds14`, un corpus precisamente orientado a intenciones expresadas por usuarios en llamadas telefonicas; permite transcribir dichas llamadas y alimentar analitica de intenciones o evaluacion de calidad.
- Prototipado rapido de ASR de dominio especifico: con 37,76 M de parametros y pesos de 0,2 GB, sirve como base para experimentos de fine-tuning en conjuntos de audio propios sin necesidad de GPU de gama alta.
- Despliegue en entornos con recursos limitados: al tratarse de Whisper Tiny, es viable ejecutar la transcripcion en CPU o en GPUs de consumo (por ejemplo, RTX 3060 o superiores) para tareas batch de bajo volumen.
- Enrutamiento de tickets por intencion: transcribir audio de reclamaciones o consultas y aplicar un clasificador posterior sobre la transcripcion para asignar el ticket al departamento correspondiente.
- Benchmark interno de referencia: util como linea base de WER para comparar futuros ajustes del mismo dominio o modelos ASR mas grandes sobre el mismo dataset.
- Generacion de subtitulos en prototipos de aplicaciones web: integrar el pipeline `automatic-speech-recognition` de `transformers` para subtitular grabaciones cortas en una demo o MVP, aceptando la tasa de error declarada (~33 % WER en el conjunto evaluado).
- Investigacion academica y aprendizaje de pipelines de fine-tuning: al incluirse la metodologia completa en la model card (hiperparametros, framework y tabla de resultados), es un recurso didactico para reproducir el ajuste.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la tabla del Trainer (no verificados):

| Metrica | Valor | Dataset | Verificado |
|---|---|---|---|
| WER | 0,3341 (33,41 %) | PolyAI/minds14 | No |
| WER ortho | 0,3331 (33,31 %) | PolyAI/minds14 | No |
| Loss de evaluacion | 0,6506 | PolyAI/minds14 | No |
| Loss de entrenamiento (paso 500) | 0,0005 | — | No |

No se han publicado comparativas adicionales con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con pesos de 37,76 M de parametros en FP32 el modelo ocupa aproximadamente 150 MB, y en FP16 en torno a 75 MB. El repo completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; GPUs de consumo como RTX 3050, RTX 3060 o superiores son mas que suficientes. Tambien cabe en A100 y H100 sin aprovecharlos.
- Cabe en consumer GPU: si, practicamente en cualquier GPU comercial de la ultima decada, e incluso se puede ejecutar en CPU.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`, servidor TGI (aunque el modelo es muy pequeno para sacar partido de TGI), endpoints de Hugging Face; las etiquetas no declaran soporte GGUF ni conversion a llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `whisper-tiny-minds14` | 37,76 M | no disponible | 0,3341 en minds14 | Apache 2.0 | Hugging Face (0 descargas) |
| `openai/whisper-tiny` | ~39 M (arquitectura de referencia) | 30 s de audio en Whisper estandar | no disponible en la informacion | Apache 2.0 | Hugging Face / OpenAI |
| Whisper small / medium (variantes) | 244 M / 769 M aprox. | 30 s de audio en Whisper estandar | no disponible en la informacion | Apache 2.0 | Hugging Face / OpenAI |

Comparativa: el modelo mantiene el tamano de Whisper Tiny pero se especializa en `PolyAI/minds14`. No se dispone de resultados de benchmark de los modelos alternativos en la informacion proporcionada, por lo que no se puede afirmar que este ajuste mejore a `openai/whisper-tiny` sobre el mismo conjunto evaluado.

## Limitaciones y advertencias

- La model card no ha sido revisada manualmente; los campos "Model description", "Intended uses & limitations" y "Training and evaluation data" indican "More information needed".
- El WER declarado (33,41 %) es alto para un modelo ASR en produccion, y la metrica figura como no verificada en el `model-index`.
- No se documentan sesgos conocidos, pero al estar ajustado sobre `PolyAI/minds14`, el dominio y los acentos del dataset podrian condicionar su comportamiento fuera de ese tipo de grabaciones.
- Riesgo de alucinacion propio de los modelos ASR (repetitions, saltos de frases, texto inventado en audio ruidoso), no cuantificado en la informacion disponible.
- No se especifican idiomas soportados; Whisper Tiny es multilingue de origen, pero la model card no confirma el conjunto de idiomas en los que este ajuste funciona correctamente.
- No hay evidencia de validacion exhaustiva mas alla de un unico punto de evaluacion (paso 500), lo que limita la confianza en su generalizacion.
- Con cero descargas y cero likes, no hay retroalimentacion de la comunidad sobre su calidad en uso real.
- Licencia Apache 2.0: uso comercial permitido con atribucion; no hay restricciones adicionales documentadas.
- Para produccion, se recomienda reentrenar o al menos revisar el dataset de evaluacion y auditar la salida del modelo frente a grabaciones reales del dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/rvaswani/whisper-tiny-minds14
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset: https://huggingface.co/datasets/PolyAI/minds14
