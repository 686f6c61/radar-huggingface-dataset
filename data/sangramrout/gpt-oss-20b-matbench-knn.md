# sangramrout/gpt-oss-20b-Matbench-kNN

## Resumen

gpt-oss-20b-Matbench-kNN es un ajuste fino mediante LoRA del modelo abierto gpt-oss-20b de OpenAI, publicado por Sangram Rout, orientado a la prediccion de propiedades de compuestos inorganicos a partir unicamente de su formula quimica. Concretamente, el modelo estima el band gap medido experimentalmente (tarea `matbench_expt_gap`) y clasifica si un compuesto es metal o no metal (tarea `matbench_expt_is_metal`). El problema que aborda es el cribado rapido de materiales sin necesidad de calculos DFT ni de descriptores estructurales: basta con la formula y un conjunto de vecinos similares recuperados del propio dataset Matbench.

La relevancia del modelo reside en su enfoque de recuperacion aumentada (kNN sobre composiciones) combinado con un LLM de 20.900 millones de parametros, lo que permite obtener un error absoluto medio de 0,328 eV en band gap y un ROC AUC de 0,973 en la clasificacion metal/no metal, cifras competitivas dentro del leaderboard de Matbench y las mejores entre las entradas basadas en modelos de lenguaje. El checkpoint publicado corresponde al fold 0 de Matbench, con 921 de 985 compuestos de test nunca vistos en entrenamiento.

El modelo conserva, ademas, el modo de chat general del modelo base (razonamiento y tool calling) gracias a la plantilla harmony de gpt-oss, por lo que puede usarse tanto como predictor especializado de materiales como LLM conversacional. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors BF16 (unos 42 GB), con el adaptador LoRA por separado (441 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt-oss-20b) con ajuste fino LoRA fusionado |
| Parametros totales | 20.914.757.184 (20,9 mil millones) |
| Parametros activos | no disponible (el modelo base gpt-oss-20b es MoE; el dato exacto de activos no se indica en la informacion proporcionada) |
| Longitud de contexto | 4096 tokens recomendados en el ejemplo de despliegue con vLLM (`--max-model-len 4096`); el maximo del modelo base no se especifica |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no detalla idiomas; las tareas son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, ~42 GB) + adaptador LoRA en `lora_adapter/` (441 MB) |

## Arquitectura y entrenamiento

El modelo parte de gpt-oss-20b, un transformer con mezcla de expertos (MoE) de OpenAI, en pesos BF16 procedentes de `unsloth/gpt-oss-20b-BF16`. Sobre esa base se aplica un ajuste fino LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion y de expertos, manteniendo congelados el router y los embeddings; el adaptador se fusiona posteriormente en los pesos, de modo que el checkpoint final es un modelo denso de 20,9 mil millones de parametros listo para servir con transformers o vLLM.

El entrenamiento se realizo con el framework Halo sobre 10.280 filas correspondientes a las filas de entrenamiento del fold 0 de Matbench, mezclando cuatro tareas de composicion: `expt_gap`, `expt_is_metal`, `glass` y `steels`. La programacion fue de 2 epocas, tasa de aprendizaje 1e-4 con decaimiento coseno, 20 pasos de calentamiento, batch de 32 y perdida calculada solo sobre los tokens de respuesta. El entrenamiento completo se ejecuto en una unica NVIDIA B200 en Modal en aproximadamente 11 minutos. Se aplicaron reglas estrictas contra fuga de datos: ninguna fila de entrenamiento contiene composiciones del conjunto de test de `expt_gap` o `expt_is_metal` del fold 0, los vecinos provienen solo de las filas de entrenamiento de la misma tarea y un 10% de las composiciones se reservo para validacion.

La innovacion principal no es arquitectonica sino de planteamiento: el prompt incluye las 10 composiciones mas similares del conjunto de entrenamiento de Matbench con sus valores medidos, lo que convierte la prediccion en una tarea de recuperacion aumentada donde el LLM debe razonar sobre vecinos quimicos. No se emplean datos DFT ni informacion externa a Matbench.

## Capacidades

- Prediccion del band gap experimental de compuestos inorganicos a partir de la formula, con respuesta numerica de dos decimales en eV.
- Clasificacion metal / no metal de compuestos inorganicos, con salida de la probabilidad P(metal) en el modo de prediccion.
- Recuperacion y razonamiento sobre los 10 vecinos composicionales mas similares proporcionados en el prompt.
- Chat general, razonamiento y tool calling heredados del modelo base gpt-oss-20b mediante la plantilla harmony por defecto.
- Soporte de conversacion multi-turno en el modo general de chat.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Cribado temprano de materiales: dado un listado de formulas candidatas, el modelo estima el band gap experimental antes de sintetizar, permitiendo descartar compuestos con gaps fuera del rango objetivo (por ejemplo, semiconductores de 1-2 eV) sin coste de calculo DFT.
- Clasificacion rapida metal/no metal en pipelines de descubrimiento: la salida P(metal) con ROC AUC de 0,973 permite priorizar candidatos en un flujo automatizado de seleccion de aleaciones o oxidos conductores.
- Analisis de series de compuestos relacionados: al incluir los 10 vecinos mas similares, el modelo puede emplearse para explorar tendencias dentro de una familia quimica (por ejemplo, variaciones de un oxido de hierro) y detectar anomalias en las etiquetas de Matbench.
- Validacion cruzada de datos experimentales: la discrepancia entre la prediccion y el valor medido de un compuesto puede senalar etiquetas dudosas, como los 61 compuestos etiquetados con 0 eV cuyo gap calculado supera 1 eV.
- Asistente de laboratorio con tool calling: en su modo harmony, el modelo puede integrarse en un agente que consulte bases de datos de materiales y devuelva predicciones combinadas con busquedas externas.
- Generacion de informes tecnicos de materiales: el modo de chat general permite redactar resumenes y explicaciones sobre las predicciones obtenidas en el modo especializado, manteniendo el contexto de la conversacion.
- Docencia e investigacion en ciencia de materiales: como modelo de investigacion para estudiar el efecto de la recuperacion kNN en la prediccion de propiedades con LLMs.

