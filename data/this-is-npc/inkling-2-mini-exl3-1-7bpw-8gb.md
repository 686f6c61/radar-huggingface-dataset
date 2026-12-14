# This-Is-NPC/Inkling-2-Mini-EXL3-1.7bpw-8GB

## Resumen

Inkling-2-Mini-EXL3-1.7bpw-8GB es una cuantización de tipo EXL3 (ExLlamaV3) del modelo `thinkingmachines/Inkling-2-Mini`, publicada por el usuario This-Is-NPC. El objetivo declarado es permitir la ejecución íntegra del modelo en GPUs con 8 GB de VRAM (Radeon RX 7600, RX 9060 XT, RTX 4060, RTX 3060 Ti, RTX 3070), ocupando 5,9 GiB en disco gracias a una asignación de bits consciente de las capas en bucle y a una tasa media de 1,70 bits por peso.

El modelo base es un transformer multimodal (image-text-to-text) con arquitectura MoE y un módulo MTP (multi-token prediction) que actúa como drafter especulativo de 3 bits. La cuantización preserva el torreón de visión a 2 bpw, el `lm_head` y los embeddings a 4 bpw, y los expertos MoE a 2,0 y 1,5 bpw según la capa. Se incluyen parches opcionales para ROCm en RDNA3/RDNA4 y un módulo de offload KV disperso estilo Quest que permite alcanzar hasta 1.048.576 tokens de contexto dentro de 6,82 GiB de VRAM.

