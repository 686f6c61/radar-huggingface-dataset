# Qucy/phoenix-glide-2b

## Resumen
Phoenix GLiDE 2B es un fine-tune de pesos completos del modelo de decisión GLiDE 2B de Fastino, publicado por el usuario Qucy bajo licencia Apache 2.0. No es un modelo generativo: es un modelo de decisión tipada que, dado un estado (texto o JSON) y un conjunto de preguntas con opciones nombradas, devuelve probabilidades sobre cada opción en una única pasada hacia delante, sin generar tokens. Su propósito concreto es la evaluación de vigilancia sintética de comunicaciones ("Phoenix"): puntuar si un mensaje debe marcarse para revisión humana y asignarle una categoría de riesgo dentro de una taxonomía acordada de 29 categorías.

El checkpoint tiene 1.881.825.088 parámetros (1,88 B), de los cuales 509 M corresponden a embeddings de tokens y 0,52 M a la cabeza de lectura de decisión de 255 vías. El repositorio ocupa 3,8 GB en safetensors en bf16. La arquitectura declarada en los metadatos es `qwen3_5` con capas de atención lineal (el model card menciona kernels de `flash-linear-attention`), aunque el pipeline del Hub aparece como `image-text-to-text`; el propio model card aclara que el modelo no tiene codificador de visión y rechaza peticiones con imágenes.

