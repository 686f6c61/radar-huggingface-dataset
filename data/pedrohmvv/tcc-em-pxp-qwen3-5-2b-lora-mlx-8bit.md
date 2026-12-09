# pedrohmvv/tcc-em-pxp-qwen3.5-2b-lora-mlx-8bit

## Resumen

El modelo `pedrohmvv/tcc-em-pxp-qwen3.5-2b-lora-mlx-8bit` es un cross-encoder especializado en entity matching de productos de supermercado, desarrollado por pedrohmvv como parte de su Trabajo de Conclusion de Curso en Ciencia de Datos para Negocios (UFPB, vinculado al proyecto CNPq/ALTA). Resuelve un problema concreto: decidir si dos descripciones de productos procedentes de distintos puntos de venta (PDV) se refieren al mismo SKU, es decir, misma marca, misma variante y mismo tamano.

Tecnicamente es un Qwen3.5-2B (1.881.825.088 parametros) al que se le ha fundido un adaptador LoRA entrenado para la tarea y que posteriormente se ha cuantizado a 8 bits en formato MLX para Apple Silicon. El modelo no genera texto libre: formula la comparacion como una pregunta de dos alternativas y responde con una letra (`A` para mismo SKU, `B` para productos distintos), de modo que el score es la probabilidad relativa de `A` frente a `B` leida en el primer token de la respuesta.

