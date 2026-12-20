# Xylolabs/Pine-1

## Resumen

Pine-1 es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por Xylolabs, obtenido mediante fine-tuning de Qwen/Qwen4-35B-A3B. El modelo esta orientado a razonamiento, generacion de codigo y uso de herramientas (tool calling), con soporte adicional de vision y coreano como idioma no ingles. Su arquitectura combina 40 capas hibridas de Gated DeltaNet y atencion dispersa (sparse attention), 256 expertos y una tabla de n-gramas de 20B, junto con un codificador de vision y decodificacion especulativa nativa (MTP).

Con 35B parametros totales y aproximadamente 3B activos por token, Pine-1 se posiciona como una alternativa eficiente en inferencia dentro de la categoria de modelos MoE de rango medio. Su relevancia actual radica en que mejora de forma sustancial los resultados de su modelo base en benchmarks de razonamiento (MMLU-Pro, SuperGPQA, AIME), codigo (LiveCodeBench, HumanEval+) e instrucciones (IFEval, IFBench), manteniendo una licencia permisiva Apache-2.0 y pesos en formato safetensors compatibles con transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (Gated DeltaNet + Sparse Attention), 256 expertos, vision encoder, MTP nativo |
| Parametros totales | 35B (56.823.261.843 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | 3B (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, MLX-8bit, MLX-4bit (variantes publicadas por el autor) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Pine-1 es un fine-tuning de Qwen/Qwen4-35B-A3B. La arquitectura base es un transformer Mixture of Experts con 40 capas hibridas que alternan Gated DeltaNet (un mecanismo de atencion lineal recurrente) y atencion dispersa, con 256 expertos y una tabla de n-gramas de 20B parametros. Incorpora un codificador de vision para entrada image-text-to-text y decodificacion especulativa nativa mediante Multi-Token Prediction (MTP), lo que reduce la latencia en generacion autoregresiva.

El entrenamiento se realizo como fine-tuning del modelo base Qwen4-35B-A3B, con enfasis en razonamiento, codigo y uso de herramientas, y con soporte anadido de coreano. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo admite modos de razonamiento con etiquetas think (niveles low/high) y modo directo sin razonamiento (off).

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking configurable (low/high/off).
- Generacion y analisis de codigo, con buen rendimiento en LiveCodeBench v6 y HumanEval+.
- Matematicas y razonamiento cientifico (AIME 2026, GPQA Diamond).
- Capacidades de vision: entrada image-text-to-text mediante codificador de vision.
- Soporte de tool calling y function calling, orientado a agentes.
- Razonamiento multi-step y uso en pipelines de agentes (AutomationBench).
- Multilingue: ingles y coreano, con metricas especificas de pureza linguistica en coreano (KoBALT-700 CJK Leak).
- Decodificacion especulativa nativa (MTP) para acelerar la inferencia.
- Seguimiento de instrucciones (IFEval, IFBench).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos, gracias a su soporte de function calling y modo thinking para resolver consultas complejas.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores, aprovechando su rendimiento en LiveCodeBench v6 (57,7%) y HumanEval+ (78,7%).
- Agentes de automatizacion: adecuado para flujos de trabajo con herramientas externas (Zapier, APIs) gracias a su capacidad de razonamiento multi-paso y tool calling.
- Asistente multimodal: al incorporar codificador de vision, puede analizar imagenes junto con texto para tareas de soporte tecnico, documentacion o accesibilidad.
- Aplicaciones en coreano: con soporte nativo de coreano y metricas de pureza linguistica, es util para atencion al cliente, generacion de contenido y analisis en ese idioma.
- Razonamiento cientifico y educativo: util para resolver problemas de matematicas y ciencia (AIME, GPQA) en plataformas de tutoria o evaluacion.
- Despliegue en entornos con recursos limitados: al ser MoE con 3B parametros activos, permite inferencia mas economica que modelos densos de tamano equivalente, con variantes cuantizadas GGUF y MLX para hardware consumer.

## Benchmarks y rendimiento

| Benchmark | Pine-1 | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Parametros | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83,3% / 86,4% | 90,0% / 86,9% | 93,3% / 80,3% | 50,0% / 70,7% |
| MMLU-Pro / SuperGPQA | 83,6% / 64,8% | 82,7% / 59,8% | 80,4% / 59,8% | 64,7% / 41,3% |
| LiveCodeBench v6 / HumanEval+ | 57,7% / 78,7% | 66,3% / 80,5% | 55,4% / 78,7% | 36,6% / 76,2% |
| IFEval (EN) / IFBench | 90,4% / 50,9% | 96,3% / 86,9% | 86,7% / 81,1% | 74,3% / 22,1% |
| CLIcK / KMMLU-Pro / KoBALT | 79,8% / 70,2% / 55,1% | 90,8% / 75,6% / 65,4% | 84,9% / 72,5% / 58,9% | 78,4% / 65,9% / 50,7% |
| 2027 CSAT (Std /450) | 383,3 | 365,5 | 347,6 | 395,0 |
| AutomationBench (Zapier 60Q) | 26,7% | 13,3% | 1,7% | 46,7% |
| AutomationBench-AA / OfficeQA Pro (ref) | no disponible | 64,0% / 69,9% | 20,3% / no disponible | no disponible |
| KoBALT-700 CJK Leak (menor mejor) | 8,7% | 13,7% | 28,1% | 29,1% |

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos completos en bfloat16 (repo de 113,7 GB) se requiere aproximadamente 114 GB de VRAM; con cuantizacion GGUF 4-bit el requisito baja a unos 20-25 GB; con MLX-8bit alrededor de 35-40 GB.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para pesos completos en bfloat16; para cuantizaciones 8-bit/4-bit pueden usarse A100 40 GB, L40S o RTX 4090 (24 GB) con GGUF 4-bit.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) o GPUs con 24 GB o mas usando cuantizacion GGUF 4-bit; no cabe en consumer GPU con pesos completos.
- Opciones de despliegue: vLLM (recomendado por el autor con `--trust-remote-code --dtype bfloat16`), transformers, llama.cpp/GGUF, MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la decodificacion especulativa nativa (MTP) deberia reducir la latencia frente a decodificacion autoregresiva estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pine-1 | 35B-A3B | no disponible | Apache-2.0 | Hugging Face (Xylolabs/Pine-1) |
| Qwen4-35B-A3B | 35B-A3B | no disponible | no disponible | Hugging Face (Qwen) |
| Solar Mini 4.5 | 34B-A3B | no disponible | no disponible | no disponible |
| Mi:dm K 3.0 Pro | 120B-A12B | no disponible | no disponible | no disponible |

Pine-1 supera a su base Qwen4-35B-A3B en practicamente todos los benchmarks reportados (MMLU-Pro 83,6% frente a 64,7%; SuperGPQA 64,8% frente a 41,3%; LiveCodeBench v6 57,7% frente a 36,6%). Frente a Solar Mini 4.5 y Mi:dm K 3.0 Pro, Pine-1 destaca en MMLU-Pro, SuperGPQA y pureza linguistica en coreano (KoBALT-700 CJK Leak de 8,7%), aunque queda por detras en IFEval/IFBench y en algunos benchmarks de codigo y coreano. En AutomationBench (Zapier), Pine-1 obtiene 26,7% frente al 13,3% de Solar Mini 4.5 y el 1,7% de Mi:dm K 3.0 Pro, aunque Qwen4-35B-A3B reporta 46,7% en esa misma prueba.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un fine-tuning de Qwen4, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el modo thinking puede mitigarlo parcialmente pero no lo elimina.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita a ingles y coreano, sin garantias en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe mantener el aviso de copyright (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.) y las condiciones de la licencia.
- Caveats para produccion: requiere `trust_remote_code=True` en transformers y vLLM, lo que implica ejecutar codigo remoto; el modelo esta en estado Preview (Pine-1-Preview en la model card) y puede cambiar; el repo ocupa 113,7 GB, lo que exige infraestructura de almacenamiento y ancho de banda considerables; algunos benchmarks de referencia (AutomationBench-AA, OfficeQA Pro) no estan disponibles para Pine-1.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF
- MLX-8bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- MLX-4bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit
- Web de Xylolabs: https://xylolabs.com/en/