Su relevancia práctica radica en el formato de salida: probabilidades calibradas por opción, contexto de hasta 40.000 tokens por pregunta y una API Python más un servidor HTTP compatible con el formato System One (`POST /v1/systemone`). Está pensado como apoyo a revisión humana, no como clasificador autónomo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `qwen3_5` con capas de atención lineal (familia GLiDE de Fastino); sin codificador de visión |
| Parametros totales | 1.881.825.088 (1,88 B), de los cuales 509 M son embeddings de tokens y 0,52 M la cabeza de decisión de 255 vías |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Hasta 40.000 tokens por prompt de pregunta (estado, pregunta y opciones) por defecto |
| Tipos de cuantizacion | No disponible (el checkpoint publicado está en bf16; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (la ficha del Hub no declara idiomas; el model card no los especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 3,78 GB en disco) |

## Arquitectura y entrenamiento
GLiDE 2B es un modelo de decisión tipada: en lugar de generar texto, lee un estado (cadena o cualquier valor JSON) junto con una o varias preguntas y produce una distribución de probabilidad sobre hasta 255 opciones nombradas mediante una cabeza de lectura dedicada. Admite tres tipos de pregunta: `choice` (una entre hasta 255 opciones), `noul` (sí/no, devuelve P(sí)) y `score` (niveles ordenados). Todas las preguntas de una petición, y de peticiones concurrentes, se puntúan juntas en micro-lotes con una sola pasada hacia delante por pregunta.

La arquitectura combina capas de atención estándar con capas de atención lineal; el model card recomienda instalar `flash-linear-attention==0.5.2` para obtener kernels rápidos, y advierte de que sin ese paquete `transformers` recurre a una implementación PyTorch mucho más lenta que no formó parte de la validación. El fine-tune de Phoenix se entrenó sobre `fastino/GLiDE-2B` para la tarea de vigilancia sintética de comunicaciones; el model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Los datos de evaluación proceden de 3.926 mensajes sintéticos reservados (1.979 etiquetados como alerta y 1.947 como no alerta), con un corte de alerta congelado seleccionado sobre una muestra de validación separada de 512 mensajes.

## Capacidades
- Decisión tipada con tres tipos de pregunta: `choice` (hasta 255 opciones nombradas), `noul` (sí/no con P(sí)) y `score` (niveles ordenados con nivel esperado).
- Probabilidades explícitas para cada opción, leídas de la cabeza de decisión de 255 vías; no se genera texto en ningún caso.
- Una pasada hacia delante por pregunta, con puntuación conjunta en micro-lotes de todas las preguntas de una petición y de peticiones concurrentes.
- Entrada de estado en texto plano o en cualquier valor JSON (por ejemplo, un objeto con campos de ticket y nivel de cliente).
- Contexto largo: hasta 40.000 tokens por prompt de pregunta (estado, pregunta y opciones).
- Clasificación de riesgo en una taxonomía de 29 categorías para la tarea Phoenix, con puntuación de alerta y selección de categoría top-1.
- Interfaces: API Python (`Glide.from_pretrained`, `model.decide`, `model.decide_batch`) y servidor HTTP con formato System One (`POST /v1/systemone`, `GET /health`).
- Sin capacidades de visión: las peticiones con imágenes se rechazan.
- No dispone de tool calling, generación de código ni modo de razonamiento extendido, al no ser un modelo generativo.

## Casos de uso
- Moderación de comunicaciones con revisión humana: el modelo puntúa cada mensaje con una probabilidad de alerta y una categoría de riesgo de las 29 de la taxonomía; con el corte congelado en validación (score ≥ 0,9576) detectó 1.296 de 1.332 alertas de alta severidad (97,3 %) con 7 falsos positivos sobre 3.926 mensajes sintéticos. Es adecuado porque devuelve probabilidades calibradas en lugar de texto libre, lo que permite fijar umbrales operativos y auditar decisiones.
- Enrutado de tickets de soporte: a partir de un estado JSON con el texto del ticket y el nivel del cliente, se pueden lanzar en una sola petición preguntas `choice` de intención, `noul` de escalado y `score` de prioridad; el ejemplo del model card muestra la salida con probabilidades por opción (intención `refund` con 0,927, urgencia 0,808, prioridad nivel 2 con 0,894). Es adecuado porque agrupa varias decisiones en una pasada y evita coste de generación.
- Triaje de alertas en pipelines de seguridad: el modelo actúa como primera etapa que descarta mensajes con probabilidad baja y escala los de alta severidad a analistas; con el corte ajustado a 100 % de recuerdo en alta severidad detectó 1.332 de 1.332 con 55 falsos positivos, lo que permite elegir el punto de operación según la capacidad del equipo de revisión.
- Clasificación de documentos estructurados: al aceptar cualquier valor JSON como estado, puede recibir registros de formularios, logs o metadatos y responder preguntas de elección o escala sobre ellos, integrándose en procesos batch mediante `decide_batch`.
- Evaluación de calidad y etiquetado asistido: con 80,0 % de precisión top-1 en categoría de riesgo sobre 1.979 alertas etiquetadas, sirve para preetiquetar conjuntos y priorizar la revisión humana en tareas de anotación.
- Servicio interno de decisiones vía HTTP: el servidor System One (`POST /v1/systemone`) permite exponer el modelo a otros sistemas sin integrar la librería Python, con carga en el arranque y comprobación de disponibilidad en `GET /health`.
- Análisis de conversaciones multi-turno con contexto largo: su ventana de hasta 40.000 tokens por pregunta permite incluir historiales extensos o varios documentos como estado antes de formular la decisión.

## Benchmarks y rendimiento
Los únicos resultados publicados corresponden a la evaluación Phoenix sobre 3.926 mensajes sintéticos reservados (1.979 alertas, 1.947 no alertas; 1.332 alertas de severidad 5 y 6). El corte de alerta se congeló sobre una muestra de validación separada de 512 mensajes.

| Punto de operacion | Alertas de alta severidad detectadas | Falsos positivos |
|---|---:|---:|
| Corte congelado en validacion (score ≥ 0,9576, redondeado) | 1.296 / 1.332 (97,3 %) | 7 |
| Recuerdo del 97 % emparejado en el conjunto de test | 1.293 / 1.332 (97,1 %) | 6 |
| Recuerdo del 100 % emparejado en el conjunto de test | 1.332 / 1.332 (100 %) | 55 |

La precisión top-1 en categoría de riesgo fue del 80,0 % (1.583 de 1.979 alertas etiquetadas). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y no procede compararlos con modelos generativos porque la tarea y el formato de salida son distintos.

## Requisitos de hardware
- Memoria en GPU: 3,76 GB tras la carga en bf16; pico de 5,11 GB con las peticiones mixtas de la prueba de latencia del model card.
- GPU probada: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), con tiempo de carga de 5 s desde almacenamiento en red.
- Cabe en GPU de consumo: con 3,76 GB de pesos en bf16 y un pico de 5,11 GB, entra en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070); no se documentan pruebas en esas tarjetas.
- Despliegue: API Python con el paquete `glide` incluido en el repositorio (hay que ejecutar desde el directorio del repo o añadirlo a `PYTHONPATH`) y servidor HTTP con `uvicorn glide.server:app` o `python -m glide.server`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Entorno validado: Python 3.12, `torch==2.14.0` (ruedas CUDA 13.0), `triton==3.8.0`, `transformers==5.17.0` y, opcional pero recomendado, `flash-linear-attention==0.5.2`. Sin ese paquete, `transformers` usa una ruta PyTorch mucho más lenta que no se validó.
- Latencia y throughput: no se publican cifras numéricas de latencia ni de tokens por segundo; el model card solo indica que la prueba de latencia usa peticiones mixtas y que la carga de pesos se copia tensor a tensor para mantener bajo el uso de memoria de host.

