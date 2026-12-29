# Torero96Dev/Ixion-Dory1.0-4B-GGUF

## Resumen
Ixion-Dory1.0-4B-GGUF es el conjunto de cuantizaciones GGUF del modelo Ixion-Dory1.0-4B, un ajuste fino literario y de roleplay sin censura sobre la arquitectura híbrida recurrente nGPT de NVIDIA (familia Dory), desarrollado por Torero96Dev. El modelo base cuenta con unos 3.975 millones de parámetros y utiliza 36 capas físicas que se despliegan en 72 capas lógicas con `n_recurrent_loops = 2`, una innovación que incrementa la profundidad efectiva sin aumentar el número de parámetros.

El repositorio ofrece cuantizaciones de precisión variable calibradas con una importance matrix específica para 2 bucles (`imatrix`), junto con tablas detalladas de perplejidad y divergencia KL frente al modelo F16 de referencia. Está orientado a generación de texto conversacional y roleplay en inglés, y resulta relevante porque el soporte de la arquitectura Dory en las herramientas de inferencia todavía es incipiente: requiere compilar una bifurcación de `llama.cpp` o utilizar `ik_llama.cpp`.

Según los metadatos públicos del Hub, el repositorio acumula unas 1.789 descargas y la cuantización recomendada por equilibrio entre tamaño y calidad es Q5_K_M (2,835 GiB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida recurrente nGPT (Dory) con 36 capas físicas desplegadas en 72 capas lógicas (`n_recurrent_loops = 2`) |
| Parámetros totales | 3.975.229.440 (aprox. 3,98 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens configurados en los ejemplos de ejecución del README (no se indica el máximo de entrenamiento) |
| Tipos de cuantización | Q8_0, Q6_K_L, Q5_K_M, Q4_K_M, IQ4_NL e IQ4_XS (embeddings de tokens y cabeza de salida en q8_0) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (llama.cpp / ik_llama.cpp), con `SHA256SUMS.txt` para verificación de integridad |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Dory de NVIDIA, un transformer híbrido recurrente denominado nGPT (normalized GPT). La clave técnica es que sus 36 capas físicas se ejecutan dos veces en bucle, produciendo una profundidad lógica de 72 capas sin duplicar el peso de los parámetros. Esta aproximación de peso compartido y recurrencia reduce huella de memoria a la vez que busca un comportamiento más cercano a modelos más profundos. Las cuantizaciones se han generado con una importance matrix `ixion-dory1.0-4b-k2.imatrix.gguf` calibrada para 2 bucles (128 chunks), manteniendo la precisión `q8_0` en los embeddings de tokens y en la cabeza de salida para limitar la degradación.

En cuanto a los datos de entrenamiento del modelo base, la información disponible no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO: la model card describe el ajuste como un fine-tune literario de roleplay "de-censored", trabajado con la herramienta Heretic de p-e-w para eliminar la censura (abliteration/decensored). Tampoco se documentan innovaciones adicionales de decodificación especulativa ni técnicas de atención lineal en la información proporcionada.

## Capacidades
- Generación de texto en inglés con estilo literario y narrativo, orientada a roleplay y escritura creativa.
- Modelo "abliterated" o decensored: sin filtros de contenido orientados a rechazo (sin curación, según el autor).
- Modo de razonamiento opcional mediante etiquetas think, desactivable y reactivable con variables (`/setvar key=no_think 1` y `/flushvar`).
- Formato de conversación tipo ChatML con preset específico para SillyTavern.
- Inferencia compatible con servidor OpenAI-compatible (`llama-server`), lo que facilita integraciones con clientes tipo OpenAI.
- No se documenta capacitación explícita para tool calling, función calling ni agentes multi-paso.
- No se documenta capacitación multilingüe: solo inglés.
- No hay soporte de visión, audio ni modalidades adicionales.

## Casos de uso
- Roleplay interactivo en SillyTavern: el modelo incluye un preset maestro ChatML listo para importar, y el ajuste "decensored" y los samplers recomendados (temp 0,7, min-p 0,05, repeat-penalty 1,05) están pensados para sesiones de personajes sin cortes por filtros.
- Escritura creativa y narrativa en inglés: la recurrencia y el modo thinking permiten generar tramas y diálogos largos, aprovechando la ventana de 32.768 tokens para mantener contexto de una novela o campaña.
- Generación de fan fiction y guiones conversacionales: el formato ChatML y el fine-tune literario facilitan la producción de diálogos consistentes por capítulos, siempre que el usuario acepte la ausencia de filtros.
- Prototipado de chatbots dentro de un servidor local: `llama-server` expone una API compatible con OpenAI; con la cuantización Q5_K_M (2,835 GiB) puede desplegarse en un PC doméstico para pruebas de integración.
- Inferencia en ARM o CPU sin GPU: la versión IQ4_XS (2,302 GiB) con repacking `-rtr` en `ik_llama.cpp` alcanza 11,00 t/s de decodificación y 31,26 t/s de prefill en 4 núcleos ARM Neoverse-N1, útil para entornos embebidos o servidores sin acelerador.
- Evaluación de arquitecturas recurrentes: para investigadores que quieran estudiar el trade-off de bucles recurrentes (`n_recurrent_loops=2`) y el efecto de la cuantización con las tablas KLD/PPL que publica el autor frente al F16.

## Benchmarks y rendimiento
Los únicos resultados publicados son las métricas de cuantización frente al F16 de referencia (PPL 8,4763, 40 chunks, `n_ctx = 512`, `n_recurrent_loops = 2`, `--flash-attn off`). No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantización | Tamaño | PPL | KLD medio | KLD 99% | Coincidencia top token |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 3,942 GiB | 8,4884 | 0,002230 | 0,008570 | 97,784 % |
| Q6_K_L | 3,197 GiB | 8,5272 | 0,009686 | 0,054244 | 94,892 % |
| Q5_K_M | 2,835 GiB | 8,5702 | 0,011559 | 0,063065 | 94,324 % |
| Q4_K_M | 2,495 GiB | 8,6535 | 0,026603 | 0,151766 | 91,020 % |
| IQ4_NL | 2,415 GiB | 8,6510 | 0,027630 | 0,175020 | 91,225 % |
| IQ4_XS | 2,302 GiB | No disponible | No disponible | No disponible | No disponible |

Otros datos de rendimiento declarados: IQ4_XS_R8 en `ik_llama.cpp` sobre 4x ARM Neoverse-N1 rinde 11,00 t/s en decodificación y 31,26 t/s en prefill.

## Requisitos de hardware
- VRAM estimada: los pesos de Q5_K_M ocupan 2,835 GiB; Q8_0 alcanza 3,942 GiB. Hay que sumar la caché KV del contexto: con `dory.recurrent_kv_cache_mode=str:last_loop` se halva el uso de la caché recurrente (paridad KL 0,0 frente a `per_loop`).
- GPU recomendadas: cualquier GPU con al menos ~4-6 GB de VRAM libre para cuantizaciones Q4/IQ4. En Turing y anteriores es obligatorio `--flash-attn off`. En el README no hay pruebas explícitas con A100, H100 ni RTX 4090, así que no se puede garantizar el rendimiento exacto en cada una.
- Consumer GPU: sí cabe en GPUs de 6-8 GB (por ejemplo RTX 3060 6/12 GB, RTX 4060) con cuantizaciones Q4_K_M o IQ4_NL; para Q8_0 harían falta unos 8 GB.
- Despliegue: `llama-server` y `llama-cli` compilados desde la bifurcación `brianchmielNV/llama.cpp@98a74c97e` (o el commit indicado) para GPU CUDA o Apple Metal, o bien `ik_llama.cpp` para CPU/ARM. El soporte de la arquitectura Dory en `llama.cpp` upstream está todavía pendiente (PR #30306), de modo que vLLM u Ollama no están confirmados como opciones viables en la información disponible.
- Latencia/throughput: solo datos CPU/ARM (11 t/s decode, 31,26 t/s prefill en ARM Neoverse-N1); no se han publicado cifras para GPU.

## Comparativa con modelos similares
No hay en la información disponible una comparativa publicada con modelos de arquitectura o tamaño equiparable. Como referencias cualitativas, se puede contrastar con otros modelos de ~4B en GGUF (por ejemplo, familias Llama 3.2 3B o Qwen2.5 3B), pero no se dispone de datos de rendimiento comparativo para enumerar con rigor en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ixion-Dory1.0-4B-GGUF | 3,98 B (36→72 capas lógicas) | 32.768 tokens configurados | OpenMDW 1.1 | GGUF en Hugging Face, requiere bifurcación de llama.cpp |
| Alternativas 3B-4B GGUF (referencial) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos: no hay evaluación de sesgos publicada; el modelo es monolingüe English-only y procede de un fine-tune literario sin validación exhaustiva.
- Alucinación: no hay benchmarks de fidelidad; en tareas factuales hay riesgo de respuestas inventadas. El modo thinking puede ayudar, pero no está evaluado.
- Idiomas: no se declara capacitación multilingüe; su uso en castellano u otros idiomas no está respaldado.
- Licencia: OpenMDW 1.1 (etiquetada como "other" en Hub). Hay que revisar sus términos exactos antes de uso comercial o de redistribución, dado que no se documentan restricciones explícitas en la información disponible.
- Descubiertos/decensored: el ajuste elimina filtros de contenido, con los riesgos legales y reputacionales asociados a contenido sin moderación. No es apto para uso abierto a usuarios finales sin moderación adicional.
- Compatibilidad: la arquitectura `dory` no está aún en `llama.cpp` upstream (PR abierto), lo que dificulta el despliegue en pipelines estándar (Ollama, vLLM, TGI); se deben usar ramas concretas.
- Configuración: requiere `--flash-attn off` (obligatorio en Turing) y `--override-kv dory.recurrent_kv_cache_mode=str:last_loop`; el preset de SillyTavern exige v1.19.1+ con Auto-Parse y ajuste de Example Messages Behavior.
- IQ4_XS no incluye métricas PPL/KLD y su rendimiento de calidad no está verificado más allá del repacking experimental.
- Las métricas de cuantización se midieron sobre 40 chunks con `n_ctx = 512`, no sobre contextos largos, por lo que la calidad en ventanas de 32k no está garantizada por el autor.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/Torero96Dev/Ixion-Dory1.0-4B-GGUF
- Modelo base: https://huggingface.co/Torero96Dev/Ixion-Dory1.0-4B
- Preset SillyTavern (archivado): https://web.archive.org/web/20250820002152/https://huggingface.co/Virt-io/SillyTavern-Presets
- Bifurcación GPU de llama.cpp: https://github.com/brianchmielNV/llama.cpp/commit/98a74c97ea09ac72f6ceda1559808fc0a2f447ce
- PR de soporte Dory en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30306
- ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- Heretic (decensoring): https://github.com/p-e-w/heretic
