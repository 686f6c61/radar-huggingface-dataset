# ZenoAbderrahim/laya-multilingual-fatwa-relevance

## Resumen
Laya Multilingual: Islamic Fatwa Relevance Judge (v2, M6) es un modelo de clasificacion de relevancia entrenado por ZenoAbderrahim sobre el modelo base convaiinnovations/laya-multilingual, un grownding de decisión no autoregresivo de 322M de parametros. Determina si una fatua islamica concreta responde de forma directa y especifica a la pregunta de un usuario, lo que resulta critico en un pipeline RAG sobre corpus de fatuas escritas y transcripciones ASR de YouTube.

El modelo se ha afinado sobre un conjunto de 20.030 pares de un dataset limpio de tres profesores (DeepSeek V4.1 Flash, MiniMax-M3.1-Flash y GPT-4o Mini) con una particion estricta 90/10 a nivel de pregunta. La version v2 corrige 950 errores de etiquetado de la v1 y presenta mejoras de hasta +26,4 puntos porcentuales de accuracy en subconjuntos fuera de distribucion, con una calibracion de temperatura posterior (T = 1,53) y un umbral operativo recomendado de p = 0,30.

Su relevancia actual reside en que permite ejecutar un juez de relevancia autoalojado a coste cero con inferencia de ~33 ms por decision en GPU, eliminando la dependencia de APIs externas en sistemas de recuperacion aumentada para dominio religioso en arabe y ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mmBERT no autoregresivo (motor de decision) |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 2,0 GB) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de convaiinnovations/laya-multilingual, un motor de decision mmBERT no autoregresivo de 322M de parametros orientado a generar predicciones de una sola pasada. Se ha afinado en modo de clasificacion de relevancia (choice) sobre 20.030 pares limpios de tres profesores: 10.000 pares de DeepSeek V4.1 Flash (7.160 escritos y 2.840 ASR de YouTube), 7.034 pares reparados de MiniMax-M3.1-Flash (reconstruyendo respuestas ausentes de multi_scholar_clean.csv y corrigiendo 950 etiquetas erroneas de la v1) y 2.996 pares oficiales limpios de GPT-4o Mini. El conjunto se dividio en 18.039 pares de entrenamiento y 1.991 de validacion con separacion estricta 90/10 a nivel de pregunta para evitar fugas.

El entrenamiento se realizo desde cero sobre el modelo base con el conjunto completo desbalanceado (34,9% de tasa positiva, conservando todos los negativos dificiles). Tras el entrenamiento se aplico calibracion de temperatura con T = 1,53, y se recomienda un umbral operativo de p = 0,30 (rango 0,30–0,35 para recall en busqueda y 0,50 para precision estricta). No se especifica en la informacion disponible si hubo RFHF, DPO u otra etapa de alineacion adicional.

## Capacidades
- Clasificacion binaria de relevancia entre una pregunta de usuario y una fatua candidata (etiquetas "answers-it" / "does-not-answer").
- Prediccion de probabilidades calibradas por clase, apta para umbrales ajustables en pipeline de recuperacion.
- Manejo conjunto de fatuas escritas y transcripciones ASR de YouTube, incluyendo arabe conversacional.
- Inferencia no autoregresiva de una sola pasada con latencia aproximada de 33 ms por decision en GPU.
- Soporte multilingue limitado a arabe e ingles.
- Integracion nativa con la libreria `laya` mediante un esquema declarativo de `state` y `questions`.
- Capacidad de rechazo de negativos dificiles: 0/165 falsos positivos en el conjunto de estres Slice B.

## Casos de uso
- Recuperacion aumentada en corpus de fatuas: el modelo filtra los fragmentos recuperados por un retriever y descarta los que no responden directamente a la pregunta, elevando la precision del contexto final entregado al generador.
- Buscador de fatuas escritas: con umbral p = 0,30 se obtiene 84,9% de accuracy y 0,830 de F1 macro en Slice C, adecuado para ranking de resultados en un portal de consultas religiosas.
- Procesado de transcripciones ASR de YouTube: evaluado especificamente sobre fatuas habladas (Slice C2 con 300 pares y 86,3% de accuracy, y Slice C3 fuera de distribucion con 95,7% de accuracy), lo que permite indexar contenido audiovisual con el mismo juez.
- Moderacion y control de calidad en pipelines de generacion: verificar que la respuesta generada por un LLM se apoya en una fatua que realmente aborda la pregunta del usuario antes de mostrarla.
- Evaluacion de conjuntos de datos en dominio religioso: usar las probabilidades calibradas para auditar etiquetas de relevancia en corpus anotados por LLM, con ROC-AUC de 0,919 en Slice C.
- Automatizacion de triaje en atencion de consultas: clasificar en 33 ms si una pregunta tiene cobertura suficiente en la base de fatuas o debe derivarse a un especialista.
- Despliegue autoalojado sin coste de API: juez de relevancia ejecutable en infraestructura propia con coste de tokens cero, apto para entornos con requisitos de privacidad o sin acceso a APIs externas.

## Benchmarks y rendimiento

Evaluacion sobre 1.385 pares no vistos sin fuga de datos (Slice C, eval_100 y Slice B):

