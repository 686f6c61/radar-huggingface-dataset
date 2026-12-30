# smokeyb2699/personaplex-franken-omni-11b-heretic

## Resumen

PersonaPlex-Franken-Omni-11B-Heretic es un checkpoint experimental publicado por el usuario smokeyb2699 en Hugging Face. Se trata de un *frankenmerge* intercalado de 68 capas que fusiona dos modelos distintos en un único grafo contiguo: Qwen2.5-VL-3B (36 capas, dimensión 2048) y nvidia/personaplex-7b-v1 basado en Helium-7B (32 capas, dimensión 4096). El resultado se presenta como un modelo omnicanal capaz de recibir texto e imágenes, ejecutar razonamiento con tool calling y generar audio hablado a través del códec neural Mimi de 24 kHz.

El interés técnico reside en los tres módulos *bridge* (Perceiver-16 con proyección SwiGLU y compuerta aprendida) que conectan los bloques de distinta dimensión entre ambas arquitecturas, así como en el proceso de *stitch-healing* y ablación *heretic* que el autor documenta con métricas de eval loss. El checkpoint pesa 9,1 GB en el repositorio (8,46 GiB en 5 shards safetensors) y declara 7.189.893.521 parámetros en los metadatos del Hub, aunque el nombre comercial indica "11B".

