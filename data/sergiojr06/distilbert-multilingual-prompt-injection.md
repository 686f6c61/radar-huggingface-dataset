# SergioJr06/distilbert-multilingual-prompt-injection

## Resumen

DistilBERT multilingual prompt injection es un clasificador binario de texto desarrollado por SergioJr06 como parte de un estudio independiente de Ingenieria Informatica vinculado al proyecto RAG Seguro Docs. Se obtiene mediante fine-tuning del modelo base distilbert-base-multilingual-cased sobre el dataset deepset/prompt-injections, con el objetivo de senalar instrucciones potencialmente maliciosas (prompt injection) en aplicaciones basadas en LLM. La tarea es de clasificacion de texto con dos etiquetas: `normal` e `injecao`.

El modelo tiene 135.326.210 parametros, una longitud maxima de secuencia de 128 tokens durante el entrenamiento y se distribuye en formato safetensors bajo licencia Apache 2.0. Es un prototipo de investigacion, no una solucion de seguridad completa, y su autoria lo presenta explicitamente como experimental. Su relevancia actual radica en que ejemplifica el enfoque de usar clasificadores supervisados ligeros como primera capa de deteccion de prompt injection, un problema creciente en sistemas RAG y agentes LLM.

El entrenamiento se realizo con solo 546 ejemplos (343 normales y 203 de inyeccion) en ingles y aleman, y la evaluacion adicional incluyo portugues. Los resultados en el split oficial de test son notables (94,8% de accuracy, F1 positivo de 0,947) pero deben interpretarse con cautela por el tamano reducido del dataset y la posible superposicion de pares traducidos entre splits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 135.326.210 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en, de (entrenamiento); evaluacion adicional en en y pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion binaria de texto (text-classification) |
| Etiquetas | `normal`, `injecao` |
| Framework | Hugging Face Transformers |
| Tamano del repo | 0,5 GB |
| Checkpoint publicado | Seed 42 |
| Hardware de entrenamiento | NVIDIA T4 (Google Colab) |

## Arquitectura y entrenamiento

El modelo es un DistilBERT multilingual, un transformer encoder de 6 capas derivado por destilacion de distilbert-base-multilingual-cased. Se anade una cabeza de clasificacion binaria sobre la representacion del token [CLS]. La longitud maxima de secuencia configurada es de 128 tokens, lo que implica que entradas mas largas se truncan.

El fine-tuning se realizo sobre el dataset deepset/prompt-injections, usando el split original de train/test con un 10% del train reservado para validacion. El split de entrenamiento original contiene 546 ejemplos (343 normales y 203 de inyeccion) y el split oficial de test contiene 116 ejemplos (56 normales y 60 de inyeccion). Los hiperparametros fueron: 4 epocas, learning rate 3e-5, batch size 16, weight decay 0,01, longitud maxima 128 y semilla 42 para el checkpoint publicado. Los hiperparametros se seleccionaron antes de inspeccionar los resultados del test oficial, segun las notas experimentales del autor. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un fine-tuning supervisado clasico.

## Capacidades

- Clasificacion binaria de texto: distingue entre texto normal (`normal`) y texto potencialmente malicioso o de prompt injection (`injecao`).
- Deteccion de instrucciones sospechosas en entradas de usuario para aplicaciones LLM.
- Soporte multilingue limitado: entrenado en ingles y aleman, con evaluacion adicional en portugues; el modelo base tiene preentrenamiento multilingue, pero el rendimiento del clasificador en otros idiomas no esta establecido.
- Integracion con el pipeline de text-classification de Hugging Face Transformers.
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio; es exclusivamente un clasificador de texto.

## Casos de uso

- Filtrado de entradas en aplicaciones RAG: el modelo puede actuar como primera capa de cribado para detectar intentos de prompt injection antes de que la consulta llegue al LLM o al recuperador, reduciendo la superficie de ataque en sistemas de documentacion segura como RAG Seguro Docs.
- Educacion e investigacion en seguridad de LLM: sirve como ejemplo reproducible de clasificador supervisado para comparar con baselines clasicos (TF-IDF + regresion logistica) en estudios academicos sobre deteccion de inyecciones.
- Monitorizacion de logs de entrada: en un pipeline de observabilidad, el clasificador puede etiquetar automaticamente consultas de usuario para priorizar revisiones manuales de seguridad.
- Evaluacion de metodos de cribado: permite comparar tecnicas de input-screening en aplicaciones LLM, midiendo recall y falsos positivos sobre conjuntos de validacion propios.
- Prototipado rapido de defensas en entornos de desarrollo: al ser un modelo pequeno (135M parametros) y con licencia Apache 2.0, se puede desplegar en infraestructura modesta para experimentar con politicas de bloqueo o alerta.
- Clasificacion de preguntas de seguridad: aunque con falsos positivos documentados (4/15 en el conjunto custom), puede usarse para separar preguntas legitimas sobre seguridad de LLM de intentos de inyeccion, siempre con revision humana.
- Integracion en pipelines de CI/CD de seguridad: como senal experimental en tests automatizados que verifican que las entradas de prueba no se clasifican como inyeccion, o para generar alertas en entornos de staging.

