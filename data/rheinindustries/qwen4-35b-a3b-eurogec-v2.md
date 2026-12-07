# RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2

## Resumen

Qwen4-35B-A3B-EuroGEC-v2 es un adaptador PEFT (LoRA) desarrollado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo MoE con 35B parametros totales y 3B activos. El adaptador especializa el modelo base en correccion gramatical y ortografica multilingue para 12 lenguas europeas (checo, aleman, griego, ingles, espanol, frances, italiano, neerlandes, polaco, portugues, sueco y ucraniano), ademas de mantener capacidades de traduccion entre pares de idiomas europeos.

El adaptador es notablemente ligero: 45,43 millones de parametros entrenables (86,7 MB en el repositorio) sobre un modelo base mucho mayor. Utiliza una arquitectura denominada AsymPeak_rsLoRA, con rangos asimetricos que varian segun la profundidad de las capas (r=8 en capas tempranas, r=32 en capas medias, r=16 en capas tardias), y una seleccion de checkpoint basada en un "soup" lineal de dos etapas de entrenamiento (SFT y CPO). El resultado es un adaptador que prioriza la precision (85,5%) sobre la exhaustividad (57,1%) en la deteccion de errores, con una tasa de sobrecorreccion muy baja (2,22%).

La relevancia actual del modelo radica en su enfoque de especializacion quirurgica sobre un MoE grande: el adaptador no toca los expertos enrutados ni los pesos N-gram, lo que segun el autor permite un injerto NVFP4 sin error de cuantizacion. Ademas, se publica una edicion pre-fusionada NVFP4 orientada a GPUs consumer como la RTX 5090, lo que facilita el despliegue en hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con adaptador PEFT AsymPeak_rsLoRA |
| Parametros totales | 35B (modelo base); 45,43M parametros entrenables en el adaptador |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (edicion pre-fusionada publicada); el adaptador en si se distribuye en safetensors |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); edicion NVFP4 separada |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen4-35B-A3B, un modelo MoE con 35B parametros totales y 3B activos. La innovacion principal del adaptador es la arquitectura AsymPeak_rsLoRA: aplica rangos LoRA asimetricos segun la profundidad de las capas (r=8 en las capas 0-11, r=32 en las capas 12-27, r=16 en las capas 28-39), con `use_rslora=True` y `alpha=16`. Ademas, se aplican `modules_to_save` sobre la interfaz PLE de la capa 1 (`key_proj`, `value_proj`, `conv1d`, normas), la compuerta de expertos compartidos en las capas 12-27 y la norma `mtp`. Segun el autor, no se modifican los expertos enrutados ni los pesos N-gram brutos (20,5B), lo que permite un injerto NVFP4 sin error de cuantizacion.

El entrenamiento se realizo en dos etapas: una primera etapa de SFT (1.500 pasos) y una segunda etapa de CPO (PGuard-CPO y Recall-CPO). El checkpoint final seleccionado, `EuroGEC_v2_Soup35`, es un "soup" lineal sin coste adicional que combina 0,65 del SFT con 0,35 del PGuard-CPO. Los datos de entrenamiento provienen exclusivamente del dataset publico RheinIndustries/EuroGEC-Real-12L, con licencia CC BY-SA 4.0. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Correccion gramatical y ortografica multilingue en 12 lenguas europeas, con enfasis en precision sobre recall.
- Generacion de texto general, heredada del modelo base Qwen4-35B-A3B.
- Traduccion entre 66 pares de idiomas europeos (132 direcciones), incluyendo pares directos no ingleses (X<->Y).
- Salida en formato JSON explicado para correcciones gramaticales (99,2% de JSON valido segun el autor).
- Razonamiento multi-paso y capacidades de codigo, matematicas y logica (retencion del 97,5% en el benchmark General Retention).
- Soporte multilingue amplio (12 idiomas), con capacidad de mantener conversaciones multi-turno (heredada del modelo base).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Correccion gramatical en produccion editorial: el adaptador puede integrarse en pipelines de revision de textos en 12 lenguas europeas, con una tasa de sobrecorreccion del 2,22% que minimiza los cambios innecesarios en textos ya correctos.
- Localizacion y traduccion automatica: con 66 pares de idiomas y chrF++ de 60,67 en el conjunto de prueba, es adecuado para traduccion directa entre lenguas europeas sin pasar por el ingles.
- Herramientas de escritura asistida: la salida JSON explicada (F0.5 de 0,7606) permite mostrar al usuario no solo la correccion sino tambien la explicacion del cambio, util en editores y correctores interactivos.
- Procesamiento de documentacion multilingue: el modelo puede normalizar y corregir textos en checo, polaco, griego o ucraniano, idiomas con menos cobertura en herramientas comerciales.
- Filtrado de calidad en datasets: la alta precision (85,5%) permite usar el adaptador para detectar y corregir errores en corpus multilingues antes de su publicacion o entrenamiento.
- Despliegue en hardware consumer: la edicion NVFP4 pre-fusionada esta pensada para GPUs como la RTX 5090, lo que permite ejecutar correccion y traduccion multilingue en estaciones de trabajo locales sin infraestructura cloud.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| EuroGEC-Real-12L (480 filas, 12 idiomas) | Edit F0.5 | 0,7779 |
| EuroGEC-Real-12L | Precision | 0,8554 |
| EuroGEC-Real-12L | Recall | 0,571 |
| EuroGEC-Real-12L (180 filas limpias) | Clean Over-Edit Rate | 0,0222 |
| Explained JSON GEC (120 filas) | F0.5 | 0,7606 |
| Explained JSON GEC | JSON valido | 99,2% |
| EuroMT-Clean-12L (396 filas) | 66-Pair chrF++ | 60,67 |
| EuroMT-Clean-12L | Direct Non-English X<->Y chrF++ | 59,56 |
| EuroMT-Clean-12L | EN<->X chrF++ | 66,43 |
| General Retention (40 preguntas) | Accuracy | 0,975 |

