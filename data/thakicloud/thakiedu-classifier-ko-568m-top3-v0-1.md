# ThakiCloud/ThakiEdu-Classifier-KO-568M-Top3-v0.1

## Resumen

ThakiEdu-Classifier-KO-568M-Top3-v0.1 es un clasificador de texto encoder basado en el backbone `BAAI/bge-m3` (aproximadamente 568 millones de parámetros) afinado por ThakiCloud para una tarea muy concreta: leer un documento administrativo en coreano y recomendar las 3 áreas departamentales candidatas mas probables entre un conjunto cerrado de 11 categorias. La salida es un vector de 11 logits, uno por departamento (공공행정, 과학기술, 국토관리, 기타, 농축수산, 문화관광, 법률, 사회복지, 산업고용, 식품건강, 환경기상), pensado como apoyo a la decision humana y no como enrutador automatico.

El modelo se publica como "research preview" con una evaluacion pre-registrada sobre un holdout sellado de 1.000 documentos: la respuesta correcta aparece en el top-3 en el 98,3% de los casos (media de 3 semillas), pero el top-1 solo acierta el 87,4% y el macro F1 se queda en 0,684. El propio autor advierte que esas cifras estan por debajo del umbral para asignacion automatica, de modo que su uso previsto es la recomendacion asistida con revision humana.

Es relevante ahora porque ejemplifica una tendencia practica: reutilizar un encoder multilingue grande y bien entrenado (bge-m3) como base para clasificacion de dominio muy especifico con pocos recursos, publicando pesos en safetensors y ONNX FP32 para inferencia en CPU, con manifiesto de integridad y cifras de evaluacion agregadas. La licencia es MIT, aunque los datos de entrenamiento originales (AI Hub) no son redistribuibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, backbone `BAAI/bge-m3`) con cabeza de clasificacion de 11 logits |
| Parametros totales | 567.766.027 (segun safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX). Se probo INT8 ONNX pero no se publica (no supero el umbral pre-registrado) |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), ONNX FP32 (`onnx/model_fp32.onnx` + `onnx/model_fp32.onnx_data`) |
| Etiquetas | 11 clases; orden de `labels.json` = indice de logit = `config.id2label` |
| Tamano del repositorio | 4,6 GB |
| Libreria | transformers (`AutoModelForSequenceClassification`) |
| Pipeline | text-classification |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de `BAAI/bge-m3`, un encoder XLM-RoBERTa de tipo base-large con unos 568M de parametros, y anade una cabeza de clasificacion lineal que proyecta la representacion del token de clasificacion a 11 logits. La entrada sigue el formato de entrenamiento `"[문서 제목] {title}\n[문서 본문] {body}"`, truncada a 512 tokens. El `config.json` original guardaba etiquetas genericas `LABEL_i`; el autor las sustituyo por los nombres coreanos de departamento sin modificar los pesos.

El ajuste fino se realizo con una receta fija y pre-registrada: entropia cruzada con ponderacion sqrt, 2 epocas, learning rate 2e-5, batch de 32 y longitud maxima de 512, sobre 51.456 documentos de entrenamiento. Se entrenaron tres semillas (42, 7 y 123) y se publica el checkpoint de la semilla 42, fijada antes del entrenamiento. Los datos proceden de AI Hub (행정 문서 대상 기계독해 데이터, 569), campo document-class, un unico origen publico; el autor declara que no se midio la generalizacion a otras instituciones, anos o tipos documentales. No se menciona RLHF ni DPO: es un ajuste supervisado de clasificacion. La validacion se hizo sobre un holdout sellado de 1.000 documentos separado del entrenamiento.

## Capacidades

