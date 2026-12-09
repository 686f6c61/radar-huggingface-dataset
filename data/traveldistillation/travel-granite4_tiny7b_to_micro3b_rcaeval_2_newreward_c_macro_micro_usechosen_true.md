# TravelDistillation/Travel-granite4_tiny7b_to_micro3b_RCAEval_2_newReward_C_Macro_Micro_usechosen_true

## Resumen

Este repositorio contiene un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base IBM Granite 4.0 Micro (identificado en la model card como `models/granite-4.0-h-micro`). El adaptador forma parte de un experimento de destilación de preferencias desde un modelo profesor de mayor tamano (Granite 4.0 Tiny, ~7B) hacia el modelo estudiante Micro (~3B), dentro de un conjunto de ablaciones etiquetado como "RQ3" por el autor (TravelDistillation). El dataset de entrenamiento son pares de preferencia generados sobre la evaluacion RCAEval 2.

No se trata de un modelo completo, sino de pesos de adaptador PEFT (formato safetensors, ~6,4 GB en el repositorio) que requieren cargar el modelo base Granite 4.0 Micro para su uso. La relevancia es acotada: es un artefacto de investigacion para estudiar tecnicas de alineacion y destilacion de preferencias, no un modelo listo para produccion. La model card es auto-generada y carece de descripcion, casos de uso, limitaciones o resultados de evaluacion.

El nombre del repositorio codifica la configuracion experimental: recompensa basada en metricas macro y micro, uso de la respuesta elegida (`usechosen=true`) y evaluacion sobre RCAEval 2. La licencia no esta declarada en la informacion disponible, lo que impide confirmar condiciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer híbrido MoE (Granite 4.0 Micro, tag `granitemoehybrid`) |
| Parametros totales | No disponible (el adaptador LoRA no declara su numero de parametros; el modelo base es ~3B segun la nomenclatura del autor) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.21.2, transformers 5.19.0, trl |
| Modelo base | models/granite-4.0-h-micro |
| Metodo de alineacion | DPO con LoRA |
| Dataset | data/preference_pairs_RCAEval_2_granite-4.0-h-micro_to_granite-4.0-h-tiny |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Granite 4.0 Micro, un modelo de la familia Granite 4 de IBM cuya arquitectura aparece etiquetada como `granitemoehybrid`, lo que sugiere una combinacion de capas tipo mezcla de expertos (MoE) con componentes hibridos (posiblemente atencion y mecanismos de estado recurrente). No se dispone de detalles adicionales sobre la arquitectura interna del modelo base en la informacion proporcionada.

El entrenamiento es un ajuste DPO con LoRA sobre pares de preferencia generados en el contexto de la evaluacion RCAEval 2, destilando el comportamiento del modelo profesor Granite 4.0 Tiny (~7B) hacia el estudiante Micro (~3B). Los hiperparametros declarados son: learning rate 5e-05, batch de entrenamiento efectivo 8 (batch 1 con 8 pasos de acumulacion de gradiente), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 10 %, una sola epoca y semilla 42. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset. La variante se etiqueta como `teacher+student` dentro del grupo de ablaciones "Granite 4 (Tiny 7B -> Micro 3B) — RQ3".

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Granite 4.0 Micro.
- Alineacion de preferencias mediante DPO: el adaptador ajusta el estilo de respuesta hacia las preferencias codificadas en los pares del dataset RCAEval 2.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso especificas del adaptador.
- No se documentan capacidades multilingues, de vision, audio ni modo de razonamiento explicito (thinking mode).
- El tag `conversational` sugiere uso en formato de dialogo, pero no hay ejemplos ni plantilla de chat documentada.

## Casos de uso

- Investigacion en destilacion de preferencias: el adaptador sirve para reproducir y analizar el efecto de DPO con LoRA al transferir preferencias de un modelo profesor de 7B a uno de 3B, comparando la variante `usechosen=true` con otras ablaciones del mismo grupo.
- Experimentos de alineacion con recompensas compuestas: el nombre indica una recompensa basada en metricas macro y micro, util para estudiar como penalizaciones agregadas afectan al comportamiento del modelo estudiante.
- Evaluacion de robustez en RCAEval 2: permite medir si el ajuste DPO mejora la calidad de las respuestas del modelo Micro en el dominio de analisis de causa raiz cubierto por ese benchmark.
- Base para comparativas de eficiencia: al ser un adaptador pequeno sobre un modelo de ~3B, facilita medir coste de entrenamiento y ganancia de calidad frente al modelo profesor en hardware modesto.
- Punto de partida para ajustes posteriores: el adaptador puede combinarse con otros LoRA o servir de inicializacion en pipelines TRL para nuevas rondas de DPO.
- Estudio de artefactos auto-generados: util como caso practico de model cards incompletas y de la necesidad de documentar licencias y evaluaciones en repositorios de investigacion.

## Benchmarks y rendimiento

El model-index del repositorio declara una entrada con la lista de resultados vacia. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 6,4 GB, pero corresponde a pesos de adaptador; el coste real de inferencia lo determina el modelo base Granite 4.0 Micro (~3B).
- VRAM estimada para el modelo base en FP16: en torno a 6-7 GB; en cuantizacion de 8 bits, ~3-4 GB; en 4 bits, ~2-3 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a escala; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia del modelo base en cuantizacion.
- Cabe en GPU de consumo con cuantizacion 4 u 8 bits, siempre que el modelo base soporte esos formatos en las librerias de despliegue.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM, TGI o llama.cpp para el modelo base si se fusionan los pesos del adaptador (la fusion no esta documentada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Granite 4.0 Micro) | ~3B (base) | No disponible | Adaptador LoRA DPO | No disponible | Hugging Face, 32 descargas |
| Granite 4.0 Micro (modelo base) | ~3B | No disponible | Modelo completo | No disponible en esta ficha | Hugging Face |
| Granite 4.0 Tiny (profesor) | ~7B | No disponible | Modelo completo | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card es auto-generada y no documenta sesgos, riesgos de alucinacion ni limitaciones de dominio.
- Es un adaptador de investigacion con 32 descargas y 0 likes; no hay evidencia de validacion externa.
- La licencia no esta declarada, por lo que no se puede confirmar el uso comercial ni la redistribucion.
- El dataset de preferencias esta ligado a la evaluacion RCAEval 2, lo que puede sesgar el estilo de respuesta hacia ese dominio concreto y degradar el comportamiento general.
- El entrenamiento de una sola epoca con batch efectivo 8 y learning rate 5e-05 puede producir sobreajuste al conjunto de preferencias; no se reportan curvas de evaluacion.
- No se especifican idiomas soportados; el comportamiento multilingue depende del modelo base y no esta verificado para este adaptador.
- El repositorio incluye pesos en safetensors de 6,4 GB; verificar la integridad y el mapeo de capas antes de cargarlo en produccion.
- El nombre del modelo base (`models/granite-4.0-h-micro`) es una ruta local, no un identificador canonico de Hugging Face; puede requerir ajustar la referencia al cargar el adaptador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/TravelDistillation/Travel-granite4_tiny7b_to_micro3b_RCAEval_2_newReward_C_Macro_Micro_usechosen_true
- Modelo base referenciado: https://huggingface.co/models/granite-4.0-h-micro
- Dataset referenciado: data/preference_pairs_RCAEval_2_granite-4.0-h-micro_to_granite-4.0-h-tiny (no se dispone de URL publica)
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de TRL (DPO): https://huggingface.co/docs/trl
