# Qtensor/MiniCPM5-15B-A2.5B-qtensor-GGUF

## Resumen
MiniCPM5-15B-A2.5B en formato GGUF, cuantizado por Qtensor a partir de `openbmb/MiniCPM5-15B-A2.5B`, es un modelo de lenguaje MoE (Mixture of Experts) con 15.002.556.640 parámetros totales y 2,5B activos por token, pensado para despliegue en hardware de gama alta de consumo. El modelo combina 160 expertos enrutados más uno compartido, atención con compuertas (Gated Attention) y una ventana de contexto de 524K tokens, con soporte para inglés y chino bajo licencia Apache 2.0.

Esta ficha recoge la variante cuantizada en GGUF lista para `llama.cpp`, que incluye varios niveles de compresión (`16G-Pro`, `12G-Speed`, `8G-Turbo` y `8G-WDDM-All160`) y un modelo borrador de decodificación especulativa (`DSpark-Q8_0`). El interés práctico del release reside en que permite ejecutar un MoE de 15B con contexto largo en tarjetas de 8, 12 y 16 GB, con manifiestos de asignación por tensor y verificación SHA-256, además de fijar en Q8_0 las matrices de atención KV y en F32 el router de expertos para evitar degradación de calidad.

La relevancia del lanzamiento es doble: por un lado, evidencia que la cuantización de `attn_k`/`attn_v` a IQ3_S (unos 30 MiB de pesos) degrada la KLD más que cuantizar el modelo completo a Q4_K_M; por otro, ofrece un reemplazo directo de `Q4_K_M` con menor tamaño y mejor fidelidad, orientado a despliegues edge y a estaciones de trabajo con GPU única.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (160 expertos enrutados + 1 compartido) con Gated Attention |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2,5B |
| Longitud de contexto | 524K (modelo base); hasta 128K verificado en la variante 16G-Pro |
| Tipos de cuantizacion | GGUF: Q5_K_M (16G-Pro), Q4_K_S (12G-Speed), IQ3_XS (8G-Turbo), IQ2 + residual BF16 (8G-WDDM-All160), Q8_0 (DSpark-Q8_0); attn_kv en Q8_0 y moe_router en F32 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con `llama.cpp`) |

## Arquitectura y entrenamiento
El modelo base es un Mixture of Experts con 15B de parámetros totales y 2,5B activos por token, distribuidos en 160 expertos enrutados más un experto compartido. La atención es de tipo Gated Attention con 2 cabezas KV, una característica sensible a la cuantización: el autor documenta que degradar únicamente unos 30 MiB de pesos `attn_k`/`attn_v` a IQ3_S produce una KLD de 0,05179, superior a la de cuantizar el modelo completo a Q4_K_M (0,04607). Por esa razón, todas las variantes fijan `attn_kv` en Q8_0 y el router MoE en F32.

El proceso seguido en este release es cuantización posterior al entrenamiento (PTQ) con el asignador Scale-Normalized Fisher-MILP de Qtensor, exhaustivamente documentado en manifiestos por tensor. No se describe en la información disponible el dataset de entrenamiento, el número de tokens ni la existencia de etapas de RLHF o DPO del modelo base. Sí se indica la presencia de un decodificador especulativo DSpark (`DSpark-Q8_0`, 439 MiB), cuyos pesos `conf_proj.weight` se mantienen en BF16 sin pérdida, compatible con el parámetro `--spec-type draft-dspark` de `llama.cpp`.

## Capacidades
- Generación de texto conversacional y razonamiento multi-paso, con modo de pensamiento controlado mediante parámetros de muestreo (temp 1.0, top_p 0.95, min_p 0.0).
- Resolución de problemas matemáticos complejos: MATH-500 medido en torno a 85,05% con SymPy y 81,47% estricto en la variante 8G-Turbo, y 88,11% de precisión combinada en held-out para 16G-Pro.
- Generación y depuración de código: HumanEval de 89,93% en 12G-Speed.
- Soporte de tool calling y llamadas a funciones: la variante 8G-Turbo completa 19 de 20 llamadas agénticas sin bucles, y 8G-WDDM-All160 alcanza 60,4% en tool calls con 90,0% en pruebas de amplitud.
- Flujos agénticos multi-paso con contexto largo (hasta 32K o 128K según la variante y la VRAM disponible).
- Capacidades bilingües en inglés y chino.
- Decodificación especulativa con el borrador DSpark-Q8_0 para incrementar el throughput manteniendo la distribución objetivo.
- Compatibilidad nativa con el backend `llama.cpp` sin forks, lo que permite servirlo con `llama-server` exponiendo una API compatible con OpenAI mediante `--jinja`.