Comparativa interna de checkpoints del autor (NVFP4, 1.036 filas):

| Checkpoint | 12L F0.5 | Precision | Recall | Clean OE | JSON F0.5 | Retencion |
|---|---|---|---|---|---|---|
| EuroGEC_v2_SFT | 0,7445 | 77,9% | 63,3% | 9,44% | 0,7260 | 95,0% |
| EuroGEC_v2_Soup35 (seleccionado) | 0,7779 | 85,5% | 57,1% | 2,22% | 0,7606 | 97,5% |
| EuroGEC_v2_RewardSoup | 0,7727 | 85,8% | 55,2% | 2,22% | 0,7465 | 92,5% |

## Requisitos de hardware

- El adaptador en si ocupa 86,7 MB (45,43M parametros entrenables), pero requiere cargar el modelo base Qwen4-35B-A3B completo para inferencia.
- VRAM estimada para el modelo base en bfloat16: no disponible con precision, pero un MoE de 35B parametros totales y 3B activos suele requerir del orden de 70 GB en bf16 si se cargan todos los pesos, o menos si se aplica cuantizacion.
- La edicion NVFP4 pre-fusionada esta disenada para GPUs consumer como la RTX 5090, lo que reduce significativamente los requisitos de VRAM frente a bf16.
- GPUs recomendadas: RTX 5090 (edicion NVFP4); A100 o H100 para el modelo base en bf16.
- Opciones de despliegue: `peft` + `transformers` (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La model card solo compara el checkpoint seleccionado con otros checkpoints del mismo autor (SFT, Soup35, RewardSoup). Para contextualizar, el modelo base Qwen/Qwen4-35B-A3B seria el punto de referencia natural, pero no se aportan sus metricas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-EuroGEC-v2 | 35B (3B activos) + adaptador 45,43M | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | Hugging Face |
| Alternativas GEC multilingues | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recall es bajo (57,1%): el modelo prioriza no corregir en exceso, por lo que puede dejar pasar errores reales, especialmente en textos con muchos errores.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- El adaptador depende del modelo base Qwen4-35B-A3B; no es un modelo autonomo y requiere cargar el base completo.
- No se documenta la longitud de contexto del modelo base ni del adaptador, lo que limita la planificacion para textos largos.
- La cobertura linguistica se limita a 12 lenguas europeas; no se garantiza comportamiento en otras lenguas.
- Riesgo de alucinacion inherente al modelo base, aunque el adaptador esta especializado en una tarea acotada.
- La licencia Apache-2.0 permite uso comercial, pero el dataset de entrenamiento es CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y compartir igual sobre los datos derivados; conviene revisar la compatibilidad para uso comercial.
- La edicion NVFP4 esta pensada para hardware especifico (RTX 5090); su portabilidad a otras GPUs no esta documentada.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2
- Edicion NVFP4: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Repositorio GitHub del estudio: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Space interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