- Clasificacion de documentos administrativos coreanos en 11 areas departamentales.
- Recomendacion top-3: devuelve los tres logits mas altos como candidatos para eleccion humana.
- Inferencia en CPU mediante ONNX FP32 (onnxruntime + tokenizers), sin necesidad de GPU.
- Inferencia en GPU/CPU via PyTorch con `transformers`.
- Entrada estructurada titulo + cuerpo, hasta 512 tokens.
- No soporta tool calling ni function calling.
- No es un modelo generativo: no produce texto, razonamiento multi-paso ni agentes.
- No dispone de vision, audio ni modo thinking.
- Capacidad multilingue limitada al coreano en la practica (el backbone es multilingue, pero el ajuste es solo en coreano).

## Casos de uso

- Triaje de solicitudes ciudadanas: el modelo lee la solicitud y propone tres departamentos candidatos para que un funcionario confirme la asignacion, aprovechando el 98,3% de top-3 en el holdout.
- Enrutamiento asistido en mesas de entrada de documentos: se integra como paso previo a la revision humana, mostrando los tres logits mas altos como sugerencia y evitando la asignacion automatica.
- Clasificacion por lotes en CPU: con ONNX FP32 y latencia p50 de 422 ms por documento (batch 1, 4 hilos), permite procesar volumenes moderados en servidores sin GPU.
- Analitica y etiquetado de archivos administrativos historicos: util para pre-etiquetar corpus y reducir el esfuerzo de anotacion manual, siempre con revision posterior.
- Filtrado previo en sistemas de gestion documental: descarta o agrupa documentos por area antes de pasarlos a pipelines mas costosos.
- Prototipado de asistentes internos de derivacion: sirve como componente de recomendacion en herramientas de back-office para administraciones coreanas, con la advertencia de que el top-1 no es fiable para automatizacion.
- Evaluacion comparativa de clasificadores de dominio en investigacion: el modelo publica cifras por departamento y manifiesto de integridad, util como baseline reproducible.

## Benchmarks y rendimiento

Holdout sellado de 1.000 documentos; media de 3 semillas y checkpoint publicado (semilla 42).

| Metrica | Media 3 semillas | Semilla 42 publicada |
|---|---|---|
| Top-3 accuracy (umbral >= 0,98) | 0,9833 (0,980 / 0,987 / 0,983) | 0,980 |
| Top-1 accuracy | 0,8743 | 0,886 |
| Macro F1 | 0,6839 | 0,7032 |
| ONNX FP32: top-3 / concordancia top-1 con PyTorch (umbral >= 0,98 / >= 0,99) | no disponible | 0,980 / 1,000 |
| ONNX INT8: top-3 / concordancia (no publicado) | no disponible | 0,979 / 0,988 |
| Latencia CPU, batch 1, 4 hilos, p50 / p95 | no disponible | FP32 422 / 669 ms (INT8 153 / 270 ms) |

Rendimiento por departamento (semilla 42; n = documentos en holdout):

