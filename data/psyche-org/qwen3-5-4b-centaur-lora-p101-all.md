# psyche-org/qwen3.5-4b-centaur-lora-p101-all

## Resumen

`psyche-org/qwen3.5-4b-centaur-lora-p101-all` es un adaptador LoRA de tipo PEFT sobre el modelo base `Qwen/Qwen3.5-4B-Base` (revision `1001bb4d826a52d1f399e183466143f4da7b741b`). Lo desarrolla la organizacion psyche-org y no es un modelo de proposito general: se ha entrenado especificamente para predecir respuestas humanas en experimentos de conducta, a partir del dataset `psyche-org/centaur-psych-101-size-all-studies-full-sessions` (80.874 transcripciones).

El entrenamiento cubre una unica epoca, con 528.857.801 tokens totales de los cuales 13.403.259 son tokens de respuesta (10.517.082 respuestas individuales). Las respuestas se marcan en el texto con la etiqueta `<<response>>` y la perdida se calcula exclusivamente sobre esos tokens, lo que convierte al adaptador en un modelo de simulacion conductual mas que en un asistente conversacional generico.

Es relevante ahora porque forma parte de una curva de escala: la misma receta se aplica a conjuntos de entrenamiento anidados (R1, R2 y R3) y a varios tamanos de modelo. Ademas, el repositorio publica instantaneas intermedias del adaptador a 5M, 10M, 20M, 50M, 100M, 200M y 500M tokens, lo que permite estudiar el efecto del volumen de datos sin reentrenar desde cero. El repo ocupa 3,9 GB e incluye los ficheros `training-manifest.json` y `train-audit.json` con el registro completo de la ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B-Base) con adaptador LoRA/PEFT |
| Parametros totales | El adaptador LoRA no declara su numero de parametros; rank 64, alpha 64, 10 tipos de modulo objetivo. El modelo base es de clase Qwen3.5-4B (parametros exactos no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens por transcripcion durante el entrenamiento |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors; la cuantizacion depende del base y del runtime) |
| Idiomas soportados | No disponible (heredados del base, no declarados) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

Otros datos del entrenamiento:

| Parametro | Valor |
|---|---|
| rango LoRA | 64 |
| alpha | 64 |
| rsLoRA | True |
| Dropout | 0 |
| Pasos de optimizador | 2.528 |
| Acumulacion de gradiente | 32 |
| Micro-batch | 1 |
| Learning rate | 5e-05, schedule lineal, 127 pasos de warm-up |
| Normalizacion de la perdida | step |
| Semilla | 3407 |
| Tokens de entrenamiento | 528.857.801 (13.403.259 tokens de respuesta, 10.517.082 respuestas) |
| Epocas | 1 |

## Arquitectura y entrenamiento

El modelo no es un transformer entrenado desde cero, sino un adaptador de rango bajo (LoRA) inyectado en 10 tipos de modulo objetivo del modelo base `Qwen/Qwen3.5-4B-Base` mediante PEFT. El adaptador aplica un rango de 64, alpha de 64, rsLoRA activado y dropout 0. Solo se actualizan los parametros LoRA; los pesos del base permanecen congelados, de modo que la inferencia requiere cargar el modelo base y montar el adaptador con `PeftModel`.

El dataset de entrenamiento es `psyche-org/centaur-psych-101-size-all-studies-full-sessions`, con 80.874 transcripciones de sesiones completas de estudios psicologicos. Las respuestas humanas se delimitan con `<<response>>` y la funcion de perdida se aplica solo a los tokens de respuesta, ignorando el enunciado y el contexto del estudio. Se entreno una unica epoca con 2.528 pasos de optimizador, learning rate 5e-05 con schedule lineal, 127 pasos de calentamiento, acumulacion de gradiente 32 y micro-batch 1, sobre transcripciones de hasta 131.072 tokens. La normalizacion de la perdida es por paso. No se documenta uso de RLHF, DPO ni otras tecnicas de alineacion adicionales.

Un rasgo tecnico destacable es la publicacion de instantaneas por umbral de tokens acumulados (`snapshots/tokens-5M` hasta `snapshots/tokens-500M`), que junto con los conjuntos anidados R1, R2 y R3 y los distintos tamanos de modelo conforman una curva de escala reproducible. El manifiesto y la auditoria (`training-manifest.json`, `train-audit.json`) permiten reconstruir el run.

## Capacidades

- Generacion de texto condicionada al contexto de un experimento de conducta, con la prediccion de la respuesta humana marcada con la etiqueta `<<response>>`.
- Prediccion de respuestas humanas en transcripciones largas: el entrenamiento soporta hasta 131.072 tokens por sesion.
- Simulacion de sujetos experimentales sobre datos de ciencias psicologicas: el modelo completa la parte de respuesta dado el enunciado y las sesiones previas.
- Adaptacion a un dataset de dominio especifico (psicologia conductual) median dos parametros LoRA, sin modificar los pesos del base.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de pensamiento; si el base las tiene, no se declaran para este adaptador.
- El modelo base Qwen3.5-4B-Base, al ser de tipo base, no incorpora una plantilla instruct de chat; el adaptador tampoco la declara.

## Casos de uso

