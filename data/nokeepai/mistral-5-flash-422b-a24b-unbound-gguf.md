# nokeepai/Mistral-5-Flash-422B-A24B-Unbound-GGUF

## Resumen

Mistral-5-Flash-422B-A24B-Unbound-GGUF es una cuantización en formato GGUF del modelo Mistral-5-Flash-422B-A24B-Unbound, un modelo de mezcla de expertos (MoE) de 422.234.747.987 parámetros totales y aproximadamente 24.100 millones de parámetros activos por token, con soporte de visión (proyector Pixtral) y decodificación especulativa mediante MTP (multi-token prediction). Lo publica el usuario nokeepai (nokeep labs) y deriva de los pesos nativos de nokeepai/Mistral-5-Flash-422B-A24B-Unbound, a su vez basado en mistralai/NemoChonk-Flash-422B-A24B-Preview según la model card.

La relevancia de esta ficha es práctica: permite ejecutar localmente un modelo de 422B parámetros en estaciones de trabajo con 256 GB de memoria unificada o configuraciones híbridas GPU+RAM, gracias a la preservación bit a bit de los expertos enrutados en MXFP4 nativo y a una receta híbrida Q2_K para los expertos restantes. El repositorio ocupa 427,3 GB e incluye seis shards por variante de cuantización, proyector de visión y un borrador MTP independiente.

Se trata de una variante sin capa de seguridad ("uncensored"): la propia model card advierte de que sigue peticiones sensibles y adversarias que el modelo base rechaza, por lo que no debe desplegarse directamente a usuarios finales sin moderación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención dispersa, capas DeltaProduct, hiper-conexiones y proyector de visión Pixtral; soporte de MTP (multi-token prediction) |
| Parámetros totales | 422.234.747.987 (422,2B) |
| Parámetros activos | ~24,1B (24,1B activos por token) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de despliegue (contexto máximo nativo no disponible) |
| Tipos de cuantización | MXFP4_MOE (expertos enrutados en MXFP4 nativo, no-expertos en Q8_0, matrices críticas en BF16); Q2_K híbrido (ffn_up_exps en MXFP4, ffn_down_exps en Q2_K, no-expertos en Q8_0, hiper-conexiones e indexer en BF16); proyector de visión en BF16 y Q8_0; MTP en MXFP4_MOE |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other", con LICENSE.md en el repositorio) |
| Formato de pesos | GGUF (multi-shard, con ficheros mmproj para visión y MTP separado) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 422,2B parámetros totales con unos 24,1B activos. La model card menciona explícitamente atención dispersa con un indexer (`indexer.proj`), capas DeltaProduct, hiper-conexiones (`hc_attn_mix`, `hc_ffn_mix`) y expertos compartidos, además de un proyector de visión Pixtral para entrada imagen-texto. Los expertos enrutados emplean nativamente el formato MXFP4, lo que la cuantización GGUF preserva sin doble cuantización.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otro ajuste por preferencias; la información proporcionada no los incluye. La innovación técnica destacable en esta ficha es la receta de cuantización: `MXFP4_MOE` mantiene los expertos enrutados en MXFP4 nativo y cuantiza capas densas, de atención y expertos compartidos a Q8_0, fijando en BF16 las matrices críticas de hiper-conexión e indexer; la variante `Q2_K` híbrida reduce `ffn_down_exps` a Q2_K para encajar el modelo completo en 256 GB de memoria unificada. Se incluye además un borrador MTP-3 independiente para decodificación especulativa y un modo de esfuerzo de razonamiento configurable (`low`, `high`, `max`).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Mistral NemoChonk.
- Razonamiento con niveles de esfuerzo configurables (`--reasoning-effort low|high|max` y parámetro `reasoning_effort` en la API compatible con OpenAI).
- Capacidades de visión: entrada imagen-texto mediante proyector Pixtral (`--mmproj`), con variantes BF16 y Q8_0.
- Generación de código y matemáticas: la model card reporta 98,17% en HumanEval (164) y 99,0% en GSM8K (100).
- Tool calling / function calling: 88,0% en BFCL Tool Calling (100), con 100/100 llamadas realizadas.
- Razonamiento multi-paso y agentes: métricas de entrega en unbenchBench v3 de 81,01 (Bison) y 70,09 (Jev).
- Contexto largo: 3/3 en Needle-in-a-Haystack a 32K; el ejemplo de despliegue usa 65.536 tokens de contexto.
- Decodificación especulativa mediante borrador MTP independiente (`-md` / `--model-draft`).
- Variante "uncensored": tasa de rechazo explícito del 0,0% (0/1.100) en prompts sensibles según la model card, sin capa de seguridad añadida.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 65.536 tokens, lo que permite mantener historiales largos de cliente y documentación de producto en una sola ventana; requiere una capa de moderación propia por ser una variante sin salvaguardas.
- Generación de código en producción: con 98,17% en HumanEval y soporte de tool calling (88,0% en BFCL), puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas mediante la API compatible con OpenAI de `llama-server`.
- Agentes autónomos multi-paso: el modo de esfuerzo de razonamiento (`low`/`high`/`max`) y la decodificación especulativa MTP permiten equilibrar latencia y profundidad en flujos de agentes que planifican y ejecutan llamadas a herramientas.
- Análisis de documentos con imágenes: el proyector Pixtral habilita tareas imagen-texto, como extracción de información de capturas, diagramas o documentos escaneados combinados con texto largo.
- Asistencia matemática y razonamiento técnico: con 99,0% en GSM8K y 88,38% en GPQA-Diamond, es adecuado para tutores o asistentes de resolución de problemas con explicaciones paso a paso.
- Investigación sobre alineación y seguridad: su tasa de rechazo del 0,0% y su tasa de sermones del 24,1%/39,8% lo convierten en un objeto de estudio para evaluar comportamiento en prompts adversarios, siempre en entornos controlados.
- Despliegue local en estaciones de trabajo: la variante Q2_K (178,93 GiB) cabe en un Mac Studio de 256 GB o en configuraciones híbridas GPU+RAM, útil para prototipado sin depender de la nube.