## Comparativa con modelos similares
No hay en la información disponible datos de modelos comparables de la misma categoría (modelos de decisión tipada con salida probabilística). Como referencia estructural, el modelo base es `fastino/GLiDE-2B`, del que este checkpoint es un fine-tune de pesos completos; el model card no publica una comparación numérica frente a él ni frente a clasificadores alternativos.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qucy/phoenix-glide-2b | 1,88 B | 40.000 tokens por pregunta | Decision tipada (choice/noul/score) y clasificacion de riesgo en 29 categorias | Apache 2.0 | Hugging Face, 34 descargas, 0 likes |
| fastino/GLiDE-2B | 1,88 B (modelo base) | 40.000 tokens por pregunta (segun el model card adaptado) | Decision tipada generica | No disponible en la informacion | Hugging Face |
| Otros clasificadores o LLM generativos | No disponible | No disponible | Clasificacion generativa o supervisada | No disponible | No disponible |

## Limitaciones y advertencias
- Los resultados de evaluación proceden de mensajes sintéticos; el propio model card advierte de que los cortes emparejados describen el compromiso en ese conjunto de test sintético y de que, para un despliegue nuevo, debe elegirse un corte sobre una muestra de validación etiquetada separada.
- El modelo está diseñado para apoyar la revisión humana, no para sustituirla; no debe usarse como clasificador autónomo en decisiones con consecuencias.
- La precisión top-1 en categoría de riesgo es del 80,0 %, de modo que aproximadamente una de cada cinco alertas recibe una categoría incorrecta.
- No dispone de codificador de visión: cualquier petición con imágenes se rechaza, pese a que el pipeline del Hub figure como `image-text-to-text`.
- No se declaran idiomas soportados en la ficha del Hub ni en el model card; no hay garantía documentada de rendimiento multilingüe.
- Sin `flash-linear-attention` instalado, la inferencia cae a una implementación PyTorch mucho más lenta que no formó parte de la validación; el aviso sobre `causal_conv1d` ausente es esperado en el entorno validado.
- El paquete `glide` no se distribuye por separado: vive en la raíz del repositorio y requiere ejecutar desde ese directorio o ajustar `PYTHONPATH`.
- El repositorio tiene pocas descargas (34) y ningún like, y el checkpoint se publicó en diciembre de 2026; se trata de un fine-tune de terceros sobre el modelo de Fastino, no de un modelo oficial del autor original.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos de licencia, pero no se documentan cláusulas adicionales específicas de la tarea de vigilancia ni requisitos de cumplimiento normativo para su uso en comunicaciones reales.
- No se documentan sesgos conocidos ni tasas de alucinación; al no generar texto, el riesgo de alucinación se traslada a la calibración de las probabilidades y a la selección de umbrales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Qucy/phoenix-glide-2b
- Modelo base: https://huggingface.co/fastino/GLiDE-2B
