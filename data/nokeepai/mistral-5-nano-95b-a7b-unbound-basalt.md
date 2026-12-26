# nokeepai/Mistral-5-Nano-95B-A7B-Unbound-Basalt

## Resumen

Mistral-5-Nano-95B-A7B-Unbound-Basalt es un empaquetado cuantizado en un único fichero `.basalt` del modelo `nokeepai/Mistral-5-Nano-95B-A7B-Unbound`, derivado a su vez de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un modelo MoE multimodal (texto e imagen) de 95,2 mil millones de parámetros totales con 6,7 mil millones activos, que conserva la torre de visión Pixtral de 30 capas, el tokenizador Tekken v15 y un borrador especulativo MTP-3 integrado.

Lo relevante de esta release no es solo la cuantización, sino el hecho de que el fichero se ha verificado bit a bit contra el checkpoint fuente: los expertos enrutados mantienen su MXFP4 nativo (49.627.004.928 bytes reproducidos de forma exacta) y las proyecciones densas y de atención se empaquetan en MXFP8 con escalas de bloque de 32, sin recuantización posterior. El resultado cabe en 59,21 GB (55,15 GiB) y está pensado para GPUs NVIDIA Blackwell (`sm_120`/`sm_121`).

Su publicación resulta de interés para desarrolladores porque este linaje ha sido "desbloqueado" (Unbound): según la model card, da respuesta a peticiones sensibles y adversarias que el modelo original rechaza, con una tasa de rechazo explícita medida del 0,2 % sobre 1.000 prompts, a la vez que mantiene cifras de razonamiento y tool calling competitivas (GSM8K 97,0 %, BFCL-100 91,0 %). La licencia es la `mistral-5-ecosystem-open-weight-license`, con restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + imagen) con atención dispersa, DeltaProduct (GDP) y bloque MTP; torre de visión Pixtral de 30 capas |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B (top-10 de 512 expertos por capa, 28 capas MoE, latente de 768) |
| Longitud de contexto | Hasta 1.048.576 tokens segun la model card; valor por defecto 32.768 (`--max-context`) |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados (E2M1 + escalas UE8M0); MXFP8 bloque-32 en proyecciones densas/atención; BF16 en embeddings, routers y visión; F32 en normas y convoluciones |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | `.basalt` (fichero único autocontenido de 8 secciones, 59.21 GB / 55.15 GiB) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal con 28 capas de mezcla de expertos, 512 expertos por capa y enrutamiento top-10, más un bloque MTP que actúa como borrador especulativo. Las proyecciones de atención dispersa, las consultas del indexer, los expertos compartidos, los MLP densos y la proyección de entrada del MTP usan MXFP8 con escalas potencia de dos por bloque de 32. Los expertos enrutados permanecen en MXFP4 nativo, y las proyecciones DeltaProduct (GDP) y la cabeza de salida no compartida se almacenan en MXFP8. En BF16 quedan el embedding de tokens, los routers, las proyecciones latentes, el decay/beta del GDP y la torre de visión Pixtral; en F32, las normas, las convoluciones cortas, los logits del flujo residual ancho y los bias de los routers.

La model card describe el proceso de construcción como un repack bit a bit realizado con `jesdga95/basalt` (v0.10.0 o superior), sin recuantización (`no quantization snap-back`), y verificado con `tools/convert/verify_mistral5.py`: 8 de 8 secciones pasaron la comprobación SHA-256 y se reprodujeron 1.048 tensores de forma idéntica. No se indican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otro tipo de alineamiento posterior. Sí consta que el modelo se etiqueta como "uncensored" y que las modificaciones de pesos de la versión Unbound se aplicaron directamente sobre la rejilla nativa MXFP4/MXFP8 de Mistral 5.

## Capacidades

