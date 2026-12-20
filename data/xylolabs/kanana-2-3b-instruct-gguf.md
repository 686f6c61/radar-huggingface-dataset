# Xylolabs/kanana-2-3b-instruct-GGUF

## Resumen

kanana-2-3b-instruct-GGUF es una cuantización en formato GGUF del modelo kakaocorp/kanana-2-3b-instruct, publicada por Xylolabs. El modelo base es Kanana-2-3B-Instruct, el modelo instruido de 3B parámetros de la segunda serie de Small Language Models (SLM) de Kakao, preentrenado desde cero en clústeres de TPU y mejorado posteriormente con fine-tuning supervisado y aprendizaje por refuerzo. Esta versión cuantizada permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha de cuantización radica en la documentación detallada de degradación de precisión: Xylolabs publica medidas de divergencia KL (WikiText-2, chat y texto retenido) y de concordancia top-1 frente al modelo BF16 para cada nivel de cuantización, lo que permite elegir el punto de equilibrio entre tamaño y fidelidad con datos medidos en NVIDIA DGX Spark. El modelo base destaca por su soporte nativo de contexto de 32.768 tokens, un tokenizador optimizado para coreano (más del 30 % de mejora en eficiencia respecto a la generación anterior) y, en los derivados 1.3B, Sliding Window Attention con reducción de KV-cache de hasta el 72,7 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (no disponible detalle exacto en la ficha; la serie 1.3B usa SWA en layout 3:1) |
| Parametros totales | 3.508.972.032 (~3,5B) |
| Parametros activos | no disponible (no consta si es MoE; todo indica modelo denso) |
| Longitud de contexto | 32.768 tokens (serie Kanana-2) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, IQ4_NL, IQ4_XS, Q3_K_M (imatrix) |
| Idiomas soportados | no disponible (optimizado para coreano según el tokenizador de la serie) |
| Licencia | kanana-open-license (other) |
| Formato de pesos | GGUF (cuantizado con imatrix) |

## Arquitectura y entrenamiento

El modelo base, Kanana-2-3B-Instruct, es un transformer de 3B parámetros preentrenado desde cero por Kakao en clústeres de TPU. Tras el preentrenamiento, el modelo pasó por un postentrenamiento con fine-tuning supervisado (SFT) y aprendizaje por refuerzo para mejorar el seguimiento de instrucciones y el razonamiento. Kakao declara que no se usaron datos de usuarios de Kakao ni en el preentrenamiento ni en el postentrenamiento.

La serie Kanana-2 incorpora un tokenizador propio que mejora la eficiencia de tokenización del coreano en más de un 30 % respecto a la generación anterior, y soporte nativo de contexto de 32.768 tokens. En los modelos comprimidos de la serie (1.3B) se emplea un pipeline de pruning y destilación en cascada (3B → 2B → 1.3B → 0.9B) y Sliding Window Attention con tamaño de ventana de 1024 en un layout híbrido 3:1 (ventana deslizante / atención completa), con YaRN aplicado a las capas de atención completa; no consta en la ficha si el modelo de 3B cuantizado aquí adopta SWA. Esta versión de Xylolabs añade cuantización GGUF con matrices de importancia (imatrix), midiendo la divergencia KL de cada cuant contra BF16.

## Capacidades

- Generacion de texto conversacional: modelo instruido con pipeline text-generation y tag conversational.
- Seguimiento de instrucciones y razonamiento: mejorado mediante SFT y aprendizaje por refuerzo en el postentrenamiento.
- Procesamiento eficiente del coreano: tokenizador de la serie con más del 30 % de mejora en eficiencia de tokenización coreana.
- Contexto largo: soporte nativo de hasta 32.768 tokens de ventana de contexto.
- Ejecucion local: formato GGUF compatible con llama.cpp, Ollama y otras herramientas de inferencia local.
- Tool calling y capacidades de agentes: no disponible (no se documenta en la model card).
- Vision, audio o modalidades adicionales: no disponible (modelo de solo texto según la información publicada).

## Casos de uso

- Asistentes conversacionales en coreano: el modelo instruido, con tokenizador optimizado para coreano y contexto de 32K, es adecuado para chatbots multirturno con conversaciones largas en dispositivos locales.
- Despliegue en hardware de consumo: con cuants de 1,98 GB (IQ4_XS) a 3,73 GB (Q8_0), cabe en GPUs de consumo e incluso en equipos sin GPU dedicada, ideal para prototipado local sin coste de API.
- Aplicaciones on-device y edge: la filosofía SLM de la serie Kanana-2 y los cuants Q3/Q4 permiten integrar el modelo en aplicaciones de escritorio o móviles con memoria limitada.
- Selección de cuant basada en datos: equipos que necesiten equilibrar calidad y memoria pueden usar las tablas KL publicadas para elegir, por ejemplo, Q6_K (2,88 GB, KL medio 0,01430) en lugar de Q8_0 con degradación mínima.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir o analizar documentos de longitud considerable en inferencia local.
- RAG local: combinado con un recuperador, el modelo puede servir como generador en pipelines de generación aumentada por recuperación ejecutados íntegramente en local, preservando la privacidad de los datos.
- Investigacion sobre cuantizacion: las métricas de divergencia KL por nivel de bits son útiles como referencia para estudios de degradación por cuantización en modelos de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni del modelo base ni de la cuantización en la información disponible. Xylolabs sí publica métricas de fidelidad de cuantización frente a BF16, medidas en NVIDIA DGX Spark con llama.cpp (b13270, -ngl 99):

