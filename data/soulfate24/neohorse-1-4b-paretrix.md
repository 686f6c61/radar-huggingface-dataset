# Soulfate24/NeoHorse-1-4B-Paretrix

## Resumen

NeoHorse-1-4B-Paretrix es una colección de cuantizaciones GGUF del modelo base TokenRhythm/NeoHorse-1-4B, publicada por el usuario Soulfate24 bajo el paraguas de su suite de cuantización empírica Paretrix. El modelo base es un transformer de 4.205.751.296 parámetros orientado a generación de texto con capacidades declaradas de razonamiento, uso de herramientas, código, seguimiento de instrucciones y visión. La aportación principal de este repositorio no es el modelo en sí, sino el método de cuantización: en lugar de aplicar un único ancho de bits de forma uniforme, Paretrix mueve cada clase de tensor de forma individual y mide su impacto frente a los logits en BF16, planificando cada nivel de cuantización mediante un problema exacto de mochila.

El resultado son trece niveles ("rungs") con nombres como Fidelity-48pc, Quality-36pc, Mini-30pc o Femto-21pc, que abarcan desde 4.275 MiB hasta 1.794 MiB, cada uno con métricas de perplejidad, divergencia KL, RMS Δp y top-p medidos. El repositorio incluye además una versión con MTP (multi-token prediction) para decodificación especulativa y un módulo draft independiente, mtp-lite32K, que recorta la cabeza de vocabulario a 32.768 tokens y consigue un ×2,03 de aceleración sobre el modelo objetivo en una RTX 4060 de 8 GB. Es relevante ahora porque demuestra que la cuantización selectiva por tensor puede dominar a las cuantizaciones uniformes estándar en el mismo presupuesto de bits, y porque el repositorio ocupa 153,1 GB al contener todos los niveles y variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el benchmark de Paretrix se ejecuta a 4.096×3; el módulo mtp-lite32K se prueba con prefijo de 16.000 tokens y `-c 16384`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx, más niveles propietarios Paretrix (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc) y Paretrix-Balanced para el módulo MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio etiquetado también con transformers; el modelo base tiene safetensors) |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura interna del modelo base TokenRhythm/NeoHorse-1-4B (número de capas, dimensiones, mecanismo de atención, datos de entrenamiento, tokens vistos, uso de RLHF o DPO). Los metadatos del Hub indican 4.205.751.296 parámetros y una relación `quantized` respecto al modelo base.

