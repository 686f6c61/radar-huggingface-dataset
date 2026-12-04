# paragonX/Inkling-2-Mini-HRNAX-S1

## Resumen
Inkling-2-Mini-HRNAX-S1 es una cuantización optimizada del modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollada por el usuario paragonX. El modelo base es un transformer MoE multimodal con bucle (looped transformer) de 26.389B parámetros lógicos, 24 capas físicas, 48 visitas con un núcleo bucleado de 3x (L6-L17), 128 expertos enrutados con top-k=8 y una torre de visión. Esta versión cuantizada reduce el peso total a 13.787 GiB (4.49 bpw efectivos), un 22.3% menos que la variante HRNAX-N1, con el objetivo de que dos ranuras de contexto completo de 262.144 tokens quepan bajo un límite de 48 GiB de memoria residente en Apple Silicon.

El formato propietario hrnax-v4 combina expertos enrutados T4 con rotación Hadamard por fila, atención T8 en las 24 capas y un cabezal de desembebido con partición Zipf (16.384 tokens calientes en T8 y 184.640 tokens fríos en T4). Está diseñado específicamente para inferencia en Metal 4 mediante el runtime Ferro (ferro 0.5.0+). La licencia es Apache-2.0, heredada del modelo base.

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un MoE multimodal de casi 26B parámetros lógicos con contexto de 262.144 tokens en hardware Apple Silicon de gama alta, manteniendo una precisión cercana a la referencia FP64 (KL medio de 0.050193 nats, top-1 del 93,03% en la suite sealed_256) y un rendimiento downstream notable (75,76% en GPQA Diamond, 87,50% en MMMU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con bucle (looped transformer), 24 capas físicas, 48 visitas, núcleo bucleado 3x (L6-L17), 128 expertos enrutados, top-k=8, torre de visión |
| Parametros totales | 26.389B lógicos (13.963.908.480 parámetros reales en safetensors según el repo) |
| Parametros activos | no disponible (top-k=8 sobre 128 expertos, sin cifra exacta publicada) |
| Longitud de contexto | 262.144 tokens (ranuras de contexto completo) |
| Tipos de cuantizacion | hrnax-v4: expertos T4 (int4b + escala F16 por fila + pre-rotación F16), atención T8, cabezal Zipf T8/T4, embeddings y torre de visión en BF16 nativo; 4.49 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards, 1.417 tensores), formato hrnax-v4 propietario; requiere Ferro 0.5.0+ |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE multimodal con bucle: 24 capas físicas que se visitan 48 veces, con un núcleo de 3 capas (L6-L17) que se recorre repetidamente. Dispone de 128 expertos enrutados con top-k=8 e incorpora una torre de visión para entrada image-text-to-text. La cuantización hrnax-v4 aplica rotación Hadamard por fila a los expertos enrutados (T4) en las 24 capas, mantiene la atención en T8 (144 proyecciones) y usa un cabezal de desembebido con partición Zipf: 16.384 tokens calientes, especiales y de herramientas en T8, y 184.640 tokens fríos en T4, con una biyección U32 (hrq_vocab_perm) que reduce un 45,7% el ancho de banda del cabezal por paso de token.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La innovación técnica destacable es el propio formato de cuantización hrnax-v4, con puertas de ablación documentadas (P0, P1, P2) y verificación de invariancia por chunks y filas. El modelo incluye un drafter especulativo opcional (incoai/Inkling-2-Mini-DFlash2, 0,923 GiB en BF16 o 0,560 GiB con --drafter-dtype i8) que no viene incluido y debe descargarse por separado.

## Capacidades
- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento de nivel graduate (GPQA Diamond 75,76%) y resolución de preguntas de opción múltiple con cadena de pensamiento (0-shot CoT).
- Comprensión multimodal image-text-to-text: la torre de visión se mantiene en BF16 nativo y procesa imágenes con una precisión top-1 del 96,94% frente a mlx-lm BF16.
- Razonamiento matemático y de ciencias (MMMU en subconjuntos Computer_Science y Math).
- Soporte de tool calling y function calling (el cabezal reserva tokens especiales y de herramientas en T8).
- Modo de razonamiento configurable mediante --reasoning-effort (por ejemplo, medium).
- Decodificación especulativa opcional con drafter DFlash2 para acelerar la generación.
- Capacidades multilingües: no disponible.

## Casos de uso
- Asistente conversacional de contexto largo en local: con 262.144 tokens de ventana y dos ranuras completas bajo 48 GiB, permite mantener conversaciones o documentos extensos en memoria sin truncar, ideal para análisis de contratos o expedientes completos.
- Análisis de documentos técnicos con imágenes: la torre de visión en BF16 permite procesar diagramas, capturas y figuras junto con texto, adecuado para revisión de papers o manuales.
- Razonamiento científico asistido: con 75,76% en GPQA Diamond, sirve para responder preguntas de nivel posgrado en física, química y biología con cadena de pensamiento.
- Evaluación de modelos y control de calidad: su verificación de invariancia por chunks y filas (0/288 diferencias, 41/41 byte-equal) lo hace apto para pipelines de regresión donde se exige reproducibilidad.
- Agentes multi-paso con tool calling: los tokens de herramientas en T8 y el soporte de razonamiento multi-paso permiten construir agentes que invocan APIs y encadenan llamadas en local.
- Prototipado en Apple Silicon: con 179 tok/s en decodificación especulativa en M5 Max y 254,2 tok/s agregados a 8 streams concurrentes, es viable para demos interactivas y desarrollo sin GPU dedicada.
- Procesamiento por lotes de imágenes y texto: el pipeline image-text-to-text y la cuantización q8 de KV (29,06 GiB) permiten servir varios flujos concurrentes en un solo equipo.

