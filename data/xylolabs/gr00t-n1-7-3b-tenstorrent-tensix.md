# Xylolabs/GR00T-N1.7-3B-Tenstorrent-Tensix

## Resumen

GR00T-N1.7-3B-Tenstorrent-Tensix es una cuantización comunitaria del modelo de visión-lenguaje-acción (VLA) nvidia/GR00T-N1.7-3B, publicada por Xylolabs. El modelo base combina un VLM con una cabeza de acción DiT de 32 capas, y esta variante reempaqueta los pesos en las rejillas numéricas nativas de Tenstorrent (Tensix BFP8 y BFP4) en formato safetensors con precisión BF16, de modo que puedan cargarse directamente en hardware TT-NN con layout `[in, out]`.

La relevancia de esta ficha radica en que demuestra que un modelo robótico de 3B parámetros puede cuantizarse a 4 bits con una pérdida mínima de precisión: en la evaluación cerrada sobre LIBERO, la variante `bfp4/` con GPTQ/OBS alcanza 146/150 episodios resueltos frente a 143/150 de la referencia BF16, es decir, mejora ligeramente la tasa de éxito mientras reduce el tamaño de los pesos a 6,91 GB por variante. Es un caso práctico de despliegue de VLA en aceleradores de inferencia no-GPU.

El repositorio ocupa 13,8 GB e incluye dos carpetas de pesos (`bfp8/` y `bfp4/`), además de informes de cuantización y benchmarks. El modelo está pensado para robótica de manipulación y no para generación de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM + cabeza de acción DiT de 32 capas (VLA) |
| Parametros totales | 3B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 y BFP4 (rejillas Tensix TT-NN); pesos almacenados en BF16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (Other) |
| Formato de pesos | safetensors (empaquetado TT-NN, layout `[in, out]`) |

## Arquitectura y entrenamiento

El modelo base nvidia/GR00T-N1.7-3B es un VLA compuesto por un VLM y una cabeza de acción DiT de 32 capas. La revisión upstream utilizada es `373d34e2723d`. Xylolabs no ha reentrenado el modelo: ha realizado una cuantización post-entrenamiento precalibrada sobre las rejillas BFP8 y BFP4 de Tenstorrent, con empaquetado TT-NN en layout `[in, out]`.

La variante `bfp8/` usa empaquetado TT-NN y se empaqueta en carga. La variante `bfp4/` emplea cuantización OBS/GPTQ (no simple RTN), lo que explica su superioridad frente a la cuantización nativa `bfloat4_b` RTN incluida como comparador. Los pesos resultantes se guardan en safetensors BF16 para preservar la rejilla numérica precalibrada. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Percepción visual y comprensión de escenas mediante el componente VLM.
- Generación de acciones robóticas de manipulación mediante la cabeza DiT.
- Ejecución en bucle cerrado sobre entornos de simulación tipo LIBERO (Spatial y LIBERO-10).
- Inferencia cuantizada en rejillas Tensix BFP8/BFP4 orientada a hardware Tenstorrent.
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no disponible como capacidad declarada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Manipulación robótica en simulación: el modelo se evalúa en LIBERO Spatial y LIBERO-10 con 150 episodios emparejados en MuJoCo, alcanzando 146/150 con la variante `bfp4/`. Es adecuado porque la cabeza DiT produce acciones directamente desde observaciones visuales.
- Despliegue en aceleradores Tenstorrent: los pesos ya están precalibrados y empaquetados en rejillas BFP8/BFP4, lo que evita recalibrar en el dispositivo y permite cargar directamente en TT-NN.
- Investigación en cuantización de VLA: el repositorio incluye `quant_report.json`, `BENCHMARKS.md` y `MANIFEST`, útiles para reproducir la comparación entre RTN y OBS/GPTQ.
- Evaluación de deriva de efector final (EEF drift): los benchmarks reportan deriva en centímetros (1,20 cm en Spatial y 5,24 cm en L10 para `bfp4/`), lo que sirve para decidir si la precisión es aceptable en tareas de precisión.
- Prototipado de políticas robóticas con presupuesto de memoria reducido: cada variante ocupa 6,91 GB, frente a los pesos BF16 completos del modelo base.
- Benchmarking de hardware de inferencia: la métrica TT-NN Exact (`432/432` en `bfp4/`) permite verificar que la carga empaquetada coincide con la rejilla esperada.

