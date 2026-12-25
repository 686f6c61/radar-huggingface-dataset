# twenim/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es un paquete multimodal preconvertido del modelo Qwen/Qwen4-35B-A3B (35 000 millones de parámetros totales y 3000 millones activos, arquitectura MoE con torre de visión nativa) publicado por el usuario twenim bajo el formato de pesos Vok. Incluye dos borradores de decodificación especulativa sin pérdida —DFlash-2 (por defecto) y el MTP nativo de Qwen4— y un `--script-guard` activado por defecto para evitar la fuga de caracteres chinos entre sistemas de escritura.

El modelo está cuantizado en 4 bits (FP4) para los expertos enrutados, manteniendo el backbone de atención, DeltaNet, hiperconexiones y capas compartidas en FP8; el repositorio ofrece además ramas `cb3` (expertos en 3 bits, 20,3 GB) y `fp8` (49,79 GB). Es relevante ahora porque permite ejecutar un modelo MoE multimodal de 35B en GPU de consumo (desde 8 GB de VRAM con tiering a RAM) con decodificación especulativa y API compatible con OpenAI, Anthropic y MCP, algo inusual en esta categoría.

La versión actualizada el 23 de diciembre de 2026 corrige la precisión del backbone (de FP4 a FP8), lo que según el autor eleva la tasa de acierto en un conjunto de 59 pruebas de programación de 31-35/59 a 57/59. Requiere `vok >= 0.4.16` y no es cargable directamente con `transformers`, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con torre de vision nativa, atencion, DeltaNet e hiperconexiones |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | 3B (3000 millones) |
| Longitud de contexto | No disponible (los presets de ejemplo usan 8192 tokens; el contexto maximo no se especifica) |
| Tipos de cuantizacion | FP4 (E2M1 + escalas de bloque E4M3) en expertos enrutados con backbone FP8 (rama `fp4`); codebook 3 bits con backbone FP4 (rama `cb3`); FP8 E4M3 (rama `fp8`); n-grams Q4_0 / Q2_0 |
| Idiomas soportados | en, zh, ko, ja, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout Vok (`quant_method: vok`; las ramas `cb3` y `fp8` indican `gizstack`); incluye `visual.safetensors`, `drafter/` y `mtp/` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B de parámetros totales y 3B activos por token, al que se añade una torre de visión nativa para entrada image-text-to-text. El paquete Vok conserva la atención, las capas DeltaNet (atención lineal), las hiperconexiones y las capas compartidas en FP8, cuantizando únicamente los expertos enrutados a FP4 con escalas de bloque E4M3. La rama `cb3` sustituye los expertos por un codebook de 3 bits con backbone en FP4 y cabeza en FP8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en la información proporcionada. Como innovaciones técnicas destacables, el paquete integra dos borradores de decodificación especulativa sin pérdida: DFlash-2 (409 MB, por defecto) y el MTP nativo de Qwen4 (872 MB, activable con `--draft mtp`), cargando solo el seleccionado en VRAM. También incluye un `--script-guard` que bloquea la fuga de caracteres chinos entre sistemas de escritura y una capa de n-grams (Q4_0 de 11,52 GB en `fp4`/`fp8`, Q2_0 de 6,4 GB en `cb3`).

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) con torre de visión nativa (`visual.safetensors`, 893 MB, cargada bajo demanda y omisible con `--no-vision`).
- Generación de código y matemáticas (el autor reporta 57/59 en un conjunto de pruebas de programación en la versión actualizada).
- Soporte de tool calling y function calling, con etiquetas de compatibilidad OpenAI y Anthropic.
- Integración con MCP (`/mcp`) y endpoints compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`, `/v1/models`) y Anthropic (`/v1/messages`).
- Decodificación especulativa sin pérdida mediante DFlash-2 o MTP nativo, con opción de desactivarla (`--drafts 0`).
- Capacidades multilingües: inglés, chino, coreano y japonés.
- Modo conversacional multi-turno con caché de prompt y múltiples slots de concurrencia (`--slots`).

## Casos de uso

- Atención al cliente automatizada: el servicio `vok serve` expone `/v1/chat/completions` con múltiples slots (hasta 64 en RTX 5090), lo que permite gestionar conversaciones multi-turno concurrentes con caché de prompt y API compatible con OpenAI para integrarse sin cambios en backends existentes.
- Generación de código en producción: la tasa reportada de 57/59 en pruebas de programación y el soporte de tool calling lo hacen adecuado para asistentes de código; se puede conectar a Claude Code mediante `vok connect claude --url ... --write --verify`.
- Agentes con herramientas: la compatibilidad con MCP y function calling permite construir agentes multi-paso que invocan herramientas externas a través del endpoint `/mcp`.
- Análisis de documentos e imágenes: la torre de visión nativa y la pipeline image-text-to-text permiten describir imágenes, extraer texto o responder preguntas sobre capturas y diagramas en el mismo flujo que el texto.
- Despliegue en estaciones de trabajo de gama media: con los presets de 16 GB (tiering automático VRAM/RAM) o 8 GB (19-23 tok/s en un portátil RTX 4060M con DFlash-2 y 28 GB de RAM libre) se puede ofrecer un asistente local a equipos sin GPUs de datacenter.
- Investigación sobre cuantización y decodificación especulativa: las ramas `fp4`, `cb3` y `fp8` junto con los dos borradores permiten comparar calidad, tamaño y latencia de forma reproducible con las mismas pruebas (el autor documenta la diferencia entre el paquete FP4 antiguo y el actual).
- Servicio multiusuario en servidor: la rama `fp8` (49,79 GB) con presets para PRO 6000, H100/H200, L40S o multi-GPU soporta mayor concurrencia cuando la precisión es prioritaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento del autor es una prueba de programación interna: la versión actualizada pasa 57 de 59 pruebas (292 de 295 en cinco ejecuciones), frente a 31-35 de 59 en el paquete FP4 anterior.

| Medición | Valor |
|---|---|
| Pruebas de programación (59 tests, versión actualizada) | 57/59 (5 ejecuciones: 292/295) |
| Pruebas de programación (paquete FP4 anterior) | 31-35/59 |
| Velocidad de generación en RTX 4060M 8 GB | 19-23 tok/s (chat individual, DFlash-2, 28 GB RAM libre) |

## Requisitos de hardware

- VRAM mínima: 8-32 GB+ con 32 GB+ de RAM para la rama `fp4` (35,28 GB de descarga); la rama `cb3` (20,3 GB) requiere 12-16 GB de VRAM y 16-24 GB de RAM; la rama `fp8` (49,79 GB) requiere 48-96 GB de VRAM.
- Presets documentados: RTX 5090 de 32 GB con 64 slots y KV de 8 bits; RTX 4090 de 24 GB totalmente en VRAM con 4 slots; RTX 4070 Ti SUPER o 5080 de 16 GB con tiering VRAM/RAM; RTX 4060M de 8 GB con contexto de 8192 y 2 slots.
- Otras plataformas verificadas: AMD Strix Halo (Radeon 8060S, `gfx1151`, ROCm UMA), Apple Silicon M4 Pro de 48 GB vía Metal y multi-GPU con pipeline sharding (`--device gpu:0,1`) o réplicas (`--gpus`).
- Nota del autor: los presets de 24, 16 y 8 GB, AMD, Apple y multi-GPU se midieron con el paquete `fp4` anterior; la versión actual necesita unos 0,7 GB más de pesos, por lo que habrá que reducir KV o dejar más expertos en RAM en esas tarjetas.
- Despliegue: únicamente con el runtime `vok >= 0.4.16` (`vok serve`, `vok chat`, `vok connect`); no es cargable directamente con vLLM, SGLang, llama.cpp ni `transformers`. Existe un endpoint `/monitor` en localhost para supervisión.
- Con hosts de menos de 32 GB de RAM el autor recomienda la rama `:cb3` o el modelo `vok-sh/Qwen3.5-9B-Vok-Q4` (7,43 GB).
- Latencia y throughput: solo se documenta la cifra de 19-23 tok/s en RTX 4060M; no hay datos para el resto de configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 (`fp4`) | 35B (3B activos) | No disponible | Apache-2.0 | HF (1.409 descargas) | Formato Vok, 35,28 GB, multimodal, drafter integrado |
| Qwen4-35B-A3B-Gizlang-NV4 (`cb3`) | 35B (3B activos) | No disponible | Apache-2.0 | HF, rama `cb3` | 20,3 GB, expertos en codebook 3 bits, menor calidad |
| Qwen4-35B-A3B-Gizlang-NV4 (`fp8`) | 35B (3B activos) | No disponible | Apache-2.0 | HF, rama `fp8` | 49,79 GB, precisión FP8 en todos los lineares |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | No disponible | No disponible | HF (modelo base) | Pedido de base en formato estándar |
| Vok-Qwen3.5-9B-Vok-Q4 | 9B (no disponible si MoE) | No disponible | No disponible | HF, 7,43 GB | Alternativa recomendada por el autor para hosts con poca RAM |

No se dispone de datos de benchmarks comparativos ni de contexto máximo para realizar una comparativa más exhaustiva.

## Limitaciones y advertencias

- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; el modelo es generativo y la cuantización de expertos a FP4 o 3 bits puede degradar la calidad, como admite el autor al comparar versiones en pruebas de código.
- La rama `cb3` presenta explícitamente menor calidad de respuesta que `fp4` (expertos en 3 bits y backbone en FP4).
- Fuga de caracteres entre sistemas de escritura: el autor activa por defecto `--script-guard` para evitarlo, lo que indica que es un problema conocido del modelo base.
- Caché de prompt defectuosa en versiones antiguas del runtime: requiere `vok >= 0.4.16`, que corrige respuestas erróneas derivadas de la caché de prompt. Paquetes descargados antes del 23 de diciembre de 2026 deben volver a descargarse.
- Compatibilidad restringida: los pesos no se pueden cargar con `transformers`, vLLM, SGLang ni llama.cpp; dependen exclusivamente del runtime `vok`.
- Idiomas: la etiqueta de la model card omite el español y el resto de idiomas europeos salvo el inglés (en, zh, ko, ja); el campo "Idiomas" de la ficha de Hugging Face figura como "no disponibles". La petición de usuario del ejemplo está en inglés, por lo que no hay evidencia de rendimiento en castellano.
- Contexto máximo no documentado; los presets de ejemplo limitan a 8192 tokens en configuraciones de poca VRAM.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base se describe como "base_model_relation: quantized" y la licencia del modelo base no figura en la información disponible; conviene verificarla antes de uso comercial.
- Los presets de hardware para 8-24 GB, AMD, Apple y multi-GPU se midieron con el paquete `fp4` anterior y no están revalidados con la versión actual.
- No hay información sobre sesgos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/twenim/Qwen4-35B-A3B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base cuantizado NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Rama `fp4`: https://huggingface.co/vok-sh/Qwen4-35B-A3B-Vok-NV4/tree/fp4 (enlace citado en la model card)
- Rama `cb3`: https://huggingface.co/vok-sh/Qwen4-35B-A3B-Vok-NV4/tree/cb3 (enlace citado en la model card)
- Rama `fp8`: https://huggingface.co/vok-sh/Qwen4-35B-A3B-Vok-NV4/tree/fp8 (enlace citado en la model card)
- Documentación del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalación de Vok: https://vok.sh/install
- Paquetes Vok: https://vok.sh/packages
- Repositorio Vok: https://github.com/vok-sh/vok/releases/latest
- Demo en vídeo (1.0x en tiempo real): https://youtu.be/SxB13uQ-HUg
- Alternativa para poca RAM: https://huggingface.co/vok-sh/Qwen3.5-9B-Vok-Q4
