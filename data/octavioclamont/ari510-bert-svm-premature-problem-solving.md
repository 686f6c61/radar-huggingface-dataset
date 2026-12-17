# OctavioClamont/ari510-bert-svm-premature-problem-solving

## Resumen

`ari510-bert-svm-premature-problem-solving` es un clasificador de texto binario publicado por el usuario OctavioClamont que detecta si una respuesta de un orientador (counselor) incurre en "resolucion prematura de problemas" (premature problem-solving) dado un contexto previo del cliente. No es un modelo generativo ni un transformer entrenado de extremo a extremo: es un pipeline de dos etapas que combina un extractor de caracteristicas congelado (`bert-base-uncased`) con un SVM lineal de scikit-learn entrenado sobre los embeddings `[CLS]` de 768 dimensiones.

El artefacto distribuido en el repositorio es unicamente el clasificador serializado (`joyce_svm.joblib`); el encoder BERT no se incluye y debe descargarse aparte de Hugging Face. El modelo se entreno sobre un conjunto muy pequeno de 120 pares contexto-respuesta en ingles, con 30 pares de validacion y 60 de test sin etiquetar.

Su relevancia es acotada: se trata de una reproduccion de un cuaderno de curso (ARI 510, Run 3 de Joyce Mitchual) orientada a benchmarking educativo y evaluacion de tecnicas de clasificacion con embeddings congelados, no a un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline: BERT congelado (`bert-base-uncased`) como extractor de features + SVM lineal (`sklearn.svm.SVC`, kernel linear, C=1.0) |
| Parametros totales | Encoder BERT: 110 millones (aproximado, `bert-base-uncased`); SVM: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de tokenizacion sobre el par contexto-respuesta) |
| Tipos de cuantizacion | No disponible (el artefacto es un `.joblib` de scikit-learn; no se distribuyen pesos cuantizados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `joblib` (clasificador SVM serializado); el encoder BERT se carga por separado en formato safetensors/PyTorch desde `bert-base-uncased` |

## Arquitectura y entrenamiento

La arquitectura es un clasificador en cascada. Primero, `bert-base-uncased` se carga con `AutoModel` y `requires_grad = False`, de modo que sus pesos permanecen congelados y no se actualizan durante el entrenamiento. Los pares `(context, response)` se tokenizan con `padding=True`, `truncation=True` y `max_length=512`, con batch size 8, y se extrae la representacion del token `[CLS]` (`last_hidden_state[:, 0, :]`), un vector de 768 dimensiones por ejemplo. Sobre esos vectores se entrena un `SVC` lineal con `C=1.0`, `class_weight="balanced"` y `random_state=42`.

El conjunto de entrenamiento consta de 120 pares (74 de clase 1, 46 de clase 0), con 30 pares de validacion (18 de clase 1, 12 de clase 0) y 60 pares de test sin etiquetas publicas. No se documenta el numero de tokens de entrenamiento (es un clasificador supervisado con etiquetas, no un modelo preentrenado), ni la composicion del dataset mas alla de los recuentos por clase. No se menciona RLHF, DPO ni ningun proceso de ajuste fino del encoder. Las transcripciones originales de counseling estan restringidas al entorno autorizado del curso y no se publican en el repositorio.

## Capacidades

- Clasificacion binaria de texto: predice si una respuesta de orientador es "Premature Problem-Solving" (1) o "Not Premature Problem-Solving" (0).
- Procesamiento de pares contexto-respuesta en ingles con ventana de hasta 512 tokens.
- Inferencia determinista y ligera: requiere una pasada de BERT por ejemplo y una prediccion de SVM.
- No soporta generacion de texto, razonamiento multi-paso, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni uso como agente.
- Capacidad multilingue: no disponible; el encoder es `bert-base-uncased` (vocabulario en ingles) y el dataset es en ingles.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Evaluacion academica de tecnicas de clasificacion: sirve como referencia reproducible para comparar embeddings congelados frente a ajuste fino en tareas de clasificacion de texto corto, dado que el F1 macro de validacion (0.7129) esta documentado y es replicable.
- Analisis de calidad de respuestas en entornos de formacion de orientadores: el clasificador puede marcar respuestas candidatas a resolucion prematura en transcripciones simuladas de practicas, siempre con revision humana posterior.
- Etiquetado asistido de corpus pequenos: puede preclasificar pares contexto-respuesta para priorizar la revision manual en proyectos de anotacion en el dominio del counseling.
- Prototipado de pipelines de NLP con scikit-learn: al ser un `.joblib` combinado con un encoder estandar de Hugging Face, se integra facilmente en cuadernos y scripts de experimentacion.
- Filtrado de datos en investigacion sobre dialogo terapeutico: permite separar respuestas que avanzan demasiado rapido hacia soluciones frente a las que exploran el problema, como paso previo a analisis estadistico.
- Benchmarking de modelos de clasificacion en cursos o competiciones: el repositorio documenta la metrica de test (0.6622) frente a un ground-truth de competicion, lo que facilita comparaciones entre equipos.
- No es adecuado para evaluacion clinica real ni para decisiones sobre pacientes, segun la propia model card.

## Benchmarks y rendimiento

Resultados de validacion (n = 30) reportados en la model card:

| Metrica / Clase | Precision | Recall | F1-Score | Support |
|---|---|---|---|---|
| 0 (Not Premature Problem-Solving) | 0.70 | 0.58 | 0.64 | 12 |
| 1 (Premature Problem-Solving) | 0.75 | 0.83 | 0.79 | 18 |
| Accuracy | — | — | 0.7333 | 30 |
| Macro Average | 0.72 | 0.71 | 0.7129 | 30 |

Matriz de confusion en validacion: `[[7, 5], [3, 15]]`.

Resultados en test completo (n = 60): metrica de 0.6622 (`0.662222`) evaluada contra el ground-truth de competicion `solution.csv`. La model card no especifica que metrica exacta corresponde a ese 0.6622.

La reproduccion coincide con el F1 macro de validacion original de Joyce Mitchual (Run 3) con diferencia 0.00000000. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales, ya que el modelo no es un LLM generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.5-1 GB para `bert-base-uncased` en precision FP32 (110 millones de parametros); el SVM lineal ocupa unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3050, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline BERT+SVM). El despliegue natural es un script de Python con `transformers`, `torch`, `scikit-learn` y `joblib`, tal como muestra la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por la naturaleza del pipeline (una pasada de BERT base y una prediccion SVM), la latencia esperada es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables publicados en la informacion proporcionada. Como referencia estructural, el componente encoder (`bert-base-uncased`) es un modelo estandar de 110 millones de parametros con contexto de 512 tokens y licencia Apache 2.0, ampliamente usado como extractor de features; sin embargo, no se han encontrado en la informacion disponible otros clasificadores especificos de "premature problem-solving" con los que comparar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ari510-bert-svm-premature-problem-solving | BERT base 110M + SVM | 512 tokens | F1 macro 0.7129 (val, n=30); 0.6622 (test, n=60) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No apto para evaluacion clinica: la model card indica explicitamente que es para coursework educativo y benchmarking de NLP.
- Tamano de muestra muy reducido: 120 ejemplos de entrenamiento y 30 de validacion limitan la generalizacion a formulaciones nuevas o estilos de counseling fuera de dominio.
- Riesgo de sobreajuste y de falsos positivos/negativos: la clase 0 tiene recall de 0.58 en validacion, es decir, se escapan aproximadamente 4 de cada 10 casos negativos.
- Sesgos conocidos: no se documentan analisis de sesgo; el dataset proviene de un entorno de curso restringido y en ingles, por lo que puede reflejar sesgos de ese corpus concreto.
- Limitacion de idioma: solo ingles; el encoder `bert-base-uncased` no cubre adecuadamente otros idiomas.
- Limitacion de contexto: 512 tokens para el par contexto-respuesta; conversaciones mas largas se truncan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la propia model card desaconseja explicitamente el uso clinico.
- Caveat de produccion: el repositorio solo contiene `joyce_svm.joblib` (tamano de repo 0.0 GB); es necesario descargar `bert-base-uncased` por separado y mantener la version exacta de scikit-learn y transformers para garantizar compatibilidad del `.joblib`.
- El pipeline no es un LLM: no genera texto, no razona y no debe presentarse como modelo conversacional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OctavioClamont/ari510-bert-svm-premature-problem-solving
- Dataset asociado: https://huggingface.co/datasets/OctavioClamont/Detecting_Premature_Problem_Solving_in_Counseling_Responses
- Encoder base utilizado: https://huggingface.co/bert-base-uncased
- Paper de BERT: https://arxiv.org/abs/1810.04805