## Benchmarks y rendimiento

Precisión frente a referencia FP64 (suite sealed_256, 101.452 tokens):

| Variante | Peso GiB | KL medio (nats) | p95 KL | Top-1 | Decisión |
|---|---:|---:|---:|---:|---|
| P0 (referencia sin comprimir cabezal) | 13.984 | 0.049727 | 0.131387 | 93,10% | Referencia |
| HRNAX-S1 (P1, seleccionada) | 13.787 | 0.050193 | 0.134126 | 93,03% | PASS |
| P2 (tail attention T4 en L18-L23) | 13.712 | 0.052107 | 0.140199 | 92,95% | RECHAZADA |

Acuerdo end-to-end en Metal (Apple M5 Max, ferro):

| KV / activación | Suite | Posiciones | Top-1 | Top-5 | KLD medio |
|---|---|---:|---:|---:|---:|
| f16 / f16 (defecto) | Texto vs PyTorch FP32 | 868 | 97,47% | 99,88% | 0.0108 |
| f16 / f16 (defecto) | Visión vs mlx-lm BF16 | 360 | 96,94% | 100,00% | 0.0107 |
| q8 / f16 | Texto vs PyTorch FP32 | 868 | 97,24% | — | 0.0106 |
| q8 / f16 | Visión vs mlx-lm BF16 | 360 | 96,94% | — | 0.0112 |

Benchmarks downstream (Inspect AI, reasoning-effort medium, temperatura 0):

| Benchmark | Subconjunto | HRNAX-S1 (kv=q8, act=f16) | HRNAX-N1 (kv=f16, act=f32) |
|---|---|---:|---:|
| GPQA Diamond | Completo (n=198) | 75,76% (±3,05%) | 70,71% (±3,24%) |
| MMMU Multiple Choice | Computer_Science, Math (limit=60) | 87,50% | no disponible |

Rendimiento en M5 Max: hasta 179 tok/s en decodificación especulativa y 254,2 tok/s agregados con 8 streams concurrentes.

## Requisitos de hardware
- VRAM/peso: 13.787 GiB de pesos (14,8 GB de repo); 37,56 GiB residentes con --kv-dtype f16 o 29,06 GiB con --kv-dtype q8 tras el benchmark.
- Memoria objetivo: dos ranuras de contexto completo de 262.144 tokens caben bajo un límite de 48 GiB residentes.
- GPU recomendadas: Apple Silicon de gama alta (verificado en M5 Max); no se documenta soporte para A100, H100 ni RTX 4090 en la información disponible.
- GPU de consumo: diseñado para Apple Silicon con Metal 4; no se indica compatibilidad con GPUs consumer NVIDIA.
- Despliegue: runtime Ferro 0.5.0+ (kernels Metal 4); drafter especulativo opcional incoai/Inkling-2-Mini-DFlash2 descargado por separado.
- Latencia y throughput: 179 tok/s en decodificación especulativa y 254,2 tok/s agregados a 8 streams en M5 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-HRNAX-S1 | 26.389B lógicos (13.787 GiB cuantizados) | 262.144 | GPQA 75,76%, MMMU 87,50% | Apache-2.0 | Hugging Face, requiere Ferro |
| Inkling-2-Mini-HRNAX-N1 | 26.389B lógicos (17.757 GiB aprox.) | 262.144 | GPQA 70,71% | Apache-2.0 | Hugging Face, requiere Ferro |
| thinkingmachines/Inkling-2-Mini (base) | 26.389B | no disponible | referencia FP64 | Apache-2.0 | Hugging Face |

La comparativa con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Formato propietario hrnax-v4: no es un GGUF estándar y requiere el runtime Ferro 0.5.0+; no funciona con llama.cpp, vLLM, Ollama ni TGI según la información disponible.
- Dependencia de hardware: verificado únicamente en Apple Silicon con Metal 4; el rendimiento en otras plataformas no está documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el formato y el runtime Ferro pueden tener sus propias condiciones.
- Precisión: la cuantización introduce un KL medio de 0.050193 nats y un top-1 del 93,03% frente a la referencia, por lo que no es idéntica al modelo base.
- El drafter especulativo no está incluido y debe descargarse por separado; sin él, el throughput será menor.
- El modelo tiene solo 25 descargas y 0 likes, lo que indica poca validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/paragonX/Inkling-2-Mini-HRNAX-S1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante previa: https://huggingface.co/paragonX/Inkling-2-Mini-HRNAX-N1
- Drafter especulativo: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime Ferro: https://github.com/paragontasx/ferro
- Inspect AI: https://inspect.ai-safety-institute.org.uk/
- Metodología de cuantización: METHODOLOGY.md en el repositorio del modelo
