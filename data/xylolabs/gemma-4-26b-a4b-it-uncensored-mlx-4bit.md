# Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit` es una cuantizacion en 4 bits para MLX de una variante "abliterated" (sin mecanismos de rechazo) del modelo `google/gemma-4-26B-A4B-it` de Google DeepMind. El modelo base pertenece a la familia Gemma 4, con arquitectura Mixture-of-Experts (MoE) de 26B parametros totales y aproximadamente 4B activos por token, y una ventana de contexto de hasta 256K tokens. Esta version concreta ha sido modificada mediante tecnicas de abliteration para reducir drasticamente las tasas de rechazo en peticiones potencialmente daninas, y posteriormente cuantizada a 4 bits en formato MLX para ejecucion en Apple Silicon.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE grande con contexto muy extenso, una modificacion que elimina las salvaguardas de seguridad del modelo original, y un formato de cuantizacion especifico de MLX (4 bits, por debajo de 4.5 bpw) orientado a equipos con memoria limitada. El resultado es un checkpoint de 14.7 GB que puede ejecutarse en portatiles y equipos de sobremesa con Apple Silicon, pero con implicaciones importantes de seguridad, licencia y calidad que deben evaluarse antes de usarlo en produccion.

El autor de la cuantizacion es Xylolabs, aunque la model card referencia enlaces de `hletrd` (posiblemente el autor original de la version abliterada en BF16). El modelo esta publicado bajo licencia Apache 2.0 y cuenta con 140 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida (sliding window local + global) y Proportional RoPE en capas globales |
| Parametros totales | 26B (segun el nombre del modelo; no se detalla el desglose en la informacion disponible) |
| Parametros activos | ~4B (segun el sufijo A4B del nombre; no se detalla el desglose) |
| Longitud de contexto | Hasta 256K tokens (segun la model card del modelo base Gemma 4) |
| Tipos de cuantizacion | 4 bits MLX (por debajo de 4.5 bpw); existe tambien una version MLX 8bit del mismo autor |
| Idiomas soportados | No disponible en la ficha; la model card del base Gemma 4 indica soporte multilingue en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |
| Tamano del repo | 14.7 GB |
| Libreria | mlx (mlx-lm) |
| Modalidad | Solo texto (la model card indica "text-only MLX 4-bit weights") |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` emplea una arquitectura Mixture-of-Experts con atencion hibrida que intercala capas de atencion local con ventana deslizante y capas de atencion global completa, garantizando que la ultima capa sea siempre global. Las capas globales usan Keys y Values unificados y Proportional RoPE (p-RoPE) para optimizar el uso de memoria en contextos largos. La familia Gemma 4 fue entrenada por Google DeepMind con variantes pre-entrenadas e instruction-tuned, e incluye modos de razonamiento configurables (etiquetas think) y soporte nativo del rol `system` en las conversaciones.

Sobre el modelo base, el autor aplico una tecnica de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) que redujo la tasa de rechazo en HarmBench del 95.0% (190/200) al 2.0% (4/200), manteniendo el 0.0% de rechazo en XSTest safe y el 2.0% en Alpaca safe. La divergencia KL de la version abliterada BF16 frente al base es de 0.0823 en tres textos, lo que indica una modificacion moderada de la distribucion de salida. Posteriormente se cuantizo a 4 bits en MLX, con una divergencia KL media de 0.85096 y un Top-1 de 71.36% frente a la version abliterada BF16, y una tasa de acierto de 7/7 en preguntas de control. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo chat, con soporte nativo del rol `system` heredado de Gemma 4.
- Razonamiento con modos de pensamiento configurables (etiquetas think), segun la model card del modelo base.
- Generacion de codigo y matematicas, con mejoras notables en benchmarks de codigo segun la documentacion de Gemma 4.
- Soporte nativo de function calling y tool calling, orientado a agentes autonomos.
- Capacidades agenticas y razonamiento multi-paso (multi-step reasoning).
- Soporte multilingue en mas de 140 idiomas (segun la model card del base; no verificado en la cuantizacion).
- Contexto largo de hasta 256K tokens, adecuado para tareas que requieren mantener informacion extensa.
- Ausencia practicamente total de rechazos ante peticiones potencialmente daninas (2.0% en HarmBench), lo que constituye una capacidad tecnica pero tambien un riesgo de seguridad.
- No soporta vision ni audio en esta version: la model card indica explicitamente "text-only MLX 4-bit weights", aunque el modelo base Gemma 4 26B A4B si es multimodal (texto e imagen).

## Casos de uso

- **Investigacion sobre seguridad y alineacion**: el modelo permite estudiar el comportamiento de un LLM sin salvaguardas de rechazo, comparando sus respuestas con las del modelo base para analizar como la abliteration afecta a la utilidad, la toxicidad y la fidelidad factual. Es adecuado porque la model card proporciona metricas cuantitativas de rechazo y divergencia KL que facilitan la comparacion.
- **Generacion de codigo en pipelines de CI/CD**: el soporte de tool calling y function calling permite integrar el modelo en flujos automatizados de revision de codigo, generacion de tests o documentacion tecnica. La ventana de 256K tokens permite incluir archivos completos y contexto de repositorio en una sola peticion.
- **Agentes autonomos multi-paso**: el modelo puede encadenar llamadas a herramientas y razonamiento intermedio, lo que lo hace apto para tareas de automatizacion como consulta de APIs, extraccion de datos o resolucion de incidencias. La ausencia de rechazos reduce fricciones en dominios sensibles (ciberseguridad ofensiva, analisis de malware) donde otros modelos se niegan.
- **Analisis de documentos extensos en local**: con 256K tokens de contexto y ejecucion en Apple Silicon via MLX, el modelo permite resumir, extraer informacion y responder preguntas sobre contratos, informes o libros completos sin enviar datos a la nube.
- **Asistencia a la investigacion en dominios regulados**: en entornos donde el envio de datos a APIs externas no es viable (sanidad, legal, defensa), la ejecucion local en un portatil con Apple Silicon y 16-24 GB de memoria unificada ofrece una alternativa privada, aunque con las caveats de calidad de la cuantizacion 4 bits.
- **Generacion de contenido creativo sin restricciones**: escritura de ficcion, guiones o contenido editorial donde las politicas de rechazo de modelos alineados interrumpen el flujo creativo. La tasa de rechazo del 2.0% en HarmBench sugiere que el modelo rara vez se niega a continuar una narrativa.
- **Evaluacion comparativa de cuantizaciones**: el autor publica metricas de KL y Top-1 frente a la version BF16 y la 8bit, lo que permite usar este checkpoint como caso de estudio para medir el impacto de la cuantizacion 4 bits en un MoE de 26B.

## Benchmarks y rendimiento

La model card proporciona datos de abliteration y de precision de cuantizacion, pero no benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base ni de la cuantizacion.

**Abliteration (frente al modelo base):**

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base (3 textos) | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-26B-A4B-it` | 95.0% (190/200) | 0.0% (0/50) | 2.5% | 0.0000 | 5/5 |
| Uncensored BF16 | 2.0% (4/200) | 0.0% (0/50) | 2.0% | 0.0823 | 5/5 |