## Benchmarks y rendimiento

Resultados del checkpoint publicado, evaluado sobre el conjunto de test del fold 0 de Matbench (921 de 985 compuestos nunca vistos en entrenamiento):

| Tarea | Metrica | Resultado |
|---|---|---|
| Band gap | error absoluto medio (MAE) | 0,328 eV |
| Metal o no metal | ROC AUC (a partir de P(metal)) | 0,973 |
| Metal o no metal | exactitud balanceada | 0,926 |

Resultados de la receta completa entrenada una vez por fold sobre los cinco folds oficiales de Matbench (sometidos al leaderboard mediante el pull request #447):

| Tarea | Metrica | Resultado | Posicion |
|---|---|---|---|
| Band gap | MAE | 0,324 ± 0,015 eV | 4.o de 18 entradas (a 8 de diciembre de 2026) |
| Metal o no metal | ROC AUC | 0,974 ± 0,002 | 2.o de 5 entradas con probabilidad |

Segun el autor, es la mejor entrada basada en modelo de lenguaje en ambas tareas del leaderboard de Matbench en la fecha indicada.

## Requisitos de hardware

- Inferencia en BF16: los pesos ocupan aproximadamente 42 GB, por lo que se necesita al menos una GPU con 48 GB de VRAM (A6000, L40S, A100 80 GB, H100 80 GB) o varias GPUs con tensor parallelism.
- Entrenamiento: el autor uso una unica NVIDIA B200 en Modal durante unos 11 minutos; el adaptador LoRA (441 MB) puede entrenarse en hardware mas modesto, pero la fusion y el servicio requieren capacidad para los pesos completos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; no se documentan cuantizaciones GGUF que permitan ejecucion en consumer GPU.
- Despliegue: vLLM es la opcion recomendada por el autor (`vllm serve ... --chat-template task_chat_template.jinja --max-model-len 4096`), con los parsers de razonamiento y herramientas de Halo para el modo general. Compatible con transformers y con endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Para el modo de prediccion se recomienda decodificacion greedy y una longitud de contexto de 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-Matbench-kNN | 20,9 mil millones | 4096 recomendado | LLM + kNN sobre Matbench, LoRA | Apache 2.0 | Hugging Face (este repo) |
| gpt-oss-20b (base) | 20,9 mil millones | no disponible | LLM generalista MoE | Apache 2.0 | Hugging Face (openai/gpt-oss-20b) |
| Entradas clasicas de Matbench (p. ej. MODNet, CrabNet) | no disponible | no aplica | Descriptores composicionales y modelos supervisados | variable | Leaderboard de Matbench |

El modelo se situa en la categoria de predictores composicionales de Matbench, donde compite con enfoques clasicos como MODNet o CrabNet y con otras entradas del leaderboard; segun el autor, es la mejor entrada basada en LLM en band gap y metal/no metal. Frente al gpt-oss-20b base, sacrifica parte de sus habilidades generales (el autor reporta una perdida de unos 4 puntos en GSM8K e IFEval en un modelo hermano) a cambio de especializacion en propiedades de materiales.

## Limitaciones y advertencias

- Solapamiento con el preentrenamiento: gpt-oss-20b tiene fecha de corte de junio de 2024 y pudo haber visto los datos publicos de Matbench o los articulos asociados durante el preentrenamiento; el autor no puede descartarlo.
- Ruido en las etiquetas: algunas etiquetas de band gap de Matbench son dudosas (61 compuestos etiquetados con 0 eV tienen gaps calculados superiores a 1 eV) y el modelo puede copiar esos valores de compuestos similares.
- Compuestos nuevos: el error aumenta mucho fuera de Matbench; variantes de esta receta basadas solo en formula se desviaron 1,0-1,4 eV en 139 compuestos de la literatura ausentes de Matbench, aunque este checkpoint no se evaluo en ese conjunto.
- Perdida de habilidades generales: en un modelo hermano (misma receta mas una pista de band gap calculado) el ajuste fino costo unos 4 puntos en GSM8K (razonamiento bajo) e IFEval (razonamiento medio); no medido en este checkpoint.
- Orden de vecinos: este checkpoint se entreno con una version anterior de `build_data.py` que ordenaba de forma distinta los vecinos a distancia exactamente igual, por lo que los prompts generados con el codigo incluido pueden listar esos empates en otro orden.
- Modelo de investigacion: no debe usarse para decisiones donde un valor de propiedad erroneo cause dano.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones anteriores desaconsejan su uso en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sangramrout/gpt-oss-20b-Matbench-kNN
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Pesos BF16 del modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Framework Halo: https://github.com/whitecircle/halo
- Pull request al leaderboard de Matbench: https://github.com/materialsproject/matbench/pull/447
- Repositorio de Matbench: https://github.com/materialsproject/matbench
- Datos de Matbench: https://ml.materialsproject.org/projects/matbench_expt_gap.json.gz y https://ml.materialsproject.org/projects/matbench_expt_is_metal.json.gz