## Benchmarks y rendimiento

Precisión de pesos frente a BF16 en 40 fotogramas de manipulación LIBERO retenidos (medido en NVIDIA H200, PyTorch 2.9.0+cu128, transformers 4.57.3):

| Variante | Carpeta / Bytes | Action PCC | Cos | nRMSE | MSE | VLM Cos | VLM Rel-L2 | TT-NN Exact |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | - | 1.000000 | 1.000000 | 0.00000 | 0.000000 | 1.000000 | 0.00000 | - |
| Xylolabs `bfp8/` | 6,91 GB | 0.999986 | 0.999986 | 0.00527 | 0.000030 | 0.999895 | 0.01832 | empaquetado en carga |
| `bfloat4_b` RTN nativo | comparador | 0.999727 | 0.999727 | 0.02356 | 0.000596 | 0.998507 | 0.09031 | 432/432 |
| Xylolabs `bfp4/` (OBS/GPTQ) | 6,91 GB | 0.999938 | 0.999938 | 0.01113 | 0.000133 | 0.999440 | 0.05566 | 432/432 |

Evaluación cerrada en LIBERO (100 episodios Spatial + 50 LIBERO-10):

| Brazo | Spatial (100) | L10 (50) | Combinado (150) | nRMSE (S / L10) | EEF drift (S / L10) |
|---|---:|---:|---:|---:|---:|
| BF16 referencia | 96/100 (96,0 %) | 47/50 (94,0 %) | 143/150 (95,3 %) | 0.000 / 0.000 | 0,00 / 0,00 cm |
| Uniform bfloat8_b (RTN) | 96/100 (96,0 %) | 47/50 (94,0 %) | 143/150 (95,3 %) | 0.022 / 0.023 | 0,92 / 3,73 cm |
| Uniform bfloat4_b (RTN nativo) | 95/100 (95,0 %) | 46/50 (92,0 %) | 141/150 (94,0 %) | 0.219 / 0.138 | 2,15 / 6,45 cm |
| `bfp4/` (OBS/GPTQ) | 98/100 (98,0 %) | 48/50 (96,0 %) | 146/150 (97,3 %) | 0.096 / 0.088 | 1,20 / 5,24 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada variante de pesos ocupa 6,91 GB, por lo que la huella de memoria depende del runtime y de las activaciones.
- GPU recomendadas: los benchmarks de precisión se midieron en NVIDIA H200; no se especifican GPU mínimas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: TT-NN con layout `[in, out]` para hardware Tensix; `tensix-runner` no ejecuta GR00T en silicio Blackhole según la model card.
- Latencia y throughput: no disponibles.
- Nota importante: los pesos están empaquetados para rejillas Tensix y no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-3B-Tenstorrent-Tensix (`bfp4/`) | 3B | no disponible | 146/150 (97,3 %) | nvidia-open-model-license | Hugging Face (Xylolabs) |
| nvidia/GR00T-N1.7-3B (BF16) | 3B | no disponible | 143/150 (95,3 %) | nvidia-open-model-license | Hugging Face (NVIDIA) |
| nvidia/GR00T-N1.7-LIBERO | no disponible | no disponible | usado como entorno de evaluación | no disponible | Hugging Face (NVIDIA) |

No se dispone de comparativas con otros VLA de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- `tensix-runner` no ejecuta GR00T en silicio Blackhole todavía, por lo que el despliegue real en hardware Tensix está limitado.
- Los pesos están empaquetados en layout `[in, out]` y rejillas BFP8/BFP4; no son un checkpoint genérico utilizable en cualquier runtime.
- La evaluación se limita a 40 fotogramas retenidos y 150 episodios LIBERO; no hay datos de generalización fuera de esos entornos.
- La variante `bfp4/` presenta deriva de efector final de hasta 5,24 cm en LIBERO-10, relevante en tareas de precisión.
- Licencia NVIDIA Open Model License: es necesario revisar sus términos antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No hay información sobre sesgos, idiomas ni riesgo de alucinación del componente VLM.
- No se declaran capacidades de tool calling, agentes ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1.7-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Revisión upstream: https://huggingface.co/nvidia/GR00T-N1.7-3B/tree/373d34e2723d
- Entorno LIBERO: https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Archivos de referencia en el repo: `BENCHMARKS.md`, `quant_report.json`, `MANIFEST`, `LICENSE`, `NOTICE`