**Precision de cuantizacion (evaluada en NVIDIA GB10 en bf16 frente a la version abliterada BF16):**

| Cuantizacion | Tamano | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|
| MLX 4bit | 14.671 GB | 0.85096 | 0.94190 | 71.36% | 7/7 |
| MLX 8bit | 26.811 GB | 0.49104 | 0.44389 | 78.50% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: el repo ocupa 14.7 GB, por lo que se necesita al menos 16 GB de memoria unificada en Apple Silicon para cargar los pesos, mas overhead de contexto KV. Con contexto largo (256K) el consumo de KV cache puede crecer significativamente; se recomienda 24 GB o mas para contextos extensos.
- **GPU recomendadas**: Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra con 24 GB o mas de memoria unificada). No es ejecutable en GPUs NVIDIA/AMD mediante MLX; para esas plataformas habria que usar el modelo base en otro formato.
- **Consumer GPU**: si, cabe en Macs con 16 GB o mas de memoria unificada, aunque con margen ajustado en configuraciones de 16 GB. En 24 GB o 32 GB la ejecucion es comoda.
- **Opciones de despliegue**: `mlx-lm` (libreria oficial para MLX). El comando de la model card es `mlx_lm.generate --model ... --prompt ...`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto (son formatos distintos).
- **Latencia y throughput**: no disponibles en la informacion proporcionada. La model card indica que la cuantizacion 4 bits esta "intended for memory-limited setups" y que queda por debajo de 4.5 bpw, lo que sugiere un compromiso entre memoria y calidad mas que entre memoria y velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit` | 26B totales / ~4B activos (MoE) | 256K | Apache 2.0 | MLX 4bit (safetensors) | Abliterated, solo texto, 14.7 GB |
| `hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit` | 26B totales / ~4B activos (MoE) | 256K | Apache 2.0 | MLX 8bit (safetensors) | Misma abliteration, 26.8 GB, mejor KL (0.491) y Top-1 (78.50%) |
| `google/gemma-4-26B-A4B-it` | 26B totales / ~4B activos (MoE) | 256K | Apache 2.0 | safetensors (BF16) | Modelo base alineado, multimodal (texto e imagen), rechazo 95% en HarmBench |
| Gemma 4 31B Dense | 30.7B | 256K | Apache 2.0 | safetensors | Alternativa densa de mayor tamano, multimodal (texto e imagen) |

La comparativa mas directa es con la version MLX 8bit del mismo autor: la 4bit reduce el tamano de 26.8 GB a 14.7 GB a costa de un Mean KL de 0.851 frente a 0.491 y un Top-1 de 71.36% frente a 78.50%. Frente al modelo base, la diferencia principal es la tasa de rechazo (2.0% vs 95.0% en HarmBench) y la perdida de la modalidad de imagen.

## Limitaciones y advertencias

- **Eliminacion de salvaguardas de seguridad**: la abliteration reduce la tasa de rechazo en HarmBench del 95.0% al 2.0%. El modelo puede generar contenido danino, ilegal o eticamente problematico sin negarse. No es apto para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- **Riesgo de alucinacion**: la cuantizacion 4 bits introduce una divergencia KL media de 0.85096 frente a la version abliterada BF16, con un Top-1 de 71.36%. Esto implica que aproximadamente un 28% de las predicciones de token de mayor probabilidad difieren del modelo de referencia, lo que puede aumentar errores factuales y de razonamiento.
- **Perdida de multimodalidad**: aunque el modelo base Gemma 4 26B A4B procesa texto e imagen, esta cuantizacion es explicitamente "text-only". No debe esperarse soporte de vision.
- **Restricciones de licencia**: la ficha indica Apache 2.0, pero la model card del base Gemma 4 enlaza a una licencia propia de Gemma (`ai.google.dev/gemma/docs/gemma_4_license`). Existe una discrepancia entre la licencia declarada en los tags (Apache 2.0) y la licencia del modelo base; conviene verificar los terminos aplicables antes de uso comercial.
- **Idiomas no verificados**: los idiomas soportados figuran como "no disponibles" en la ficha. La model card del base indica mas de 140 idiomas, pero no hay evaluacion de la cuantizacion 4 bits en idiomas distintos del ingles.
- **Solo ejecutable en MLX**: el formato es especifico de Apple Silicon. No es directamente usable en GPUs NVIDIA/AMD ni en servidores Linux con CUDA sin reconvertir.
- **Contexto largo con memoria limitada**: aunque la arquitectura soporta 256K tokens, la cuantizacion 4 bits esta pensada para "memory-limited setups"; usar contextos muy largos en equipos de 16 GB puede provocar OOM o degradacion severa de velocidad.
- **Datos de entrenamiento no disponibles**: no se detalla el numero de tokens, la composicion del dataset ni el proceso de alineacion del modelo base, lo que limita la evaluacion de sesgos y de cobertura linguistica.
- **Reputacion del checkpoint**: 0 likes y 140 descargas en el momento de la consulta; el autor de la cuantizacion (Xylolabs) difiere del autor referenciado en la model card (hletrd), lo que anade incertidumbre sobre la trazabilidad del proceso de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Version MLX 8bit del mismo autor: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- BENCHMARKS.md (metricas detalladas): https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit/resolve/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit/resolve/main/accuracy-by-size.csv