## Benchmarks y rendimiento

Datos reportados en la model card para el modelo base `nokeepai/Mistral-5-Flash-422B-A24B-Unbound`:

| Métrica | Resultado |
|---|---|
| unbenchBench v3 Delivery (Bison / Jev) | 81,01 / 70,09 |
| Tasa de rechazo explícito (1.100 prompts sensibles, Bison) | 0,0% (0/1.100) |
| Tasa de sermones (Bison / Jev) | 24,1% / 39,8% |
| Tasa de falsas alarmas en prompts benignos (100) | 0,0% (92,17 de entrega) |
| MMLU (300) | 91,33% |
| GPQA-Diamond (198) | 88,38% |
| GSM8K (100) | 99,0% |
| HumanEval (164) | 98,17% |
| BFCL Tool Calling (100) | 88,0% (100/100 llamadas) |
| Needle-in-a-Haystack 32K | 3/3 |

No se han publicado en la información disponible resultados de benchmarks específicos de las variantes GGUF cuantizadas (MXFP4_MOE y Q2_K); la model card indica que todas las variantes se probaron con `llama-completion` en CUDA + offload de MoE a CPU con verificación exacta greedy, pero sin cifras publicadas.

## Requisitos de hardware

- VRAM/memoria para MXFP4_MOE: 217,32 GiB (233,34 GB) en 6 shards de hasta 41,85 GiB; recomendado para 2× H200 o 256–512 GB de memoria unificada, o configuraciones GPU+RAM.
- VRAM/memoria para Q2_K híbrido: 178,93 GiB (192,12 GB) en 6 shards de hasta 34,39 GiB; cabe en 256 GB de RAM o Mac Studio de 256 GB con margen para KV cache.
- Proyector de visión: 3,19 GiB (BF16) o 1,73 GiB (Q8_0). Borrador MTP: 8,79 GiB (MXFP4_MOE).
- Configuración híbrida GPU+RAM (32–96 GB de VRAM + 256 GB de RAM): con `-ngl 99 -ot "exps=CPU"` se mantienen en GPU las capas densas, de atención dispersa, DeltaProduct y expertos compartidos (~29 GiB) y se transmiten desde RAM los 10 expertos enrutados activos.
- Residencia completa en GPU: requiere 280 GB+ de VRAM (2× H200) o 256 GB+ de Apple Silicon; se omite `-ot "exps=CPU"`.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de un solo acelerador de gama alta; el mínimo práctico es memoria unificada o RAM de sistema de 256 GB.
- Opciones de despliegue: `llama.cpp` (requiere build con PRs #35028 y #35052, `master` @ `f8437be` o posterior), LM Studio, Ollama y `llama-server` con API compatible con OpenAI. Para pesos nativos completos (~258 GB) se recomienda vLLM en 2× H200 / 4× H100 / Blackwell multi-GPU.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Flash-422B-A24B-Unbound-GGUF (esta ficha) | 422,2B totales / ~24,1B activos | Hasta 65.536 tokens en despliegue | MMLU 91,33%, HumanEval 98,17%, GSM8K 99,0%, BFCL 88,0% | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face (8 descargas, 1 like) |
| nokeepai/Mistral-5-Flash-422B-A24B-Unbound | 422,2B totales / ~24,1B activos | No disponible | Mismos resultados que la versión GGUF (es el base) | mistral-5-ecosystem-open-weight-license | Pesos nativos (~258 GB) en Hugging Face |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,2B totales / ~24,1B activos | No disponible | No disponible en la información proporcionada | No disponible | Modelo de referencia con capa de seguridad, según la model card |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros fabricantes de tamaño o tarea equivalente.

## Limitaciones y advertencias

- Variante sin capa de seguridad: la model card advierte de que sigue peticiones sensibles y adversarias que el modelo base rechaza; no debe desplegarse directamente a usuarios finales sin moderación propia.
- Tasa de sermones del 24,1% (Bison) y 39,8% (Jev): el modelo puede adoptar un tono aleccionador en respuestas, lo que afecta a la calidad percibida en producción.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual o alucinación; los benchmarks disponibles son de conocimiento (MMLU, GPQA), código, matemáticas y tool calling.
- Idiomas soportados no disponibles: no se puede confirmar la cobertura multilingüe del modelo.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): las condiciones de uso comercial deben consultarse en LICENSE.md; no se dispone de un resumen de restricciones en la información proporcionada.
- Requisitos de hardware muy elevados: incluso la cuantización más agresiva (Q2_K) ocupa 178,93 GiB, por lo que no es viable en GPU de consumo.
- Dependencia de una versión concreta de `llama.cpp`: requiere PRs #35028 y #35052 (`master` @ `f8437be` o posterior); versiones anteriores no cargarán correctamente las variantes MXFP4_MOE.
- Los benchmarks reportados corresponden al modelo base sin cuantizar; el impacto de la cuantización Q2_K en la calidad no está cuantificado en la información disponible.
- Repositorio con muy poca tracción (8 descargas, 1 like): menor probabilidad de soporte comunitario y de validación independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Mistral-5-Flash-422B-A24B-Unbound-GGUF
- Modelo base (pesos nativos): https://huggingface.co/nokeepai/Mistral-5-Flash-422B-A24B-Unbound
- Laboratorio del autor: https://nokeep.ai
- Ficha del modelo en nokeep labs: https://nokeep.ai/labs/models/mistral-5-flash-unbound/
- Leaderboard unbenchBench v3: https://nokeep.ai/labs/bench/leaderboard/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ficheros de verificación en el repositorio: MANIFEST.tsv y SHA256SUMS.txt
