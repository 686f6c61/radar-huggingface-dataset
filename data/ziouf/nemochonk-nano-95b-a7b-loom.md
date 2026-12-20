# ziouf/NemoChonk-Nano-95B-A7B-Loom

## Resumen

NemoChonk-Nano-95B-A7B-Loom (edición ziouf) es un paquete de inferencia para el modelo NemoChonk-Nano-95B-A7B-Preview de Mistral, empaquetado en el formato Loom (`model.json` más programas `.loom`) para su ejecución en GPUs AMD con arquitectura gfx1151 (Strix Halo). El modelo base es un Mixture-of-Experts (MoE) de 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token (A7B), derivado del checkpoint GGUF publicado por Unsloth en cuantización UD-Q4_K_XL.

El paquete no modifica los pesos: aporta la receta de ejecución optimizada para el hardware Strix Halo, con decodificación especulativa mediante MTP (Multi-Token Prediction, profundidad 7 con tope adaptativo de 5), visión Pixtral, soporte de tool calling y contexto nativo de 1 millón de tokens. La única optimización propia respecto a la receta upstream (loom-fun Main #11) es el aumento de la capacidad de chunk de prefill de 5632 a 6528 tokens, que mejora el throughput de prefill entre un 0,9 % y un 3,4 % según el preset.

Su relevancia radica en que demuestra la viabilidad de servir un modelo MoE de 95B con contexto de 1M y visión sobre un APU de consumo (Ryzen AI Max+ 395 con 128 GB de memoria unificada), alcanzando 68,22 tok/s en decodificación greedy con un consumo mediano de 133,8 W.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Wide-Residual de 3 flujos, 32 bloques GDP, 8 bloques DSA (sparse attention) y 28 capas Latent-MoE; visión Pixtral |
| Parámetros totales | 95B (95.000 millones) |
| Parámetros activos | ~7B (A7B) |
| Longitud de contexto | 1.048.576 tokens (preset `chat-1m`); presets adicionales `chat-128k`, `chat-32k`, `chat-4x8k` |
| Tipos de cuantización | UD-Q4_K_XL (checkpoint principal, dos shards); MTP en Q8_0 (`mtp-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf`); proyector visión en BF16 (`mmproj-BF16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Mistral-5-Ecosystem-Open-Weight-License (la model card declara `license: mit` en el frontmatter y `license_name: mistral-5-ecosystem-open-weight-license`; prevalece la licencia del modelo base) |
| Formato de pesos | GGUF (checkpoint base de Unsloth) empaquetado en formato Loom (`.loom` + `model.json` + `model.json.lock`) |
| Librería de inferencia | loom / loom-serve / hrx-loom (0.3.0) |
| Tamaño del repositorio | 59,1 GB |
| Modelo base | unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF (revisión `25d0e9572ce7fec24a70273d1b1e745f5f052290`) |
| Hardware objetivo | AMD gfx1151 (Strix Halo / Ryzen AI Max+ 395, Radeon 8060S) |

## Arquitectura y entrenamiento

La arquitectura NemoChonk combina tres elementos diferenciados: un backbone con Wide-Residual de 3 flujos (tres corrientes residuales paralelas en lugar de una única corriente estándar), 32 bloques GDP y 8 bloques DSA (sparse attention, atención dispersa) que habilitan el contexto nativo de 1M tokens sin el coste cuadrático de la atención densa. Sobre ese backbone se sitúan 28 capas Latent-MoE con 512 expertos y enrutamiento top-10, lo que explica la relación 95B totales / ~7B activos. El módulo de visión es Pixtral, con proyector en BF16.

El paquete Loom añade decodificación especulativa mediante MTP (Multi-Token Prediction) con profundidad de draft 7 y tope adaptativo de 5, además de un mecanismo de prefill por chunks. Los kernels MoE de prefill trabajan con tiles de 128 filas por experto; con 512 expertos y top-10, un chunk de 6528 tokens reparte de media 127,5 tokens por experto (frente a ~110 con 5632), reduciendo el padding y las lecturas de pesos por experto. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo thinking controlable mediante `reasoning_effort` (valores disponibles: al menos `low`) y `chat_template_kwargs.enable_thinking`.
- Generación de código y matemáticas (capacidad esperada de un modelo de su clase; no hay benchmarks publicados en la información disponible).
- Visión imagen-texto: pipeline `image-text-to-text` con encoder Pixtral y proyector BF16.
- Tool calling / function calling nativo.
- Contexto largo nativo de hasta 1M tokens con presets intermedios de 128k, 32k y 4x8k.
- Decodificación especulativa MTP integrada en el runtime (draft depth 7, tope adaptativo 5).
- Atención dispersa (DSA) para contexto largo eficiente.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un codebase entero y responder preguntas de arquitectura, refactorización o búsqueda de bugs sin trocear el código, manteniendo coherencia entre ficheros.
- Agentes de programación con tool calling: el soporte nativo de function calling y el modo thinking permiten construir agentes que ejecutan comandos, leen ficheros y verifican resultados en varios pasos, con la decodificación especulativa MTP manteniendo latencias bajas en respuestas cortas.
- Procesamiento de documentos extensos con visión: informes, contratos o PDFs escaneados de cientos de páginas pueden procesarse en una sola petición combinando el encoder Pixtral y el contexto de 1M, extrayendo datos estructurados o resumiendo secciones.
- Asistente de atención al cliente multi-turno: las conversaciones largas con historial extenso caben en el preset `chat-32k` o `chat-128k` sin truncar, y el modelo puede invocar APIs de pedidos o devoluciones mediante tool calling.
- Despliegue local en estación de trabajo con APU: sobre un equipo con Ryzen AI Max+ 395 y 128 GB de memoria unificada se sirve el modelo completo en Q4_K_XL con `loom-serve`, útil para entornos con requisitos de privacidad donde los datos no pueden salir de la máquina.
- Evaluación comparativa de recetas de inferencia: el paquete incluye presets y métricas reproducibles (A/B de prefill, tests de aceptación), lo que lo hace adecuado como banco de pruebas para medir optimizaciones de kernels MoE y decodificación especulativa en gfx1151.
- Generación de código en pipelines de CI/CD: integrado vía API compatible con OpenAI (`/v1/chat/completions`), puede revisar diffs, generar tests o documentar cambios con llamadas a herramientas del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de rendimiento de inferencia medidas en un GEEKOM A9 Mega (Ryzen AI Max+ 395 / Radeon 8060S, gfx1151, 122 GB LPDDR5X) con `loom-serve 0.3.0`, preset `chat-1m`, decodificación greedy y `--pool_backing=fixed`:

| Métrica | Valor |
|---|---|
| Decode tok/s (prompt corto de 300 tokens, greedy) | 68,22 |
| Consumo mediano | 133,8 W |
| Consumo p95 | 140,4 W |
| Frecuencia mediana durante la ejecución | 2,53 GHz |
| VmSize en caliente (`chat-1m`, pool fijo) | ~71 GB |

Comparativa A/B de prefill entre la receta upstream (Main #11, chunk 5632) y esta tarjeta (chunk 6528), mediana de 2 muestras por sesión, 2 sesiones por brazo, diseño ABBA:

| Preset / prompt | Upstream (Main #11) | Esta tarjeta (6528) | Delta |
|---|---:|---:|---:|
| `chat-32k`, prompt de 32k | 2756,5 tok/s | 2850,6 tok/s | +3,4 % |
| `chat-128k`, prompt de 128k | 2581,9 tok/s | 2653,1 tok/s | +2,8 % |
| `chat-1m`, prompt de 32k | 2820,9 tok/s | 2847,3 tok/s | +0,9 % |
| `chat-1m`, prompt de 8k | 2875,8 tok/s | 2863,4 tok/s | -0,4 % (empate) |

Las salidas greedy de 16 tokens sobre prompts de 8k y 16k tokens son idénticas bit a bit respecto a upstream, lo que confirma que el cambio de chunk no altera la numeración de la inferencia.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint pesa 59,1 GB en el repositorio (UD-Q4_K_XL en dos shards, MTP Q8_0 y proyector BF16); con `--pool_backing=fixed` en `chat-1m` el proceso reserva ~71 GB de VmSize. En memoria unificada se recomienda un mínimo de 96-128 GB para el preset de 1M; para presets de 32k/128k el requisito baja pero no se publica cifra exacta.
- GPU recomendadas: AMD Radeon 8060S / Ryzen AI Max+ 395 (gfx1151, Strix Halo) es el objetivo medido. No se documenta soporte para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en APUs Strix Halo con 128 GB de memoria unificada; no hay datos de ejecución en GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` (vía `hrx-loom[hf]==0.3.0`, instalable con pipx), Lemonade (`lemonade pull ziouf/NemoChonk-Nano-95B-A7B-Loom`) y `loom-fetch` para descarga. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 68,22 tok/s en decodificación greedy con prompt corto; prefill entre ~2653 y ~2875 tok/s según preset y longitud de prompt; consumo mediano de 133,8 W y p95 de 140,4 W.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base en la información proporcionada, por lo que la comparativa se limita a características estructurales frente a alternativas de la misma categoría (MoE de ~95B con ~7B activos y contexto largo):

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B (esta tarjeta) | 95B / ~7B | 1M nativo | Mistral-5-Ecosystem-Open-Weight | GGUF (Unsloth) + paquete Loom | Visión Pixtral, MTP, DSA, tool calling; objetivo gfx1151 |
| NemoChonk-Nano-95B-A7B-Preview (upstream Mistral) | 95B / ~7B | 1M nativo | Mistral-5-Ecosystem-Open-Weight | Pesos originales | Mismo modelo sin empaquetado Loom ni optimización de prefill |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (Unsloth) | 95B / ~7B | 1M nativo | Mistral-5-Ecosystem-Open-Weight | GGUF cuantizado | Checkpoint base de esta tarjeta; sin receta de ejecución |
| NemoChonk-Nano-95B-A7B-Preview-loom (loom-fun, Main #11) | 95B / ~7B | 1M nativo | Mistral-5-Ecosystem-Open-Weight | Paquete Loom | Receta upstream; esta tarjeta la mejora en prefill (+0,9 a +3,4 %) |

No se han incluido alternativas de otros fabricantes (por ejemplo, otros MoE de ~100B) porque la información disponible no proporciona datos comparativos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo derivado de Mistral, cabe esperar los sesgos habituales de los corpus web, pero no hay documentación específica.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; en tareas de contexto muy largo (1M) el riesgo de perder información intermedia no está cuantificado.
- Limitaciones de contexto e idioma: el contexto de 1M es nativo pero el coste de memoria crece con el preset (`chat-1m` reserva ~71 GB); los idiomas soportados no están documentados.
- Restricciones de licencia: la model card declara `license: mit` en el frontmatter pero `license_name: mistral-5-ecosystem-open-weight-license` con enlace a la licencia de Mistral. Para uso comercial debe verificarse la licencia del modelo base (Mistral-5-Ecosystem-Open-Weight-License), que puede imponer condiciones adicionales; la declaración MIT del empaquetado no sustituye a la del modelo base.
- Caveats de producción: el paquete solo está probado en AMD gfx1151 con `loom-serve 0.3.0`; no hay soporte documentado para CUDA, vLLM ni llama.cpp. El repositorio de la tarjeta contiene únicamente programas y metadatos: los pesos se descargan de la revisión fijada de Unsloth, por lo que la reproducibilidad depende de que ese checkpoint siga disponible. `prefill_capacity` está limitado a 8192 por una guarda de rango del kernel (`nc_moe_bucket_512_tm128`), de modo que 6528 es el máximo práctico. La optimización de prefill no mejora la decodificación y en prompts de 8k el efecto es neutro (-0,4 %).
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es una tarjeta recién publicada sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ziouf/NemoChonk-Nano-95B-A7B-Loom
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Receta upstream Loom (loom-fun): https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom
- Modelo original Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Lemonade (servidor de inferencia): https://lemonade-server.ai/docs/guide/install/
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
