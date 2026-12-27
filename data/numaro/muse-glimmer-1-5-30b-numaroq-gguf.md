# Numaro/Muse-Glimmer-1.5-30B-NumaroQ-GGUF

## Resumen

NumaroQ GGUF es una familia de cuantizaciones de un solo archivo, en formato GGUF estándar de `llama.cpp`, del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, un transformer denso de aproximadamente 29,6 mil millones de parámetros con capacidades de visión, vídeo y generación de código. Lo publica Numaro (numaro.tech) y está pensado para ejecutarse sin kernels personalizados ni bifurcaciones de motor, directamente en `llama.cpp` upstream, LM Studio o cualquier runner compatible con GGUF.

Su relevancia actual radica en la eficiencia de la cuantización: las variantes IQ3_M (13,312 GB) e IQ3_XXS (13,081 GB) logran una divergencia KL entre un 8 % y un 35 % menor que las cuantizaciones equivalentes de Unsloth en WikiText-2 en inglés, código multilingüe y texto conversacional, con tamaños de archivo ligeramente inferiores. Esto permite cargar un modelo de 30B con soporte de imagen y vídeo completo en GPUs de 16 GB para texto y código, y en GPUs de 24 GB para multimodal.

El repositorio incluye, además de los pesos cuantizados, dos proyectores multimodales (`mmproj`) en Q8_0 (2,055 GB) y BF16 (3,853 GB) para el procesamiento de imagen y vídeo. La licencia heredada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión + código), segun la model card del cuantizador |
| Parametros totales | 27.854.794.240 (metadatos del Hub; la model card indica 29,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso configuran `-c 16384`) |
| Tipos de cuantizacion | IQ3_M (13,312 GB), IQ3_XXS (13,081 GB); proyectores mmproj en Q8_0 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un solo archivo, compatible con `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo base, `meta-models/Muse-Glimmer-1.5-30B`, es un transformer denso de unos 29,6B de parámetros con torre de visión acoplada mediante un proyector multimodal separado (`mmproj`), lo que permite procesar imagen y vídeo además de texto. La model card del cuantizador no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La aportación técnica de esta publicación es la metodología de cuantización NumaroQ, evaluada con `llama-perplexity --kl-divergence` frente a la referencia BF16 en tres dominios (WikiText-2 en inglés, código multilingüe fuera de distribución y texto conversacional retenido), junto con medidas de velocidad con `llama-bench` (`pp512`/`tg128`) en una RTX PRO 6000 Blackwell. Los pesos resultantes son GGUF estándar de un solo archivo, sin kernels ni parches propietarios, y requieren una versión de `llama.cpp` con soporte para Muse Glimmer 1.5 (PR `ggml-org/llama.cpp#35153`). El proyector multimodal permite además limitar el número de tokens por imagen con `--image-max-tokens`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imagen y vídeo (pipeline `image-text-to-text`) mediante los archivos `mmproj` incluidos.
- Generación y razonamiento sobre código, con evaluación específica en código multilingüe.
- Procesamiento de texto multilingüe (la evaluación de código fuera de distribución abarca varios lenguajes; la lista oficial de idiomas no está disponible).
- Ejecución local en `llama.cpp`, LM Studio y runners compatibles con GGUF, con soporte de GPU NVIDIA, AMD (Vulkan/ROCm) y Apple Silicon (Metal).
- Compatible con endpoints (etiqueta `endpoints_compatible` del Hub).
- No se menciona soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente de código en local: con `IQ3_M` (13,31 GB) cabe completo en una GPU de 16 GB y permite autocompletado, revisión y generación de código sin depender de la nube, útil en entornos con requisitos de confidencialidad.
- Análisis de capturas y diagramas técnicos: el modelo acepta imagen mediante `mmproj-Q8_0` y puede describir interfaces, leer diagramas de arquitectura o extraer texto de capturas en un flujo de documentación técnica.
- Atención al cliente multimodal: conversaciones multi-turno con contexto ampliado (los ejemplos usan 16 384 tokens) y capacidad de procesar imágenes enviadas por el usuario, como capturas de error o fotos de productos.
- Procesamiento de vídeo para extracción de información: con el proyector multimodal y `--image-max-tokens` ajustable, se pueden analizar fotogramas clave para resumir contenido o detectar eventos en grabaciones cortas.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: al caber en RTX 4060 Ti 16G, 4080, 5070 Ti o 5080, es adecuado para prototipado e investigación con presupuesto de hardware limitado.
- Servidor de inferencia autoalojado con `llama-server`: la compatibilidad con endpoints y el formato GGUF estándar facilitan exponer el modelo como API compatible con OpenAI en infraestructura propia.
- Evaluación comparativa de cuantizaciones: los datos de KLD y velocidad publicados permiten usar este repositorio como referencia para medir el impacto de la cuantización de 3 bits en modelos de 30B.

## Benchmarks y rendimiento

Evaluación con `llama-perplexity --kl-divergence` frente a la referencia BF16 y `llama-bench` (`pp512`/`tg128`) en RTX PRO 6000 Blackwell, según la model card:

| Tier | Release | Tamano | WT2 KLD (↓) | Code KLD (↓) | Chat KLD (↓) | Top-1 igual (WT2 / Code / Chat) | Velocidad (`pp512` / `tg128`) |
|---|---|---:|---:|---:|---:|---:|---:|
| IQ3_M | Unsloth `UD-IQ3_M` | 13,354 GB | 0,04409 | 0,02287 | 0,02613 | 91,78 % / 96,63 % / 95,07 % | 4 943 / 96,7 t/s |
| IQ3_M | NumaroQ-IQ3_M | 13,312 GB | 0,03683 (−16,46 %) | 0,01954 (−14,57 %) | 0,01686 (−35,47 %) | 92,47 % / 96,46 % / 95,90 % | 5 108 / 96,3 t/s |
| IQ3_XXS | Unsloth `UD-IQ3_XXS` | 13,124 GB | 0,04673 | 0,02388 | 0,02614 | 91,56 % / 96,56 % / 95,11 % | 4 970 / 98,0 t/s |
| IQ3_XXS | NumaroQ-IQ3_XXS | 13,081 GB | 0,04258 (−8,89 %) | 0,02203 (−7,77 %) | 0,01913 (−26,82 %) | 91,88 % / 96,63 % / 96,01 % | 5 095 / 97,0 t/s |
| Ref 4-bit | Unsloth `UD-Q4_K_XL` (QAT) | 15,686 GB | 0,05689 | 0,03310 | 0,05621 | 90,63 % / 95,69 % / 92,68 % | 4 974 / 85,2 t/s |
| Ref 3-bit | ISTA-DASLab `GSQ-RCO-IQ3_XXS` | 12,628 GB | 0,13489 | 0,08251 | 0,07186 | 86,60 % / 93,63 % / 91,61 % | 4 597 / 112,0 t/s |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores miden fidelidad de cuantización y velocidad de inferencia.

## Requisitos de hardware

- VRAM para texto y código: `IQ3_XXS` (13,081 GB) e `IQ3_M` (13,312 GB) caben completos en GPUs de 16 GB (RTX 4060 Ti 16G, 4080, 5070 Ti, 5080) con `-ngl 999`.
- VRAM para multimodal: se recomienda GPU de 24 GB o más (RTX 3090, 4090, 5090, L4) para cargar el modelo, `mmproj-Q8_0` (2,055 GB) y una caché KV ampliada; con `mmproj-BF16` (3,853 GB) el margen se reduce.
- GPU de gama profesional: las mediciones publicadas se hicieron en RTX PRO 6000 Blackwell; no hay datos para A100 ni H100 en la información proporcionada.
- AMD (Vulkan / ROCm) y Apple Silicon (Metal, Macs con 24 GB o más de memoria unificada) están soportados de forma nativa por `llama.cpp`.
- Despliegue alternativo en CPU o con reparto híbrido entre GPU y RAM del sistema.
- Herramientas: `llama-server`, `llama.cpp` (versión con el PR #35153), LM Studio y cualquier runner GGUF compatible.
- Latencia y throughput disponibles: aproximadamente 5 095-5 108 t/s en `pp512` y 96,3-97,0 t/s en `tg128` para los tiers IQ3 (en la GPU medida). El `IQ3_XXS` de ISTA-DASLab alcanza 112,0 t/s en generación a costa de un KLD notablemente mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / tamano | Contexto | Rendimiento (KLD WT2 / Chat) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| NumaroQ-IQ3_M (este repo) | 27,85B (denso) | IQ3_M, 13,312 GB | No disponible | 0,03683 / 0,01686 | Apache-2.0 | Hugging Face (GGUF) |
| Unsloth `UD-IQ3_M` | 27,85B (denso) | IQ3_M, 13,354 GB | No disponible | 0,04409 / 0,02613 | Apache-2.0 | Hugging Face (GGUF) |
| Unsloth `UD-Q4_K_XL` (QAT) | 27,85B (denso) | 4-bit, 15,686 GB | No disponible | 0,05689 / 0,05621 | Apache-2.0 | Hugging Face (GGUF) |
| ISTA-DASLab `GSQ-RCO-IQ3_XXS` | 27,85B (denso) | IQ3_XXS, 12,628 GB | No disponible | 0,13489 / 0,07186 | Apache-2.0 | Hugging Face (GGUF) |
| `meta-models/Muse-Glimmer-1.5-30B` (BF16) | 29,6B | BF16 (referencia) | No disponible | Referencia | Apache-2.0 | Hugging Face |

Todas las alternativas derivan del mismo modelo base; la comparación, por tanto, se centra en la fidelidad de la cuantización y el tamaño. La ventana de contexto no se detalla en ninguna de las fuentes consultadas.

## Limitaciones y advertencias

- Los sesgos del modelo base no se documentan en la información disponible; al ser un modelo multimodal entrenado con datos web es esperable un sesgo no cuantificado.
- Riesgo de alucinación: los KLD publicados miden fidelidad respecto a BF16, no veracidad; no hay evaluación de tasas de alucinación.
- La cuantización a 3 bits implica una pérdida medible de precisión (KLD de 0,017-0,043 según dominio); para tareas sensibles conviene usar `IQ3_M` o el modelo en BF16.
- No hay información sobre idiomas soportados oficialmente; la cobertura fuera del inglés o del código multilingüe no está garantizada.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe cumplir también las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B`.
- Requiere una versión de `llama.cpp` que incluya el soporte de Muse Glimmer 1.5 (PR #35153); versiones anteriores no cargarán los pesos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es una publicación nueva, sin validación independiente de la comunidad.
- El número de parámetros indicado en los metadatos del Hub (27.854.794.240) no coincide exactamente con los 29,6B declarados en la model card; no se aclara la causa.
- La ventana de contexto real no está especificada; los 16 384 tokens de los ejemplos son una configuración de servidor, no un límite documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Numaro/Muse-Glimmer-1.5-30B-NumaroQ-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Sitio del cuantizador: https://numaro.tech
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35153
