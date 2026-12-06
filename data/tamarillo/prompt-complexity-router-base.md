# Tamarillo/prompt-complexity-router-base

## Resumen

Tamarillo/prompt-complexity-router-base es un clasificador de complejidad de prompts y enrutamiento de coste desarrollado por el usuario Tamarillo. No es un modelo generativo: es un encoder de clasificación de secuencias que estima, para cada prompt entrante, la probabilidad de que sea necesario invocar un modelo de frontera (caro) frente a uno ligero (barato). Se ofrece como sustituto directo del `BERTRouter` de lm-sys/RouteLLM y como alternativa a nvidia/prompt-task-and-complexity-classifier, con licencia Apache-2.0 y sin necesidad de `trust_remote_code`.

El modelo se construye sobre el backbone jhu-clsp/mmBERT-base (familia ModernBERT multilingüe) y totaliza 307.532.547 parámetros. Se ha entrenado con contexto de 2.048 tokens, aunque el RoPE nativo de mmBERT soporta hasta 8.192 tokens. Su salida es una distribución de 3 clases (fuerte / empate / débil) que se transforma en una puntuación continua de complejidad en el intervalo [0, 1].

Es relevante para equipos que despliegan pipelines con varios LLM y quieren reducir coste sin degradar la calidad: permite decidir en milisegundos si un prompt debe ir a un modelo grande o pequeño. Según la model card, alcanza el primer puesto en la media ROC-AUC de dos suites OOD públicas (0,927) y ofrece exportaciones ONNX con paridad del 100 % respecto a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT / mmBERT (encoder transformer bidireccional), cabeza de clasificación de 3 clases |
| Parametros totales | 307.532.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; 8.192 tokens nativos por RoPE |
| Tipos de cuantizacion | FP32, FP16 y Gather-INT8 (exportaciones ONNX); cuantización GGUF no disponible |
| Idiomas soportados | en, zh, es, fr, de, ru, pl, ja, ko, pt, it, ar, tr, nl, th, hi (16 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), ONNX (FP32, FP16, Gather-INT8) |
| Modelo base | jhu-clsp/mmBERT-base |
| Pipeline | text-classification |
| Tamano del repo | 7,5 GB |
| Dependencia de codigo | ninguna (`trust_remote_code` no necesario) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de estilo ModernBERT (backbone mmBERT-base), con atención de RoPE y sin decodificación autorregresiva. Sobre el encoder se añade una cabeza `AutoModelForSequenceClassification` de 3 etiquetas: 0 = se necesita modelo fuerte, 1 = empate/moderado, 2 = basta modelo débil. La puntuación tipo RouteLLM se obtiene como `1 - (softmax[1] + softmax[2]) == softmax[0]`, y la puntuación continua de complejidad como `softmax[0] + 0.5 * softmax[1]`.

El entrenamiento se realizó sobre el corpus propio Tamarillo/prompt-routing-complexity-2026 (3.639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts de test OOD estrictamente disjuntos generados con Phi-4-mini-instruct, en 8 idiomas y 5 estratos ortogonales a la longitud), complementado con lmarena-ai/arena-human-preference-140k, lmarena-ai/arena-human-preference-55k, routellm/gpt4_judge_battles, qwedsacf/competition_math, google-research-datasets/mbpp y FiscalNote/billsum. La model card no detalla el número total de tokens de entrenamiento ni si se aplicó RLHF o DPO (en un clasificador no sería el procedimiento habitual). La innovación destacable es el diseño de evaluación OOD con control explícito de longitud (suite Length-Inverted) y multilingüe, además de las exportaciones ONNX con paridad funcional completa.

## Capacidades

- Clasificación de complejidad de prompts en tres clases (fuerte, empate, débil) y puntuación continua en [0, 1].
- Enrutamiento coste/calidad tipo RouteLLM: sustitución directa de `routellm/bert_gpt4_augmented` en `BERTRouter`.
- Multilingüe en 16 idiomas, incluidos español, chino, árabe, hindi, tailandés, japonés y coreano.
- Manejo de contexto multi-turno largo: `tokenizer.model_max_length` fijado en 2.048 tokens, cuatro veces el valor típico de 512.
- Salida compatible con `AutoModelForSequenceClassification` de transformers, sin código remoto.
- Exportaciones ONNX para CPU y edge, con variantes FP32, FP16 y Gather-INT8.
- Capacidad de observabilidad de agentes: permite etiquetar cada llamada LLM con una puntuación de complejidad para análisis posterior.
- No soporta generación de texto, tool calling, visión, audio ni razonamiento multi-paso; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de coste en producción: colocar el clasificador delante de un par de modelos (por ejemplo, un modelo ligero y uno de frontera) y enviar cada prompt al modelo caro solo cuando `P(STRONG) >= 0.29`, reduciendo el gasto en tokens de frontera.
- Sustitución directa en RouteLLM: reemplazar el checkpoint de `BERTRouter` por este modelo sin modificar el código de lm-sys/RouteLLM, aprovechando además el contexto de 2.048 tokens para conversaciones multi-turno.
- Observabilidad de agentes: registrar la puntuación de complejidad de cada prompt en un pipeline de agentes para detectar consultas anómalamente complejas, auditar costes por sesión o priorizar revisiones humanas.
- Despliegue en edge o navegador: usar la exportación ONNX INT8 o FP16 con onnxruntime para enrutar en local (por ejemplo, en una extensión de navegador o en un gateway ligero) sin GPU.
- Gatekeeping de presupuesto: en una API multiinquilino, rechazar o degradar a modelo pequeño los prompts de baja complejidad cuando se supera el presupuesto mensual del cliente.
- Filtrado previo en pipelines de evaluación: clasificar grandes lotes de prompts de benchmarks antes de ejecutar evaluaciones costosas, para estratificar por dificultad.
- Enrutamiento multilingüe: al cubrir 16 idiomas, permite aplicar la misma política de coste a tráfico en español, chino, árabe o hindi sin entrenar clasificadores por idioma.

