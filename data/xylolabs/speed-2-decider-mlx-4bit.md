# Xylolabs/Speed-2-Decider-MLX-4bit

## Resumen

Speed-2-Decider es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) entrenado desde cero para "decisiones tipadas": dado un estado y un conjunto de opciones, selecciona la opción óptima y devuelve probabilidades calibradas. Lo desarrolla Xylolabs (copyright de Jiyong Youn / Xylolabs Inc.) a partir del modelo base sKT-Ai-Labs/Speed-2-Decider, y esta ficha concreta es la cuantización MLX de 4 bits para Apple Silicon.

La pieza publicada por Xylolabs es una conversión cuantizada, no un entrenamiento nuevo: mapea sin pérdidas el modelo `Speed2CausalLM` original a la arquitectura estándar `MixtralForCausalLM` (PCC = 1.000000) y aplica cuantización de 4 bits con `group_size=64`, dejando los embeddings atados y la atención en 8 bits y los routers MoE en FP16. El resultado pesa 0,491 GB en disco (0,5 GB de repositorio) y está pensado para entornos con memoria limitada.

Su relevancia es doble: por un lado, ofrece un formato nativo de MLX ejecutable en Macs con Apple Silicon mediante `mlx-lm`; por otro, permite evaluar un modelo orientado a decisiones estructuradas (enrutado, clasificación, selección de acciones en agentes) con coste de memoria muy bajo, algo poco común frente a los modelos generalistas de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mixtral; mapeo sin pérdidas desde `Speed2CausalLM` a `MixtralForCausalLM` |
| Parametros totales | No disponible (el recuento de parámetros publicado no está verificado) |
| Parametros activos | No disponible (es MoE, pero no se informa del número de expertos activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4 bits (`group_size=64`), con embeddings atados y atención en 8 bits y routers MoE en FP16; existen variantes MLX 3/6/8 bits, GGUF y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 0,491 GB de pesos) |

| Metadato adicional | Valor |
|---|---|
| ID de Hugging Face | Xylolabs/Speed-2-Decider-MLX-4bit |
| Modelo base | sKT-Ai-Labs/Speed-2-Decider (revisión `e2801430d4b3`) |
| Librería | mlx |
| Pipeline | text-generation |
| Descargas / likes | 68 / 0 |
| Creado / actualizado | 20-12-2026 / 24-12-2026 |

## Arquitectura y entrenamiento

El modelo base es un MoE estilo Mixtral entrenado desde cero para decisiones tipadas. La conversión de Xylolabs transforma la clase `Speed2CausalLM` en `MixtralForCausalLM` de forma "sin pérdidas", con un coeficiente de correlación de Pearson de 1,000000 entre las salidas antes y después del mapeo, lo que indica equivalencia funcional del grafo. Sobre esa base se aplica cuantización MLX de 4 bits con tamaño de grupo 64; de forma selectiva, los embeddings atados y las capas de atención se mantienen en 8 bits, y los routers de los expertos en FP16, presumiblemente para preservar la precisión de la selección de expertos, que es crítica en un MoE.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; tampoco se documentan innovaciones de decodificación (especulativa, etc.) ni detalles de atención lineal o híbrida. El único dato de evaluación de la conversión es cualitativo y cuantitativo a nivel de fidelidad: pérdida KL media de 0,024807 frente al modelo original y acuerdo top-1 del 87,34 % en el conjunto de evaluación interno del autor de la cuantización.

## Capacidades

- Generación de texto y conversación (`text-generation`, etiqueta `conversational`).
- Decisiones tipadas: selección de una opción entre un conjunto cerrado de candidatos (`true`/`false`, categorías, etiquetas, acciones), con probabilidades normalizadas y calibradas sobre las opciones.
- Clasificación y enrutado de texto con etiquetas arbitrarias definidas en el prompt.
- Razonamiento de tipo "siguiente acción" en el contexto de agentes, al recibir un estado y una lista de acciones posibles.
- Ejecución en Apple Silicon mediante `mlx-lm` (CLI `mlx_lm.generate` y API de Python), lo que habilita despliegue local en Macs.
- No se documentan capacidades de visión, audio, tool calling explícito, ni idiomas soportados; no hay evidencia disponible de soporte multilingüe más allá de lo que permita el modelo base.
- No se documenta modo de razonamiento con etiquetas think ni decodificación especulativa.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del usuario y una lista de equipos destino ("billing", "shipping", "technical") y devuelve la opción con mayor probabilidad; el ejemplo de la model card (mensaje sobre cargo duplicado → `billing` con 0,56, `shipping` 0,29, `technical` 0,15) muestra el flujo típico. Es adecuado porque devuelve distribución de probabilidad, no solo texto libre.
- Toma de decisiones binarias en pipelines: preguntas como "¿debemos emitir reembolso?" con opciones `true`/`false` se resuelven con una única llamada y probabilidad calibrada, útil para umbrales automáticos en sistemas de riesgo o atención al cliente.
- Agentes multi-acción: al recibir el estado del entorno y un menú de acciones, el modelo selecciona la siguiente acción a ejecutar; encaja con MoE de tamaño reducido y latencia baja en hardware de consumer (Macs Apple Silicon).
- Clasificación de documentos en backoffice: definir las categorías en el prompt y usar la salida como etiqueta; al ser un modelo instruido explícitamente para opciones, evita la post-procesabilidad frágil de un modelo de chat genérico.
- Filtrado previo (guardrail ligero): decidir entre "permitir" o "bloquear" una petición con bajo consumo de memoria (0,491 GB de pesos), ejecutable en un Mac portátil.
- Pruebas A/B y evaluación de modelos: el propio repo incluye métricas de fidelidad (KL media y acuerdo top-1) frente al modelo original, lo que permite usar esta cuantización como referencia para validar despliegues MLX frente a otras cuantizaciones (3/6/8 bits, GGUF, NVFP4).

