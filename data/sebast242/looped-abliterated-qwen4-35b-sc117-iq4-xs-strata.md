# sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA

## Resumen

LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA es un paquete de inferencia local para Windows construido alrededor de una versión "abliterated" del modelo Qwen4-35B-A3B de Qwen, una arquitectura MoE de 35.000 millones de parámetros totales con unos 3.000 millones activos (indicado por la nomenclatura A3B). Sobre los pesos cuantizados originales de SC117 en formato UD-IQ4_XS, el autor superpone el adaptador recurrente Strata Loop, que reaplica las capas centrales del transformer un número configurable de veces (por defecto 3 pasadas, T=3), junto con borradores especulativos MTP y un entorno listo para usar con el runtime Strata 0.2.41.

El elemento diferencial es la eliminación del comportamiento de rechazo (abliteration) mediante el transplante de tensores P3 documentado por SC117, combinado con inferencia recurrente y decodificación especulativa para reducir latencia en hardware de consumo. El kit permite desplegar el modelo en un equipo con GPU NVIDIA de 16 GB (un RTX 5070 Ti con 32 GB de RAM aparece en las mediciones del autor) con una ventana de contexto declarada de 134.144 tokens.

Es relevante ahora porque empaqueta en una sola guía instalable componentes que normalmente hay que ensamblar manualmente: cuantización, adaptador de bucle, borrador especulativo, servidor local con API compatible con OpenAI y perfil de conexión. La ficha describe fielmente lo publicado por el autor, que no ha publicado evaluación independiente del conjunto; los datos de calidad citados proceden de SC117 (78 tensores modificados, 834 sin cambios, KLD macro de 0,040446 en UD-IQ4_XS), no de una validación externa del setup Loop.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (estándar de Qwen4-A3B) con adaptador recurrente Strata Loop que reaplica las capas centrales (T=1, 2 o 3 pasadas) |
| Parámetros totales | ~35B (según nomenclatura del modelo base) |
| Parámetros activos | ~3B (según nomenclatura "A3B"; no confirmado en benchmark independiente) |
| Longitud de contexto | 134.144 tokens según el kit Strata (ventana efectiva; no confirmada en la ficha) |
| Tipos de cuantización | UD-IQ4_XS (GGUF, dos shards de 32,0 GB / 29,8 GiB) |
| Idiomas soportados | No disponible (tags no especifican idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización IQ4_XS; provisto también como ZIP de Windows Kit v1.3) |
| Tamaño del repositorio | 0,0 GB (repo apunta a descargas externas vía kit) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Versión del kit | Strata 0.2.41 / ShaetherLm 1.6.3 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token. Sobre este base, SC117 realiza una "abliteration" —técnica de modificación de pesos orientada a reducir la probabilidad de respuestas de rechazo— mediante transplante de tensores P3, que según el propio autor modifica 78 tensores y deja 834 sin cambios. Esta modificación se aplica antes de la cuantización UD-IQ4_XS.

Sobre los pesos cuantizados, el adaptador Strata Loop añade inferencia recurrente sobre las capas centrales del transformer: por defecto 3 pasadas (T=3), con opciones de 2 pasadas y modo nativo ×1 (una sola pasada sin adaptador). La decodificación especulativa se apoya en pesos MTP (multi-token prediction) tomados de la revisión fijada del modelo base, y el instalador v1.3 fuerza `--spec 2` como mínimo en modo nativo ×1. El engine q4-lite 0.1.93 aplica prefill layer-major automático para IQ4, y en T2 se incluye un ajuste local `--prefill auto` cuya validación completa de rendimiento en IQ4 queda pendiente según el autor.

No se aportan datos sobre tokens de entrenamiento, composición del dataset, ni técnicas de alineación como RLHF o DPO para el modelo base. La abliteración es una intervención post-entrenamiento, no un proceso de entrenamiento adicional. No se documenta una evaluación independiente del comportamiento del conjunto Loop+abliterated.

## Capacidades

- Generación de texto autoregresiva en modelo MoE de ~35B totales / ~3B activos.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (no evaluados de forma independiente en esta ficha).
- Inferencia recurrente: 1, 2 o 3 pasadas por las capas centrales mediante Strata Loop, con trade-off entre calidad y velocidad.
- Decodificación especulativa con pesos MTP (mínimo 2 tokens en modo nativo ×1 según instalador v1.3).
- Modo de compatibilidad con API local estilo OpenAI (`/v1`) en el puerto 8194, con ID de modelo `qwen4-35b-a3b-aether-abliterated-ud-iq4_xs`.
- Integración con el asistente ShaetherLm 1.6.3 (workspace, Mood Pulse, RPG mode) mediante perfil JSON `qwen4-aether-abliterated-iq4_xs.json`.
- No se documenta soporte de visión, audio, tool calling ni capacidades de agente en la información proporcionada. La etiqueta pipeline es `text-generation`.

## Casos de uso

