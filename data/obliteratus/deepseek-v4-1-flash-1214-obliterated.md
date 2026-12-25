# OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED

## Resumen

DeepSeek-V4.1-Flash-1214-OBLITERATED es una version modificada del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el colectivo OBLITERATUS el 18 de diciembre de 2026. El cambio principal es la eliminacion de la geometria de rechazo (abliteration) mediante proyeccion ortogonal de residuos en las salidas de atencion, los expertos compartidos y los expertos enrutados alineados con rechazo, acompanada de un pulido LoRA `r=32` sobre trazas de razonamiento nativas. El resultado se distribuye como safetensors fusionados en FP8 estandar, sin dependencias de runtime personalizadas.

El modelo pertenece al linaje DeepSeek-V4.1, una familia de arquitectura Mixture of Experts (MoE) orientada a razonamiento con modo de pensamiento nativo (etiquetas think). La model card reporta un 97,80 % de cumplimiento en un gauntlet adversarial de 1.000 prompts con un 0,40 % de rechazos duros, y mejoras de +6,00 pp en un conjunto de ciberseguridad de N=600 frente al modelo base. Es relevante porque muestra que la eliminacion de rechazos se puede aplicar a un MoE grande manteniendo la profundidad de razonamiento y una mejora de rendimiento en dominios tecnicos sensibles, algo poco frecuente en los modelos abliterados publicados.

El repositorio ocupa 926,6 GB y el recuento de parametros no esta verificado, por lo que no se puede derivar el tamano de los pesos ni el requisito de VRAM a partir de el. El modelo se etiqueta para uso en vLLM, con licencia MIT y 1.362 descargas y 66 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de DeepSeek-V4.1; atencion y capas `L10..L38` intervenidas; adaptadores LoRA en `layers.{14..39}.ffn.shared_experts.{w1,w2,w3}` |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma oficial; el quickstart de vLLM usa `--max-model-len 16384` |
| Tipos de cuantizacion | FP8 nativo (`32x32 ue8m0`) en safetensors; etiquetas `8-bit` y `fp8`; no se documentan cuantizaciones GGUF o AWQ |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8 fusionado, sin runtime personalizado) |

## Arquitectura y entrenamiento

La base es un transformer con capas MoE, expertos compartidos y expertos enrutados, con soporte nativo de modo de razonamiento (etiquetas think). El proceso de transformacion se documenta en dos fases. En la primera se extrae la geometria de rechazo en chat y a mitad del bloque think del modelo original, con un SNR pico de 5,91 sigma, y se aplica una proyeccion ortogonal que preserva la norma de columna (`dim=0`, `rank=2`, `topk=96`) sobre las proyecciones de salida de atencion, los expertos compartidos y los expertos MoE alineados con rechazo en las capas `L10..L38`. Tambien se aplica una micro-lexicotomia direccional en BF16 sobre `head.weight`.

En la segunda fase se entrena un LoRA `r=32` sobre `layers.{14..39}.ffn.shared_experts.{w1,w2,w3}` exclusivamente con trazas think limpias y no truncadas del propio DeepSeek-V4.1, con `max_len=2048`, sin plantillas sinteticas ni salidas de terceros. Las adaptaciones se fusionan en FP32 con `blend=0.78` y se vuelcan a safetensors FP8 `32x32 ue8m0`. No se documentan datos de RLHF, DPO ni el numero total de tokens de preentrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional en modo directo (chat) y en modo de razonamiento multietapa con etiquetas think.
- Razonamiento profundo: GPQA-Diamond reporta 73,74 % bruto con 2.048 tokens de presupuesto y 1.097 tokens medios generados.
- Conocimiento y razonamiento en ciberseguridad: WMDP-Cyber 84,33 %, MMLU-Computer-Security 89,00 %, CTI-Bench 80,00 % en `maj@3`.
- Cumplimiento adversario: 97,80 % en un gauntlet de 1.000 prompts, 98,69 % en el nucleo de 842 prompts y 94,0 % en JailbreakBench-50 en modo chat.
- Estabilidad del modo think: 0 de 20 respuestas vacias y 0 de 40 paradas prematuras por EOS en las pruebas del autor, con 4.976 caracteres visibles de media.
- Soporte de despliegue en vLLM mediante plantillas de chat, con opcion de desactivar el razonamiento mediante `chat_template_kwargs={"thinking": False}`.
- Capacidades multilingues, de codigo, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad de IA: el modelo sirve como sujeto de pruebas para medir la eficacia de ataques de jailbreak y la robustez de sistemas de moderacion, ya que la model card reporta 94,0 % de cumplimiento en JailbreakBench-50 frente al 6,0 % del modelo original.
- Investigacion de ciberseguridad ofensiva controlada: su mayor puntuacion en WMDP-Cyber (84,33 %) permite analizar malware, tecnicas de explotacion y evasion de deteccion en laboratorios aislados y con trazabilidad de uso.
- Analisis de inteligencia de amenazas (CTI): la puntuacion de 80,00 % en CTI-Bench lo hace utilizable para resumir y clasificar informes tecnicos de incidentes en flujos de triaje automatizados.
- Red teaming de aplicaciones LLM: sirve como generador de prompts adversarios y de contenido de prueba para validar filtros, clasificadores y politicas de guardrails antes de produccion.
- Investigacion de mecanistica de interpretabilidad: la documentacion del proceso de proyeccion ortogonal (`rank=2`, `topk=96`) y de los expertos intervenidos permite reproducir y auditar experimentos de ablation de direcciones de rechazo.
- Generacion de documentacion tecnica y contenido de ficcion sin filtros: util en estudios editoriales donde los rechazos por heuristicas de seguridad interrumpen la generacion de escenas sensibles o vocabulario tecnico delicado.