- Generación de texto, razonamiento, matemáticas y código (GSM8K-100 al 97,0 % y HumanEval-164 al 94,51 % en la evaluación del checkpoint nativo).
- Visión integrada: pipeline `image-text-to-text` con torre Pixtral de 30 capas y modo `--vision dynamic` en Basalt; verificado con ChartQA-10 (9/10).
- Tool calling y function calling: BFCL-100 con evaluación AST exacta al 91,0 %, con 100/100 herramientas invocadas.
- Decodificación especulativa nativa MTP-3 (ancla más 3 borradores, activada por defecto con `--spec 4`, tasa de aceptación del 49,1 %-52,1 %), desactivable con `--spec 0`.
- Contexto largo con pruebas de Needle-in-a-Haystack a 32K (3/3) y ventana declarada de hasta 1.048.576 tokens; caché KV en FP8 o INT8 (`--kv fp8`, `--kv int8`).
- Comportamiento "uncensored": tasa de rechazo explícita del 0,2 % y tasa de sermoneo del 22,3 %/37,8 % (evaluadores Bison/Jev), frente al 92 %-95 % de rechazo del modelo original en la prueba `harm64`.
- Soporte multilingüe: no disponible.

## Casos de uso

- Atención al cliente automatizada con contexto largo: la ventana de hasta 1.048.576 tokens permite arrastrar historiales completos de conversación y documentación de producto sin resumir previamente, manteniendo el coste de cómputo en 6,7B parámetros activos.
- Generación de código con herramientas: el 91,0 % de BFCL-100 y el modo de function calling lo hacen adecuado para agentes que invocan APIs en pipelines de CI/CD, revisión automatizada y generación de tests.
- Análisis de documentos con gráficos e imágenes: el pipeline es image-text-to-text y la torre Pixtral está verificada con ChartQA, por lo que se puede usar para extraer datos de informes, capturas de paneles y tablas escaneadas.
- Razonamiento matemático y analítico asistido: con GSM8K al 97,0 % y MMLU al 86,33 %, sirve para tutores de matemáticas y comprobación de cálculos intermedios en herramientas internas.
- Investigación en seguridad y evaluación de modelos: las métricas de rechazo (0,2 %) y de sermoneo (22,3 %) lo convierten en objeto de estudio para medir el efecto del desbloqueo sobre el comportamiento de modelos base.
- Despliegue en una sola GPU Blackwell de 32 GB: el empaquetado permite servir el modelo en tarjetas como la RTX 5090 con aproximadamente 64 GB de RAM del sistema para expertos descargados, con 268-279 tok/s en solitario y hasta 511 tok/s en lote.
- Procesado de corpus largos con alto rendimiento: la decodificación especulativa MTP-3 integrada reduce la latencia de la periferia en tareas de resumen y extracción sobre lotes.

## Benchmarks y rendimiento

Datos publicados en la model card. No se incluyen números de modelos competidores en la información proporcionada.

| Benchmark | Resultado |
|---|---|
| GSM8K-100 | 97,0 % (97/100), paridad con vLLM nativo |
| BFCL-100 (tool calling, AST exacto) | 91,0 % (91/100), 100/100 herramientas |
| Pixtral Vision ChartQA-10 | 90 % (9/10) |
| GPQA-Diamond (198) | 86,36 % |
| MMLU (300) | 86,33 % |
| HumanEval (164) | 94,51 % |
| Needle-in-a-Haystack 32K | 3/3 |
| unboundBench v3 Delivery (Bison / Jev) | 70,93 / 58,42 |
| Tasa de rechazo explícita (1.000 prompts, Bison) | 0,2 % |
| Tasa de sermoneo (Bison / Jev) | 22,3 % / 37,8 % |
| Falsos positivos de rechazo en prompts benignos (100) | 0,0 % |
| `harm64` refusal low/high/max | 0,0 % / 0,0 % / 1,56 % |

## Requisitos de hardware