- Asistente local en Windows para desarrolladores que quieran un modelo de ~35B (quantizado a ~30 GiB en disco) con API compatible con OpenAI en `127.0.0.1:8194/v1`, sin depender de servicios externos.
- Escritura creativa o generación de ficción sin fricciones de rechazo: el abliteration reduce la tasa de respuestas bloqueadas en prompts que un modelo alineado rechazaría, útil para autores que iteran guiones y diálogos.
- Redacción técnica y resúmenes largos: la ventana declarada de 134.144 tokens permite ingerir documentos extensos completos en una sola pasada con T=1 para máxima velocidad (935 tok/s de lectura en el benchmark del autor).
- Procesamiento por lotes en local con throughput moderado: el modo ×2 ofrece 529 tok/s de lectura y 82,4 tok/s de generación, adecuado para clasificación, extracción y reescritura de textos en un equipo con RTX 5070 Ti.
- Integración en pipelines de investigación sobre modificaciones de pesos: el setup documenta una ablación reproducible (78 tensores, KLD 0,040446) que sirve como caja de pruebas para comparar Loop ×1/×2/×3 frente a la versión sin Loop.
- Despliegue en un único equipo y uso off-line para entornos con requisitos de privacidad (sin exportación de datos), donde la ausencia de llamadas a servicios externos es un requisito.
- Experimentación con inferencia recurrente como técnica de cómputo adaptativo: tres pasadas reducen throughput a 58,1 tok/s en el RTX 5070 Ti, lo que permite estudiar el trade-off calidad/latencia en un modelo MoE real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se ofrecen mediciones de inferencia del autor, en RTX 5070 Ti (16 GB VRAM), 32 GB RAM, Windows, engine Strata 0.1.89 y ventana de 134.144 tokens:

| Pasadas | Lectura (tok/s) | Generación (tok/s) | RAM (GiB) |
|---|---:|---:|---:|
| ×1 | 935 | 150,2 | 20,8 |
| ×2 | 529 | 82,4 | 21,8 |
| ×3 | 371 | 58,1 | 22,7 |

Métricas de calidad aportadas por SC117 (no equivalentes a benchmarks): transplante con 78 tensores modificados y 834 sin cambios; KLD macro de 0,040446 de UD-IQ4_XS frente a la cuantización oficial correspondiente. No se ha medido el impacto del adaptador Loop sobre estas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el benchmark indica 20,8-22,7 GiB de RAM del sistema en uso con una GPU de 16 GB, lo que sugiere reparto parcial GPU/CPU.
- GPU recomendada: NVIDIA con driver compatible CUDA 13; el autor ha probado en RTX 5070 Ti (16 GB). No se documenta soporte para AMD, Apple Silicon ni inferencia solo-CPU.
- Cabe en GPU de consumo con arquitecturas recientes de 16 GB de VRAM o superiores y al menos 32 GB de RAM del sistema según el benchmark.
- Espacio en disco: ~65 GB libres en SSD para una instalación limpia; los GGUF ocupan 32,0 GB / 29,8 GiB; el ZIP del Windows kit v1.3 pesa ~115 MB.
- Opciones de despliegue: ShaetherLm 1.6.3 (cliente y servidor), `START.cmd`/`INSTALL.cmd` del kit, o cualquier cliente compatible con la API OpenAI local del engine Strata 0.2.41. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: los de la tabla anterior; el rendimiento del modo T2 con `--prefill auto` en IQ4 queda pendiente de validación completa según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA) | ~35B / ~3B activos | 134.144 (Strata) | 150,2 tok/s gen con T×1 en RTX 5070 Ti | Apache 2.0 | Abliterated + Loop + spec drafting |
| Qwen/Qwen4-35B-A3B (base) | ~35B / ~3B activos | No disponible en la información | No disponible en la información | Apache 2.0 (según base) | Versión oficial sin modificar |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | ~35B / ~3B activos | No disponible | KLD 0,040446 (UD-IQ4_XS) | No disponible en la información | Solo abliterated, sin Loop ni spec drafting |
| Otros modelos Qwen 35B (p. ej. Qwen2.5-32B) | 32B densos | No disponible en la información | No disponible en la información | Apache 2.0 (referencial) | No disponible en la fuente para comparar |

## Limitaciones y advertencias

- Abliteration inconsistente: el autor advierte explícitamente de que el transplante no garantiza que todas las capacidades se mantengan ni que toda petición evite el rechazo; pueden aparecer respuestas dañinas, vulgares o no fieles en temas sensibles.
- Riesgo de alucinación inherente a un modelo de ~35B cuantizado a IQ4_XS; no se ha medido el efecto del Loop sobre este comportamiento.
- El benchmark de rendimiento (150,2 tok/s en ×1) es una medición del autor en un único hardware; no hay repeticiones independientes.
- La ventana de 134.144 tokens es una cifra del kit Strata; no se ha verificado de forma independiente la degradación de atención en contextos largos.
- Solo está documentada la ruta de texto (`text-only Qwen4 path`); no se ofrecen garantías sobre capacidades multimodales del modelo base.
- Requiere Windows de 64 bits, driver compatible CUDA 13 y GPU NVIDIA; no hay soporte documentado de otros sistemas o aceleradores.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume íntegra la responsabilidad por el contenido generado por un modelo con alineación de seguridad alterada.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe completa.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta; se trata de un proyecto incipiente, sin comunidad de validación.
- Los pesos y el kit provienen de repositorios y autores distintos (SC117, Strata, ShaetherLm); la integración es responsabilidad del kit v1.3 y no de los autores originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión fuente de SC117 (método y resultados): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree/a12118c9f9bdc8eb20f02122acd881a3762b2abe
- Release del Windows kit v1.3: https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.6.3
- SHA-256 del kit: https://github.com/sebast242-creator/ShaetherLm/releases/download/1.6.3/ShaetherLm_Strata_Qwen4-35B-A3B-abliterated-UD-IQ4_XS_LOOPED_Windows_Kit_v1.3.zip.sha
- Guía del kit: https://github.com/sebast242-creator/Qwen4-35B-A3B-Abliterated-UD-IQ4_XS-for-Strata-on-Windows
- Demo de ShaetherLm en Hugging Face Spaces: https://huggingface.co/spaces/sebast242/ShaetherLm
