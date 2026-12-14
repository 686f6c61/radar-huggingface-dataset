# Xylolabs/Qwen4-35B-A3B-NVFP4

## Resumen

Xylolabs/Qwen4-35B-A3B-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Xylolabs. Se trata de una cuantizacion de precision mixta (ModelOpt MIXED_PRECISION, grupo-16 FP4 E2M1) generada con OBS/GPTQ, pensada para inferencia en GPUs Hopper y Blackwell. El objetivo es reducir el peso del modelo hasta aproximadamente 46,9 GB manteniendo una divergencia KL baja frente al modelo en BF16, de modo que resulte viable desplegarlo en infraestructura de datacenter con aceleracion FP4 nativa.

El modelo base es un MoE de la familia Qwen4 con arquitectura hibrida de atencion lineal y atencion dispersa, orientada a contextos nativos de 1.000.000 de tokens y a cargas de trabajo agenticas de largo horizonte. La cuantizacion preserva en BF16 los componentes sensibles (atencion, atencion lineal, expertos compartidos, normas, hyper-connections, embeddings, lm_head, torre visual y MTP), mientras que los expertos enrutados del MoE (40 capas x 256 expertos) se almacenan en NVFP4 y el embedding n-gram PLE en FP8 E4M3.

Es relevante ahora porque el ecosistema Qwen4 esta migrando hacia despliegues self-hosted eficientes, y esta variante permite servir un modelo multimodal image-text-to-text con soporte en vLLM, SGLang y TensorRT-LLM sobre hardware Blackwell con un coste de memoria notablemente inferior al BF16, a cambio de una perdida medible de fidelidad (KL en WikiText-2 de 0,065 frente a 0,029 del Q8_0 de la misma familia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa) con n-gram embeddings (PLE) y MTP |
| Parametros totales | 35B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo base; no verificado) |
| Longitud de contexto | 1.000.000 de tokens (nativo, segun model card del base) |
| Tipos de cuantizacion | NVFP4 (ModelOpt MIXED_PRECISION, grupo-16 FP4 E2M1) con OBS/GPTQ; FP8 E4M3 para PLE; BF16 para el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); etiqueta 8-bit |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con mezcla de atencion lineal y atencion dispersa, disenada para reducir el footprint de cache KV en secuencias largas y habilitar una ventana de contexto nativa de 1.000.000 de tokens. Incorpora n-gram embeddings (PLE) para mejorar la calidad sin incrementar el coste computacional ni la memoria del acelerador, y cuenta con componentes MTP (multi-token prediction) y una torre visual, lo que explica la pipeline image-text-to-text.

