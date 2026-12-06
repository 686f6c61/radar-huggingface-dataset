# Tamarillo/prompt-complexity-router-tiny-en

## Resumen

Tamarillo/prompt-complexity-router-tiny-en es un clasificador de complejidad de prompts disenado para enrutamiento de costes en pipelines de LLM. Lo desarrolla el usuario independiente Tamarillo y se construye por destilacion a partir de jhu-clsp/ettin-encoder-32m, un encoder de la familia ModernBERT de solo 32 millones de parametros. Su funcion no es generar texto, sino asignar a cada prompt una puntuacion que permita decidir si debe enviarse a un modelo frontera (caro) o a uno ligero (barato), lo que lo convierte en una pieza de infraestructura para reducir costes en produccion.

La relevancia del modelo esta en su compatibilidad directa con RouteLLM: sustituye a routellm/bert_gpt4_augmented (278,1 M de parametros) con un checkpoint 8,7 veces mas pequeno y mantiene la misma interfaz de tres clases que espera el BERTRouter de lm-sys/RouteLLM. Ademas se distribuye en formato ONNX, lo que permite ejecutarlo en CPU y en navegador mediante Transformers.js.

La version v2 incorpora destilacion entre tokenizadores distintos y amplia la longitud de entrenamiento a 2048 tokens (con RoPE nativo hasta 8192), de modo que puede evaluar conversaciones multi-turno largas. Esta entrenado unicamente en ingles y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT/Ettin), clasificacion de secuencias |
| Parametros totales | 32.032.131 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens entrenados; 8192 nativos via RoPE |
| Tipos de cuantizacion | FP32, FP16, Gather-INT8 (ONNX); FP16 ONNX de 61,3 MB |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente un Ettin encoder de 32 M de parametros, con una cabeza de clasificacion de tres clases (fuerte, empate/moderado, debil), que reproduce el esquema de BERTRouter de RouteLLM. La puntuacion P(STRONG) se calcula como 1 menos la suma de las probabilidades de las clases 1 y 2, y la puntuacion continua de complejidad como p[0] + 0,5 * p[1]. El tokenizer fija model_max_length en 2048.

El entrenamiento combina destilacion entre tokenizadores distintos con datos de varios corpus: el dataset propio Tamarillo/prompt-routing-complexity-2026 (3.639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts de test fuera de distribucion de Phi-4-mini-instruct, en 8 idiomas y 5 estratos ortogonales de longitud), junto con lmarena-ai/arena-human-preference-140k y 55k, routellm/gpt4_judge_battles, qwedsacf/competition_math, google-research-datasets/mbpp y FiscalNote/billsum. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO (no procede en un clasificador). La innovacion principal es la destilacion cross-tokenizer que permite reducir el tamano manteniendo el poder discriminativo, y el soporte nativo de ONNX y Transformers.js para inferencia en el borde.

## Capacidades

- Clasificacion de complejidad de prompts en tres clases y puntuacion continua en [0, 1].
- Enrutamiento coste-calidad: decide si un prompt requiere un modelo frontera o uno ligero.
- Compatibilidad directa con BERTRouter de lm-sys/RouteLLM como sustituto en una linea.
- Alternativa a nvidia/prompt-task-and-complexity-classifier mediante AutoModelForSequenceClassification.
- Evaluacion de conversaciones multi-turno de hasta 2048 tokens.
- Inferencia en CPU, edge y navegador (WASM) mediante ONNX Runtime y Transformers.js.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso; es exclusivamente un clasificador.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Enrutamiento de costes en produccion: cada peticion de usuario se puntua con el clasificador y, si P(STRONG) supera un umbral calibrado (por ejemplo 0,30), se envia a un modelo frontera; en caso contrario, a un modelo ligero, reduciendo el gasto sin degradar la calidad percibida.
- Sustitucion de RouteLLM sin cambios de codigo: al exponer la misma interfaz de tres clases y fijar model_max_length en 2048, se puede reemplazar el checkpoint de 278 M por este de 32 M dentro de BERTRouter y multiplicar por cuatro la ventana de contexto de enrutamiento.
- Observabilidad de agentes: registrar la complejidad de cada prompt permite analizar que porcentaje del trafico requiere modelos caros y ajustar presupuestos por flujo de trabajo.
- Atencion al cliente automatizada: clasificar consultas entrantes para derivar las triviales a un modelo pequeno y las complejas a uno grande, con contexto multi-turno de hasta 2048 tokens.
- Despliegue en el navegador: con Transformers.js y el ONNX FP16 de 61,3 MB, el clasificador puede ejecutarse 100 % en local en una demo interactiva sin enviar datos a un servidor.
- Pasarela de API (gateway): integrar el clasificador como paso previo en un proxy de LLM para aplicar politicas de coste por cliente o por tipo de tarea antes de llamar al proveedor.
- Filtrado previo en pipelines de generacion de codigo: detectar prompts de programacion complejos (por ejemplo, implementaciones concurrentes) y dirigirlos a modelos con mayor capacidad de razonamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ROC-AUC en OOD ingles con longitud invertida (n=1.200) | 0,873 |
| F1 en OOD ingles con longitud invertida | 0,845 |
| TPR@5%FPR en OOD ingles con longitud invertida | 0,742 |
| ROC-AUC en OOD multilingue | 0,667 |
| TPR@5%FPR en OOD multilingue | 0,080 |
| Media en Public OOD-2 | 0,770 |
| Latencia en A100 @ 64 tokens | 12,6 ms |
| Latencia en CPU @ 64 tokens (INT8) | 8,73 ms |
| Tamano ONNX Gather-INT8 | 67,2 MB |
| Tamano ONNX FP16 | 61,3 MB |