Es relevante por dos motivos. Primero, demuestra que un modelo de 2B parametros fine-tuneado puede abordar entity matching en retail con un F1 ponderado de 0,841 en un test de 290 pares reales. Segundo, publica de forma transparente el proceso de cuantizacion y su impacto medido (2 decisiones cambiadas de 290 frente a la version bf16), algo poco habitual en modelos derivados de trabajos academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA fundido, cuantizacion afina weight-only |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, grupos de 64, sin calibracion; tensores no cuantizados en bf16 |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (cuantizacion afina en uint32 con escala y sesgo por grupo) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`), un transformer decoder-only de 2B parametros. Sobre esa base se entreno un adaptador LoRA especifico para entity matching producto x producto; el adaptador del paso 1.400 (sha256 `ff90bf2b5a922054ea50b6ff95f546401fadce593dded70b2c7c88f8d5fa2fde`) se fusiono a la base en float32 y se guardo en bf16. Despues se convirtio con `mlx_lm.convert` aplicando cuantizacion afina solo de pesos, 8 bits, grupos de 64 y sin calibracion, manteniendo las activaciones en bf16 (reduce memoria y disco, no tiempo de calculo).

La formulacion de la tarea es de clasificacion binaria via prompt: se presenta el par de descripciones como una pregunta con dos opciones y se lee la probabilidad de `A` frente a `B` en el primer token de la respuesta (ids 32 y 33 en el tokenizador de esa revision). El umbral de decision es 0,890625, fijado en validacion con el modelo no cuantizado y no reajustado para esta version. El chat template se aplica con el razonamiento desactivado (etiquetas think deshabilitadas). El entorno de conversion fue `mlx` 0.32.5 y `mlx-lm` 0.32.2 sobre un Mac M4 de 16 GiB.

## Capacidades

- Clasificacion binaria de pares de descripciones de producto (mismo SKU vs. productos distintos).
- Salida de score continuo como probabilidad relativa de `A` frente a `B`, util para umbralizar.
- Inferencia en Apple Silicon mediante MLX, con pico de memoria medido de 2,30 GB.
- Procesamiento de descripciones de PDV en portugues de supermercados del Nordeste brasileno.
- No soporta generacion de texto libre, tool calling, function calling, agentes, vision ni audio: es un cross-encoder de clasificacion.
- Capacidades multilingues limitadas al portugues; no se documenta soporte de otros idiomas para esta tarea.

## Casos de uso

- Deduplicacion de catalogo en retail: dado un par de descripciones de PDV de tiendas distintas, el modelo devuelve un score que permite decidir si son el mismo SKU y consolidar el catalogo maestro. Es adecuado porque el umbral 0,890625 esta calibrado sobre el modelo sin cuantizar y el 8 bits solo cambia 2 de 290 decisiones.
- Matching en integracion de proveedores: al incorporar un nuevo surtido, se compara cada descripcion entrante contra el catalogo existente y se marca automaticamente como coincidencia o nueva referencia, reduciendo revision manual.
- Enriquecimiento de datos de precios: para comparar precios entre cadenas, el modelo empareja productos equivalentes entre PDV y permite construir series comparables por SKU.
- Auditoria de surtido: detectar discrepancias entre lo declarado por el proveedor y lo publicado en tienda comparando descripciones y aislando falsos negativos.
- Pipeline de limpieza de datos en proyectos de analitica: como paso previo a agregaciones por producto, el cross-encoder resuelve variantes de escritura (por ejemplo, "LEITE INTEGRAL ITALAC 1L" frente a "LEITE ITALAC INTEG CX 1 LT") antes de unir tablas.
- Prototipado local en Mac: gracias a MLX y a los 2,30 GB de pico, se puede ejecutar en un Mac M4 de 16 GiB para validar la tarea antes de desplegar la version bf16 con transformers en servidor.

## Benchmarks y rendimiento

Test estandar de 290 pares de descripciones reales de PDV, anotados por el autor. F1 ponderado post-estratificado con intervalo de confianza al 95 % por bootstrap estratificado:

| Variante | F1 ponderado [IC 95 %] | Decisiones distintas del L1 |
|---|---|---|
| L1 (transformers, bf16, sin cuantizar) | 0,847 [0,679; 0,958] | n/a |
| Este modelo (MLX, 8 bits) | 0,841 [0,675; 0,952] | 2 de 290 |
| MLX, 4 bits (no publicado) | 0,826 [0,662; 0,939] | 5 de 290 |

Delta F1 de este modelo frente al L1: -0,0064 [-0,0210; 0,0000]. Segun el criterio fijado antes de la ejecucion (maximo 3 decisiones cambiadas y limite inferior del IC del delta F1 de al menos -0,05), el 8 bits es aceptable y el 4 bits no supera el criterio. Los intervalos son amplios (en torno a 0,28) y los resultados de L1 y 8 bits quedan dentro del ruido mutuo. Medicion en hardware unico y en un solo dia.

## Requisitos de hardware

- VRAM/pico de memoria en inferencia: 2,30 GB medidos con `mx.get_peak_memory` en un Mac M4 de 16 GiB.
- Tamano en disco: aproximadamente 1,9 GB (repo de 2,0 GB).
- GPU recomendadas: exclusivamente Apple Silicon. Requiere `mlx` y `mlx-lm`; no funciona en GPU NVIDIA ni en CPU x86 sin conversion previa.
- Cabe en cualquier Mac con Apple Silicon y al menos 8 GiB de RAM unificada; el autor lo valido en un M4 de 16 GiB.
- Opciones de despliegue: MLX (`mlx-lm`) con `transformers` solo para el tokenizador. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en este formato; para esos entornos hay que usar el adaptador LoRA sobre la base Qwen3.5-2B.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en la tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (MLX 8 bits) | 1,88B | no disponible | 0,841 | Apache 2.0 | MLX safetensors |
| Adaptador LoRA sobre Qwen3.5-2B (L1, bf16) | 1,88B | no disponible | 0,847 | Apache 2.0 | safetensors (transformers) |
| Version MLX 4 bits (no publicada) | 1,88B | no disponible | 0,826 | Apache 2.0 | MLX safetensors |

No se dispone de comparacion con otros modelos de entity matching en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: descripciones de PDV de supermercados del Nordeste brasileno en portugues; el rendimiento fuera de ese dominio no esta documentado.
- Test pequeno (290 pares) y pocos positivos en validacion (25), con anotador unico y posible fuga residual entre particiones.
- El score no es una probabilidad calibrada; el umbral 0,890625 se fijo con el modelo sin cuantizar y no se reajusto para esta version.
- Solo MLX: los pesos en formato MLX (uint32 con escala y sesgo por grupo) no se cargan directamente con transformers, llama.cpp ni vLLM; para esos entornos hay que usar el adaptador sobre la base.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos o negativos en la clasificacion, especialmente en pares ambiguos de marca o variante.
- Intervalos de confianza amplios (en torno a 0,28) y medicion en hardware unico y un solo dia, lo que limita la generalizacion de las cifras.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones del adaptador original siguen vigentes en esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pedrohmvv/tcc-em-pxp-qwen3.5-2b-lora-mlx-8bit
- Adaptador LoRA original: https://huggingface.co/pedrohmvv/tcc-em-pxp-qwen3.5-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto (script `scripts/inferencia_local_pxp.py`): no disponible como URL en la informacion proporcionada
