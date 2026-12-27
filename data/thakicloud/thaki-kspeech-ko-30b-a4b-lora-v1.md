# ThakiCloud/Thaki-KSpeech-KO-30B-A4B-LoRA-v1

## Resumen

Thaki-KSpeech-KO-30B-A4B-LoRA-v1 es un adaptador LoRA para transcripcion automatica del habla (ASR) en coreano, desarrollado por ThakiCloud sobre el modelo base NVIDIA Nemotron 3.5 Transcribe 30B-A4B. El adaptador especializa el modelo base en transcripcion de reuniones y habla espontanea en coreano, tareas donde el modelo original presenta tasas de error elevadas. Se distribuye como adaptador PEFT (r=32 mas el `multi_modal_projector`, 36,9 M de parametros entrenables) sin fusionar con el modelo base.

El modelo relevante ahora porque combina un modelo base grande con arquitectura Mixture-of-Experts y un adaptador de bajo coste que reduce el WER entre 2,3 y 3,5 puntos porcentuales en coreano frente al mismo modelo base evaluado con el mismo pipeline. La pieza critica es que el adaptador se publica junto a una guarda de decodificacion (`guarded-dg-v1`, archivo `infer_guarded.py`) obligatoria: sin ella, el checkpoint cae en bucles de repeticion y fue rechazado en la evaluacion del autor. El contexto de uso esta acotado a locuciones individuales de hasta 45 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base NVIDIA Nemotron 3.5 Transcribe 30B-A4B) |
| Parametros totales | No disponible para el adaptador aislado; el repo pesa 0,1 GB (solo pesos del adaptador). El modelo base es de 30B |
| Parametros activos | 4B en el modelo base (denominacion A4B) |
| Longitud de contexto | No disponible. Maximo de generacion: `min(8192, ceil(2.0 × (16 + 7.58 × segundos)))` tokens |
| Tipos de cuantizacion | No disponible (entrenado y evaluado en bf16) |
| Idiomas soportados | Coreano (ko) y ingles (en) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`), igual que el modelo base |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo NVIDIA Nemotron 3.5 Transcribe 30B-A4B, un transformer con arquitectura Mixture-of-Experts de 30B parametros totales y 4B activos, disenado para transcripcion automatica del habla. El adaptador LoRA tiene rango 32 y entrena conjuntamente el `multi_modal_projector`, con 36,9 M de parametros entrenables. Se carga con `PeftModel` y no se fusiona con los pesos base. El pipeline de inferencia queda fijado en `pipeline.json`: modelo base en revision `c17667641642c4265ff2b7037dd101b7d4567634` en bf16, decodificacion voraz (`do_sample=False`) y un prompt fijo que instruye transcripcion literal con puntuacion y mayusculas.

El entrenamiento uso el dataset AI Hub «회의 음성» (Meeting Speech, #132) y «한국어 음성» (Korean Speech, #123); los datos no se incluyen en el repositorio. No se dispone de informacion sobre numero total de tokens de entrenamiento, composicion detallada del dataset ni sobre si hubo RLHF o DPO. La innovacion tecnica principal no es el adaptador en si, sino la guarda de decodificacion `guarded-dg-v1`: detecta bucles de repeticion cuando los ultimos 40 o mas tokens son una unidad de 1 a 64 tokens repetida 4 veces o mas y detiene la generacion, marcando la salida como `unverified` y devolviendo texto vacio. Solo las salidas `ok` pasan por post-procesado (`cleanup_generation_loops` de NVIDIA y eliminacion de tokens especiales y etiquetas de hablante).

## Capacidades

- Transcripcion automatica del habla en coreano y en ingles, nivel de locucion individual.
- Prompt de transcripcion literal: incluye muletillas y repeticiones, con puntuacion y capitalizacion.
- Deteccion y corte de bucles de repeticion mediante la guarda `guarded-dg-v1`.
- Clasificacion de la salida en estados `ok`, `empty` o `unverified`, apta para enrutar a revision humana.
- Procesamiento de segmentos de audio de hasta 45 segundos; los audios largos deben trocearse antes de llamar a `transcribe`.
- Evaluacion en habla de reuniones y habla espontanea coreana, ademas de comprobacion de regresion en ingles (FLEURS).
- No incluye diarizacion de hablantes, marcas temporales a nivel de palabra ni transcripcion en streaming.

## Casos de uso

- Transcripcion de reuniones coreanas: con segmentos de audio de hasta 45 segundos, el adaptador reduce el WER al 25,78% en el conjunto `dev_132` (AI Hub #132) frente al 28,08% del base, por lo que es adecuado para generar actas a partir de grabaciones ya segmentadas.
- Habla espontanea y conversacional: en `test_gen` (AI Hub #123) el WER baja al 21,29% frente al 25,63% del base, escenario tipico de llamadas, entrevistas y podcasts informales.
- Pipelines con revision humana automatizada: la salida `unverified` permite separar segmentos problematicos y enviarlos a revision manual sin rehacer todo el lote.
- Subtitulado y archivado de contenido audiovisual en coreano: con transcripcion literal y post-procesado de puntuacion, sirve de base para subtitulos que luego se segmentarian manualmente, dado que no hay marcas temporales por palabra.
- Evaluacion comparativa de ASR en produccion: el pipeline reproducible con hash de guarda y `pipeline.json` permite comparar versiones o modelos base bajo las mismas condiciones.
- Uso con audio en ingles: el adaptador mantiene las prestaciones en ingles dentro de limites pre-registrados (FLEURS), por lo que puede integrarse en sistemas bilingues coreano-ingles.
- Investigacion sobre LoRA en modelos ASR MoE: el checkpoint sirve como referencia de especializacion de bajo rango (36,9 M parametros entrenables) sobre un modelo de 30B A4B.

## Benchmarks y rendimiento

| Conjunto (locuciones) | Rol | Base WER | Adaptador WER | Base CER | Adaptador CER | Sin verificar (base → adaptador) |
|---|---|---|---|---|---|---|
| dev_132: AI Hub #132 (798) | seleccion de checkpoint | 28,08% | 25,78% | 11,14% | 9,59% | 0 → 2 (base: 3 vacios) |
| dev_gen: AI Hub #123 eval_clean (800) | seleccion de checkpoint | 24,47% | 20,95% | 10,32% | 7,24% | 0 → 0 |
| test_gen: AI Hub #123 eval_clean, disjunto (800) | solo informe | 25,63% | 21,29% | 9,99% | 6,78% | 0 → 0 |

Ambas columnas se midieron con la misma guarda `guarded-dg-v1`, el mismo prompt y el mismo pre-procesado; una locucion `unverified` se puntua como hipotesis vacia. En la model card aparece ademas una tabla de puertas de regresion donde las cifras del base se sellaron sin la guarda (no son comparables bajo las mismas condiciones) y que se corta en los datos proporcionados (Zeroth-Korean test, CER base 2,91%); el resto de filas y el resultado de esas puertas no estan disponibles en la informacion recibida.

## Requisitos de hardware

- VRAM estimada: al menos 80 GB para inferencia (base en bf16 mas adaptador), segun indica el autor.
- GPU recomendadas: NVIDIA H200 NVL verificada (reproduccion exacta de resultados); B200 no verificada; A100 80 GB y H100 80 GB son compatibles en memoria por los 80 GB requeridos, aunque no constan como verificadas en la informacion disponible.
- Cabe en GPU de consumo? No en una sola GPU consumer: el requisito de 80 GB supera los 24 GB de una RTX 4090. No se proporciona ruta de cuantizacion.
- Opciones de despliegue: `transformers` en un commit concreto (`66f51e76efd8542232b8bdd40ade7d1edbaac46f`), `peft>=0.17`, `soundfile`, `librosa` y `accelerate`, usando `infer_guarded.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER coreano (test_gen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-KSpeech-KO-30B-A4B-LoRA-v1 | Adaptador 36,9 M sobre base 30B/4B activos | Segmentos de hasta 45 s | 21,29% | OpenMDW 1.1 | Hugging Face (24 descargas) |
| NVIDIA Nemotron 3.5 Transcribe 30B-A4B (base, con guarda) | 30B totales / 4B activos | Segmentos de hasta 45 s | 25,63% | OpenMDW 1.1 | Hugging Face |
| Otros modelos ASR coreano (Zeroth-Korean, etc.) | No disponible | No disponible | No disponible (solo se cita el conjunto en la tabla de regresion) | No disponible | No disponible |

La unica comparativa directa con datos es contra el propio modelo base bajo la misma guarda y mismo pipeline. No se dispone de datos de benchmarks de modelos competidores en la informacion proporcionada.

## Limitaciones y advertencias

- La guarda `guarded-dg-v1` es obligatoria: sin ella el adaptador puede entrar en bucles de repeticion y fue rechazado en la evaluacion; ejecutar solo `generate()` da una configuracion no publicada con resultados distintos.
- `adapter_config.json` apunta a una ruta local (`/tmp/nemotron30b`), por lo que la carga automatica del modelo base puede fallar; hay que cargar el base explicitamente con la revision indicada.
- No hay diarizacion de hablantes, ni marcas temporales por palabra, ni streaming: no apto para esas funciones en produccion.
- Limite explicito de 45 segundos por llamada: los audios largos deben segmentarse antes; por encima se degrada o no esta evaluado.
- Idiomas limitados a coreano e ingles; no hay evaluacion en castellano ni en otras lenguas.
- Las cifras de WER son elevadas en habla de reunion y espontanea (mas del 20%-25%), por lo que el uso en produccion requiere revision humana o verificacion adicional.
- El numero de locuciones `unverified` aumenta en el adaptador en `dev_132` (0 a 2, mas 3 salidas vacias del base): pequena pero presente tasa de fallos que devuelven texto vacio.
- Sesgos: no se ha publicado analisis de sesgos ni de demografia de los corpus de entrenamiento; los datos son de AI Hub y no se incluyen en el repo.
- Riesgo de alucinacion: no evaluado formalmente, pero los mecanismos de corte de bucles indican riesgo de repeticion si se sale del pipeline.
- Licencia OpenMDW 1.1: no es una licencia permisiva clasica (Apache/MIT); revisar los terminos de uso comercial antes de desplegar.
- Hardware muy demandado (80 GB+), lo que restringe el uso a entornos con GPU de datacenter.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThakiCloud/Thaki-KSpeech-KO-30B-A4B-LoRA-v1
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Articulo tecnico (ingles): https://thakicloud.com/tech-blog/en/agentops/nemotron-transcribe-korean-lora/
- Articulo tecnico (coreano): https://thakicloud.com/tech-blog/ko/agentops/nemotron-transcribe-korean-lora/
- Model card en coreano: [MODEL_CARD.ko.md](./MODEL_CARD.ko.md)
- Licencia: LICENSE (archivo del repositorio)
