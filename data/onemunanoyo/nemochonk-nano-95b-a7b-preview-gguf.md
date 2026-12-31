# onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen
NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Mistral, publicado por primera vez bajo el nombre Mistral 5 Nano Preview. Con 95.200 millones de parámetros totales y aproximadamente 6.700 millones activos por token, está diseñado para ofrecer un equilibrio entre capacidad de razonamiento y coste computacional en inferencia. Su pipeline declarado es `image-text-to-text`, lo que indica capacidad multimodal de entrada (texto e imagen) y salida textual.

Esta ficha corresponde a la conversión GGUF publicada por el usuario onemunanoyo, que no aplica cuantización adicional: los expertos enrutados conservan su formato nativo MXFP4 y el resto de pesos de texto permanecen en BF16 o F32. El resultado son dos shards de 44,51 GB y 15,39 GB, más un `mmproj` opcional de 3,38 GB para el codificador de visión. La conversión está orientada a ejecución local con llama.cpp en versiones recientes que incluyan soporte para NemoChonk.

Es relevante ahora porque permite ejecutar offline un MoE de 95B con solo ~6,7B de parámetros activos en hardware de consumo razonable, manteniendo la fidelidad numérica de los expertos gracias a conservar MXFP4 en lugar de cuantizarlos de nuevo. La licencia es la Mistral 5 Ecosystem Open-Weight License, con condiciones específicas que conviene revisar antes de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (image-text-to-text); incluye capa MTP (multi-token prediction) |
| Parámetros totales | 98.492.739.727 (según metadatos del Hub; ~95,2B denominados en la model card) |
| Parámetros activos | ~6,7B (según la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF BF16_MXFP4 (expertos en MXFP4 nativo, resto BF16/F32); sin otras cuantizaciones publicadas en este repo |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | GGUF (2 shards: 44,51 GB y 15,39 GB) + mmproj BF16 (3,38 GB) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de tipo Mixture of Experts con 95,2B parámetros totales y ~6,7B activos, lo que sitúa su coste por token en el orden de un modelo de ~7B denso. Incorpora una capa MTP (multi-token prediction) incluida en los dos shards principales, un mecanismo habitualmente empleado para decodificación especulativa y mejora del throughput de generación. El pipeline `image-text-to-text` implica que el modelo acepta imágenes mediante un codificador de visión y un proyector separados (`mmproj`), que pueden cargarse junto al modelo principal en llama.cpp.

La conversión GGUF del autor preserva el formato numérico original: los expertos enrutados mantienen sus códigos y escalas en MXFP4 reempaquetados para GGUF, mientras que el resto de los pesos de texto quedan en BF16 o F32. No se han documentado en la información disponible los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineamiento) de la versión original de Mistral. Se especifica que la conversión se realizó desde la revisión `8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07` del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`.

## Capacidades
- Generación de texto y conversación multi-turno (pipeline `conversational`).
- Entrada multimodal imagen-texto mediante el `mmproj` opcional (codificador de visión BF16 + proyector).
- Razonamiento y tareas generativas generales propias de un MoE de 95B con ~6,7B activos.
- Plantilla de chat en formato Tekken v15, embebida en el primer shard; se incluye además un `chat_template.jinja` independiente.
- Soporte en llama.cpp con `--jinja` para plantillas de chat y `--no-repack` para evitar recuentización en carga.
- Capacidad de multi-token prediction (MTP) integrada en los shards principales.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente; dependen del prompt y del runtime.

## Casos de uso
- Asistente local multimodal en estación de trabajo: cargando el modelo principal (dos shards) junto con `mmproj` en llama.cpp, se puede construir un chat offline que describa o analice imágenes en local sin llamadas a la nube.
- Generación de documentación técnica asistida por imagen: capturas de diagramas de arquitectura o de pantallas de error como entrada para producir descripciones, resúmenes o pasos de troubleshooting.
- Chat de soporte en developer tooling: el diseño MoE con ~6,7B activos permite latencias propias de un modelo de ~7B manteniendo capacidad de un 95B en la conversación multi-turno.
- Experimentación en investigación sobre cuantización MXFP4: el repo conserva los expertos en MXFP4 sin recuantizar, lo que permite reproducir resultados respecto al modelo BF16 original con menor huella de disco que el lanzamiento BF16 completo.
- Inferencia en entornos con GPU de gama alta pero VRAM limitada: al residir en disco 44,51 + 15,39 GB, la carga en VRAM puede fraccionarse o hacerse parcialmente en RAM con llama.cpp para ejecutar en una única GPU de 48 GB o incluso 24-48 GB con offload mixto.
- Evaluación de plantillas Tekken v15: el repo incluye el `chat_template.jinja`, útil para clientes y servidores propios que necesiten integrar la plantilla de Mistral sin extraerla del GGUF.
- Benchmarking de llama.cpp en versiones con soporte NemoChonk (b13502 o superior): caso de uso experimental para medir throughput y comparar rendimiento entre configuraciones con `--no-repack`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite a un documento `EVALUATION.md` en el repositorio con las tablas completas, condiciones y registros, pero los datos numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16_MXFP4: el conjunto de pesos ocupa 44,51 + 15,39 GB en disco (≈59,9 GB); cargado en memoria se necesita al menos esa cantidad (idealmente más para KV cache y activaciones). Con `mmproj` se añaden 3,38 GB adicionales.
- GPU recomendadas: H100 80 GB para ejecución totalmente en GPU sin offload; A100 80 GB igualmente cubre la carga; A100 40 GB y RTX 4090 24 GB requieren offload parcial a RAM o ejecución mixta CPU/GPU con llama.cpp.
- Consumer GPU: no cabe entero en RTX 4090 (24 GB) ni en RTX 3090 (24 GB); es viable solo con offload a RAM, con penalización de velocidad.
- Opciones de despliegue: `llama.cpp` (versión reciente con soporte NemoChonk; el autor ha verificado con b13502 y `--no-repack`). Para visión, añadir `--mmproj mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf`. vLLM, TGI, Ollama u otros: no disponible en la información proporcionada.
- Parámetros recomendados de servidor: `--jinja --no-repack`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF (esta ficha) | 95,2B / ~6,7B | No disponible | Sí (image-text-to-text) | Mistral 5 Ecosystem Open-Weight | GGUF en HF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95,2B / ~6,7B | No disponible | Sí | Mistral 5 Ecosystem Open-Weight | Pesos originales (BF16) en HF |
| No disponible | — | — | — | — | — |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (MoE ~95B con ~7B activos y multimodalidad) para establecer una comparativa numérica fiable.

## Limitaciones y advertencias
- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "open weight" con términos propios; hay que revisar el archivo `LICENSE` incluido antes de cualquier uso comercial, ya que las condiciones pueden no ser equivalentes a Apache 2.0 o MIT.
- Este repositorio es una conversión realizada por un tercero (`onemunanoyo`), no por Mistral; el rendimiento y comportamiento numérico pueden diferir del modelo original publicado en BF16.
- La decodificación de MXFP4 en llama.cpp debe ejecutarse con `--no-repack`; activar repack puede alterar los pesos y afectar a la precisión respecto al original.
- El conjunto de pesos ocupa ~60 GB en disco, lo cual es elevado para entornos de consumo; el offload parcial a RAM reduce notablemente la velocidad de generación.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; se desconoce el alineamiento aplicado (RLHF/DPO, filtros de seguridad, etc.) al modelo base.
- Idiomas soportados no documentados en el repo de GGUF; conviene verificar la model card de Mistral para el modelo base.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada en la información proporcionada; plantear despliegues con ventanas largas requiere verificarla contra la documentación de Mistral.
- Compatibilidad de runtime restringida: el autor verifica con llama.cpp b13502 y versiones recientes con soporte NemoChonk; versiones antiguas pueden no cargar el modelo o el formato MXFP4 correctamente.
- La plantilla de chat Tekken v15 se embebe en el primer shard, pero el soporte de opciones vía `chat_template_kwargs` depende del cliente y puede variar.
- Multi-token prediction (MTP) requiere soporte específico en el runtime; en caso contrario, la capa no aporta aceleración.

## Enlaces
- Repositorio GGUF en Hugging Face: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Shard 1/2 (BF16_MXFP4): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/NemoChonk-Nano-95B-A7B-Preview-BF16_MXFP4-00001-of-00002.gguf
- Shard 2/2 (BF16_MXFP4): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/NemoChonk-Nano-95B-A7B-Preview-BF16_MXFP4-00002-of-00002.gguf
- Proyector multimodal (mmproj BF16): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf
- Checksums SHA-256: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/SHA256SUMS
- Manifiesto de artefactos: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/MANIFEST.json
- Guía de uso (USAGE.md): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/USAGE.md
- Tablas de evaluación (EVALUATION.md): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/EVALUATION.md
- Plantilla de chat independiente: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/chat_template.jinja
- Licencia: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/LICENSE