Lo que sí está documentado es el proceso de cuantización. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada clase de tensor, la mueve por separado a cada tipo de cuantización disponible, midiendo la divergencia frente a los logits en BF16. Con esas celdas de medida resuelve un problema exacto de mochila para planificar cada nivel, y un duelo al régimen de veredicto (contexto 4.096×3) decide si el plan sustituye al campeón anterior. El autor afirma 33 dominaciones estrictas de Pareto y que lo medido en un modelo se hereda en el siguiente de la misma familia. El módulo MTP reutiliza la capa MTP de Qwen3.5-4B junto con el embedding propio del modelo y una cabeza de vocabulario recortada a 32.768 tokens mediante una tabla `d2t` (PR #29143 de llama.cpp, primera release b13009).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y seguimiento de instrucciones, según los tags del repositorio.
- Generación de código (tag `coding`).
- Uso de herramientas y function calling (tags `tool-use`, `agentic`).
- Capacidades de visión declaradas en los tags (`vision`), aunque no se detalla el soporte efectivo.
- Decodificación especulativa mediante MTP: la versión MTP funciona de forma autónoma y el módulo `mtp-lite32K` actúa como draft para cualquier nivel plano.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp.
- No se documentan capacidades multilingües ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de código en local: el nivel Quality-36pc (2.940 MiB) o Mini-30pc (2.482 MiB) cabe en GPUs de consumo y, con los tags de coding y tool-use, puede integrarse en editores o pipelines de revisión de código sin depender de la nube.
- Agentes con uso de herramientas en equipos modestos: la combinación de `agentic` y `tool-use` con cuantizaciones de 2,4-2,9 GiB permite ejecutar bucles multi-paso de llamadas a funciones en una RTX 4060 de 8 GB.
- Servidores de inferencia con decodificación especulativa: emparejando un nivel plano con `mtp-lite32K-Paretrix-Balanced.gguf` y `--spec-type draft-mtp --spec-draft-n-max 5` se obtiene un ×2,03 de velocidad sobre el objetivo solo en RTX 4060, útil para reducir latencia en atención al cliente o chat interactivo.
- Despliegue en entornos con VRAM muy limitada: Femto-21pc (1.794 MiB) o Pico-24pc (2.024 MiB) permiten servir el modelo en GPUs de 4 GB o en CPU con llama.cpp, a costa de un KLD de 0,164 y 0,097 respectivamente.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como banco de pruebas reproducible para estudiar el compromiso tamaño-calidad, ya que publica PPL, ΔPPL, KLD, RMS Δp y top-p para cada nivel.
- Investigación sobre decodificación especulativa con cabezas recortadas: `mtp-lite32K-BF16.gguf` es la fuente para generar nuevas cuantizaciones del draft y estudiar el efecto del recorte de vocabulario a 32K.
- Prototipado de aplicaciones de visión: el tag `vision` sugiere soporte multimodal, aunque el repositorio no documenta el pipeline concreto ni los requisitos.

## Benchmarks y rendimiento

Métricas de cuantización publicadas por el autor (PPL, ΔPPL, KLD, RMS Δp y top-p frente a BF16):

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 4275 | 9,1250 | −0,0031 | 0,0041 | 1,69% | 98,2% |
| Fidelity-48pc | 3865 | 9,1030 | −0,0251 | 0,0044 | 1,91% | 97,9% |
| Precision-42pc | 3393 | 9,1072 | −0,0209 | 0,0064 | 2,15% | 96,9% |
| Q6_K-imx (stock) | 3304 | 9,2024 | +0,0742 | 0,0095 | 2,88% | 96,8% |
| Q5_K_M-imx (stock) | 2948 | 9,2892 | +0,1611 | 0,0196 | 3,64% | 95,3% |
| Quality-36pc | 2940 | 9,0807 | −0,0474 | 0,0153 | 3,29% | 95,5% |
| Compact-33pc | 2709 | 9,1196 | −0,0085 | 0,0239 | 4,18% | 94,7% |
| Mini-30pc (recomendado) | 2482 | 9,2070 | +0,0789 | 0,0366 | 5,23% | 92,2% |
| IQ4_XS-imx (stock) | 2435 | 9,5070 | +0,3789 | 0,0570 | 6,25% | 90,9% |
| Nano-27pc | 2253 | 9,2727 | +0,1445 | 0,0523 | 6,12% | 90,5% |
| IQ3_M-imx (stock) | 2095 | 9,5645 | +0,4364 | 0,1372 | 10,22% | 85,6% |
| Pico-24pc | 2024 | 9,5943 | +0,4662 | 0,0970 | 8,21% | 86,5% |
| Femto-21pc | 1794 | 9,7033 | +0,5751 | 0,1639 | 11,17% | 83,1% |

Rendimiento de decodificación especulativa (RTX 4060 8 GB, build 13024, prefijo de 16.000 tokens, `-c 16384`, plantilla de chat, n_max 2-5):

| Objetivo | MTP | Módulo | n_max | KV q8_0 |
|---|---|---|---:|---:|
| NeoHorse-1-4B Quality-36pc | fused head (`mtp/`) | 90 MiB | 5 | 97,6 t/s · ×1,60 |
| NeoHorse-1-4B Quality-36pc | `mtp-lite32K` | 654 MiB | 5 | 121,6 t/s · ×2,03 |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia según nivel: desde 4.275 MiB (Q8_0) hasta 1.794 MiB (Femto-21pc), más la caché KV. El autor recomienda para la versión MTP KV cache `q5_1` y draft cache `q8_0`.
- El módulo `mtp-lite32K` pesa 654 MiB, pero su embedding (497 MiB) permanece en memoria host, por lo que el draft ocupa unos 155 MiB de VRAM.
- GPU recomendada para el draft: RTX 4060 de 8 GB (medido); niveles de 2,4-2,9 GiB caben en GPUs de consumo de 8 GB, y los niveles Pico y Femto en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (build b13009+ para `mtp-lite32K`, build 13024 en las pruebas), `llama-server` con `-md` y `--spec-type draft-mtp`; también `-hf … --spec-type draft-mtp` para seleccionar automáticamente el archivo `mtp-` por los dígitos de su nombre. No se documenta vLLM, TGI ni Ollama.
- Throughput medido: 97,6 t/s con la cabeza MTP fusionada y 121,6 t/s con `mtp-lite32K` (×1,60 y ×2,03 respectivamente frente al objetivo solo), en RTX 4060 8 GB con contexto cargado.
- Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoHorse-1-4B-Paretrix | 4,21B | no disponible | PPL 9,08-9,70 según nivel; KLD 0,0041-0,1639 | Apache 2.0 | Hugging Face (GGUF) |
| Q5_K_M-imx estándar (mismo modelo) | 4,21B | no disponible | PPL 9,2892; KLD 0,0196; 2.948 MiB | Apache 2.0 | mismo repositorio |
| IQ4_XS-imx estándar (mismo modelo) | 4,21B | no disponible | PPL 9,5070; KLD 0,0570; 2.435 MiB | Apache 2.0 | mismo repositorio |
| IQ3_M-imx estándar (mismo modelo) | 4,21B | no disponible | PPL 9,5645; KLD 0,1372; 2.095 MiB | Apache 2.0 | mismo repositorio |

No se dispone de datos de modelos de otros autores para comparar directamente.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del inglés.
- Riesgo de alucinación no evaluado: no se publican benchmarks de tarea ni evaluaciones de fidelidad.
- El nivel Femto-21pc presenta un KLD de 0,1639 y un top-p de 83,1%, lo que indica una degradación considerable; no es apto para tareas sensibles a la precisión.
- El nivel recomendado (Mini-30pc) tiene un ΔPPL positivo de +0,0789 frente a BF16; los niveles inferiores empeoran de forma marcada.
- `mtp-lite32K` requiere llama.cpp b13009 o posterior; las builds anteriores rechazan su cabeza de 32K y deben usar la versión MTP con `mtp/`.
- La versión MTP no debe ejecutarse junto con un draft DFlash o DSpark simultáneamente.
- El repositorio ocupa 153,1 GB por incluir todos los niveles y variantes; descargar el repositorio completo no es necesario para usar un solo nivel.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base TokenRhythm/NeoHorse-1-4B no tiene documentación pública de su licencia ni de sus datos de entrenamiento en la información disponible.
- La capacidad de visión está declarada en los tags pero no se documenta su funcionamiento ni los requisitos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/NeoHorse-1-4B-Paretrix
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Regla de la escalera mod 3: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-the-mod-3-ladder
- Benchmarks de Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- llama.cpp: https://github.com/ggml-org/llama.cpp
