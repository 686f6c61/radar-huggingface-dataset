# Tamarillo/prompt-complexity-router-tiny-en

## Resumen

Tamarillo/prompt-complexity-router-tiny-en (v3) es un clasificador de texto de 32 millones de parametros desarrollado por Tamarillo que estima la complejidad de un prompt en ingles para decidir a que modelo LLM conviene enrutar cada peticion. Se construye sobre el encoder jhu-clsp/ettin-encoder-32m y usa una cabeza de clasificacion de tres clases (fuerte, empate y debil) compatible con la interfaz BERTRouter de lm-sys/RouteLLM, lo que permite sustituir ese router sin modificar codigo.

Su relevancia practica viene de la combinacion de tamano reducido, licencia Apache-2.0 y latencia inferior a 10 ms en CPU: se puede ejecutar en el mismo proceso de un gateway de inferencia, en edge o incluso en navegador via Transformers.js, para decidir entre un modelo frontier y un modelo rapido con presupuesto de coste controlado. La v3 se ha calibrado con destilacion de un ensamble de dos profesores y alcanza 0.805 de ROC-AUC media en las tres suites publicas de evaluacion fuera de distribucion declaradas en la model card, con un contexto de entrenamiento de 2048 tokens sobre un RoPE nativo de 8192.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, backbone jhu-clsp/ettin-encoder-32m) con cabeza de clasificacion de secuencia de 3 clases |
| Parametros totales | 32.032.131 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado a 2048 tokens; RoPE nativo hasta 8192 |
| Tipos de cuantizacion | ONNX Gather-INT8 (q8) y FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX; tambien compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo hereda el backbone jhu-clsp/ettin-encoder-32m (encoder moderno con RoPE) y anade una cabeza de clasificacion en tres etiquetas: 0 (necesita modelo fuerte), 1 (empate o complejidad moderada) y 2 (basta modelo debil). La puntuacion exacta de RouteLLM se obtiene como `1 - (softmax[1] + softmax[2])`, equivalente a `softmax[0]`, y adicionalmente se define una puntuacion continua de complejidad como `softmax[0] + 0.5 * softmax[1]`. Requiere `transformers>=4.48,<5` y no usa `trust_remote_code`.

El entrenamiento de la v3 parte de un calentamiento (warm-start) sobre la v2 y aplica destilacion de un ensamble de dos profesores. Las fuentes de datos listadas en la model card incluyen el corpus propio Tamarillo/prompt-routing-complexity-2026 (3639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts de test fuera de distribucion generados con Phi-4-mini-instruct, en 8 idiomas y 5 estratos de longitud), junto con lmarena-ai/arena-human-preference-140k y 55k, routellm/gpt4_judge_battles, withmartian/routerbench, qwedsacf/competition_math, google-research-datasets/mbpp y FiscalNote/billsum. Para el test fuera de distribucion se separan deliberadamente los generadores de train y test y se incluye una suite "length-inverted" para evitar que el clasificador aprenda a enrutar solo a partir de la longitud del prompt. El umbral de referencia publicado en calibration.json para repartir 50% del presupuesto al modelo fuerte es 0.320.

## Capacidades

- Clasificacion binaria y de tres clases de un prompt en ingles segun la probabilidad de requerir un modelo fuerte.
- Puntuacion continua de complejidad en el rango [0, 1] para umbrales ajustables por presupuesto.
- Interfaz compatible con RouteLLM `BERTRouter` (3 clases, softmax sobre logits, respeto de `model_max_length`).
- Alternativa ligera a nvidia/prompt-task-and-complexity-classifier como `AutoModelForSequenceClassification` estandar.
- Ejecucion en navegador via Transformers.js y ONNX Runtime Web (FP16 y q8).
- Inferencia CPU sub-10 ms con ONNX Gather-INT8 a 64 tokens.
- No realiza generacion de texto, tool calling, razonamiento multi-paso ni vision: es un clasificador de una sola pasada.

## Casos de uso

