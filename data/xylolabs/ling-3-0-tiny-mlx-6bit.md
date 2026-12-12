# Xylolabs/Ling-3.0-tiny-MLX-6bit

## Resumen

Ling-3.0-tiny-MLX-6bit es una cuantización de 6 bits del modelo Ling-3.0-tiny de inclusionAI, preparada por Xylolabs para su ejecución nativa en Apple Silicon mediante la librería MLX. El modelo base es un MoE híbrido de razonamiento con 7.900 millones de parámetros totales y solo 1.300 millones activos por token, lo que lo sitúa en la franja de modelos ligeros capaces de correr en hardware de consumo. Esta versión concreta ocupa 6,6 GB en disco y emplea una mezcla de precisiones (BF16 sin pérdida en proyecciones MLA críticas, 8 bits en atención y MLP compartido, 6 bits en embeddings y expertos enrutados).

La relevancia de esta ficha radica en que combina dos tendencias actuales: por un lado, las arquitecturas híbridas de atención lineal (KDA + MLA) que reducen el coste del contexto largo; por otro, las técnicas de cuantización post-entrenamiento de alta fidelidad (Full-Hessian Block-OBS + GPTQ intra-bloque) que permiten retener casi toda la calidad del modelo original en un formato manejable. El resultado es un modelo que mantiene un 94,14 % de acuerdo top-1 con la referencia BF16 en WikiText-2, con una divergencia KL de solo 0,0168.

El modelo está pensado para despliegue local y en el borde (edge), validado sobre DGX Spark, MacBook con Apple Silicon y Mac mini. Soporta razonamiento híbrido configurable por petición y capacidades agénticas, lo que lo hace útil para prototipado rápido y aplicaciones donde no se dispone de GPU de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida KDA-MLA (3 capas KDA + 1 capa MLA por bloque de 4) con MoE disperso (128 expertos enrutados, 8 activos + 1 compartido) |
| Parametros totales | 7.893.355.648 (7,9B) |
| Parametros activos | 1,3B por token |
| Longitud de contexto | no disponible (validado a 8K en las pruebas de memoria del modelo base) |
| Tipos de cuantizacion | 6 bits (esta versión); el modelo base ofrece BF16, FP8 e INT4; Xylolabs publica además variantes MLX de 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea una arquitectura híbrida de atención lineal que alterna capas de Kimi Delta Attention (KDA) y Multi-Head Latent Attention (MLA) en una proporción 3:1: por cada bloque de cuatro capas, tres son KDA y una es MLA. Esta combinación busca equilibrar la eficiencia del contexto largo (KDA, de coste lineal) con la capacidad expresiva de la atención latente (MLA). La FFN es un MoE disperso con 128 expertos enrutados, de los que se activan 8 por token más un experto compartido, lo que permite mantener una huella computacional baja (1,3B activos) sin renunciar a la capacidad total del modelo.

Sobre el entrenamiento del modelo base no se proporcionan en la información disponible detalles sobre número de tokens, composición del dataset ni si hubo RLHF o DPO. La model card sí menciona razonamiento híbrido nativo con modo thinking configurable por petición mediante el parámetro `enable_thinking`, lo que sugiere un entrenamiento orientado tanto a respuestas rápidas como a razonamiento multi-paso.

La innovación técnica de esta ficha concreta reside en la cuantización: Xylolabs aplica Full-Hessian Block-OBS en dos pasadas con reconstrucción por bloques e GPTQ intra-bloque. Las proyecciones `embed_q` y `unembed_out` de las capas MLA (3, 7, 11, 15, 19, 23) y las normas/convoluciones se mantienen en BF16/FP32 sin pérdida para preservar la compatibilidad con `mlx-lm` estándar. El resto se distribuye en 8 bits (lm_head, MLP de la capa 0, atención no crítica y expertos compartidos) y 6 bits (embeddings y proyecciones gate/up/down de los 23 bloques de expertos enrutados).

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento multi-paso con modo thinking configurable por petición (`enable_thinking`).
- Capacidades agénticas: tareas de agente generales, seguimiento de instrucciones y razonamiento científico y matemático.
- Generación y razonamiento sobre código.
- Procesamiento de contexto largo gracias a la combinación KDA-MLA.
- Razonamiento híbrido: respuestas rápidas sin thinking o cadenas de razonamiento extendidas.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de razonamiento local en portátil: con 6,6 GB de pesos y un pico de memoria de aproximadamente 8,34 GiB a contexto de 8K, el modelo cabe en un MacBook con Apple Silicon y permite razonamiento multi-paso sin conexión a la nube, útil para entornos con requisitos de privacidad.
- Prototipado de agentes en el borde: su modo thinking configurable permite alternar entre respuestas rápidas para tareas simples y cadenas de razonamiento para tareas de agente, lo que facilita iterar sobre flujos agénticos en un Mac mini o DGX Spark sin GPU de centro de datos.
- Generación de código en estaciones de trabajo: el modelo base declara capacidades de coding; esta cuantización de 6 bits conserva un 94,72 % de acuerdo top-1 en texto conversacional, suficiente para autocompletado y revisión de código en local.
- Razonamiento matemático y científico asistido: el modelo base está orientado a razonamiento matemático y científico; con el modo thinking activado se puede usar para resolver problemas paso a paso en cuadernos locales.
- Atención al cliente automatizada en despliegue ligero: la arquitectura híbrida soporta contexto largo, lo que permite gestionar conversaciones multi-turno con historial extenso en hardware de consumo.
- Evaluación y experimentación con cuantización: al publicarse variantes de 4, 6 y 8 bits con métricas KL y top-1 frente a BF16, este modelo sirve como banco de pruebas para estudiar el impacto de la cuantización en arquitecturas MoE híbridas.
- Despliegue en dispositivos con memoria limitada: con 6,6 GB de pesos, es adecuado para Mac mini o portátiles con 16 GB de RAM unificada donde una variante de 8 bits (8,9 GB) resultaría ajustada.