| Conjunto | Pares | M6 @ 0,50 (estricto) | M6 @ 0,30 (recomendado) | ROC-AUC | Ganancia vs v1 (M0) |
|---|---:|---|---|---:|---:|
| Slice C — todos los pares | 1.000 | 85,6% acc · 0,828 MF1 | 84,9% acc · 0,830 MF1 (83,4% rec / 85,5% spec) | 0,919 | +17,6 pp acc |
| ↳ C1 Academicos escritos (4 fuentes) | 400 | 77,8% acc · 0,769 MF1 | 75,8% acc | 0,861 | +16,3 pp acc |
| ↳ C2 Saleh Al-Fawzan (ASR YouTube) | 300 | 86,0% acc · 0,817 MF1 | 86,3% acc | 0,925 | +10,7 pp acc |
| ↳ C3 Aziz Farhan Al-Anazi (OOD YouTube) | 300 | 95,7% acc (42/42 negativos dificiles rechazados) | 95,7% acc (91,8% rec / 96,7% spec) | 0,982 | +26,4 pp acc |
| • C3 subconjunto arabe conversacional | 100 | 96,0% acc · 0,940 MF1 | — | 0,994 | +46,0 pp acc |
| Slice A — eval_100 (escrito anotado a mano) | 100 | 79,0% acc | 82,0% acc | 0,938 | +4,0 pp acc |
| Slice B — YouTube 55 preguntas (estres negativos faciles) | 285 | 30/60 pos · 0/165 FP | 34/60 pos · 0/165 FP | 0,955 | −7 FP (7 → 0) |

Metodologia de etiquetado de Slice C: 878 pares anotados una vez por un LLM y 122 pares menos seguros revisados por segunda vez; ningun academico ha revisado las etiquetas. Latencia aproximada de 33 ms por decision en GPU. Coste de inferencia: 0,00 USD autoalojado.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 322M de parametros en fp32 (1,29 GB) y repo de 2,0 GB en safetensors, la inferencia en precision completa requiere aproximadamente 2–3 GB de VRAM, y en fp16/bf16 aproximadamente 1–1,5 GB.
- GPU recomendadas: inferencia en GPU con latencia de ~33 ms por decision; el tamano es compatible con GPUs de consumo como RTX 3060/4060/4090. Para despliegue de alto throughput se puede escalar con A100 o H100, aunque la informacion no especifica pruebas en estos modelos.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, tanto en precision completa como en fp16.
- Opciones de despliegue: libreria `laya` (`laya.load(...)`) y transformers con pesos safetensors. No se documentan en la informacion disponible despliegues en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~33 ms por decision en GPU, con inferencia no autoregresiva de una sola pasada; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-multilingual-fatwa-relevance (M6) | 321,9M | no disponible | Juez de relevancia de fatuas ar/en | Apache 2.0 | HF (transformers) |
| convaiinnovations/laya-multilingual (base) | ~322M | no disponible | Motor de decision no autoregresivo | no disponible en la informacion | HF |
| v1 checkpoint (M0) del mismo modelo | 321,9M | no disponible | Juez de relevancia (version previa) | Apache 2.0 | HF (tag `v1`) |

No se dispone de datos en la informacion proporcionada sobre alternativas comparables de clasificacion de relevancia en dominio islamico multilingue; los unicos modelos referenciables son el modelo base y la version v1.

## Limitaciones y advertencias
- Ningun academico ha revisado las etiquetas del conjunto Slice C: 878 pares fueron anotados por un LLM y 122 recibieron doble comprobacion, lo que introduce riesgo de sesgo y error de etiquetado en la evaluacion.
- La evaluacion es interna y sobre un unico dataset (binbaz_fatwas_rag y corpus de profesores seleccionados); no hay benchmarks independientes publicados.
- Rendimiento modesto en fatuas escritas de academicos (Slice C1 con 77,8% de accuracy a 0,50 y 75,8% a 0,30), lo que sugiere mayor dificultad con fuentes escritas multiples.
- Cobertura linguistica limitada a arabe e ingles; no hay informacion sobre otras lenguas.
- No se dispone de longitud de contexto publicada, lo que limita planificar entradas largas de fatuas o preguntas extensas.
- En Slice B (estres de negativos faciles) con umbral 0,30 solo se detectan 34 de 60 positivos: el umbral debe ajustarse segun el equilibrio recall/precision buscado.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial, pero la aplicacion en dominio religioso requiere supervision humana en produccion por el riesgo de decisiones incorrectas.
- Las probabilidades dependen de la calibracion T = 1,53 y del umbral elegido; reutilizar el modelo sin recalibrar puede degradar la fiabilidad de las probabilidades.
- Riesgo de alucinacion no aplica en sentido generativo por ser un clasificador no autoregresivo, pero si existe riesgo de clasificaciones erroneas en pares ambiguos o fuera de distribucion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ZenoAbderrahim/laya-multilingual-fatwa-relevance
- Checkpoint v1 (tag `v1`): https://huggingface.co/ZenoAbderrahim/laya-multilingual-fatwa-relevance/tree/v1
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset: https://huggingface.co/datasets/ZenoAbderrahim/binbaz_fatwas_rag
- Repositorio Daleel: https://github.com/AbderrahimZineddineEsi/daleel