- Gateway de inferencia con doble tier: el clasificador se ejecuta antes de reenviar la peticion y decide entre un modelo frontier y uno rapido segun el umbral de presupuesto; al evaluarse en menos de 10 ms en CPU no anade latencia apreciable al camino critico.
- Reduccion de coste en produccion: para trafico mayoritariamente sencillo (por ejemplo preguntas de FAQ o resumenes cortos) la tasa de envio al modelo fuerte baja del 50%, con una penalizacion medible en calidad acotada por la AUC de la suite de calibracion.
- Observabilidad de agentes: clasificar en tiempo real el historial de prompts de un agente para detectar peticiones que se han derivado hacia modelos rapidos cuando deberian haber ido a modelos fuertes, como metrica de calidad del router.
- Enrutado en navegador o edge: con el ONNX FP16 de 61.3 MB se puede ejecutar en un worker WASM antes de llamar a la API, de modo que el cliente decide el modelo sin enviar el prompt a un servicio intermedio.
- Control de presupuesto multiusuario: aplicar el umbral por tenant o por API key (0.32 para reparto 50/50, otros valores para reservas mas generosas) sin reentrenar el modelo.
- Filtros de priorizacion de cola: usar la puntuacion continua de complejidad para ordenar peticiones asincronas y asignar GPU de mayor capacidad a las mas complejas dentro de un mismo lote.

## Benchmarks y rendimiento

Datos extraidos de la model card (v3, comparados con la v2 del mismo modelo y con otros routers de la familia):

| Suite / metrica | tiny-en v3 | tiny-en v2 | small v3 (140.6M) | base v2 (307.5M) |
|---|---:|---:|---:|---:|
| TwinRouter-2026 AUC | 0.868 | 0.863 | 0.863 | 0.914 |
| TwinRouter-2026 TPR@5%FPR | 0.036 | 0.000 | 0.283 | 0.365 |
| Length-Inverted OOD AUC | 0.879 | 0.873 | 0.861 | 0.874 |
| Length-Inverted OOD TPR@5%FPR | 0.747 | no disponible | 0.738 | 0.768 |
| Prompt-Routing-2026 AUC | 0.990 | 0.984 | no disponible | no disponible |
| Arena-140K Non-EN AUC | 0.846 | 0.836 | no disponible | no disponible |
| Multilingual OOD (mgsm/aya) AUC | 0.666 | no disponible | 0.968 | 0.980 |
| Media OOD-3 publica | 0.805 | 0.801 | 0.897 | 0.923 |
| Media EN-OOD2 (TwinRouter + Length-Inverted) | 0.874 | 0.868 | no disponible | no disponible |
| Long Multi-Turn 2K F1@0.50 | 0.820 | 0.852 | no disponible | no disponible |
| Arena-55k APGR | 0.438 | 0.442 | no disponible | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K y similares) porque el modelo es un clasificador y no un generador.

## Requisitos de hardware

- Inferencia en CPU: 9.18 ms a 64 tokens con ONNX Gather-INT8 (67.2 MB); es el modo recomendado para gateways y edge.
- Inference con PyTorch en FP32: perfil de pesos de unos 128 MB en memoria; el repo ocupa 1.2 GB en total por incluir todos los artefactos (safetensors, ONNX FP16, ONNX q8, activos).
- GPU aconsejadas: A100 a 64 tokens en 12.2 ms por la columna de la model card; practicamente cualquier GPU consumer (RTX 3060 o superior) es suficiente. El modelo cabe en CPU, en portatiles y en dispositivos embebidos con ONNX Runtime.
- Despliegue: transformers (`AutoModelForSequenceClassification`), Transformers.js, ONNX Runtime (CPU y WASM), Text Embeddings Inference (etiqueta `text-embeddings-inference` en la model card) y endpoints compatibles.
- Throughput: no publicado como peticiones por segundo; con 9.18 ms por prompt a 64 tokens en CPU el techo teorico por nucleo ronda las 100 peticiones por segundo, sin contar colas y tokenizacion.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Idiomas | TwinRouter-2026 AUC | OOD-3 publica | Licencia |
|---|---|---:|---|---:|---:|---|
| Tamarillo/prompt-complexity-router-tiny-en v3 | jhu-clsp/ettin-encoder-32m | 32.0M | EN | 0.868 | 0.805 | Apache-2.0 |
| Tamarillo/prompt-complexity-router-small v3 | jhu-clsp/mmBERT-small | 140.6M | Multi | 0.863 | 0.897 | Apache-2.0 |
| Tamarillo/prompt-complexity-router-base v2 | jhu-clsp/mmBERT-base | 307.5M | Multi | 0.914 | 0.923 | Apache-2.0 |
| routellm/bert_gpt4_augmented | BERT | 278M | EN | no disponible (Diferencia de -12.5 pp declarada en EN-OOD2) | no disponible | no disponible en la informacion proporcionada |
| nvidia/prompt-task-and-complexity-classifier | no disponible | 184M | EN | no disponible (Diferencia de -8.3 pp declarada en EN-OOD2) | no disponible | no disponible en la informacion proporcionada |