## Benchmarks y rendimiento

Los datos disponibles corresponden a métricas de fidelidad de cuantización medidas en `mlx-lm 0.32.2` frente a la referencia BF16 exacta (control de auto-KL de 0,000000), sobre WikiText-2 (80×512), chat en texto plano (37×512) y prosa reservada (40×512). La comprobación de respuestas usa decodificación greedy (BF16 = 6/7).

| Cuantización | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,607 | 0,016817 | 94,14 % | 0,008599 | 96,29 % | 0,012662 | 94,72 % | 6/7 |
| Xylolabs MLX 8-bit | 8,868 | 0,011073 | 95,44 % | 0,005724 | 96,97 % | 0,008039 | 95,87 % | 6/7 |
| Xylolabs MLX 4-bit | 5,521 | 0,061203 | 89,65 % | 0,027711 | 93,25 % | 0,038613 | 90,60 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 6,6 GB de pesos; aproximadamente 8,34 GiB de pico de memoria a contexto de 8K según el modelo base en FP8.
- GPU recomendadas: el modelo base se ha validado en NVIDIA DGX Spark y en Apple Silicon (MacBook y Mac mini); esta variante MLX está pensada para Apple Silicon.
- ¿Cabe en GPU de consumo? Sí, en Apple Silicon con memoria unificada suficiente (16 GB o más recomendable); no está orientado a GPU NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: el modelo base en FP8 alcanza unos 100-105 tokens/s en DGX Spark y 86-90 tokens/s en un MacBook M4 Pro; no se proporcionan cifras específicas para esta cuantización de 6 bits.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| Ling-3.0-tiny-MLX-6bit (esta ficha) | 7,9B | 1,3B | no disponible | MIT | safetensors MLX | Cuantización 6 bits, 6,6 GB |
| Ling-3.0-tiny (base) | 7,9B | 1,3B | no disponible | MIT | BF16/FP8/INT4 | Referencia sin cuantizar |
| Xylolabs Ling-3.0-tiny-MLX-8bit | 7,9B | 1,3B | no disponible | MIT | safetensors MLX | Mayor fidelidad (KL 0,0111), 8,9 GB |
| Xylolabs Ling-3.0-tiny-MLX-4bit | 7,9B | 1,3B | no disponible | MIT | safetensors MLX | Menor tamaño (5,5 GB), peor KL (0,0612) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación: el KL en WikiText-2 sube a 0,0168 frente a 0,0111 en 8 bits, y el acuerdo top-1 baja al 94,14 % frente al 95,44 %.
- La comprobación de respuestas greedy da 6/7 tanto en BF16 como en las tres cuantizaciones, por lo que no discrimina bien entre variantes; conviene validar en tareas propias.
- No se dispone de información sobre sesgos conocidos del modelo base ni sobre su comportamiento multilingüe.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base inclusionAI/Ling-3.0-tiny.
- El formato MLX limita el despliegue a Apple Silicon; para GPU NVIDIA habría que recurrir a las variantes BF16/FP8/INT4 del modelo base.
- La longitud de contexto no está especificada en la información disponible; las pruebas de memoria se hicieron a 8K.
- El repositorio no registra descargas ni likes, por lo que su adopción y validación por la comunidad es todavía inexistente.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://modelscope.cn/organization/inclusionAI
- OpenRouter: https://openrouter.ai/inclusionai/ling-3.0-tiny:free
