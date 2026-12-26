# tysirai/MedGemma-4B-ZeroShot-Brain

## Resumen

`tysirai/MedGemma-4B-ZeroShot-Brain` es un paquete de inferencia alojado (hosted) publicado por TysirAI que envuelve `google/medgemma-4b-it` para clasificación multiclase zero-shot de tipo de tumor cerebral en cortes de resonancia magnética (IRM) del conjunto Figshare. No es un modelo entrenado desde cero: el grafo carga los pesos originales de MedGemma 4B desde el repositorio de Google en el commit `290cda5eeccbee130f987c4ad74a59ae6f196408` y expone una interfaz de imagen de entrada a probabilidades por clase.

La tarea se resuelve sin generar texto: se puntúa la probabilidad del token correspondiente a cada letra de opción (A/B/C) en la primera posición de respuesta y se aplica softmax sobre las tres opciones, con pesos en bfloat16 y el preprocesador del modelo reescalando cada corte a 896 × 896 píxeles. Las etiquetas evaluadas son meningioma, glioma y tumor pituitario.

Su relevancia es acotada pero clara para evaluar pipelines médicos zero-shot sobre modelos de visión-lenguaje de tamaño medio (4B): describe de forma reproducible el prompt y la regla de decisión, y separa explícitamente el código (Apache-2.0) de los pesos (términos de uso de Health AI Developer Foundations). Con 0 descargas y 0 likes en el momento de la consulta, es una publicación recién creada (26 de diciembre de 2026), de uso exclusivamente de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (vision-language model) derivado de `google/medgemma-4b-it`; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 4B (segun el identificador del modelo base `medgemma-4b-it`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la fidelidad documentada se midio con pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | pesos: Health AI Developer Foundations terms of use; codigo: Apache-2.0 (transformers) |
| Formato de pesos | safetensors en el repo de origen; los pesos no se copian, se cargan desde `google/medgemma-4b-it` |
| Entrada | `images` (tipo `image`), reescalado a 896 x 896 |
| Salida | `cls:probs`, Tensor(B, K) con probabilidades por clase |
| Tarea | `medical/classification/multiclass` |
| Version | v1 |

## Arquitectura y entrenamiento

El modelo es un envoltorio de inferencia (`kind: hosted`, librería `tysirai`) sobre el VLM `google/medgemma-4b-it`. La entrada es una imagen; el procesador del modelo base redimensiona cada corte a 896 × 896; la salida no es texto generado, sino un vector de probabilidades `cls:probs` de forma Tensor(B, K), obtenido mediante `vlm.ChoiceScore@1`: se toma la probabilidad del token de respuesta de cada opción en el primer paso de decodificación y se normaliza con softmax sobre las tres opciones.

El prompt es fijo: mensaje de sistema «You are an expert radiologist.», pregunta «What type of brain tumor does this MRI slice show?» y opciones A. meningioma, B. glioma, C. pituitary tumor, con la instrucción «Answer with the letter of the correct option only.». Según la model card, el prompt se fijó antes de ver cualquier puntuación sobre Figshare.

Los pesos proceden del preentrenamiento de MedGemma por parte de Google sobre datos médicos públicos y privados de-identificados. La model card indica que el README del repositorio de origen no enumera ningún conjunto de resonancia magnética cerebral y que parte de los datos de entrenamiento no es pública, por lo que no se sabe si los cortes de Figshare estuvieron incluidos en el entrenamiento. No se documenta en la información disponible si hubo fases de RLHF, DPO ni detalles de número de tokens.

## Capacidades

- Clasificación multiclase de imagen médica en modo zero-shot: tipo de tumor cerebral entre meningioma, glioma y tumor pituitario.
- Puntuación por opciones (choice scoring) sobre tokens de letra, sin generación de texto libre.
- Procesamiento de cortes individuales de IRM a 896 × 896 píxeles.
- Inferencia por lotes: la salida tiene dimensión de batch (Tensor(B, K)).
- Hereda las capacidades del VLM base `google/medgemma-4b-it` (visión-lenguaje médico), aunque este paquete solo expone la tarea de clasificación.
- No se documenta soporte de tool calling, agentes, modo thinking, audio ni capacidades multilingües en la información disponible.

## Casos de uso

- Clasificación exploratoria de IRM cerebral en investigación: el modelo pregunta directamente por el tipo de tumor con opciones cerradas y devuelve probabilidades normalizadas, lo que permite ordenar los cortes por confianza sin ninguna fase de ajuste.
- Triaje de datasets de imagen médica: aplicar `cls:probs` sobre lotes completos de cortes para separar casos de glioma, meningioma y tumor pituitario antes de una revisión manual, usando el umbral de probabilidad como filtro.
- Validación de pipelines VLM zero-shot: el prompt y la regla de decisión (`ChoiceScore@1`, bfloat16) están fijados de antemano, lo que permite comparar resultados entre librerías y dispositivos.
- Integración en notebooks de evaluación con la API de TysirAI: `tysirai.load("hf://tysirai/MedGemma-4B-ZeroShot-Brain@v1")` y una llamada `model(images=images)` devuelven `cls:probs`, simplificando el prototipado rápido.
- Investigación sobre sesgo de modelos médicos: al disponer de probabilidades por clase en lugar de una respuesta única, es posible estudiar calibración y confusión entre clases tumorales.
- Referencia de fidelidad en entornos de desarrollo: la card publica tolerancias (`atol 0.02`, `rtol 0`) para el output `cls:probs`, útiles para comprobar replicabilidad entre versiones de hardware y librerías.
- Estudio de fuga de datos en preentrenamiento médico: la documentación deja explícito el desconocimiento sobre si Figshare está en los datos de entrenamiento, lo que lo convierte en un caso de estudio para evaluar contaminación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Este modelo concreto no reporta puntuaciones de MMLU, HumanEval, GSM8K ni ninguna métrica de exactitud o F1 sobre el conjunto Figshare.

## Requisitos de hardware

- Los pesos se describen como de 4B parámetros en bfloat16; la card no publica cifras de VRAM medidas.
- Se indica que las salidas de fidelidad se generaron en una NVIDIA L4, por lo que esa GPU es una referencia conocida y funcional para el flujo documentado.
- No se documentan recomendaciones de A100, H100 ni RTX 4090, ni si el modelo cabe en GPU de consumo; no disponible.
- Los tipos de cuantización disponibles no están documentados, por lo que no se puede confirmar un tamaño reducido para GPU de consumo.
- Opciones de despliegue: la API de TysirAI (`tysirai.load`) y el procesador/librería de transformers; no se documenta integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Aval del autor: un VLM puede puntuar de forma distinta en otro dispositivo o versión de librería.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MedGemma-4B-ZeroShot-Brain (este modelo) | 4B (base) | no disponible | Clasificacion multiclase de tipo de tumor en IRM | Health AI Developer Foundations terms of use | Hosted via TysirAI; pesos en `google/medgemma-4b-it` |
| google/medgemma-4b-it (modelo base) | 4B | no disponible | VLM medico general (generacion visual-textual) | Health AI Developer Foundations terms of use | Hugging Face, commit `290cda5eeccb` |
| MedGemma de mayor tamano (variante 27B referenciada en el informe tecnico) | no disponible | no disponible | VLM medico | Health AI Developer Foundations terms of use | no disponible |
| Otros VLM medicos de 3B-8B | no disponible | no disponible | Vision-lenguaje / clasificacion | no disponible | no disponible |

Las cifras de rendimiento comparado no están disponibles en la información proporcionada; la única diferencia documentada frente al modelo base es que este paquete restringe la salida a tres probabilidades de clase sin generación de texto.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; la propia card advierte «Research use only; not for diagnosis». No debe emplearse en diagnóstico clínico.
- Restricciones de licencia: los pesos están bajo Health AI Developer Foundations terms of use, no son open source ni de uso comercial libre; el código es Apache-2.0.
- Riesgo de alucinación derivado del VLM subyacente: aunque se puntúan letras de opción, `cls:probs` puede asignar alta confianza a una clase incorrecta.
- Desconocimiento sobre contaminación: no se sabe si los cortes de Figshare estuvieron en los datos de preentrenamiento, lo que puede inflar aparentemente el rendimiento y no se ha publicado ninguna métrica.
- No se documentan sesgos demográficos, de sesgo de adquisición (equipo, protocolo de IRM) ni de población de entrenamiento.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- Reproducibilidad limitada: los resultados dependen del dispositivo y de la versión de librería; la fidelidad documentada usa tolerancia `atol 0.02` con `rtol 0` sobre `cls:probs`.
- Modelo recién publicado (26 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia de la comunidad sobre su comportamiento en producción.
- Dependencia de un repositorio externo: los pesos se cargan desde `google/medgemma-4b-it` en un commit concreto; si ese repositorio cambia o se retira, la carga puede fallar.
- Repo de 0.0 GB porque los pesos no se copian en este paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MedGemma-4B-ZeroShot-Brain
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Commit de los pesos: https://huggingface.co/google/medgemma-4b-it/tree/290cda5eeccbee130f987c4ad74a59ae6f196408
- Paper: Sellergren et al., «MedGemma Technical Report», arXiv:2507.05201 (2025): https://arxiv.org/abs/2507.05201
- Licencia de pesos: Health AI Developer Foundations terms of use (referenciada en la model card)
