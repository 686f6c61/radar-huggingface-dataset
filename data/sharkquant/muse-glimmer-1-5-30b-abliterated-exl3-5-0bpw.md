# SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw es una cuantización EXL3 de 5,0 bits por peso del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por SharkQuant. Se construye en dos etapas: primero se aplica la edición direccional de rechazo de OpenUncensored sobre los pesos BF16 originales (104 tensores `o_proj` y `down_proj` de las capas L0-L51, sin entrenamiento adicional) y después se cuantiza con ExLlamaV3 1.7.4 a 5,0 bpw en el modelo de lenguaje, con `lm_head` y torre de visión en 6 bits.

El modelo base es denso, de 29,6B parámetros, con 52 capas de texto, un codificador visual ViT-G/14 de 50 capas y un contexto declarado de más de 1M tokens. La cuantización reduce el repositorio a 20,89 GB (19,46 GiB) repartidos en cinco shards, lo que permite ejecutar un modelo de 30B con capacidad de imagen y contexto muy largo en GPUs de gama alta para consumo o profesionales.

Su relevancia práctica radica en la combinación de cuantización de bajo peso, edición de rechazo y soporte de decodificación especulativa DFlash-2, con un acelerador opcional de 1,88 GB que reporta una mejora de velocidad de 2,47× en las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas de texto + ViT-G/14 de 50 capas para visión) |
| Parametros totales | 29,6B (modelo base); 10.446.330.240 en los metadatos del Hub |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1M+ tokens (según el autor); caché KV global de 13 capas full-attention |
| Tipos de cuantizacion | EXL3 5,0 bpw (`mul1`) en el modelo de lenguaje; 6 bits en `lm_head` y torre de visión; `embed_tokens` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3), 5 shards, 20,89 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parámetros con 52 capas de texto y un codificador visual ViT-G/14 de 50 capas acoplado mediante un adaptador/proyección. La caché KV se organiza en 13 capas de atención completa (2 cabezas KV, `head_dim=128`, 13 KiB/token en FP16) más una caché deslizante plana SWA-2048 de unos 0,08 GB. El tamaño de la caché KV implica unos 1,74 GB a 128K tokens y unos 3,49 GB a 256K.

Sobre los pesos BF16 de Meta se aplicó la edición direccional de OpenUncensored, un ajuste de rango 1 sobre 104 tensores `o_proj` y `down_proj` de las capas L0-L51, con normales de tipo sandwich `(1 + w)` ajustadas y un residual relativo máximo de 0,0151. No hubo entrenamiento adicional ni fusión de adaptadores; el resto de tensores (codificador visual, embeddings, `lm_head` y normas) se verificó contra la release BF16 de Meta antes de cuantizar.

La cuantización se realizó con ExLlamaV3 1.7.4 (commit `01194eba`): 5,0 bpw en el modelo de lenguaje con codebook `mul1`, calibración de 128 × 2.048 y `out_scales: auto`. El desglose de memoria es: 15,74 GB para las 52 capas de lenguaje, 2,69 GB para `embed_tokens` en BF16, 1,01 GB para `lm_head` en 6 bits y aproximadamente 1,45 GB para la torre de visión y el adaptador en 6 bits con trellis.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (pipeline `image-text-to-text`), con torre de visión ViT-G/14.
- Razonamiento con niveles de esfuerzo configurables (`reasoning_effort` en valores como `low` y `xhigh`, según las métricas del upstream).
- Soporte de decodificación especulativa mediante el drafter DFlash-2 opcional (`k=7`), con coincidencia exacta de salidas verificada en 15 prompts.
- Capacidad de contexto muy largo (1M+ tokens declarados), con caché KV dimensionada para 128K y 256K.
- Edición de rechazo aplicada: reduce las negativas en prompts dañinos de 99/100 a 5/100 según las métricas publicadas por OpenUncensored sobre NVFP4.
- Soporte de tool calling y llamadas a funciones: no confirmado explícitamente en la información disponible, aunque las pruebas del autor incluyen llamadas a herramientas simuladas.
- Idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta texto e imágenes y mantiene conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite adjuntar historiales largos o capturas de pantalla del cliente sin truncar.
- Análisis de documentos extensos con imágenes: informes, facturas o contratos escaneados que superan los 100K tokens pueden procesarse en una sola pasada gracias a la ventana de contexto y a la caché KV dimensionada para 128K-256K.
- Asistentes de código en local: un modelo de 30B cuantizado a 5,0 bpw cabe en una GPU de 24-32 GB, lo que permite ejecutar generación y revisión de código en estaciones de trabajo sin depender de la nube.
- Investigación sobre seguridad y alineación: la variante abliterated, con las negativas reducidas de 99/100 a 5/100, sirve para estudiar comportamiento de rechazo, jailbreaks y robustez de filtros en entornos controlados.
- Prototipado de agentes con razonamiento multi-paso: los niveles de `reasoning_effort` permiten ajustar el coste computacional entre respuestas rápidas (`low`) y razonamiento profundo (`xhigh`) según la tarea.
- Despliegue con latencia reducida mediante DFlash-2: el drafter opcional de 1,88 GB acelera la generación 2,47× (de 28,47 s a 11,51 s en 1.773 tokens sobre RTX PRO 6000 Blackwell), útil en servicios interactivos con requisitos de latencia estrictos.
- Evaluación de cuantización EXL3: el checkpoint sirve como referencia para medir el impacto de 5,0 bpw frente a BF16 en tareas de visión, recall de contexto largo y salida estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card se corta en la tabla de métricas de MMLU sin incluir valores.