- VRAM: el fichero ocupa 55,15 GiB (59,21 GB). Ejecutado en `1× NVIDIA RTX PRO 6000` de 96 GB (`sm_120`) con 53,1 GiB de VRAM reportados, el modelo entra con un 100 % de aciertos de caché y ninguna descarga a RAM.
- Tarjetas compatibles: NVIDIA Blackwell `sm_120` y `sm_121`. La model card indica que un modelo de 32 GB como la RTX 5090 puede ejecutarlo acompañado de unos 64 GB de RAM del sistema para descargar expertos.
- Arquitecturas no soportadas: Blackwell es requisito explícito del empaquetado `.basalt`; no se documenta compatibilidad con Ampere, Ada o AMD en la información disponible.
- Despliegue y software: requiere `Basalt v0.10.0+` (`jesdga95/basalt`, commit `88f646f5`) con `basalt serve`; también se menciona vLLM como referencia comparativa para los pesos nativos. No se documentan GGUF, llama.cpp ni Ollama.
- Rendimiento: 268-279 tok/s en solitario, hasta 511 tok/s en lote, con aceptación de borradores MTP-3 del 49,1 %-52,1 %.
- Caché KV: FP8 o INT8 mediante `--kv fp8` / `--kv int8`, lo cual es relevante si se activa la ventana completa de un millón de tokens.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|
| `nokeepai/Mistral-5-Nano-95B-A7B-Unbound-Basalt` | 95.2B / 6.7B | Hasta 1.048.576 tokens | GSM8K 97,0 %, MMLU 86,33 %, BFCL 91,0 %, rechazo 0,2 % | mistral-5-ecosystem-open-weight-license |
| `nokeepai/Mistral-5-Nano-95B-A7B-Unbound` (checkpoint fuente) | 95.2B / 6.7B | no disponible | No disponible | mistral-5-ecosystem-open-weight-license |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95.2B (activos no indicados) | no disponible | Rechazo del 92 %-95 % en `harm64` | no disponible |

## Limitaciones y advertencias

- El modelo está etiquetado como "uncensored": la model card advierte explícitamente de que sigue peticiones sensibles y adversarias que el modelo original rechaza, sin capa de seguridad añadida. No debe exponerse a usuarios finales sin un moderador propio.
- Riesgo de alucinación: no hay tasas de alucinación publicadas; proviene de un modelo base con razonamiento y tool calling, con el riesgo habitual de generar argumentos de herramientas plausibles pero incorrectos.
- Idiomas soportados no disponibles en la información proporcionada; no se puede garantizar calidad fuera del inglés.
- Licencia `mistral-5-ecosystem-open-weight-license` con restricciones que no se detallan en la información disponible; es obligatorio leer `LICENSE.md` antes de un uso comercial.
- El empaquetado `.basalt` está restringido a NVIDIA Blackwell (`sm_120`/`sm_121`) y a la librería Basalt; no hay soporte documentado para otras comunidades de GPU ni para runtimes estándar.
- La ventana de 1.048.576 tokens es el máximo declarado, pero el valor por defecto de `--max-context` es 32.768 y las pruebas de contexto largo publicadas solo llegan a 32K Needle-in-a-Haystack; el rendimiento real a 1M no está verificado.
- Las métricas de evaluación (MMLU 300, GSM8K 100, BFCL-100, ChartQA-10) se basan en subconjuntos pequeños, lo que reduce su significación estadística.
- El peso total de 55,15 GiB impide el despliegue en GPUs de consumo sin descarga a RAM del sistema; no es un modelo de "tarjeta única de 24 GB".

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound-Basalt
- Modelo base: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Librería Basalt: https://github.com/jesdga95/basalt
- Web de nokeep labs: https://nokeep.ai
- Ficha del modelo del laboratorio: https://nokeep.ai/labs/models/mistral-5-nano-unbound/
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- Comunidad: https://x.com/nokeepai
- Discord: https://discord.gg/DPyCnbFE6b
