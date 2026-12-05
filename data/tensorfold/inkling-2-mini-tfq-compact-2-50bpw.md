# TensorFold/Inkling-2-Mini-TFQ-Compact-2.50bpw

## Resumen

Inkling-2-Mini TFQ Compact 2.50bpw es una cuantización del modelo base thinkingmachines/Inkling-2-Mini, publicada por TensorFold bajo el formato propietario TFQ (TensorFold Quantization) en su variante TFP6 con precisión nativa int8 con signo. El modelo original es un Mixture-of-Experts de 26.4B parámetros con arquitectura de transformer con bucle (looped transformer): 24 capas físicas que ejecutan 48 visitas lógicas por token, con las capas L06 a L17 repetidas tres veces, 128 expertos enrutados por capa, dimensión oculta H=2304, dimensión intermedia I=1152 y un vocabulario activo de 200.058 tokens.

La relevancia de esta ficha concreta es que reduce el checkpoint original a 2.50 bits por peso en las matrices MoE, lo que permite que el núcleo del modelo ocupe 10.79 GiB y quepa en GPUs de consumo de 12 GB y 16 GB, así como en Macs con memoria unificada de 16 GB. Es una de las cinco variantes de la familia TFQ de TensorFold (Micro, Compact, Balanced, Pro y Ultra), y se posiciona como el punto de equilibrio entre tamaño y fidelidad de cuantización.