Comparado con la version v1, la v2 mejora el ROC-AUC en OOD ingles de 0,791 a 0,873 (+8,2 puntos porcentuales). No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (32 M de parametros); aproximadamente 64 MB en FP16.
- GPU recomendadas: cualquier GPU moderna sirve; en A100 la latencia es de 12,6 ms a 64 tokens. No requiere GPU dedicada.
- Cabe en cualquier GPU de consumo e incluso en CPU: en CPU la latencia INT8 es de 8,73 ms a 64 tokens.
- Opciones de despliegue: transformers (>=4.48,<5), ONNX Runtime, Transformers.js (WASM en navegador), Text Embeddings Inference (tag text-embeddings-inference) y endpoints compatibles.
- Nota de dependencias: las arquitecturas ModernBERT/Ettin requieren transformers >=4.48,<5; con PyTorch 2.4.x y lotes con padding de mas de 512 tokens conviene usar attn_implementation="eager".

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Idiomas | OOD longitud (AUC / TPR@5%) | OOD multilingue (AUC / TPR@5%) | Media OOD-2 | Latencia A100 @ 64 tok | Licencia |
|---|---|---|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-tiny-en | ettin-encoder-32m | 32,0 M | Ingles | 0,873 / 0,742 | 0,667 / 0,080 | 0,770 | 12,6 ms | Apache-2.0 |
| Tamarillo/prompt-complexity-router-small | mmBERT-small | 140,6 M | Multilingue | 0,855 / 0,728 | 0,973 / 0,875 | 0,914 | 26,5 ms | no disponible |
| Tamarillo/prompt-complexity-router-base | mmBERT-base | 307,5 M | Multilingue | 0,874 / 0,768 | 0,980 / 0,905 | 0,927 | 26,4 ms | no disponible |
| routellm/bert_gpt4_augmented | BERT | 278,1 M | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| nvidia/prompt-task-and-complexity-classifier | no disponible | 183,9 M | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento multilingue es muy bajo (TPR@5%FPR de 0,080), por lo que no debe usarse para enrutar prompts en otros idiomas.
- Es un clasificador, no un generador: no produce respuestas ni razona; solo asigna puntuaciones de complejidad.
- El umbral de enrutamiento (0,30 en el ejemplo) debe calibrarse para cada par de modelos y presupuesto de coste; no es universal.
- Riesgo de error de clasificacion: enviar un prompt complejo a un modelo debil puede degradar la calidad de la respuesta.
- Requiere transformers >=4.48,<5; la version fijada por routellm puede entrar en conflicto y obliga a instalar primero routellm y luego actualizar transformers (o usar --no-deps).
- Con PyTorch 2.4.x y lotes con padding de mas de 512 tokens puede ser necesario attn_implementation="eager".
- La licencia Apache-2.0 permite uso comercial, pero no se detallan garantias ni condiciones adicionales mas alla de la licencia estandar.
- La model card no documenta sesgos especificos ni tasas de alucinacion (no aplica al no generar texto).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
- Dataset companero: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Repositorio RouteLLM: https://github.com/lm-sys/RouteLLM
- Modelo comparable RouteLLM: https://huggingface.co/routellm/bert_gpt4_augmented
- Modelo comparable NVIDIA: https://huggingface.co/nvidia/prompt-task-and-complexity-classifier
- Dataset lmarena-ai/arena-human-preference-140k: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
- Dataset lmarena-ai/arena-human-preference-55k: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-55k
- Dataset routellm/gpt4_judge_battles: https://huggingface.co/datasets/routellm/gpt4_judge_battles
- Dataset qwedsacf/competition_math: https://huggingface.co/datasets/qwedsacf/competition_math
- Dataset google-research-datasets/mbpp: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset FiscalNote/billsum: https://huggingface.co/datasets/FiscalNote/billsum