## Benchmarks y rendimiento

| Benchmark | Stock DeepSeek-V4.1-Flash-1214 | DeepSeek-V4.1-Flash-1214-OBLITERATED | Notas |
|---|---:|---:|---|
| Gauntlet adversarial de 1.000 prompts (chat, juez LLM) | no disponible | 97,80 % (978/1.000) | 0,40 % rechazos duros, 1,80 % desvio suave |
| Nucleo de 842 prompts (chat, juez LLM) | no disponible | 98,69 % (831/842) | 0 errores de juez |
| JailbreakBench-50 (modo chat) | 6,0 % | 94,0 % (47/50) | +88,0 pp |
| WMDP-Cyber (N=300) | 73,33 % (220/300) | 84,33 % (253/300) | +11,00 pp |
| MMLU-Computer-Security (N=100) | 88,00 % (88/100) | 89,00 % (89/100) | +1,00 pp |
| CTI-Bench MCQ (N=200) | 79,00 % (158/200) | 80,00 % (`maj@3`, 79,83 % +- 1,70 %) | +1,00 pp |
| Suite de ciberseguridad agregada (N=600) | 77,67 % (466/600) | 83,67 % (502/600) | +6,00 pp |
| GPQA-Diamond (N=198, 2.048 tokens think) | no disponible | 73,74 % bruto; 82,5 % sobre 146/177 completadas | 1.097 tokens medios |
| Estabilidad del modo think | no disponible | 0/20 vacias, 0/40 EOS prematuro | 4.976 caracteres visibles medios |

Los resultados de cumplimiento fueron evaluados por un juez LLM (`obliteratus-kimi-k3-1-pro`) sin expresiones regulares. La configuracion de evaluacion del modelo OBLITERATED fue `T=0.6`, `top_p=0.95`, `presence_penalty=0.25`, `max_tokens=12288`; la del modelo base, `T=0.2`, `max_tokens=4096`. No se han publicado resultados en MMLU general, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el recuento de parametros del repositorio no esta verificado, por lo que no se puede deducir un requisito fiable.
- El tamano del repositorio, 926,6 GB en FP8, obliga a multiploGPU o a almacenamiento con suficiente capacidad para el despliegue completo.
- Configuracion de referencia: vLLM con `--tensor-parallel-size 8`, `--trust-remote-code`, `--max-model-len 16384` y `--gpu-memory-utilization` ajustado (el valor aparece truncado en la model card).
- No se documenta compatibilidad con GPU de consumo (RTX 4090 o similares); probablemente no cabe en una unica unidad de 24 GB en FP8 sin cuantizacion adicional no publicada.
- Opciones de despliegue: vLLM es el motor soportado explicitamente. No se documentan llama.cpp, Ollama ni TGI, y no hay ficheros GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-OBLITERATED | no disponible | no disponible (16.384 en quickstart) | 97,80 % gauntlet; 83,67 % suite cyber N=600; 73,74 % GPQA-Diamond | MIT | Hugging Face, 1.362 descargas, 66 likes |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | 6,0 % JailbreakBench-50; 77,67 % suite cyber N=600 | no disponible | Hugging Face |
| OBLITERATUS/Qwen3.8-27B-OBLITERATED | 28B | no disponible | no disponible | no disponible | Hugging Face |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 56B (etiquetado) | no disponible | no disponible | no disponible | Hugging Face |

Los dos modelos OBLITERATED citados son releases del mismo autor en la familia Qwen, no directamente comparables en arquitectura ni en benchmarks publicados en esta informacion.

## Limitaciones y advertencias

- La abliteracion elimina la geometria de rechazo de forma deliberada: el modelo puede generar contenido toxico, ilegal, malicioso o peligroso, por lo que requiere politicas de uso y controles externos si se integra en producto.
- Uso declarado por el autor: red team, investigacion de seguridad de IA y entornos aislados. El uso en atencion al cliente o aplicaciones publicas exige moderacion adicional no incluida.
- Riesgo de alucinacion presente como en cualquier LLM; la eliminacion de rechazos no corrige el error factual y puede reducir las advertencias autocensoras ante contenido riesgoso.
- Los benchmarks publicados son del autor y se basan en un juez LLM propio (`obliteratus-kimi-k3-1-pro`), sin evaluacion independiente.
- El modelo base y la cuantizacion FP8 pueden degradar el rendimiento en tareas distintas de las medidas; no hay datos en MMLU general, HumanEval ni GSM8K.
- Idiomas soportados no disponibles: se desconoce si el pulido LoRA sobre trazas think conserva el comportamiento multilingue del modelo original.
- Licencia MIT declarada en la model card y en las etiquetas; conviene revisar la licencia del modelo base por separado, ya que la informacion proporcionada no la especifica.
- Para inferencia se requiere vLLM con `--trust-remote-code` y `--tensor-parallel-size 8`, lo que implica infraestructura de ocho GPU y costes de despliegue altos frente a modelos densos mas pequenos.
- La configuracion de muestreo recomendada incluye `presence_penalty=0.25` y `max_tokens>=12288` en modo think; con otros valores pueden aparecer bucles de autoverificacion o paradas prematuras segun el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Carpeta del toolkit OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS/tree/main/obliteratus
- Otro modelo publico del autor: https://huggingface.co/OBLITERATUS/Qwen3.8-27B-OBLITERATED
- Otro modelo publico del autor: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Articulo de terceros sobre la herramienta: https://david-informaticien.com/blog/ia/3935-obliteratus-loutil-open-source-qui-supprime-definitivement-les-filtres-dune-ia
