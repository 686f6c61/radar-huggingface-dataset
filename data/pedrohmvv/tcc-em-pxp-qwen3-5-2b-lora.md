# pedrohmvv/tcc-em-pxp-qwen3.5-2b-lora

## Resumen

El modelo `pedrohmvv/tcc-em-pxp-qwen3.5-2b-lora` es un adaptador LoRA (Low-Rank Adaptation) sobre el modelo base Qwen3.5-2B, desarrollado por el autor pedrohmvv en el marco de su Trabajo de Fin de Grado en Ciencia de Datos para Negocios (UFPB, Brasil). Resuelve una tarea muy concreta: el entity matching o emparejamiento de entidades entre descripciones de productos de supermercado procedentes de distintos puntos de venta (PDV), determinando si dos descripciones corresponden al mismo SKU (misma marca, misma variante y mismo tamaño).

El adaptador se formula como un cross-encoder con etiqueta verbalizada: el par de descripciones se presenta como una pregunta de dos alternativas y el modelo responde con una única letra, `A` (mismo SKU) o `B` (productos distintos). La puntuación del par es la probabilidad de `A` leída en el primer token de la respuesta, con un umbral de decisión de 0,890625 fijado en validación.

Es relevante ahora porque demuestra que un modelo pequeño (2B parámetros) ajustado con LoRA puede alcanzar un rendimiento comparable a un modelo de referencia externo de gran escala en una tarea de retail concreta, con un F1 ponderado de 0,846 frente al 0,845 del modelo de referencia, y porque el adaptador es ligero (0,1 GB) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre transformer decoder (Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA: r=16, alpha=32, dropout=0,05) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (entrenamiento), 8 bits y 4 bits probados en inferencia local |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un transformer decoder de 2.000 millones de parámetros. La formulación es de cross-encoder: el par de descripciones se concatena en un prompt con dos alternativas (A = mismo SKU, B = productos distintos) y el modelo genera una única letra. El adaptador LoRA se inserta en los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z` y `out_proj`, con r=16, alpha=32 y dropout de 0,05. El entrenamiento es SFT en bf16 sin cuantizar el modelo base, con tasa de aprendizaje 2e-4, agendador lineal, 50 pasos de calentamiento, 2 épocas y lote efectivo de 32, sobre una única GPU H100 de 80 GB. Se seleccionó el checkpoint del paso 1.400 de 2.568 (el de menor eval_loss, 0,0037).

Los datos de entrenamiento suman 41.071 pares: 23.758 derivados de la liga académica TAIL/UFPB, 14.200 generados por perturbación controlada y negativos por tamaño, 1.974 rotulados por el autor y 1.139 positivos sintéticos generados por un modelo de lenguaje. Ningún modelo de lenguaje etiquetó pares de validación o test. Una innovación destacable es la lectura del score como softmax restringida a los tokens `A` (id 32) y `B` (id 33) en el primer token de la respuesta, lo que proporciona una probabilidad calibrada en lugar de una generación libre.

## Capacidades

- Clasificación binaria de pares de descripciones de productos de supermercado (mismo SKU o no).
- Entity matching y product matching en el dominio del retail.
- Generación de una respuesta de una sola letra (`A` o `B`) con probabilidad asociada.
- Inferencia con score exacto P(A) mediante softmax restringida a dos tokens.
- Funcionamiento en modo cross-encoder (par de entradas, no generación libre).
- Soporte de cuantización en 8 bits con degradación mínima (0,006 puntos de F1).
- Capacidades multilingües limitadas al portugués en el dominio de entrenamiento.
- No dispone de tool calling, function calling ni modo agente.
- No dispone de capacidades de visión, audio ni thinking mode (el razonamiento se desactiva en el chat template).

## Casos de uso

- Deduplicación de catálogos de supermercado: el adaptador compara descripciones de productos de distintos PDV y decide si corresponden al mismo SKU, permitiendo unificar inventarios y evitar duplicados en la base de datos maestra.
- Consolidación de datos de la competencia (price intelligence): al comparar descripciones de distintas cadenas, el modelo permite emparejar productos equivalentes para comparar precios de forma fiable.
- Limpieza de datos en pipelines ETL de retail: integrado como paso de resolución de entidades, reduce la fragmentación de SKUs en almacenes de datos y mejora la calidad del catálogo.
- Enriquecimiento de fichas de producto: al identificar el mismo SKU entre fuentes, se pueden fusionar atributos (marca, variante, tamaño) procedentes de múltiples proveedores.
- Automatización de tareas de auditoría de surtido: el modelo permite verificar si un producto listado en una tienda corresponde realmente al SKU solicitado, detectando sustituciones o errores de etiquetado.
- Investigación académica en entity matching: sirve como baseline reproducible y ligero (0,1 GB) para comparar con enfoques léxicos o modelos de gran escala en tareas de matching de productos.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 2B, puede ejecutarse en GPU de consumo (por ejemplo, Mac M4 o RTX 4090) con cuantización en 8 bits, manteniendo un F1 de 0,847.

## Benchmarks y rendimiento

| Método | F1 ponderado [IC 95%] |
|---|---|
| Este adaptador | 0,846 [0,678; 0,957] |
| Qwen3.5-2B sin ajuste (zero-shot) | 0,477 [0,228; 0,701] |
| Baselines léxicos (TF-IDF, BM25, Levenshtein, Jaccard) | 0,427 a 0,478 |
| GPT-6 Luna (zero-shot, referencia externa) | 0,845 [0,679; 0,955] |

La precisión ponderada es 0,788 y la revocación, 0,913. Frente al zero-shot y a los cuatro baselines léxicos, la diferencia es estadísticamente significativa (McNemar, p < 0,001 en las cinco comparaciones). Frente al GPT-6 Luna no hay diferencia detectable (ΔF1 +0,002; McNemar 7 contra 8, p = 1,0), lo que no prueba equivalencia. En inferencia local con score exacto P(A), el adaptador reproduce el resultado de la plataforma (F1 ponderado 0,847). Con cuantización en 8 bits la caída es de 0,006 puntos de F1; con 4 bits la caída es de 0,022, lo que incumple el criterio preregistrado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 2B parámetros, por lo que en bf16 requiere aproximadamente 4-5 GB y en 8 bits aproximadamente 2-3 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: H100 de 80 GB para entrenamiento (confirmado); para inferencia, GPU de consumo como RTX 4090 o Apple Silicon (Mac M4 probado por el autor).
- Cabe en GPU de consumo: sí, en modelos como RTX 4090, RTX 3090 o Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: `transformers` con soporte para Qwen3.5 y `peft`; es obligatorio cargar la base con `Qwen3_5ForConditionalGeneration` (no con `AutoModelForCausalLM`, que aplicaría solo la base sin aviso). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 ponderado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3.5-2B) | 2B (base) | No disponible | 0,846 | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3.5-2B zero-shot | 2B | No disponible | 0,477 | Apache 2.0 | Hugging Face (base) |
| GPT-6 Luna (zero-shot) | No disponible | No disponible | 0,845 | No disponible | Referencia externa |
| Baselines léxicos (TF-IDF, BM25, etc.) | No aplica | No aplica | 0,427-0,478 | No aplica | Implementación propia |

## Limitaciones y advertencias

- El adaptador solo se distribuye como pesos LoRA; es imprescindible cargar la base Qwen3.5-2B con la revisión exacta `15852e8c16360a2fea060d615a32b45270f8a8fc` y la clase `Qwen3_5ForConditionalGeneration`; de lo contrario, PEFT aplica solo la base sin error ni aviso y los scores dejan de ser válidos.
- Los datos de entrenamiento, validación y test no se distribuyen, lo que limita la reproducibilidad completa.
- El modelo está entrenado únicamente en portugués y en el dominio de productos de supermercado; su rendimiento fuera de ese dominio o idioma no está evaluado.
- El umbral de decisión (0,890625) está fijado para esta tarea y distribución concretas; no es necesariamente transferible a otros conjuntos de datos.
- Riesgo de alucinación: aunque la tarea es de clasificación binaria restringida a dos tokens, el modelo podría generar respuestas fuera de `A` o `B` si no se aplica la barrera de etiqueta y la verificación del prompt descritas en el código de inferencia.
- La cuantización en 4 bits incumple el criterio preregistrado de degradación máxima (caída de 0,022 frente al límite de −0,05), por lo que no se recomienda para producción.
- La varianza entre semillas no se midió (una única ejecución con semilla 42), lo que limita la estimación de robustez.
- El intervalo de confianza del F1 es amplio ([0,678; 0,957]) debido al tamaño reducido del test (290 pares), lo que implica incertidumbre considerable en el rendimiento esperado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B también debe cumplir su propia licencia Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/pedrohmvv/tcc-em-pxp-qwen3.5-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto (código de inferencia `scripts/inferencia_local_pxp.py`): no disponible en la información proporcionada
- Paper o blog del TCC: no disponible en la información proporcionada