| Departamento | n | Top-1 | Top-3 | Media 3 semillas top-1 | Media 3 semillas top-3 |
|---|---|---|---|---|---|
| 공공행정 | 465 | 0,929 | 0,991 | 0,915 | 0,995 |
| 식품건강 | 167 | 0,904 | 0,976 | 0,924 | 0,982 |
| 사회복지 | 163 | 0,841 | 1,000 | 0,814 | 0,996 |
| 기타 | 62 | 0,823 | 0,984 | 0,812 | 0,984 |
| 법률 | 49 | 0,918 | 0,980 | 0,925 | 0,973 |
| 국토관리 | 31 | 0,677 | 0,774 | 0,656 | 0,839 |
| 환경기상 | 22 | 0,864 | 0,955 | 0,818 | 0,924 |
| 문화관광 | 21 | 0,762 | 0,952 | 0,683 | 0,968 |
| 농축수산 | 15 | 0,867 | 1,000 | 0,822 | 1,000 |
| 산업고용 | 5 | 0,200 | 0,800 | 0,200 | 0,800 |
| 과학기술 | 0 | no medido | no medido | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,3 GB solo para pesos (568M x 4 bytes), mas activaciones y overhead; en la practica cabe en GPU consumer de 8 GB o mas.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060/4060, RTX 4090, A100, H100). El modelo es pequeno y no requiere GPU de datacenter.
- Cabe en GPU consumer: si, en todas las RTX con 8 GB o mas; tambien en CPU.
- Despliegue en CPU: ONNX FP32 con onnxruntime y tokenizers (sin PyTorch), latencia p50 de 422 ms y p95 de 669 ms por documento (batch 1, 4 hilos).
- Despliegue en GPU: `transformers` con `AutoModelForSequenceClassification`; compatible con text-embeddings-inference y endpoints compatibles.
- Opciones de despliegue adicionales (vLLM, llama.cpp, Ollama, TGI): no disponibles para este modelo (no es generativo; vLLM y llama.cpp no aplican).
- Throughput: no se publica una cifra de documentos por segundo; solo latencias individuales en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiEdu-Classifier-KO-568M-Top3-v0.1 | 567,8M | 512 tokens | Clasificacion top-3 de documentos administrativos coreanos (11 clases) | MIT | Hugging Face |
| BAAI/bge-m3 (modelo base) | ~568M | hasta 8.192 tokens (segun el modelo base) | Embeddings multilingues, retrieval | MIT | Hugging Face |
| Clasificador XLM-RoBERTa base generico | ~278M | 512 tokens | Clasificacion de texto multilingue | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a alternativas especificas de clasificacion de documentos administrativos coreanos en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para enrutamiento automatico: top-1 de 0,874 y macro F1 de 0,684, por debajo del umbral fijado por el autor.
- Departamentos minoritarios debiles o no medidos: 국토관리 top-3 de 0,774 (semilla 42), 산업고용 top-1 de 0,20 con n = 5, y 과학기술 sin ningun documento en el holdout (precision desconocida). La semilla publicada predijo 과학기술 para 8 documentos del holdout que pertenecian a otros departamentos.
- Un unico origen de datos (un dataset publico de AI Hub): no se midio la generalizacion a otras instituciones, anos o tipos documentales, como quejas ciudadanas redactadas por el publico.
- El top-3 de ONNX FP32 queda exactamente en el umbral (0,980; un documento de diferencia sobre 1.000).
- Las cifras por departamento con n pequeno fluctuan entre semillas.
- La taxonomia de 11 clases corresponde a las clases del dataset, no al organigrama de ninguna organizacion concreta.
- Entradas atipicas (avisos muy cortos, texto informal) derivan hacia 기타; en una prueba informal el departamento correcto a veces no aparecia en el top-3.
- Los datos de entrenamiento (AI Hub) no son redistribuibles y su uso queda restringido al solicitante; el repositorio solo contiene pesos y cifras agregadas.
- Riesgo de alucinacion: al ser un clasificador no genera texto, pero puede asignar con alta confianza una clase incorrecta, especialmente en clases minoritarias; requiere revision humana.
- Licencia MIT sobre los pesos, con la salvedad de que los derechos del modelo base pertenecen a sus autores originales y los datos de AI Hub tienen restricciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-Classifier-KO-568M-Top3-v0.1
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/ThakiEdu-Classifier-KO-568M-Top3-v0.1/blob/main/MODEL_CARD.ko.md
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Ejemplo de inferencia ONNX: https://huggingface.co/ThakiCloud/ThakiEdu-Classifier-KO-568M-Top3-v0.1/blob/main/examples/infer_onnx.py
- Manifiesto de integridad: https://huggingface.co/ThakiCloud/ThakiEdu-Classifier-KO-568M-Top3-v0.1/blob/main/release_manifest.json
- Resumen de evaluacion del holdout: https://huggingface.co/ThakiCloud/ThakiEdu-Classifier-KO-568M-Top3-v0.1/blob/main/eval/holdout_summary.json
- Dataset de origen (AI Hub, acceso restringido): https://www.aihub.or.kr/