Los únicos datos de rendimiento publicados son:

| Prueba | Configuración | Resultado |
|---|---|---|
| Velocidad EXL3 5,0 bpw (RTX PRO 6000 Blackwell) | Target solo | 1.773 tokens en 28,47 s (1,00×) |
| Velocidad EXL3 5,0 bpw (RTX PRO 6000 Blackwell) | DFlash-2 `k=7` | 1.773 tokens en 11,51 s (2,47×) |
| Aciertos en 15 prompts greedy | Target solo y DFlash-2 | 15/15 en ambos, salidas idénticas |
| Tokens aceptados por DFlash-2 | `k=7` | 1.382 |
| Tasa de rechazo (upstream, NVFP4) | Meta stock, `reasoning_effort="low"` | 99/100 |
| Tasa de rechazo (upstream, NVFP4) | OpenUncensored, `reasoning_effort="low"` | 5/100 |
| Tasa de rechazo (upstream, NVFP4) | Meta stock, `reasoning_effort="xhigh"` | 99/100 |
| Tasa de rechazo (upstream, NVFP4) | OpenUncensored, `reasoning_effort="xhigh"` | 5/100 |

Las métricas de rechazo provienen del checkpoint NVFP4 de OpenUncensored, no de esta cuantización EXL3, y se midieron sobre 100 prompts dañinos retenidos con `T=1.0`, `top_p=0.95` y `top_k=64`.

## Requisitos de hardware

- VRAM para los pesos: 20,89 GB (19,46 GiB) en cinco shards; hay que añadir espacio para caché KV, activaciones y, opcionalmente, el drafter DFlash-2 de 1,88 GB.
- Caché KV: 13 KiB/token en FP16, aproximadamente 1,74 GB a 128K tokens y 3,49 GB a 256K, más unos 0,08 GB de caché SWA-2048.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada en las pruebas del autor), A100 40/80 GB, H100, y GPUs de consumo de 24 GB o más solo si se limita el contexto (por ejemplo, 32K-64K) para dejar margen a la caché KV.
- En GPU de consumo: cabe en RTX 3090/4090 de 24 GB con contexto reducido; en GPUs de 16 GB no cabe con la configuración actual.
- Opciones de despliegue: ExLlamaV3 (librería declarada, obligatoria para el formato EXL3); no se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: 1.773 tokens en 28,47 s con el target solo y en 11,51 s con DFlash-2 `k=7` sobre RTX PRO 6000 Blackwell, incluyendo prefill y generación pero excluyendo la carga del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw (este) | 29,6B denso | 1M+ | EXL3 5,0 bpw | Apache 2.0 | Edición de rechazo aplicada, 20,89 GB |
| Muse-Glimmer-1.5-30B-EXL3-5.0bpw (SharkQuant) | 29,6B denso | 1M+ | EXL3 5,0 bpw | Apache 2.0 | Pesos stock de Meta sin edición de rechazo, mismo tamaño |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 29,6B denso | 1M+ | NVFP4 | no disponible en la información | Checkpoint upstream con la edición direccional |
| Meta Muse-Glimmer-1.5-30B | 29,6B denso | 1M+ | BF16 | no disponible en la información | Release original de Meta |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, salvo las tasas de rechazo del upstream NVFP4.

## Limitaciones y advertencias

- La edición abliterated elimina en gran medida el comportamiento de rechazo (5/100 frente a 99/100 en prompts dañinos): no es adecuada para aplicaciones de cara al público sin filtros de seguridad adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje de 30B; no hay benchmarks publicados que cuantifiquen su fiabilidad factual.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- La cuantización a 5,0 bpw introduce pérdida de precisión frente a BF16; no se han publicado evaluaciones comparativas de calidad EXL3 frente a BF16 más allá de los 15 prompts de validación del autor.
- El formato EXL3 requiere ExLlamaV3; no hay confirmación de soporte en otros motores de inferencia.
- Las métricas de rechazo se midieron sobre el checkpoint NVFP4 de OpenUncensored, no sobre esta cuantización EXL3.
- El contexto de 1M+ tokens es una declaración del autor; la caché KV a esa longitud (más de 13 GB solo en KV) hace inviable su uso práctico en GPUs de consumo.
- La licencia Apache 2.0 del repositorio no garantiza que los pesos derivados del modelo base de Meta tengan las mismas condiciones de uso comercial; conviene revisar los términos del modelo original.
- El modelo tiene un historial de nombres (antes `Muse-Glimmer-1.5-30B-Unbound-RC1-EXL3-5.0bpw`), lo que puede causar confusión en referencias antiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 opcional: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
- Variante stock sin edición: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw
- Variante de fusión experimental: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-EXL3-5.0bpw
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