Es relevante ahora porque ejemplifica una práctica emergente en la comunidad open source: construir modelos multimodales híbridos mediante fusión de pesos y cuantización agresiva, con soporte declarado para GPUs de consumo (RTX 2050 de 4 GB) mediante streaming por capas. La información pública disponible es escasa (0 descargas, 0 likes, sin benchmarks independientes) y todo proviene de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido intercalado de 68 capas (Qwen2.5-VL + Helium-7B) con 3 bridges Perceiver-16 y compuertas SwiGLU |
| Parametros totales | 7.189.893.521 segun metadatos del Hub (la model card declara 11B en el nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit y 8-bit (etiquetas del modelo); descompresor NF4 en PyTorch puro en modo low-memory |
| Idiomas soportados | No disponible |
| Licencia | other (NVIDIA Open Model License Agreement + Apache-2.0 + Kyutai Moshi/Mimi Apache-2.0 / CC-BY-4.0) |
| Formato de pesos | safetensors (5 shards, 8,46 GiB, 5747 tensores) |
| Pipeline del Hub | feature-extraction |
| Libreria | transformers (con `trust_remote_code=True`) |
| Tamano del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

El modelo apila cuatro etapas de backbone separadas por tres módulos *bridge*:

- **Etapa A (`backbone.layers[0..17]`)**: 18 capas de Qwen2.5-VL (d=2048), con codificador de visión y embeddings de texto en la entrada, orientadas a percepción, OCR e intención.
- **Bridge 0 (`q2h_mid`)**: Perceiver-16 + Pre-RMSNorm + SwiGLU 2048→4096, con ganancia aprendida |tanh(g0)| = 0,3338.
- **Etapa B (`backbone.layers[18..33]`)**: 16 capas de Helium (d=4096) para modelado acústico temprano y persona, con `voices.tgz` asociado.
- **Bridge 1 (`h2q_mid`)**: Perceiver-16 con proyección 4096→2048, inicializada a cero, |tanh(g1)| = 0,0071.
- **Etapa C (`backbone.layers[34..51]`)**: 18 capas de Qwen2.5-VL (d=2048), conectadas a `tool_lm_head` para emitir `<tool_call>` en JSON.
- **Bridge 2 (`q2h_upper`)**: Perceiver-16 con SwiGLU 2048→4096 *warm-started*, |tanh(g2)| = 0,4622.
- **Etapa D (`backbone.layers[52..67]`)**: 16 capas de Helium (d=4096) hacia `personaplex_text_head` + depformer + codec Mimi para salida en WAV a 24 kHz.

El entrenamiento declarado por el autor consiste en un proceso de *stitch-healing* conjunto con métricas de eval loss: Etapa C pasa de 1,7692 a 1,2961 y Etapa D de 7,3811 a 1,8553. La prueba de ablación sobre los bridges muestra que con bridges activados la eval loss de la Etapa D es 1,8553 frente a 9,6367 con bridges a cero, una ganancia de 7,7814. No se informan volúmenes de tokens, composición del dataset ni si hubo RLHF o DPO. El término *heretic* en el nombre y la referencia a "Heretic-Abliterated LoRA-SFT" sugieren que se aplicó una ablación sobre las ramas de visión y de PersonaPlex antes del merge, pero la model card no detalla la metodología.

## Capacidades

- Generación de texto y razonamiento multimodal, con entrada de texto e imagen desde el codificador de visión de Qwen2.5-VL.
- Tool calling y function calling, mediante la cabecera `tool_lm_head` que emite el payload JSON de `<tool_call>`.
- Generación de audio hablado en formato WAV a 24 kHz mediante el códec neural Mimi integrado en PersonaPlex.
- Interfaz unificada en dos pasos: `generate_stage_c_tool_text(...)` para la parte de razonamiento/herramienta y `respond_omni(text=..., grounded_answer=...)` para la respuesta omnicanal con audio codificado en base64.
- Soporte de cuantización de 4 y 8 bits, con flujo de memoria reducida por streaming de capas (`chunk_layers`).
- Capacidad de ejecución en CPU mediante un descompresor NF4 implementado en PyTorch puro.
- No se documentan idiomas concretos, modo *thinking* explícito ni soporte de vídeo o audio de entrada en la model card.

## Casos de uso

- **Asistentes de voz con razonamiento**: combinando `generate_stage_c_tool_text` y `respond_omni`, el modelo puede resolver una consulta (por ejemplo una operación aritmética) y sintetizar la respuesta en audio a 24 kHz, lo que evita integrar dos pipelines separados de LLM y TTS.
- **Agentes de atención al cliente con tool calling**: la Etapa C emite `<tool_call>` en JSON estructural, encajable en orquestadores que necesitan invocar APIs de negocio a partir de texto del usuario.
- **OCR y comprensión visual asistida**: el codificador de visión de Qwen2.5-VL permitiría procesar capturas o documentos y alimentar con el resultado al módulo de tool calling para, por ejemplo, extraer campos y rellenar formularios.
- **Prototipado de vocal avatars con personalización**: el módulo `voices.tgz` asociado a la Etapa B permite generar respuestas habladas con control de persona sobre un mismo backbone.
- **Evaluación en GPUs de consumo**: el modo `low_memory_streaming=True` con `chunk_layers=8` está pensado para un pico de VRAM de 3,2 GiB, lo que permite correr el modelo en una RTX 2050 de 4 GB para pruebas de viabilidad.
- **Investigación sobre model merging cross-architecture**: la arquitectura de bridges Perceiver-16 con compuertas ternarias aprendidas (|tanh(g0..g2)|) sirve como banco de pruebas reproducible para estudiar técnicas de fusión de pesos entre modelos de distinta dimensión latente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas internas de *eval loss* durante el proceso de stitching y ablación:

| Metrica | Antes | Despues |
|---|---|---|
| Stage C (tool/vision) eval loss | 1,7692 | 1,2961 |
| Stage D (PersonaPlex) eval loss | 7,3811 | 1,8553 |
| Bridge ablation, Stage D eval loss | 9,6367 (bridges a cero) | 1,8553 (bridges activos) |

No hay datos de MMLU, HumanEval, GSM8K, WER para audio ni métricas de calidad de voz.

## Requisitos de hardware

- **VRAM mínima declarada**: 3,2 GiB de pico con `low_memory_streaming=True` y `chunk_layers=8` en 4 bits.
- **GPU recomendadas por el autor**: Colab T4 o L4 con 12 GB o más para carga completa; RTX 2050 de 4 GB en modo streaming; CPU en modo descompresión NF4 en PyTorch.
- **Compatibilidad con consumer GPU**: sí, siempre que se use cuantización 4 bits y el modo streaming. No hay datos sobre latencia con la configuración de carga completa más allá del requisito de 12 GB.
- **Opciones de despliegue**: `transformers` con `AutoModel` y `trust_remote_code=True` (la ruta de carga principal documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors cuantizado en NF4 no es directamente compatible con todas esas herramientas sin conversión adicional.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PersonaPlex-Franken-Omni-11B-Heretic (este modelo) | 7,19B segun metadatos | No disponible | Texto, visión y audio | other (combinada) | Hugging Face, safetensors 4-bit/8-bit |
| nvidia/personaplex-7b-v1 (Helium-7B) | ~7B | No disponible | Texto y audio | NVIDIA Open Model License | Hugging Face (repo con license agreement) |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3,8B | 32k (estándar de Qwen2.5-VL) | Texto y visión | Apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | ~7,6B | 128k en variantes estándar | Texto | Apache-2.0 | Hugging Face |

El modelo combina la componente visual y de tool calling de Qwen2.5-VL-3B con la componente de audio y persona de PersonaPlex-7B, a costa de una licencia agregada que hereda restricciones de la NVIDIA Open Model License y requiere `trust_remote_code`.

## Limitaciones y advertencias

- El modelo es un experimento de fusión sin métricas de calidad publicadas; los únicos datos son eval loss interno del autor, lo que no garantiza comportamiento real en uso en producción.
- La discrepancia entre "11B" en el nombre y 7.189.893.521 parámetros en los metadatos del Hub sugiere que el conteo comercial no coincide con el tamaño efectivo del checkpoint.
- **Licencia `other`**: es una combinación de tres licencias (NVIDIA Open Model License, Apache-2.0 y Kyutai Moshi/Mimi). Cualquier uso comercial requiere revisar si las cláusulas de la NVIDIA Open Model License se cumplen para el uso previsto, y el checkpoint hereda esas obligaciones.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del autor al cargar el modelo; debe revisarse antes de usarlo en entornos sensibles.
- No hay información sobre idiomas soportados ni sobre calidad multilingüe. No hay evaluación del WER en audio ni de fidelidad del tool calling en JSON.
- Los bridges con |tanh(g1)| = 0,0071 están muy cerca de cero tras el stitching, por lo que la información que fluye entre la Etapa B y la Etapa C es mínima; conviene validar empíricamente si la fusión mantiene calidad en consultas que cruzan ambas modalidades.
- Riesgo de alucinación y de salida incoherente no cuantificado; el modo `feature-extraction` del Hub sugiere que la intención del autor puede ser la extracción de embeddings en más casos de los documentados.
- No hay información sobre sesgos, contexto máximo real ni comportamiento en producción.

## Enlaces

- [Hugging Face: smokeyb2699/personaplex-franken-omni-11b-heretic](https://huggingface.co/smokeyb2699/personaplex-franken-omni-11b-heretic)
- No se ha proporcionado ningún otro enlace (paper, blog, repositorio o demo) en la información disponible.