## Casos de uso
- Atención al cliente y asistentes conversacionales: el modelo mantiene conversaciones multi-turno con contexto de hasta 32K tokens en configuraciones de 8-12 GB de VRAM, lo que permite cargar historiales extensos e instrucciones de negocio sin truncar.
- Generación de código en pipelines de CI/CD: los datos de HumanEval (89,93% en 12G-Speed) y el soporte de tool calling lo hacen adecuado para asistentes de revisión de código y generación de pruebas automatizadas con llamadas a herramientas externas.
- Agentes de razonamiento y automatización: la combinación de tool calling y modo de pensamiento permite construir agentes que consulten APIs, ejecuten cálculos y encadenen varios pasos con contexto largo.
- Asistencia matemática y educativa: el rendimiento en MATH-500 (85,05% con SymPy en 8G-Turbo, 88,11% combinado en 16G-Pro) permite usarlo como tutor con verificación simbólica de resultados.
- Despliegue en estaciones de trabajo con una sola GPU de 8, 12 o 16 GB: los niveles de cuantización permiten elegir entre velocidad (530+ tok/s a 8K en RTX 5080 con 12G-Speed) y fidelidad (KLD de 0,00923 en 16G-Pro) según los recursos.
- Servicios multilingües inglés-chino: útil para soporte, traducción asistida y generación de contenido bilingüe sin modelos adicionales.
- Análisis de documentos largos: con 524K de contexto en el modelo base y hasta 128K verificado en 16-Pro, es viable procesar contratos, informes o bases de código extensas en una única pasada.
- Prototipado de IA en el edge con Windows: la variante 8G-WDDM-All160 (4,88 GiB, 6,52 GiB de VRAM) está pensada para entornos Windows con WDDM donde no se dispone de GPU de datacenter.

## Benchmarks y rendimiento
Los datos publicados en la información disponible son mediciones del propio autor de la cuantización, no benchmarks independientes del modelo base. No se ofrecen resultados de MMLU, GSM8K ni otros benchmarks estándar en esta información.

| Metrica | QTensor-16G-Pro | QTensor-12G-Speed | QTensor-8G-Turbo | QTensor-8G-WDDM-All160 | Referencia oficial Q4_K_M | BF16 |
|---|---|---|---|---|---|---|
| General KLD (menor es mejor) | 0,00923 (-80,0% vs Q4_K_M) | 0,02708 (-41,2% vs Q4_K_M) | no disponible | no disponible | 0,04607 | referencia |
| Perplejidad | 9,808 | no disponible | no disponible | no disponible | no disponible | 9,784 |
| MATH-500 SymPy | no disponible | no disponible | 85,05% (81,47% estricto) | no disponible | no disponible | no disponible |
| MATH-500 sobrepensamiento por límite de longitud | no disponible | 4,42% (-40% vs Q4_K_M) | no disponible | no disponible | 7,37% | no disponible |
| HumanEval | no disponible | 89,93% | no disponible | no disponible | 89,21% | no disponible |
| Precisión combinada held-out | 88,11% | no disponible | no disponible | 90,0% amplitud | no disponible | no disponible |
| Tool calling agéntico | no disponible | no disponible | 19/20 sin bucles | 60,4% | no disponible | no disponible |
| Velocidad con DSpark-Q8_0 (τ) | 362,8 tok/s (τ 5,05) @ 128K | 445,8 tok/s (τ 5,02) @ 32K; 530+ tok/s @ 8K | 412,7 tok/s (τ 4,83) @ 32K | 135,4 tok/s (q5_0) / 172,1 tok/s (q8_0) | 442,9 tok/s @ 32K | no disponible |

Las cifras de velocidad se obtuvieron con `llama-server` sobre RTX 5080 (16 GB) usando `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 --min-p 0 --jinja`.

