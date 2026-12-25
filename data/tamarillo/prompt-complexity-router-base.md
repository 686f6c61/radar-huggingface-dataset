# Tamarillo/prompt-complexity-router-base

## Resumen

Tamarillo/prompt-complexity-router-base es un clasificador de texto basado en la arquitectura ModernBERT/mmBERT, desarrollado por Tamarillo, que decide si un prompt debe enrutarse a un LLM "fuerte" (frontera, más caro) o a uno "débil" (más rápido y barato). Con 307,5 millones de parámetros y una ventana de 2.048 tokens, actúa como el componente `BERTRouter` del ecosistema RouteLLM, permitiendo reducir el gasto en APIs de modelos frontera sin degradar la calidad de las respuestas.

El modelo se distribuye bajo licencia Apache 2.0, cubre 16 idiomas (incluido el español) y ofrece pesos en safetensors, ONNX (FP16 e INT8) y cuantizaciones para despliegue en CPU o GPU. Su relevancia actual radica en que el enrutamiento dinámico de prompts se ha convertido en una técnica estándar de optimización de costes en pipelines de agentes y aplicaciones de producción con LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT, codificador transformer multilingüe) |
| Parametros totales | 307.532.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32, FP16, ONNX INT8 (Gather-INT8) |
| Idiomas soportados | 16: en, zh, es, fr, de, ru, pl, ja, ko, pt, it, ar, tr, nl, th, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx FP16, model_quantized.onnx INT8) |

## Arquitectura y entrenamiento

El modelo es un codificador transformer de la familia ModernBERT, concretamente una adaptación de `jhu-clsp/mmBERT-base`, orientado a clasificación de secuencias con dos clases (débil/fuerte). La cabeza de clasificación produce logits que, tras softmax, dan la probabilidad de que el prompt requiera un modelo frontera. El contexto máximo es de 2.048 tokens, lo que permite incorporar historiales multi-turno.

El entrenamiento se realizó sobre una mezcla de datasets: `Tamarillo/prompt-routing-complexity-2026` (propio), datos de preferencia de Arena (`arena-human-preference-140k` y `55k`), batallas de jueces de `routellm/gpt4_judge_battles`, y datasets de razonamiento y código como `competition_math`, `mbpp` y `billsum`. No se detalla el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La innovación principal es su integración directa como `BERTRouter` en RouteLLM y su soporte multilingüe de 16 idiomas con una ventana de 2.048 tokens, inusual en clasificadores de enrutamiento.

## Capacidades

- Clasificación binaria de complejidad de prompt (débil vs. fuerte) con probabilidad calibrada.
- Enrutamiento de prompts en 16 idiomas, incluido español.
- Procesamiento de historiales multi-turno de hasta 2.048 tokens.
- Integración directa como `BERTRouter` en `lm-sys/RouteLLM` (drop-in de una línea).
- Ejecución sin `trust_remote_code` en `transformers`, ONNX Runtime y el SDK `tamarillo-guardrails`.
- Soporte de cuantización INT8 para inferencia en CPU.
- Observabilidad de agentes y optimización de costes en pipelines de LLM.
- No genera texto: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de tráfico en producción: intercalar el router entre la aplicación y dos backends (un modelo pequeño y uno frontera) para enviar solo los prompts complejos al modelo caro, reduciendo el gasto en API.
- Atención al cliente automatizada: clasificar consultas multi-turno de hasta 2.048 tokens para decidir si basta un modelo ligero o se requiere uno avanzado, manteniendo la calidad en consultas complejas.
- Pipelines de agentes: usar el router como paso previo en cada iteración de un agente para asignar presupuesto de cómputo según la complejidad del subobjetivo.
- Generación de código en CI/CD: detectar prompts que implican razonamiento algorítmico o pruebas formales y enrutarlos a modelos con mayor capacidad de código.
- Observabilidad y control de costes: registrar la probabilidad de complejidad por prompt para analizar qué porcentaje del tráfico consume modelos frontera y ajustar umbrales.
- Despliegue en edge o navegador: con la variante ONNX INT8 (611,4 MB) o los modelos tiny/small de la familia, ejecutar el enrutamiento en CPU o WASM sin GPU.
- Filtrado previo en sistemas RAG: decidir si una consulta requiere recuperación y razonamiento avanzado o puede resolverse con un modelo pequeño.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Public OOD-2 Mean AUC | 0,927 |
| CPU latency (64 tokens, FP32) | 53,04 ms |
| Tamano ONNX FP16 | 587,0 MB |
| Tamano ONNX INT8 | 611,4 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el modelo es un clasificador y no un generador, por lo que esas métricas no aplican directamente.

## Requisitos de hardware

- VRAM estimada: ~1,2 GB en FP16 para pesos (307,5M parámetros); ~0,6 GB en INT8.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM (RTX 3060, RTX 4090, A100, H100); el modelo es pequeño y no requiere GPU de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU/GPU), `tamarillo-guardrails[onnx]`, `lm-sys/RouteLLM` (`BERTRouter`), Text Embeddings Inference (tag `text-embeddings-inference`).
- Latencia: 53,04 ms en CPU a 64 tokens en FP32; el modelo tiny-en de la familia alcanza 9,18 ms.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-base | 307,5M | 2.048 | 16 | Apache 2.0 | OOD-2 Mean AUC 0,927 |
| Tamarillo/prompt-complexity-router-tiny-en | 32,0M | no disponible | 1 (en) | Apache 2.0 | OOD-2 Mean 0,773 (solo inglés) |
| RouteLLM BERTRouter (base) | no disponible | 512 (típico) | no disponible | no disponible | no disponible |

La comparativa con otros routers de la literatura (por ejemplo, los routers de matriz o de similitud de RouteLLM) no está disponible en la información proporcionada. Frente a la variante tiny-en, el modelo base sacrifica latencia (53 ms vs. 9 ms) a cambio de cobertura multilingüe y mayor AUC.

## Limitaciones y advertencias

- Es un clasificador binario; no genera respuestas ni razona por sí mismo.
- La calibración del umbral (0,29 por defecto) depende del conjunto de calibración y puede requerir ajuste por dominio.
- Riesgo de clasificación errónea en prompts ambiguos o muy cortos, lo que puede enviar consultas complejas a modelos débiles.
- Ventana de 2.048 tokens: historiales más largos se truncan y pueden perder señal de complejidad.
- Sesgos potenciales heredados de los datasets de preferencia de Arena y de los jueces GPT-4 utilizados en el entrenamiento.
- Aunque la licencia Apache 2.0 permite uso comercial, el rendimiento en dominios muy específicos (código propietario, jerga técnica) no está validado.
- No se han publicado evaluaciones independientes ni benchmarks estándar; las cifras de AUC provienen del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-base
- Demo en Space: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- PyPI (SDK): https://pypi.org/project/tamarillo-guardrails/
- Modelo tiny-en: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- RouteLLM: https://github.com/lm-sys/RouteLLM