| Quant | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Concordancia top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,73 GB | 0,00271 | 0,00249 | 0,00301 | 0,00274 | 97,53 % | 6/7 |
| Q6_K | 2,88 GB | 0,01318 | 0,01321 | 0,01651 | 0,01430 | 94,25 % | 7/7 |
| Q5_K_M | 2,51 GB | 0,04539 | 0,04533 | 0,04990 | 0,04687 | 89,91 % | 6/7 |
| Q5_K_S | 2,46 GB | 0,05068 | 0,04884 | 0,05696 | 0,05216 | 89,31 % | 6/7 |
| IQ4_NL | 2,07 GB | 0,19011 | 0,21111 | 0,20262 | 0,20128 | 79,78 % | 6/7 |
| IQ4_XS | 1,98 GB | 0,19931 | 0,22224 | 0,20850 | 0,21001 | 79,45 % | 6/7 |
| Q3_K_M | 1,79 GB | 1,06837 | 1,00117 | 0,98519 | 1,01824 | 57,83 % | 5/7 |

Los cuants IQ4_XS y Q3_K_M se sitúan por debajo de 4,5 bpw y se recomiendan solo para entornos con memoria limitada; Q3_K_M muestra una degradación muy notable (KL medio 1,01824).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde ~2 GB (IQ4_XS, 1,98 GB) hasta ~4 GB (Q8_0, 3,73 GB) solo de pesos, más overhead de contexto y KV-cache; con contexto de 32K la memoria total será mayor.
- GPUs recomendadas: no disponible una recomendación oficial; por tamaño, cualquier GPU de consumo con 4-6 GB de VRAM (por ejemplo RTX 3060 de 6 GB o superior) ejecuta cómodamente los cuants Q5/Q6/Q8. Las mediciones de Xylolabs se realizaron en NVIDIA DGX Spark.
- Consumer GPUs: sí; todos los cuants caben en GPUs de consumo de 4 GB en adelante (Q3_K_M e IQ4_XS incluso en equipos con solo 2-3 GB de VRAM o en CPU).
- Opciones de despliegue: llama.cpp (comando de ejemplo: llama-cli -hf Xylolabs/kanana-2-3b-instruct-GGUF:Q5_K_S), y por extensión Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no aplican directamente a GGUF (requerirían los pesos originales safetensors del modelo base).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-GGUF (este) | ~3,5B | 32.768 | GGUF (Q3-Q8) | kanana-open-license | Cuantización con métricas KL publicadas |
| kanana-2-1.3b-instruct (Kakao) | 1,3B | 32.768 | safetensors | kanana-open-license | Derivado por pruning/destilación; SWA 3:1, KV-cache reducida ~72,7 % a 32K |
| Qwen2.5-3B-Instruct (Alibaba) | 3B | 32.768 (hasta 128K con YaRN) | safetensors/GGUF comunitarios | Apache 2.0 (Qwen license) | Multilingüe amplio, ecosistema GGUF muy amplio |
| Llama-3.2-3B-Instruct (Meta) | 3B | 128K | safetensors/GGUF comunitarios | Llama 3.2 Community License | Fuerte ecosistema, multilingüe oficial en varios idiomas |

Kanana-2-3B se diferencia por su optimización específica para coreano; Qwen2.5 y Llama 3.2 ofrecen mayor cobertura multilingüe y licencias más permisivas o más probadas comercialmente, pero sin la eficiencia de tokenización coreana de Kanana-2.

## Limitaciones y advertencias

- Licencia kanana-open-license (tipo "other"): conviene revisar el texto completo en LICENSE antes de cualquier uso comercial, ya que no es una licencia estándar permisiva como Apache 2.0 o MIT.
- Riesgo de alucinacion: no evaluado públicamente en la información disponible; al ser un SLM de 3B, la fiabilidad factual será inferior a la de modelos de mayor tamaño.
- Idiomas: la serie está optimizada para coreano; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- Degradacion por cuantizacion: Q3_K_M sufre una degradación severa (KL medio ~1,02, concordancia top-1 del 57,83 %); IQ4_XS e IQ4_NL también muestran KL notable (~0,20). Para calidad cercana al original se recomienda Q6_K o superior.
- Datos de evaluacion limitados: las métricas de Xylolabs miden fidelidad frente a BF16 (KL y concordancia), no capacidad absoluta del modelo.
- Sin documentacion de tool calling, agentes ni modalidades: no usar en escenarios que dependan de estas capacidades sin validación previa.
- Contexto: 32.768 tokens es inferior al de alternativas como Llama-3.2-3B (128K), lo que puede limitar casos de uso con documentos muy extensos.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Coleccion Kanana-2 SLM en Hugging Face: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre el desarrollo de Kanana-2 SLM: https://tech.kakao.com/posts/826
- Tabla completa de benchmarks de cuantizacion: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-GGUF/blob/main/accuracy-by-size.csv
- Kanana-2-3B-Base: https://huggingface.co/kakaocorp/kanana-2-3b-base