## Benchmarks y rendimiento

Datos publicados en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Media ROC-AUC en 2 suites OOD publicas | 0,927 |
| Length-Inverted OOD (n=1.200), AUC | 0,874 |
| Length-Inverted OOD, F1 | 0,852 |
| Length-Inverted OOD, TPR@5%FPR | 0,768 |
| Multilingual OOD (n=400), AUC | 0,980 |
| Multilingual OOD, TPR@5%FPR | 0,905 |
| Latencia A100 @ 64 tokens | 26,4 ms |
| Latencia CPU mas rapida @ 64 tokens | 53,04 ms (FP32 ONNX) |
| Tamano ONNX FP16 | 587,0 MB |
| Tamano ONNX Gather-INT8 | 611,4 MB |

Comparación declarada por el autor frente a alternativas: +3,6 pp de AUC medio OOD respecto a la v1 (0,891), +15,6 pp frente a routellm y +19,7 pp frente a nvidia.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 0,6-0,7 GB de pesos, más activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- VRAM en FP32: aproximadamente 1,2-1,3 GB de pesos.
- GPU recomendadas: A100 o H100 para máximo throughput en lote; RTX 4090, RTX 3090, RTX 4060 Ti o superiores para uso en producción; también válido en GPUs de portátil con 6-8 GB.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM; también en CPU.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`), ONNX Runtime (CPU/edge), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face, e integración en lm-sys/RouteLLM vía `BERTRouter`.
- Latencia y throughput: 26,4 ms por petición de 64 tokens en A100; 53,04 ms en CPU con ONNX FP32; 8,73 ms en CPU con la variante tiny-en INT8 (no aplicable a este checkpoint).
- Nota de compatibilidad: requiere `transformers>=4.48,<5`; con PyTorch 2.4.x y CUDA en lotes con padding de más de 512 tokens, usar `attn_implementation="eager"`.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Idiomas | AUC OOD-2 medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-base | mmBERT-base | 307,5 M | 16 | 0,927 | Apache-2.0 | Hugging Face |
| Tamarillo/prompt-complexity-router-small | mmBERT-small | 140,6 M | Multilingue | 0,914 | Apache-2.0 | Hugging Face |
| Tamarillo/prompt-complexity-router-tiny-en | ettin-encoder-32m | 32,0 M | Ingles | 0,770 | Apache-2.0 | Hugging Face |
| routellm/bert_gpt4_augmented (BERTRouter) | BERT | no disponible | Ingles (principalmente) | aprox. 0,771 (segun autor) | no disponible en la informacion | lm-sys/RouteLLM |
| nvidia/prompt-task-and-complexity-classifier | no disponible | no disponible | no disponible | aprox. 0,730 (segun autor) | no disponible en la informacion | Hugging Face |

Los valores de routellm y nvidia proceden de la comparación publicada por el autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce respuestas, código ni razonamiento; solo una puntuación de complejidad.
- El umbral recomendado (0,29) es una calibración por defecto; debe recalibrarse para cada par de modelos y presupuesto de coste.
- El contexto de entrenamiento es de 2.048 tokens; aunque RoPE soporte 8.192, el rendimiento más allá de 2.048 no está validado en la model card.
- Riesgo de deriva de distribución: los prompts OOD de evaluación se generaron con Phi-4-mini-instruct y el entrenamiento con Qwen3-8B; dominios muy distintos (código propietario, jerga interna) pueden degradar la calibración.
- La cobertura lingüística se limita a 16 idiomas; otros idiomas no están garantizados.
- No se han publicado análisis de sesgos demográficos ni de robustez frente a prompts adversarios.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base mmBERT-base tiene su propia licencia que conviene revisar.
- Dependencia de versión: `transformers>=4.48,<5`; `routellm` puede fijar una versión anterior incompatible, por lo que hay que instalar routellm primero y luego actualizar transformers.
- El repo ocupa 7,5 GB, en gran parte por las exportaciones ONNX; para despliegues ligeros conviene descargar solo los ficheros necesarios.
- Cifras de benchmarks y latencias provienen exclusivamente de la model card del autor; no hay validación independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-base
- Dataset companero: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Variante tiny-en: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
- Variante small: https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio RouteLLM: https://github.com/lm-sys/RouteLLM