La eleccion entre tiers de la familia es clara: tiny-en es la opcion para trafico ingles con presupuesto de latencia minimo; small y base aportan el soporte multilingue (0.968 y 0.980 de AUC en la suite mgsm/aya frente a 0.666 del tiny) y mejor TPR@5%FPR, a cambio de mayoria de parametros y latencias de CPU entre 3 y 6 veces mayores.

## Limitaciones y advertencias

- Solo ingles: la AUC multilingue en mgsm/aya es 0.666, frente a 0.968 de la variante small. Para trafico no ingles hay que usar small v3 o base v2.
- El modelo clasifica complejidad, no calidad: una AUC alta no garantiza que el modelo enrutado acierte; el umbral 0.320 es una referencia para reparto 50/50 y debe recalibrarse con trafico propio.
- En la suite Long Multi-Turn 2K el F1@0.50 con umbral por defecto bajo de 0.852 (v2) a 0.820 (v3), aunque la AUC sin umbral se mantuvo estable (0.888 a 0.886). Conviene revalidar el umbral si el trafico es de conversaciones largas.
- La deteccion de casos que requieren modelo fuerte con muy pocos falsos positivos es debil: TPR@5%FPR de 0.036 en TwinRouter-2026, frente a 0.283 y 0.365 en small y base. No sirve para politicas agresivas de "solo llamar al frontier cuando sea seguro".
- Riesgo de sobreajuste al dominio: los datos de entrenamiento son mayoritariamente enrutado de LLM y benchmarks similares; prompts legales o medicos con jerga propia pueden quedar fuera de distribucion.
- Sesgos de generador: parte del corpus procede de salidas de Qwen3-8B y el test OOD de Phi-4-mini-instruct; hay que verificar en el propio trafico del producto.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base jhu-clsp/ettin-encoder-32m y los datasets de origen tienen sus propias condiciones que deben revisarse antes de redistribuir el checkpoint.
- El repositorio ocupa 1.2 GB y las etiquetas de la model card contradicen el tamaño de los artefactos (61.3 MB FP16, 67.2 MB q8); verificar el fichero descargado antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Datos de entrenamiento y evaluacion: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Variante multilingue (small v3): https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Variante multilingue (base v2): https://huggingface.co/Tamarillo/prompt-complexity-router-base
- Repositorio RouteLLM (BERTRouter): https://github.com/lm-sys/RouteLLM
- Dataset lmarena-ai/arena-human-preference-140k: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
- Dataset lmarena-ai/arena-human-preference-55k: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-55k
- Dataset routellm/gpt4_judge_battles: https://huggingface.co/datasets/routellm/gpt4_judge_battles
- Dataset withmartian/routerbench: https://huggingface.co/datasets/withmartian/routerbench
- Dataset qwedsacf/competition_math: https://huggingface.co/datasets/qwedsacf/competition_math
- Dataset google-research-datasets/mbpp: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset FiscalNote/billsum: https://huggingface.co/datasets/FiscalNote/billsum
