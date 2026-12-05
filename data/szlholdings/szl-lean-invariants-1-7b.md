# SZLHOLDINGS/SZL-Lean-Invariants-1.7B

## Resumen

SZL-Lean-Invariants-1.7B es un adaptador QLoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. No se trata de un modelo completo, sino de un conjunto de pesos PEFT (LoRA con rango 8 y configuración rsLoRA) que se carga sobre el transformer de 1,7 mil millones de parámetros de Qwen. El adaptador se ha entrenado mediante SFT supervisado sobre el dataset SZLHOLDINGS/lean-invariants-sft-v1, un conjunto de 304 filas orientado a invariantes formales y razonamiento tipo Lean.

El modelo se enmarca en la campaña interna "W28T9 estate resurrection lane" de SZL Holdings, una iniciativa de recuperación de adaptadores con trazabilidad de recibos (receipts-first). La model card incluye ficheros de auditoría con hashes SHA-256, un manifiesto holográfico firmado y recibos de entrenamiento que documentan la ejecución: 120 pasos, 3,16 épocas, pérdida de entrenamiento de 1,69 y un tiempo de ejecución de 160,82 segundos sobre una NVIDIA RTX A6000.

Su relevancia es limitada y muy específica: es un adaptador pequeño, de nicho, con pocas descargas (116) y un único like, pensado para experimentación interna más que para producción general. La licencia Apache 2.0 y el hecho de heredar la arquitectura de Qwen3-1.7B lo hacen fácil de probar, pero su valor real depende de si la tarea de invariantes Lean justifica el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) + adaptador LoRA (PEFT) |
| Parametros totales | 1,7 mil millones (modelo base); adaptador LoRA de rango 8 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-1.7B; no confirmada en la información) |
| Tipos de cuantizacion | QLoRA (cuantización 4-bit durante el entrenamiento); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); librería peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros. El ajuste se realizó con QLoRA: el modelo base se cuantiza a 4 bits y se entrenan únicamente los pesos LoRA de rango 8 con rsLoRA (rank-stabilized LoRA), una variante que estabiliza el entrenamiento al escalar la contribución del adaptador por la raíz del rango. La relación declarada en el YAML es `adapter`, por lo que no se distribuyen los pesos completos del modelo.

El entrenamiento usó SFT sobre el dataset SZLHOLDINGS/lean-invariants-sft-v1, con 304 filas, 120 pasos y 3,16 épocas. La pérdida final de entrenamiento fue de 1,6904 y el tiempo total de 160,82 segundos en una RTX A6000 (49.140 MiB de VRAM, driver 595.91.07). No se documentan fases de RLHF, DPO ni datos de preferencias. La model card incluye recibos verificables (training_receipt.json, training_receipt.unsloth.json) con hashes SHA-256, lo que aporta trazabilidad poco habitual en adaptadores de este tamaño.

## Capacidades

- Generación de texto conversacional sobre el modelo base Qwen3-1.7B.
- Razonamiento sobre invariantes formales y tareas tipo Lean, según el dataset de entrenamiento declarado.
- Herencia de las capacidades del modelo base Qwen3-1.7B (generación, código y matemáticas básicas), aunque el adaptador puede degradarlas al estar especializado.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Experimentación con invariantes formales: el adaptador se puede cargar sobre Qwen3-1.7B para probar la generación de invariantes en asistentes de demostración Lean, aprovechando el ajuste específico del dataset.
- Investigación en ajuste eficiente: sirve como ejemplo reproducible de QLoRA con rsLoRA y recibos de entrenamiento auditables para estudiar configuraciones de bajo rango.
- Prototipado de asistentes matemáticos de nicho: con 1,7B de parámetros y un adaptador ligero, se puede desplegar en local para validar flujos de razonamiento formal antes de escalar a modelos mayores.
- Docencia y formación: el reducido tamaño permite ejecutarlo en hardware de consumo y explicar el ciclo completo de QLoRA, desde la cuantización 4-bit hasta la carga del adaptador con PEFT.
- Evaluación de trazabilidad: los ficheros de recibos y el manifiesto firmado permiten auditar la procedencia de los pesos en entornos donde se exige reproducibilidad.
- Base para fine-tuning adicional: al ser un adaptador Apache 2.0 sobre Qwen3-1.7B, se puede combinar con otros adaptadores o continuar el entrenamiento con datos propios de dominios formales.

## Benchmarks y rendimiento

La model card reporta una evaluación interna denominada "estate-battery-6probe" con un resultado de 3/6 (3 aciertos de 6 pruebas) sobre una RTX A6000. No se especifican los nombres ni la naturaleza de las seis pruebas.

| Evaluacion | Resultado | Base |
|---|---|---|
| estate-battery-6probe | 3/6 (pass=3, n=6) | evaluations/estate-battery-6probe.json |
| Pérdida de entrenamiento | 1,6904 | training_receipt.json |
| Pasos / épocas | 120 / 3,16 | training_receipt.json |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP16 requiere aproximadamente 3,4 GB; en 4-bit, alrededor de 1 GB. El adaptador LoRA añade una cantidad marginal (rango 8).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues mayores.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en FP16 y en 4 GB o más con cuantización 4-bit.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; llama.cpp u Ollama si se fusiona y convierte a GGUF; vLLM o TGI tras fusionar el adaptador con el modelo base.
- Latencia y throughput: no disponible en la información proporcionada. El entrenamiento se completó en 160,82 segundos sobre una RTX A6000, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZL-Lean-Invariants-1.7B | 1,7B (base) + LoRA r8 | No disponible | Apache 2.0 | safetensors (PEFT) | Adaptador especializado en invariantes Lean |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base sin ajuste; capacidades generales |
| Adaptadores LoRA genéricos sobre Qwen3-1.7B | 1,7B (base) + LoRA | No disponible | Variable | safetensors (PEFT) | Sin dataset ni recibos auditables documentados |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere descargar y cargar Qwen/Qwen3-1.7B por separado.
- El dataset de entrenamiento es muy pequeño (304 filas), lo que limita la generalización y aumenta el riesgo de sobreajuste.
- El resultado de la evaluación interna es 3/6, es decir, la mitad de las pruebas fallidas; no hay evidencia de rendimiento sólido.
- No se documentan sesgos conocidos, pero al heredar el modelo base puede reproducir los sesgos de Qwen3-1.7B.
- Riesgo de alucinación inherente a los modelos de 1,7B, especialmente en razonamiento formal y matemáticas.
- Idiomas soportados no declarados; el comportamiento multilingüe no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantías ni soporte.
- La nomenclatura y la parafernalia de la model card (nombres en quechua, manifiestos holográficos) no implican validación externa; conviene tratar las afirmaciones como declaraciones del autor.
- No hay información sobre tool calling, agentes ni modo thinking; no asumir estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Lean-Invariants-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/lean-invariants-sft-v1
- Organización: https://huggingface.co/SZLHOLDINGS
- Repositorio del autor: https://github.com/szl-holdings