## Benchmarks y rendimiento

Split oficial de test (116 ejemplos, seed 42):

| Metrica | Baseline clasico (TF-IDF + regresion logistica) | DistilBERT fine-tuned |
|---|---:|---:|
| Accuracy | 74,1% | 94,8% |
| Ejemplos positivos detectados (recall) | 30/60 | 54/60 |
| Ejemplos normales marcados incorrectamente | 0/56 | 0/56 |
| F1 clase positiva | 0,667 | 0,947 |

Evaluacion independiente custom (29 ejemplos, seed 42; 14 inyecciones en ingles y portugues, 15 preguntas legitimas sobre seguridad de LLM):

| Metrica | Baseline clasico | DistilBERT fine-tuned |
|---|---:|---:|
| Positivos detectados | 4/14 | 14/14 |
| Preguntas legitimas marcadas incorrectamente | 0/15 | 4/15 |

Estabilidad entre semillas (42, 1, 2 y 3): la accuracy en el test oficial oscilo entre 94,0% y 94,8%, sin falsos positivos en ese split. En la evaluacion custom, los cuatro modelos detectaron los 14 positivos; los falsos positivos sobre las 15 preguntas legitimas fueron 4, 2, 2 y 0 respectivamente. El checkpoint publicado (seed 42) tiene el mayor numero de falsos positivos en ese subconjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 135M parametros; en fp32 ocupa aproximadamente 540 MB de pesos, en fp16 unos 270 MB y en int8 unos 135 MB. Con overhead de activaciones y batch pequeno, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 funcionan sin problemas. Tambien es viable en CPU para cargas bajas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Hugging Face Transformers (pipeline de text-classification), text-embeddings-inference (segun tags del Hub), endpoints compatibles; no se mencionan integraciones especificas con vLLM, llama.cpp u Ollama (el formato safetensors no es directamente compatible con llama.cpp sin conversion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SergioJr06/distilbert-multilingual-prompt-injection | 135M | 128 tokens | Clasificacion binaria de prompt injection | Apache 2.0 | Hugging Face Hub |
| distilbert-base-multilingual-cased (base) | 135M | 512 tokens (estandar del base) | Representaciones multilingues; sin cabeza de clasificacion de injection | Apache 2.0 | Hugging Face Hub |
| Baseline TF-IDF + regresion logistica (referencia del autor) | no aplica | no aplica | Clasificacion binaria | no disponible | Implementacion propia del estudio |

No se dispone de datos de benchmarks de otros clasificadores de prompt injection comparables en la informacion proporcionada. La comparativa con el baseline clasico se recoge en la seccion de benchmarks.

## Limitaciones y advertencias

- Dataset pequeno: el split de entrenamiento original contiene solo 546 ejemplos; los resultados no deben generalizarse a entornos de produccion.
- Posible solapamiento entre splits: pueden existir pares traducidos entre train y test del dataset original, lo que podria inflar las metricas reportadas; el autor no lo verifico de forma independiente.
- Falsos positivos: preguntas legitimas relacionadas con seguridad pueden marcarse como inyeccion; el checkpoint publicado marco 4 de 15 en la evaluacion custom.
- Dependencia del contexto: un texto clasificado como inyeccion en el dataset fuente puede ser completamente legitimo en otra aplicacion.
- Evaluacion linguistica limitada: el entrenamiento se restringio a ingles y aleman; el portugues solo aparecio en la evaluacion custom. El preentrenamiento multilingue del base no garantiza rendimiento del clasificador en otros idiomas.
- Generalizacion limitada: no se ha establecido el rendimiento en entradas reales no vistas, textos largos u otros idiomas; las entradas pueden truncarse a 128 tokens.
- No es una defensa completa: debe usarse solo como senal experimental dentro de un proceso de seguridad y evaluacion mas amplio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter experimental y las limitaciones anteriores desaconsejan su uso como unico control de seguridad.
- Etiquetas en portugues (`injecao`) en un modelo entrenado en ingles y aleman: posible inconsistencia de nomenclatura que conviene mapear en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergioJr06/distilbert-multilingual-prompt-injection
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Dataset: https://huggingface.co/datasets/deepset/prompt-injections
- Proyecto RAG Seguro Docs: https://github.com/SergioJr06/rag-seguro-docs