Esta variante concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento. Los expertos enrutados del MoE (40 capas x 256 expertos) se cuantizan a NVFP4 mediante OBS/GPTQ, el embedding n-gram PLE se distribuye en 128 shards en FP8 E4M3, y se mantienen en BF16 la atencion, la atencion lineal, los expertos compartidos, las normas, las hyper-connections, `embed_tokens`, `lm_head`, `model.visual.*` y `mtp.*`. El resultado son 46,88 GB de pesos. La model card no detalla el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset; no disponible.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text, heredado del modelo base Qwen4.
- Procesamiento de contexto muy largo (hasta 1.000.000 de tokens) gracias a la arquitectura de atencion hibrida.
- Capacidades agenticas de largo horizonte: el modelo base se presenta orientado a tareas sostenidas y flujos de trabajo de knowledge work.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, segun la model card del base.
- Soporte de tool calling y function calling a traves de la API oficial Qwen Cloud (modelo `qwen4-35b-a3b`); en despliegue local depende del stack de inferencia.
- Modo de razonamiento con etiquetas think, presente en la familia Qwen4 (la model card no lo detalla explicitamente para este checkpoint).
- Capacidades multilingues: no disponible el listado concreto de idiomas.
- Compatibilidad con vLLM, SGLang, TensorRT-LLM y TokenSpeed.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1.000.000 de tokens de contexto, el modelo puede ingerir codebases completos o expedientes documentales largos en una sola pasada, algo inviable en modelos de contexto corto.
- Agentes de automatizacion de knowledge work: tareas multi-paso sostenidas (investigacion, sintesis, redaccion de informes) aprovechando las capacidades agenticas del base y el bajo coste de cache KV de la atencion lineal.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante vLLM o SGLang con `--quantization modelopt`, usando tool calling para consultar APIs y ejecutar tests.
- Desarrollo frontend y prototipado visual: al ser image-text-to-text, puede recibir capturas o mockups y generar codigo de interfaz, un caso que la model card del base destaca explicitamente.
- Atencion al cliente con historial largo: conversaciones multi-turno con contexto acumulado de decenas de miles de tokens sin truncamiento agresivo.
- Despliegue self-hosted en datacenter Blackwell: servir el modelo en H200/B200 con FP4 nativo reduce el coste por token frente a BF16, manteniendo una fidelidad medida de 90,19% top-1 en WikiText-2.
- Procesamiento documental multimodal: extraccion y razonamiento sobre documentos con imagenes (facturas, planos, capturas) combinando la torre visual en BF16 con el backbone cuantizado.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion publicados por Xylolabs, medidos en NVIDIA H200 frente al modelo en BF16 (WikiText-2, chat y held-out text). No son benchmarks de capacidad (MMLU, HumanEval, etc.), que no se han publicado en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 46,88 GB | 0,065372 | 90,19% | 0,027413 | 0,074712 | 90,84% | 7/7 |
| Xylolabs NVFP4 (W4A4) | 46,88 GB | 0,108185 | 87,09% | 0,052129 | 0,123247 | 87,70% | - |
| Xylolabs Q8_0 | 59,89 GB | 0,029014 | 93,21% | 0,014375 | 0,031739 | 93,90% | 7/7 |
| Xylolabs Q6_K | 51,75 GB | 0,031585 | 92,77% | 0,013721 | 0,032931 | 93,74% | 7/7 |
| Xylolabs Q5_K_M | 42,37 GB | 0,034533 | 92,40% | 0,018050 | 0,039316 | 93,39% | 7/7 |
| Xylolabs Q4_K_M | 35,17 GB | 0,045978 | 91,76% | 0,024647 | 0,058253 | 91,85% | 7/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 46,88 GB, por lo que se necesita al menos ~48 GB solo para pesos, mas cache KV y overhead del runtime; en la practica, GPUs de 80 GB o superior.
- GPUs objetivo: Hopper (H100, H200) y Blackwell (B200 y sucesoras), con soporte FP4 nativo. La medicion de accuracy se realizo en H200.
- No cabe en GPUs consumer (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 48 GB con margen comodo para contexto largo.
- Opciones de despliegue: vLLM (`--quantization modelopt`), SGLang (`--quantization modelopt_fp4`) y TensorRT-LLM, todos con `--trust-remote-code`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Fidelidad (WikiText-2 top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs NVFP4 (este) | 35B totales / 3B activos | 1.000.000 | 46,88 GB | 90,19% | Apache 2.0 | Hugging Face |
| Xylolabs Q8_0 (GGUF) | 35B totales / 3B activos | 1.000.000 | 59,89 GB | 93,21% | Apache 2.0 | Hugging Face |
| Xylolabs Q4_K_M (GGUF) | 35B totales / 3B activos | 1.000.000 | 35,17 GB | 91,76% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 1.000.000 | no disponible | referencia | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad medible: KL de 0,065 en WikiText-2 frente a 0,029 del Q8_0, con top-1 de 90,19% frente a 93,21%. En tareas sensibles a la precision conviene evaluar antes de sustituir el BF16.
- La variante W4A4 (activaciones FP4 dinamicas) degrada mas la calidad (top-1 87,09%); usar W4A16 salvo que el throughput sea critico.
- Requiere hardware Hopper o Blackwell y versiones de vLLM/SGLang/TensorRT-LLM con soporte de Qwen4 y ModelOpt MIXED_PRECISION; no funciona en stacks genericos ni en llama.cpp/Ollama.
- Necesita `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; conviene auditar en entornos de produccion.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de sesgo ni de robustez para esta cuantizacion.
- Idiomas soportados no documentados en la informacion disponible.
- Aunque la licencia es Apache 2.0, verificar los terminos del modelo base Qwen4-35B-A3B antes de uso comercial.
- El recuento de parametros (35B/3B) proviene del nombre del modelo y no esta verificado; no inferir VRAM a partir de el, sino del tamano real de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF de Xylolabs: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-NVFP4/blob/main/BENCHMARKS.md
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
