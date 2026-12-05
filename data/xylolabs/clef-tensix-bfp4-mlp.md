# Xylolabs/clef-Tensix-BFP4-MLP

## Resumen

Clef-Tensix-BFP4-MLP es una versión cuantizada de Cloudflare/clef, un modelo de decisión y clasificación de texto publicado por Xylolabs y optimizado para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo base, desarrollado por Cloudflare, resuelve un problema concreto: dado un estado estructurado (por ejemplo, un JSON con datos de negocio) y un conjunto de preguntas con opciones predefinidas, devuelve distribuciones de probabilidad sobre las opciones permitidas para cada pregunta. No es un modelo generativo de texto libre, sino un clasificador de decisión con esquema conjunto.

La variante de Xylolabs aplica cuantización de bloque de coma flotante (block floating point, BFP) sobre el modelo original: las proyecciones MLP se almacenan en `bfloat4_b`, mientras que la atención y las capas DeltaNet se mantienen en `bfloat8_b` y el resto en bf16. El resultado son 23,59 GB empaquetados frente a los 55,0 GB del repositorio completo, con una divergencia media de KL de 0,0094 respecto al modelo BF16 de referencia sobre 44 registros y 55 preguntas.

El modelo tiene 27.356.728.560 parámetros totales (según safetensors) y soporta inglés y coreano. Su relevancia actual radica en que demuestra un flujo de cuantización de precisión mixta orientado a aceleradores Tenstorrent, un hardware alternativo a las GPU convencionales, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (modelo de decisión con esquema conjunto) |
| Parámetros totales | 27.356.728.560 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16.384 tokens (según el rango de registros evaluados) |
| Tipos de cuantización | MLP en bfloat4_b; atención y DeltaNet en bfloat8_b; resto en bf16 |
| Idiomas soportados | inglés, coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado BFP para TT-NN) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef es un modelo de decisión con esquema conjunto: recibe un estado estructurado y un conjunto de preguntas tipadas (`choice`, `noul`, etc.) y produce logits por pregunta sobre las opciones permitidas. La arquitectura combina capas de atención con capas DeltaNet, una variante de atención lineal recurrente que reduce el coste computacional en secuencias largas. Los detalles exactos del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación de esta variante es el pipeline de cuantización de Xylolabs (`tensix-bfp-gptq` v0.1.0), que aplica GPTQ con formatos de bloque de coma flotante propios de TT-NN. Las proyecciones del backbone usan el layout matricial [in, out] de TT-NN, y el repositorio incluye scripts (`pack_tensix.py`, `verify_grid.py`) para empaquetar y verificar los pesos en el dispositivo. La evaluación de calidad se realiza mediante divergencia KL media entre las distribuciones de opciones permitidas del modelo cuantizado y el BF16, sobre registros de 152 a 16.384 tokens.

## Capacidades

- Clasificación de decisión: devuelve distribuciones de probabilidad sobre opciones predefinidas para preguntas tipadas sobre un estado estructurado.
- Preguntas de tipo `choice` con criterios explícitos por opción.
- Preguntas de tipo `noul` (respuesta sí/no o binaria según el esquema).
- Procesamiento de estados estructurados en formato JSON (facturas, registros de negocio, etc.).
- Manejo de contexto largo de hasta 16.384 tokens por registro.
- Capacidades multilingües limitadas a inglés y coreano.
- Ejecución en NPU Tenstorrent Tensix mediante TT-NN, además de inferencia en GPU con PyTorch/CUDA.
- No soporta generación de texto libre ni tool calling; es un modelo discriminativo, no generativo.

## Casos de uso

- Validación de facturas y documentos financieros: dado un JSON con datos de una factura, el modelo responde preguntas como el estado del pago o si el importe supera un umbral, devolviendo probabilidades calibradas por opción.
- Triaje de tickets de soporte: clasificar un estado estructurado de un ticket en categorías predefinidas (prioridad, departamento, tipo de incidencia) con umbrales de confianza explícitos.
- Enrutamiento de decisiones en pipelines de negocio: usar las distribuciones de salida para decidir automáticamente entre acciones permitidas, con la ventaja de que las opciones están acotadas por el esquema.
- Moderación o cumplimiento normativo: preguntas binarias sobre registros estructurados (por ejemplo, si un documento cumple una condición regulatoria) con salida probabilística auditable.
- Extracción de decisiones sobre datos coreanos e ingleses: el soporte bilingüe permite aplicar el mismo esquema a registros en ambos idiomas.
- Despliegue en hardware Tenstorrent: entornos que ya operan NPU Wormhole o Blackhole pueden ejecutar el modelo cuantizado en BFP4/BFP8 para reducir huella de memoria y aprovechar el acelerador.
- Evaluación de esquemas de decisión en investigación: servir como referencia cuantizada para medir el impacto de BFP4/BFP8 en la calidad de clasificación frente a BF16.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL media respecto a BF16, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Métrica | Valor |
|---|---|
| Divergencia KL media vs BF16 (BFP4) | 0,0093908380 |
| Registros evaluados | 44 |
| Preguntas evaluadas | 55 (40 etiquetadas) |
| Rango de longitud de registro | 152 a 16.384 tokens |
| Tamaño empaquetado (BFP4) | 23,59 GB |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 55,0 GB; la variante BFP4 empaquetada ocupa 23,59 GB. La inferencia en GPU con PyTorch requiere cargar los pesos en precisión de trabajo, por lo que se recomienda al menos 48 GB de VRAM para la variante cuantizada y 80 GB para el modelo completo en BF16.
- GPU recomendadas: A100 80 GB, H100 80 GB para el modelo completo; A6000 48 GB o L40S 48 GB como mínimo para la variante BFP4.
- GPU de consumo: no cabe en RTX 4090 (24 GB) con los 27.356 millones de parámetros, ni siquiera en la variante BFP4 empaquetada de 23,59 GB, que deja margen insuficiente para activaciones y contexto.
- Aceleradores objetivo: NPU Tenstorrent Wormhole y Blackhole mediante TT-NN, con formatos `bfloat4_b` y `bfloat8_b`.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch y CUDA; TT-NN para Tensix; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-Tensix-BFP4-MLP | 27.356 M | hasta 16.384 | BFP4/BFP8/BF16 mixta | Apache 2.0 | Hugging Face |
| Cloudflare/clef (base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Modelos de clasificación de decisión comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base ni de alternativas directas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo discriminativo: no genera texto libre ni admite tool calling; solo responde sobre opciones predefinidas en el esquema.
- Idiomas limitados a inglés y coreano; no se garantiza comportamiento en castellano.
- Riesgo de alucinación estructural: aunque las salidas están acotadas a opciones, las probabilidades pueden estar mal calibradas en estados fuera de distribución.
- La cuantización BFP4 introduce una divergencia KL media de 0,0094 frente a BF16; en dominios sensibles conviene validar con datos propios antes de producción.
- La inferencia en NPU Tensix requiere código personalizado (`joint_schema_model`, `pack_tensix.py`) y no es compatible con stacks estándar de Transformers sin adaptación.
- Sesgos del modelo base no documentados en la información disponible; hereda los del dataset de entrenamiento de Cloudflare/clef.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de `LICENSE` y `NOTICE` y citar la release original de Cloudflare/clef.
- El tamaño de 27.356 millones de parámetros impide su despliegue en GPU de consumo, incluso cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/clef-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix/blob/main/LICENSE