- Simulacion de participantes en estudios de psicologia: dado el diseno experimental y las sesiones previas, el modelo genera la respuesta del participante marcada con `<<response>>` para compararla con datos reales o para estimar efectos antes de reclutar muestra.
- Estudio de escalado de datos: cargando las instantaneas `snapshots/tokens-5M` a `tokens-500M`, se puede medir como evoluciona la calidad de la prediccion de respuestas humanas en funcion de los tokens de entrenamiento.
- Aumento de datos para experimentos: usar el modelo para generar respuestas sinteticas plausibles en condiciones experimentales poco representadas y analizar la variabilidad entre ejecuciones.
- Validacion de modelos cognitivos: comparar la distribucion de respuestas generadas con la humana para medir sesgos sistematicos de simulacion.
- Investigacion en analisis de sesiones largas: aprovechando el contexto de 131.072 tokens, analizar transcripciones completas sin truncado y predecir respuestas en las ultimas fases del estudio.
- Evaluacion de comportamiento en entornos de benchmark: conectar el adaptador al base y evaluar tareas de prediccion de respuestas humanas frente a otros baselines del mismo conjunto de datos.
- Reentrenamiento y reproduccion: el repositorio incluye manifiesto y auditoria; se puede reproducir el run (semilla 3407, 2.528 pasos) y variar el rango LoRA o el conjunto de datos para estudios de ablacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa dentro de un repo de 3,9 GB, pero la inferencia requiere cargar el modelo base Qwen3.5-4B completo: el requisito de VRAM viene dominado por el base, no por el LoRA.
- Con pesos en fp16/bf16, el modelo base de 4.000 millones de parametros necesita en torno a 8-10 GB de VRAM solo para pesos, mas la cache KV; con contexto de hasta 131.072 tokens la memoria de cache crece de forma significativa.
- Con cuantizacion de 8 bits el base cae a unos 4-5 GB de VRAM; con 4 bits, alrededor de 2-3 GB, mas cache. Estos valores son estimaciones dependientes del runtime, no cifras publicadas por el autor.
- Cabe en GPU de consumo: RTX 4090 (24 GB) en fp16/bf16 para contextos moderados, y RTX 3090/4080 para cuantizacion de 8 o 4 bits. En contextos de 131.072 tokens puede requerir GPU de mayor memoria o tecnicas de atencion eficiente.
- Recomendadas para produccion: A100 40/80 GB o H100 para contextos largos y trazabilidad; GPU consumer para investigacion.
- Opciones de despliegue: transformers junto a peft (`PeftModel.from_pretrained`) es la ruta documentada. Para inferencia optimizada se puede exportar el adaptador fusionado y servir con vLLM o TGI; no se documenta soporte nativo de llama.cpp/Ollama para este adaptador.
- Latencia y throughput estimados: no disponibles (no documentados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| psyche-org/qwen3.5-4b-centaur-lora-p101-all | Adaptador LoRA sobre base Qwen3.5-4B (no declara parametros) | Hasta 131.072 tokens | Prediccion de respuestas humanas en experimentos | No disponible | Hugging Face, repo 3,9 GB, con snapshots |
| Qwen/Qwen3.5-4B-Base | Clase 4B | Segun el base (no disponible en esta ficha) | Modelo base de proposito general | No disponible | Hugging Face |
| Otros modelos de la curva Centaur (conjuntos R1/R2/R3 y otros tamanos) | Variable | Variable | Misma tarea, misma receta | No disponible | No disponibles en la informacion proporcionada |
| Alternativas de simulacion conductual (p. ej. modelos de prediccion de respuestas) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa de rendimiento cuantitativa: el repositorio no publica benchmarks ni resultados frente a modelos alternativos.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin el base `Qwen/Qwen3.5-4B-Base` en la revision indicada no funciona. Cualquier cambio de revision del base puede invalidar el montaje.
- El modelo esta especializado en prediccion de respuestas humanas en experimentos de conducta; no esta pensado para generacion general ni para atender instrucciones de usuario.
- El entrenamiento es de una unica epoca y con perdida solo sobre tokens de respuesta; el comportamiento fuera del formato `<<response>>` no esta caracterizado.
- Riesgo de alucinacion de respuestas plausibles pero no observadas: la salida es una prediccion, no un dato real; no debe presentarse como evidencia empirica.
- La licencia no esta declarada: antes de uso comercial o redistribucion hay que consultar al autor y verificar la licencia del modelo base.
- Los idiomas soportados no estan declarados; el dataset procede de transcripciones de estudios y la cobertura linguistica no esta documentada.
- El contexto de 131.072 tokens es el usado en entrenamiento; la calidad de la prediccion en transcripciones extremadamente largas no esta medida con benchmarks publicados.
- El repositorio registra 0 descargas y 0 likes, y hay pocas referencias externas: no hay validacion comunitaria publicada.
- Las instantaneas intermedias son adaptadores parciales del mismo run; no deben tratarse como modelos completos independientes sin comparar su calidad frente a la version final.
- Los datos del dataset contienen sesiones de psicologia humana; revisar los requisitos de privacidad y gobernanza de datos antes de reutilizar el modelo en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/psyche-org/qwen3.5-4b-centaur-lora-p101-all
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Revision del base usada en entrenamiento: `1001bb4d826a52d1f399e183466143f4da7b741b`
- Dataset de entrenamiento: https://huggingface.co/datasets/psyche-org/centaur-psych-101-size-all-studies-full-sessions
- Revision del dataset: `e5c5b564c4276fbf8405c59bd69d1dccd7cae7f5`
- Ficheros de auditoria del run (en el repo): `training-manifest.json`, `train-audit.json`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