El checkpoint conserva intactos los componentes no MoE (atención, DeltaNet con compuerta, torre de visión, embeddings y lm_head, 3.59 GiB) y el cabezal opcional de decodificación especulativa MTP (0.59 GiB). La licencia es Apache 2.0 y el pipeline es image-text-to-text, por lo que admite entrada multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer), Mixture-of-Experts; 24 capas físicas, 48 visitas lógicas (L06..L17 repetidas 3x), 128 expertos enrutados por capa, H=2304, I=1152 |
| Parametros totales | 1.927.460.352 (según safetensors del repo); el modelo base se describe como 26.4B, discrepancia no aclarada en la información disponible |
| Parametros activos | no disponible (MoE con 128 expertos enrutados por capa, sin cifra de activación publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 (2.50 bpw) en matrices MoE; componentes no MoE en precisión original; soporta ejecución de activaciones int8 con Hadamard 128x128 (tfp6_a8) y BF16 (tfp6_a16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (TFQ, 24 shards MoE verificados XXH64) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucle: 24 capas físicas que se ejecutan en 48 visitas lógicas por token, con el tramo L06..L17 repetido tres veces. Incluye 128 expertos enrutados por capa, atención con gated DeltaNet, `attn_res`, torre de visión, embeddings con vocabulario activo de 200.058 tokens y softcapping de logits finales a 30.0. Dispone además de un cabezal MTP nativo para decodificación especulativa. Las capas L00..L19 del checkpoint original usan NVFP4 nativo y L20..L23 MXFP8 nativo.

La cuantización TFQ Compact aplica una calibración consciente del bucle de tres pasadas: ejecuta el forward exacto de 48 visitas (con diferencia máxima absoluta de 0.00000000 frente a la implementación oficial `Inkling2LoopForCausalLM`) y acumula Hessianos ponderados por w² y sensibilidades del jacobiano Softcapped-SwiGLU en las tres pasadas, de modo que el núcleo en bucle recibe mayor asignación de bits (+0.10 a 0.24 bpw por encima del preámbulo y la cola). Las 9.216 matrices MoE enrutadas se cuantizan con una estrategia MCKP global templada, con LDLQ-H en dos etapas y pulido por coordenadas de dos pasadas. No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Generación de código (etiqueta `coding`).
- Razonamiento matemático y de múltiples pasos, evaluado en dominios de chat, código, matemáticas, prosa y uso de herramientas.
- Entrada multimodal image-text-to-text mediante torre de visión.
- Decodificación especulativa nativa mediante cabezal MTP opcional.
- Ejecución de activaciones en int8 con Hadamard (tfp6_a8) o en BF16 (tfp6_a16).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en estación de trabajo local: el checkpoint cabe en una RTX 4070 o 3060 de 12 GB y permite autocompletado y generación de código sin depender de la nube, manteniendo el 95.44% de Top-1 respecto al modelo original.
- Chat multi-turno en Mac de 16 GB: al residir completamente en memoria unificada (10.79 GiB de núcleo), se puede desplegar un asistente conversacional local con contexto prolongado y baja latencia.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en un flujo único.
- Prototipado de agentes con tool calling: la evaluación incluyó el dominio de herramientas y el modelo conserva el 99.922% de Top-5, lo que lo hace apto para pipelines de agentes con llamadas a funciones.
- Servicio de inferencia en GPU de 16 GB: con el cabezal MTP activado (11.38 GiB totales) y margen de KV de 4.6 a 5.2 GiB, se puede montar un endpoint de inferencia para equipos pequeños.
- Investigación en cuantización: al ser una de cinco variantes con métricas KL y Top-1 documentadas, sirve para estudiar el compromiso entre bits por peso y fidelidad en arquitecturas MoE con bucle.
- Generación de texto en producción con licencia Apache 2.0: permite uso comercial sin restricciones adicionales, siempre que se respeten las condiciones de la licencia del modelo base.

## Benchmarks y rendimiento

Evaluación sobre 50 secuencias de 2.048 tokens (102.350 predicciones next-token, incluidas 46.262 de texto de asistente) en cinco dominios estrictamente reservados: chat, código, matemáticas, prosa y herramientas.

| Metrica | Valor |
|---|---|
| Model-Text KL | 0.024393 (A8) |
| Top-1 | 95.44% |
| Top-5 | 99.922% |
| Delta PPL | +1.205% |
| Paradas prematuras | 0 de 46.262 (0.000%) |
| Shards verificados | 24/24 XXH64 |

Comparativa interna de la familia TFQ (mismo modelo base):

| Variante | bpw | Nucleo / Total | KL | Top-1 | Delta PPL |
|---|---:|---:|---:|---:|---:|
| Micro | 2.00 | 9.37 / 9.96 GiB | 0.070282 | 92.62% | +4.686% |
| Compact (esta) | 2.50 | 10.79 / 11.38 GiB | 0.024393 | 95.44% | +1.205% |
| Balanced | 3.00 | 12.21 / 12.80 GiB | 0.014582 | 96.49% | +0.497% |
| Pro | 4.00 | 15.06 / 15.65 GiB | 0.004024 | 98.18% | -0.079% |
| Ultra | 4.50 | 16.48 / 17.08 GiB | 0.002631 | 98.56% | +0.009% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: 10.79 GiB para el núcleo sin MTP; 11.38 GiB con el cabezal MTP (0.59 GiB adicionales).
- GPU recomendadas: RTX 4070 y RTX 3060 de 12 GB (núcleo justo, con KV ajustada); RTX 5080, RTX 4080 y RTX 5060 Ti de 16 GB (holgura de 4.6 a 5.2 GiB para KV).
- Apple Silicon: Mac de 16 GB o 24 GB con memoria unificada, ejecución 100% residente.
- Cabe en GPU de consumo: sí, en modelos de 12 GB y 16 GB; en 12 GB conviene prescindir del MTP.
- Opciones de despliegue: el formato TFQ requiere el runtime TensorFold/TFQ (repositorios en GitHub); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini TFQ Compact (esta ficha) | 26.4B (MoE, bucle) | no disponible | TFQ 2.50 bpw | Apache 2.0 | Hugging Face, runtime TFQ |
| Inkling-2-Mini TFQ Micro | 26.4B (MoE, bucle) | no disponible | TFQ 2.00 bpw | Apache 2.0 | Hugging Face, runtime TFQ |
| Inkling-2-Mini TFQ Balanced | 26.4B (MoE, bucle) | no disponible | TFQ 3.00 bpw | Apache 2.0 | Hugging Face, runtime TFQ |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B (MoE, bucle) | no disponible | BF16/nativo | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2.50 bpw introduce una degradación medible: KL de 0.024393, Top-1 del 95.44% y un aumento de perplejidad del 1.205% respecto al modelo original.
- El modelo base presenta una discrepancia entre los 26.4B declarados en la model card y los 1.927.460.352 parámetros del safetensors del repo; conviene verificar la integridad del checkpoint antes de usarlo en producción.
- El formato TFQ es propietario de TensorFold y requiere su runtime específico; no hay evidencia de soporte en ecosistemas estándar como vLLM, llama.cpp u Ollama.
- El checkpoint está marcado con `inference: false` en su model card, lo que puede indicar que no está pensado para inferencia directa sin herramientas adicionales.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación en la información disponible.
- Aunque la licencia es Apache 2.0, el uso comercial debe respetar también las condiciones del modelo base thinkingmachines/Inkling-2-Mini.
- El repo tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del checkpoint.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Compact-2.50bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Variante Micro (2.00 bpw): https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Micro-2.00bpw
- Variante Balanced (3.00 bpw): https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Balanced-3.00bpw
- Variante Pro (4.00 bpw): https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Pro-4.00bpw
- Variante Ultra (4.50 bpw): https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Ultra-4.50bpw
- Variante del modelo Small (587B): https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-Compact-2.32bpw