## Benchmarks y rendimiento

La model card de la conversión publica datos de fidelidad respecto al modelo original en el conjunto de evaluación propio (no son benchmarks estándar como MMLU o HumanEval, que no están disponibles):

| Build | Pesos (GB) | KL media | Top-1 medio | Decisión sobre 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0,416 | 0,045838 | 81,67 % | 53/64 (82,8 %) |
| MLX-4bit (esta ficha) | 0,491 | 0,024807 | 87,34 % | 58/64 (90,6 %) |
| MLX-6bit | 0,642 | 0,015532 | 90,19 % | 59/64 (92,2 %) |
| MLX-8bit | 0,793 | 0,014588 | 90,58 % | 60/64 (93,8 %) |

No se han publicado resultados de benchmarks en la información disponible para tareas estándar (MMLU, HumanEval, GSM8K, etc.) ni comparativas frente a otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los pesos ocupan 0,491 GB en 4 bits; con overhead de runtime y KV cache, el consumo total estará en el rango de 1 GB o menos para上下文 cortos, aunque no se publica una cifra oficial.
- Hardware objetivo: Apple Silicon (MLX). No se documenta ejecución en CUDA con estos pesos concretos; para GPU NVIDIA existen formatos alternativos (GGUF y NVFP4) publicados por el mismo autor.
- ¿Cabe en consumer GPU? El tamaño de pesos sí, pero la librería nativa es MLX; en GPUs consumer NVIDIA haría falta la variante GGUF o NVFP4.
- Opciones de despliegue: `mlx-lm` (incluida en el quickstart) y `mlx_lm.generate`; el modelo base se ejecuta con `transformers` + `trust_remote_code=True` en CUDA y bfloat16, aunque esta build concreta es MLX.
- Latencia y throughput: no disponibles.
- El modelo base requiere código remoto (`trust_remote_code`) en transformers, lo que añade una dependencia de confianza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed-2-Decider MLX-4bit (esta ficha) | No disponible (MoE) | No disponible | KL=0,024807, top-1=87,34 %, 58/64 decisiones | Apache-2.0 | Hugging Face, MLX |
| Speed-2-Decider MLX-8bit | No disponible (MoE) | No disponible | KL=0,014588, top-1=90,58 %, 60/64 | Apache-2.0 | Hugging Face, MLX |
| Speed-2-Decider GGUF | No disponible (MoE) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Speed-2-Decider NVFP4 | No disponible (MoE) | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de modelos comparables de la misma categoría (decisiones tipadas sobre MoE) en la información proporcionada; las únicas alternativas documentadas son las otras cuantizaciones y formatos del propio Speed-2-Decider.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: frente a 8 bits, esta build baja del 90,58 % al 87,34 % de acuerdo top-1 y la decisión pasa de 60/64 a 58/64. Para aplicaciones sensibles conviene usar 6 u 8 bits.
- Sesgos: no se documentan, pero al ser un modelo entrenado desde cero para decisiones, hereda los sesgos del dataset de entrenamiento, cuyo contenido no se describe.
- Alucinación: aunque su tarea principal es selección cerrada de opciones, no hay garantía de que respete el formato en inputs fuera de distribución.
- Contexto: no se informa de la longitud de contexto; no debe asumirse un contexto largo.
- Idiomas: no se especifican idiomas soportados; no hay evidencia de multilingüismo.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código del autor; auditar antes de usar en producción.
- El recuento de parámetros no está verificado y no debe usarse para inferir VRAM o tamaño.
- Solo se publican métricas internas de fidelidad a la cuantización; no hay benchmarks de tareas externas que permitan comparar con modelos generalistas.
- Advertencia de la propia model card: la build de 3 bits está por debajo de 4,5 bpw; esta de 4 bits está pensada para entornos con memoria limitada, no como réplica exacta del modelo original.
- La fecha de creación y actualización del repo (diciembre de 2026) y el escaso número de descargas (68) indican que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Variante GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Variante MLX 3 bits: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Variante MLX 6 bits: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