## Requisitos de hardware
- VRAM medida pico (incluye contexto y DSpark-Q8_0 cuando está habilitado):
  - `QTensor-16G-Pro`: fichero de 11,48 GiB; pico de 14,76 GiB con contexto de 128K y `-np 4`.
  - `QTensor-12G-Speed`: fichero de 8,36 GiB; pico de 10,32 GiB con contexto de 32K y `-np 4`.
  - `QTensor-8G-Turbo`: fichero de 5,80 GiB; pico de 7,80 GiB con contexto de 32K y `-np 1`.
  - `QTensor-8G-WDDM-All160`: fichero de 4,88 GiB; pico de 6,52 GiB (6.679 MiB de proceso) con contexto de 32K y `-np 1`.
  - `DSpark-Q8_0`: 439 MiB como borrador, con un ahorro de unos 463 MiB de VRAM frente a BF16.
- GPUs recomendadas: RTX 5080, RTX 4080 y RTX 5060 Ti de 16 GB para 16G-Pro; GPUs de 12 GB o más para 12G-Speed; GPUs de 8 GB para 8G-Turbo con DSpark y 32K de contexto, o de 6 GB sin DSpark con 8K-16K. Los datos de VRAM y velocidad están medidos en RTX 5080.
- Cabe en GPUs de consumo: sí, desde 6 GB en la variante más comprimida y hasta 6,52 GiB de VRAM.
- Opciones de despliegue: `llama.cpp >= b12847` (v1.1.1+), que incluye soporte `minicpm5_moe` y `--spec-type draft-dspark`; se sirve mediante `llama-server` con API compatible con OpenAI usando `--jinja`. No se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput medidos en RTX 5080: 530+ tok/s a 8K en 12G-Speed con DSpark; 445,8 tok/s a 32K; 362,8 tok/s a 128K en 16G-Pro; 412,7 tok/s a 32K en 8G-Turbo; 135-172 tok/s en 8G-WDDM-All160.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QTensor MiniCPM5-15B-A2.5B GGUF (este) | 15B totales, 2,5B activos | 524K (128K verificado en 16G-Pro) | KLD 0,00923-0,02708; HumanEval 89,93% en 12G-Speed | Apache 2.0 | Hugging Face, 6.038 descargas |
| openbmb/MiniCPM5-15B-A2.5B Q4_K_M oficial | 15B totales, 2,5B activos | 524K | KLD 0,04607; HumanEval 89,21%; 442,9 tok/s con DSpark | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B BF16 | 15B totales, 2,5B activos | 524K | KLD de referencia; PPL 9,784 | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | Borrador especulativo | no aplica | Decodificación especulativa | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes de tamaño o arquitectura equivalente.

## Limitaciones y advertencias
- El repositorio pesa 39,1 GB en total y contiene varias cuantizaciones; conviene descargar solo el fichero de la variante deseada y el borrador, no el repositorio completo.
- La cuantización introduce degradación de calidad medible: es mayor en `IQ3_XS` y en los niveles `8G` que en `16G-Pro`; en producción sensible se recomienda 16G-Pro o 12G-Speed.
- El flag `--min-p 0` es obligatorio: con el valor por defecto `min_p = 0.05` de `llama.cpp` pueden aparecer bucles de repetición.
- La decodificación especulativa requiere `llama.cpp >= b12847` con soporte de `--spec-type draft-dspark`; versiones anteriores no funcionan con el borrador DSpark.
- El idioma soportado por el modelo base es inglés y chino; el rendimiento en otros idiomas, incluido el castellano, no está documentado.
- No se documentan sesgos específicos, pero al ser un MoE entrenado mayoritariamente en inglés y chino, puede presentar sesgos culturales y lingüísticos propios de ese corpus.
- El riesgo de alucinación está presente como en cualquier modelo generativo, y el propio autor advierte de problemas de sobrepensamiento en matemáticas: un 4,42% de casos que agotan el límite de longitud en 12G-Speed y un 7,37% en la referencia Q4_K_M.
- En la variante 8G-WDDM-All160 el throughput cae considerablemente (135-172 tok/s), adecuada para Windows WDDM pero no para cargas de alta concurrencia.
- Los benchmarks y métricas de KLD proceden del autor de la cuantización; no se han verificado de forma independiente.
- No se documentan resultados de benchmarks estándar como MMLU o GSM8K en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Qtensor/MiniCPM5-15B-A2.5B-qtensor-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo base DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Artículo asociado: https://arxiv.org/abs/2510.13999
- Manifiestos de asignación por tensor: disponibles en el repositorio (por ejemplo `./MiniCPM5-15B-A2.5B-QTensor-12G-Q4_K_S.milp-allocation.txt`).