La relevancia de esta ficha radica en que demuestra una vía práctica para desplegar un modelo MoE multimodal de ~3.100 millones de parámetros en hardware de consumo, con decodificación especulativa y contexto de un millón de tokens, algo poco habitual en el ecosistema open source con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con MTP drafter; cuantización EXL3 (`codebook = mul1`) |
| Parametros totales | 3.114.661.200 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 24.576 tokens en modo denso; hasta 1.048.576 tokens en modo disperso |
| Tipos de cuantizacion | EXL3 1,70 bpw (media), con asignación por capa: `lm_head` 4 bpw, `embed_tokens` 4 bpw, MTP drafter 3 bpw, torre de visión 2 bpw, atención 6 bpw en capas en bucle (L06..L17) y 5 bpw en capas externas, expertos MoE 2,0 bpw en `down_proj` de L00, L06..L17 y L23, y 1,5 bpw en el resto |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3), 5,9 GiB en `model.safetensors`; repo de 6,3 GB |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` emplea una arquitectura transformer con mezcla de expertos (MoE) y atención de ventana deslizante fija de 1024 tokens en 40 de sus 48 capas efectivas, reservando solo 8 capas de contexto completo (más una en el drafter MTP) sin RoPE en el modelo objetivo. Esta combinación es la que hace viable el contexto de un millón de tokens: la mayor parte de las capas opera con una ventana corta y un coste de memoria acotado (~60 MiB en total), mientras que el módulo de offload KV disperso gestiona los bloques de contexto largo.

La cuantización EXL3 se generó con una traza de calibración propia (`cal_trace`, 250 x 2048) y una receta de asignación de bits por capa recogida en `extras/recipe_8gb.yaml`. El drafter MTP se cuantiza a 3 bits para habilitar decodificación especulativa con `num_draft_tokens=7` y `sparse_draft_head=4096`. Los parches ROCm incluidos fusionan operaciones del kernel MoE (reduce ponderado en la proyección down, activación y rotación de entrada en gate|up), reducen lecturas de pesos en las puertas `AttnResidual` y reutilizan buffers de salida. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline `image-text-to-text`.
- Procesamiento de imágenes y texto combinados (torre de visión incluida en la cuantización a 2 bpw).
- Razonamiento de múltiples pasos y decodificación especulativa mediante el drafter MTP de 3 bits.
- Contexto largo: hasta 1.048.576 tokens en modo disperso con `NIAH PASS` según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente; el modo MTP y el contexto largo son compatibles con flujos multi-paso.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no confirmado en la información disponible.
- Compatibilidad con ROCm en RDNA3 (`gfx1102`) y RDNA4 (`gfx1200`) mediante parches opcionales.

## Casos de uso

- Asistente conversacional local en GPU de 8 GB: el modelo cabe en 6,57-6,92 GiB de VRAM en modo denso 24K, por lo que puede ejecutarse en un PC de consumo con RTX 4060 o RX 7600 para atención al cliente o asistencia personal sin depender de la nube.
- Análisis de documentos largos con contexto de 1M: en modo disperso, el modelo mantiene `NIAH PASS` a 131.072 tokens y gestión de 1.048.576 tokens, adecuado para resumir contratos, informes o bases de código extensas.
- Procesamiento de capturas y documentos escaneados: la torre de visión a 2 bpw permite tareas image-text-to-text como extracción de datos de facturas o descripción de imágenes en local.
- Generación de código asistida: con throughput de decodificación de hasta 156 tok/s en modo JSON y 120 tok/s en código (RX 9060 XT), es viable como copiloto en entornos de desarrollo con presupuesto de VRAM ajustado.
- Despliegue en servidor OpenAI-compatible: `extras/serve_inkling2_8gb.py` expone una API FastAPI compatible con OpenAI, lo que facilita integrarlo en pipelines existentes sin reescribir clientes.
- Investigación en cuantización extrema: la receta `recipe_8gb.yaml` y los parches ROCm sirven como referencia para estudiar asignación de bits por capa y offload KV en GPUs de consumo.
- Prototipado de agentes con contexto largo: el modo disperso con `sparse_attend` a 1M tokens (7,01 ms/step con `q=1`, 5,55 ms/step con `q=8`) permite experimentar con memoria de trabajo extensa en hardware modesto.

## Benchmarks y rendimiento

Datos medidos en AMD RX 9060 XT con ROCm 7.2.4, VRAM <= 6,92 GiB, según la model card:

| Modo | Contexto | Prefill | Decode | VRAM pico (alloc / res) | RAM / Recall |
|---|---|---|---|---|---|
| Denso 24K Q6 + MTP | 24.576 | — | ~59-156 tok/s según prompt (JSON 156,0; código 120,0; struct 75,4; list 58,7) | 6,57 / 6,92 GiB | Paridad greedy exacta |
| Disperso 1M + MTP | 32.768 | 559,5 tok/s | 76-86 tok/s | 6,57 / 6,81 GiB | NIAH PASS |
| Disperso 1M + MTP | 131.072 | 584,0 tok/s | ~57 tok/s | 6,58 / 6,81 GiB | NIAH PASS |
| Disperso 1M, asignación completa 1M (9 capas dispersas) | 1.048.576 | — | `sparse_attend` a 1.000.000 tokens: 7,01 ms/step (q=1), 5,55 ms/step (q=8) | 6,43 / 6,45 GiB | RAM 11,7 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,57-6,92 GiB en modo denso 24K; 6,43-6,81 GiB en modo disperso 1M.
- GPU objetivo: AMD Radeon RX 7600 8 GB, RX 9060 XT, NVIDIA RTX 4060, RTX 3060 Ti, RTX 3070.
- Cabe en GPU de consumo de 8 GB; no se recomienda por debajo de 8 GB por el margen de seguridad.
- Despliegue: ExLlamaV3 con `extras/serve_inkling2_8gb.py` (servidor FastAPI OpenAI-compatible); parches ROCm opcionales para RDNA3/RDNA4.
- Prefill en modo disperso: 32K en 58,5 s con `max_chunk_size=1280`; 54,3 s con 1536, pero este último reserva 7,00 GiB y excede el presupuesto de 8 GB.
- RAM del sistema: 11,7 GiB en la asignación completa de 1M tokens por el offload de bloques KV a RAM fijada.
- Latencia de atención dispersa a 1M tokens: 7,01 ms/step (q=1) y 5,55 ms/step (q=8).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría (tamaño, contexto o tarea).

## Limitaciones y advertencias

- Modelo cuantizado a 1,70 bpw: la pérdida de precisión frente al modelo base no se ha evaluado con benchmarks estándar; la model card solo reporta paridad greedy en modo denso 24K.
- Los benchmarks se midieron en una única GPU (RX 9060 XT, ROCm 7.2.4); el rendimiento en NVIDIA o en otras GPUs AMD puede diferir.
- El modo disperso 1M requiere parches específicos y depende de RAM del sistema (11,7 GiB en la asignación completa), lo que limita su uso en equipos con poca memoria.
- `max_chunk_size=1536` reserva 7,00 GiB y excede el presupuesto de 8 GB, por lo que no se usa; hay que respetar el valor 1280.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de sesgo en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los parches deben verificarse por separado.
- Solo 45 descargas y 0 likes en el momento de la ficha: ecosistema pequeño y poca validación comunitaria.
- El repositorio tiene 6,3 GB y el modelo 5,9 GiB en disco; el despliegue requiere aplicar parches y copiar `sparse_cpu.py` manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/This-Is-NPC/Inkling-2-Mini-EXL3-1.7bpw-8GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Receta de cuantización: `extras/recipe_8gb.yaml` (dentro del repositorio)
- Servidor OpenAI-compatible: `extras/serve_inkling2_8gb.py` (dentro del repositorio)
- Parche ROCm RDNA: `extras/exllamav3_inkling2_rdna.patch` (dentro del repositorio)
- Parche KV disperso 1M: `extras/exllamav3_inkling2_1m_sparse_kv.patch` y `extras/sparse_cpu.py` (dentro del repositorio)
