# Parth2904/nli-req-deberta-v2

## Resumen

nli-req-deberta-v2 es un cross-encoder de inferencia de lenguaje natural (NLI) especializado en pares de requisitos de software, desarrollado por Parth2904 como parte de un proyecto academico (IT314 Software Engineering, AI Requirements Conflict Detector). El modelo recibe dos requisitos y devuelve tres probabilidades: contradiccion, entailment y neutral, lo que permite ordenar candidatos por probabilidad de conflicto o duplicidad antes de que un LLM los clasifique definitivamente.

Se trata de un fine-tuning de cross-encoder/nli-deberta-v3-base, un DeBERTa-v2 con 184.424.451 parametros totales, publicado bajo licencia Apache 2.0 y entrenado exclusivamente en ingles. El modelo no decide por si mismo si dos requisitos entran en conflicto: su funcion es priorizar pares candidatos para que un clasificador posterior (tipicamente un LLM) los revise, reduciendo el coste de analisis en conjuntos grandes de requisitos.

Es relevante en el nicho de ingenieria de requisitos asistida por IA, donde la deteccion de conflictos y duplicados entre especificaciones funcionales y no funcionales es una tarea costosa manualmente. Con solo 30 descargas y 0 likes, es un modelo de proposito muy especifico y validacion limitada, adecuado para prototipos y experimentacion mas que para produccion critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 cross-encoder (clasificacion de pares) |
| Parametros totales | 184.424.451 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | max length de entrenamiento 160 tokens (no se especifica contexto maximo nativo) |
| Tipos de cuantizacion | no disponible (pesos fp16 en entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Pipeline | text-classification |
| Modelo base | cross-encoder/nli-deberta-v3-base |
| Tamano del repo | 0.4 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en DeBERTa-v2: procesa conjuntamente el par de requisitos (concatenados con los tokens especiales del tokenizer) y produce una cabeza de clasificacion de tres clases (contradiccion, entailment, neutral). Al ser cross-encoder, no genera embeddings independientes por frase: la atencion cruzada entre ambos textos es lo que permite capturar relaciones de contradiccion o implicacion, a costa de no poder precalcular representaciones.

El entrenamiento consistio en 1 epoca de una ejecucion de 2 epocas (seleccionada sobre el split de desarrollo), con learning rate 1e-5, batch 16, longitud maxima 160, seed 314 y pesos fp16. Los datos suman 10.778 filas mas 8.000 filas de MNLI: 287 pares de requisitos escritos a mano de dominios diversos (pedidos, clinicas, logistica, IoT y otros) y aproximadamente 5.000 pares generados por reglas a partir de un dataset publico de requisitos funcionales y no funcionales (FR_NFR_Dataset.xlsx, unos 6.000 requisitos) cuyo origen y licencia no se registraron. Se excluyo cualquier frase del benchmark de evaluacion del proyecto. No se menciona RLHF ni DPO; es un fine-tuning supervisado de clasificacion.

## Capacidades

- Clasificacion NLI de pares de requisitos: devuelve probabilidades de contradiccion, entailment y neutral.
- Deteccion de conflictos por contradiccion mutua: la media de la probabilidad de contradiccion en ambas direcciones (A,B) y (B,A) reduce el sesgo de orden.
- Deteccion de duplicados por entailment mutuo: el minimo de la probabilidad de entailment en ambas direcciones.
- Ranking de pares candidatos para priorizar la revision por un LLM.
- Entrada en ingles, frases cortas de requisitos (6-45 palabras).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multimodales (vision, audio) ni modo thinking.

## Casos de uso

- Priorizacion de conflictos en especificaciones: dado un conjunto de requisitos, generar todos los pares candidatos y ordenarlos por probabilidad media de contradiccion para que un LLM o un revisor humano revise primero los mas probables. El modelo esta disenado exactamente para este paso de ordenacion.
- Deteccion de requisitos duplicados: usar el entailment mutuo (minimo en ambas direcciones) para marcar pares que probablemente expresan la misma exigencia con distinta redaccion, antes de consolidar el documento.
- Pre-filtrado en pipelines de validacion de requisitos: integrar el cross-encoder como etapa barata (CPU, 184M parametros) que descarta pares claramente neutrales y reduce el numero de llamadas costosas a un LLM clasificador.
- Analisis de cambios en versiones de especificaciones: comparar requisitos de una version anterior y una nueva para detectar pares que se contradicen tras una modificacion, ordenando los candidatos por probabilidad.
- Investigacion academica en ingenieria de requisitos: servir de baseline reproducible para experimentos de deteccion de conflictos y duplicados, con datos y metodologia documentados en la model card.
- Prototipos de asistencia a analistas: herramienta interna que resalta pares sospechosos en una revision de requisitos, dejando la decision final al analista (el modelo no decide por si solo).
- Evaluacion comparativa de metodos: usar la senal NLI como alternativa a la similitud coseno (que en el benchmark del autor obtiene AP 0.38 frente a 0.81 del modelo) en estudios sobre tecnicas de matching de requisitos.

## Benchmarks y rendimiento

Resultados del benchmark v2 del propio proyecto (conjunto pequeno, etiquetas estrictas), segun la model card:

| Metrica | v2 epoca 1 | Similitud coseno |
|---|---|---|
| Average precision ordenando conflictos etiquetados (held-out) | 0.81 | 0.38 |
| Conflictos held-out con score > 0.5 | 9 de 10 | no disponible |
| Precision sobre pares marcados | 43% (21 pares) | no disponible |
| Duplicados (entailment mutuo), dev AUC/AP | 0.93 / 0.81 | no disponible |
| Duplicados (entailment mutuo), held-out AUC/AP | 0.94 / 0.63 | no disponible |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (184M parametros, repo de 0.4 GB); en CPU es viable para lotes moderados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien A100/H100 si se integra en un servicio mayor, aunque el modelo no las necesita.
- Cabe en cualquier GPU consumer y en CPU; la model card muestra uso con device="cpu".
- Opciones de despliegue: sentence-transformers (CrossEncoder), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles; al ser un cross-encoder no encaja en el flujo estandar de vLLM/llama.cpp/Ollama para generacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 160 tokens maximos y 184M parametros se espera baja latencia por par en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nli-req-deberta-v2 | 184.424.451 | 160 tokens de entrenamiento | NLI de requisitos (3 clases) | apache-2.0 | Hugging Face, 30 descargas |
| cross-encoder/nli-deberta-v3-base | no disponible en la informacion | no disponible | NLI generico (3 clases) | no disponible en la informacion | Hugging Face (modelo base) |
| Similitud coseno con embeddings | no disponible | no disponible | Matching por similitud | no disponible | Amplia |

La comparativa detallada con alternativas especializadas en requisitos no esta disponible en la informacion proporcionada. El unico contraste cuantitativo documentado es frente a similitud coseno en el benchmark del autor (AP 0.81 frente a 0.38).

## Limitaciones y advertencias

- No es un detector de dependencias: ningun score separa pares del tipo "A depende de B".
- No es un filtro fiable: aproximadamente la mitad de sus marcas de alta contradiccion no son conflictos etiquetados (43% de precision en el benchmark del autor).
- Conjunto etiquetado muy pequeno: un solo conflicto mueve una cifra held-out unos 10 puntos.
- Fugas entre splits: diez IDs de requisitos aparecen tanto en las etiquetas de dev como en las de held-out, lo que puede inflar las metricas.
- Solo ingles y frases cortas de requisitos (6-45 palabras); no se ha validado en textos largos ni en otros idiomas.
- Procedencia de datos parcialmente desconocida: el dataset FR_NFR_Dataset.xlsx no tiene origen ni licencia registrados, lo que introduce incertidumbre sobre el uso comercial aunque la licencia del modelo sea Apache 2.0.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si de falsos positivos y falsos negativos en la clasificacion.
- No debe usarse como decision automatica de conflictos: su proposito declarado es ordenar candidatos para revision posterior.
- Modelo de proyecto academico con muy poca adopcion (30 descargas, 0 likes); sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Parth2904/nli-req-deberta-v2
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-base
- Dataset de requisitos citado (FR_NFR_Dataset.xlsx): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo del proyecto: no disponibles en la informacion proporcionada
