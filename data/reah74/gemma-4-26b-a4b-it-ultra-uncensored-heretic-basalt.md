# reah74/Gemma-4-26B-A4B-it-ultra-uncensored-heretic-Basalt

## Resumen

Gemma-4-26B-A4B-it-ultra-uncensored-heretic-Basalt es un paquete de pesos cuantizados del modelo multimodal Gemma 4 26B-A4B-it, publicado por el usuario reah74. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint BF16 de la variante "ultra-uncensored-heretic" de llmfan46 (derivada a su vez del modelo oficial de Google) a un formato propietario denominado Basalt v2 (`.basalt`), optimizado para GPUs NVIDIA Blackwell con soporte de NVFP4 y FP8.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token (de ahí el sufijo A4B), con capacidades de visión mediante una torre ViT de 27 capas. La variante "heretic" emplea técnicas de abliteration (ARA) para reducir drásticamente los rechazos del modelo, según el autor original en un 97%.

La relevancia de este paquete reside en su formato de despliegue: comprime los expertos a NVFP4 (11,964 GiB) y las proyecciones a FP8 E4M3, permitiendo ejecutar un modelo MoE de 26B con visión en una única GPU consumer de 16 GB (RTX 5080) mediante offloading selectivo de expertos a RAM. Incluye además el drafter especulativo oficial de Google (`gemma-4-26B-A4B-it-assistant`) para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower ViT (27 capas, `gemma4v`) |
| Parametros totales | 26B (26.000 millones) |
| Parametros activos | ~4B (sufijo A4B) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 (expertos, escalas UE4M3 por bloques de 16 valores), FP8 E4M3 (proyecciones y head), BF16 (embeddings), FP32 (routers y norms) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`), convertido desde safetensors BF16 |
| Tamano del repo | 18,4 GB (pack de 17,160 GiB) |
| Hardware requerido | NVIDIA Blackwell (`sm_120` / `sm_121`) |
| Drafter especulativo | `google/gemma-4-26B-A4B-it-assistant` incluido |
| Motor de inferencia | Basalt (compilado con `-DBASALT_MODELS=gemma4`) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B-it de Google, un transformer de mezcla de expertos con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token. Incorpora una torre de visión ViT de 27 capas (`gemma4v`) en BF16/FP32 (1,113 GiB) que habilita entrada image-text-to-text. El checkpoint original se distribuye en safetensors BF16 y esta conversión lo transforma a un formato empaquetado con expertos en NVFP4 (redondeados una sola vez desde BF16, con escalas UE4M3 por bloques de 16 valores) y proyecciones/head en FP8 E4M3.

La variante "ultra-uncensored-heretic" de llmfan46 aplica técnicas de abliteration/ARA sobre el modelo instructivo oficial, reduciendo los rechazos en un 97% según el autor. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable de este paquete es la inclusión del drafter especulativo oficial de Google (`gemma-4-26B-A4B-it-assistant`) y el esquema de colocación por niveles (tier placement) que permite mantener 95 de 128 expertos por capa en VRAM y el resto en RAM fijada a CUDA (CUDA-pinned), con una tasa de acierto de decodificación en VRAM del 99,4%.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 131.072 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante torre ViT de 27 capas.
- Generación de código y matemáticas (capacidades heredadas del modelo instructivo Gemma 4).
- Decodificación especulativa con drafter oficial, con tasas de aceptación medidas de hasta 99,4% en salida estructurada.
- Modo "uncensored": reducción drástica de rechazos según el autor original (97% menos).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU consumer con visión: el pack cabe en una RTX 5080 de 16 GB con offloading de expertos a RAM (8,69 GiB en VRAM, 3,40 GiB en RAM fijada), lo que permite ejecutar un MoE de 26B multimodal en hardware de escritorio.
- Generación estructurada de alta velocidad: con 419 tok/s en salida estructurada y 99,4% de aceptación del drafter, es adecuado para generar JSON, SQL o código con esquemas fijos en pipelines de producción.
- Procesamiento de documentos largos con imágenes: la ventana de 131.072 tokens y la torre de visión permiten analizar contratos, informes o papers con figuras en una sola pasada.
- Asistentes conversacionales sin restricciones de contenido: la variante heretic reduce los rechazos, útil en entornos de investigación creativa, redacción de ficción o análisis de contenido sensible donde los filtros estándar interrumpen la generación.
- Prellenado masivo de contexto: 13.794 tok/s en prefill de 8K permite indexar y resumir corpus grandes de forma eficiente antes de la generación.
- Desarrollo y pruebas de pipelines multimodales: al incluir el drafter especulativo y el formato empaquetado, sirve para validar flujos de decodificación especulativa y cuantización NVFP4/FP8 en Blackwell antes de desplegar en producción.
- Prototipado de agentes con contexto largo: la combinación de contexto de 128K y velocidad de generación conversacional (249,5 tok/s) permite mantener historiales extensos en bucles agénticos.

## Benchmarks y rendimiento

Medidos por el autor en una RTX 5080 16 GB (360 W), Ryzen 9 7900 y 96 GB DDR5, con `--max-context 131072 --kv fp8 --vram-reserve-mib 500 --seed 42`:

| Benchmark | Velocidad (tok/s) | Aceptación drafter (%) | Longitud media de draft |
|---|---:|---:|---:|
| `pp8192` (prefill 8K) | 13.794 | — | — |
| `tg conv` (conversación) | 249,5 | 65,8 | 2,63 |
| `tg struct` (estructurado) | 419,0 | 99,4 | 5,91 |
| `tg prose` (prosa) | 219,8 | 54,8 | 2,24 |

Datos de colocación: 95 de 128 expertos por capa en VRAM (8,69 GiB, 99,4% de acierto en decodificación), 35 en RAM fijada a CUDA (3,40 GiB), 0% de spill a SSD, 965 MiB de VRAM libre. Tiempo de carga: 4 s para pesos, 6 s hasta motor listo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU obligatoria: NVIDIA Blackwell con `sm_120` o `sm_121` (por ejemplo, RTX 50 series o GPUs de centro de datos Blackwell). No funciona en arquitecturas anteriores.
- VRAM: el pack completo ocupa 17,160 GiB, pero con tier placement se ejecuta en 16 GB de VRAM más RAM del sistema. En el benchmark, 8,69 GiB de expertos en VRAM + 3,40 GiB en RAM fijada.
- RAM del sistema: 96 GB DDR5 en el benchmark de referencia; se recomienda al menos esa cantidad para el offloading de expertos.
- GPU consumer: sí, cabe en RTX 5080 16 GB con offloading. En GPUs con más VRAM (RTX 5090 32 GB, B200) se puede mantener un mayor porcentaje de expertos en VRAM y reducir la dependencia de RAM.
- Motor de despliegue: exclusivamente Basalt (compilado con `-DBASALT_MODELS=gemma4` o `all`). No es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato `.basalt`.
- Latencia y throughput: ver tabla de benchmarks (219,8–419 tok/s en generación, 13.794 tok/s en prefill 8K).
- Ajuste de `vram-reserve-mib`: si el monitor está conectado a la GPU, incrementar a 1024–1536 MiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-ultra-uncensored-heretic-Basalt (este) | 26B totales / ~4B activos | 131.072 | Sí (ViT 27 capas) | Apache 2.0 | Basalt `.basalt` (NVFP4/FP8), solo Blackwell |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | Sí | Apache 2.0 | safetensors BF16, múltiples motores |
| llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic | 26B totales / ~4B activos | no disponible | Sí | Apache 2.0 | safetensors, múltiples motores |
| google/gemma-4-26B-A4B-it-assistant | Drafter especulativo | no disponible | no disponible | Apache 2.0 | safetensors |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de calidad frente a alternativas de otros fabricantes. La diferencia clave de este pack frente al checkpoint original es el formato cuantizado y el motor Basalt, que restringe el hardware a Blackwell pero reduce el espacio a 17,160 GiB.

## Limitaciones y advertencias

- La variante "uncensored/heretic" reduce deliberadamente los rechazos, lo que implica mayor riesgo de generar contenido dañino, ofensivo o inexacto sin filtros. No es adecuada para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación inherente al modelo base; la reducción de rechazos puede agravar la generación de afirmaciones no verificadas con tono seguro.
- Compatibilidad de hardware muy restringida: solo GPUs NVIDIA Blackwell (`sm_120`/`sm_121`). No funciona en Ampere, Ada Lovelace ni Hopper, ni en CPU.
- Dependencia de un motor de inferencia no estándar (Basalt, licencia MIT) que no tiene el ecosistema de vLLM, llama.cpp u Ollama; no hay integración con servidores OpenAI-compatible más allá del servidor propio de Basalt.
- El rendimiento medido depende del tier placement; en sistemas con menos RAM o VRAM, el porcentaje de expertos en RAM fijada aumentará y el throughput caerá.
- Idiomas soportados no documentados en la información disponible; no se puede garantizar calidad multilingüe.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base de Google y del checkpoint heretic de llmfan46, ya que las modificaciones de abliteration pueden tener implicaciones de uso responsable.
- El autor reporta 1 like y 1.304 descargas, lo que indica una validación comunitaria escasa; el pack es reciente (creado el 2026-11-29) y no ha sido auditado de forma independiente.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/reah74/Gemma-4-26B-A4B-it-ultra-uncensored-heretic-Basalt
- Modelo base heretic: https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter especulativo oficial: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
