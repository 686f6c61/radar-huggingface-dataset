# Xylolabs/phi-4-Tenstorrent-Tensix-BFP8

## Resumen

phi-4-Tenstorrent-Tensix-BFP8 es una cuantización del modelo microsoft/phi-4 (14.659.507.200 parámetros) realizada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent. El modelo base phi-4 es un transformer decoder-only de 14.700 millones de parámetros desarrollado por Microsoft, orientado a razonamiento, matemáticas y generación de código. Esta versión concreta no modifica la arquitectura, sino que reempaqueta los pesos en formatos de coma flotante por bloques (block floating point) bfloat8_b y bfloat4_b, nativos del hardware Tensix.

La motivación es permitir que phi-4 se ejecute de forma eficiente en aceleradores Tenstorrent mediante la pila de software tt-metal, ttnn y tt-forge, en lugar de GPUs convencionales. El repositorio contiene dos variantes: BFP8, que cuantiza atención y MLP a bfloat8_b manteniendo el resto en bf16 (16,539 GB empaquetados, KL media de 0,00071 frente a BF16), y BFP4, más agresiva (11,559 GB, KL media de 0,02224).

Es relevante porque demuestra una ruta práctica de despliegue de un modelo de razonamiento de 14B en hardware alternativo a NVIDIA, con métricas de degradación medidas sobre 16.280 posiciones de texto en inglés y coreano. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (phi-4 de Microsoft), pesos reempaquetados en block floating point para Tensix |
| Parametros totales | 14.659.507.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base phi-4) |
| Tipos de cuantizacion | bfloat8_b (BFP8) y bfloat4_b (BFP4), con capas residuales en bf16 |
| Idiomas soportados | en (segun metadatos); las metricas KL cubren ingles y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetados por carpetas bfp8/ y bfp4/), con ficheros auxiliares quant4.json, model.safetensors.index.json, pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base phi-4 es un transformer decoder-only denso de 14.700 millones de parámetros entrenado por Microsoft con un pipeline que combina datos web y sintéticos de alta calidad, seguido de ajuste supervisado y optimización de preferencias. Esta ficha no ha recibido información detallada sobre el número exacto de tokens, la composición del dataset ni las etapas de RLHF/DPO del modelo original, por lo que esos datos se consideran no disponibles en la información proporcionada.

La innovación de esta versión es la cuantización en coma flotante por bloques orientada al hardware Tensix. En BFP8 se cuantizan a bfloat8_b las proyecciones de atención y MLP, dejando el resto en bf16; en BFP4 se aplica bfloat4_b a las proyecciones gate y up de atención y MLP, bfloat8_b a la proyección down del MLP y bf16 al resto. Los pesos se empaquetan con pack_tensix.py y se verifican con verify_grid.py, que permite round-trip de valores contra torch. La ejecución sobre Tensix requiere tt-metal v0.81.1 y el flag `--use_hf_rope` en tt-transformers.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base phi-4.
- Resolución de problemas matemáticos y de código, capacidades centrales del phi-4 original.
- Conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Ejecución en dos formatos de cuantización con distinto compromiso fidelidad/tamaño.
- Despliegue en hardware Tenstorrent Tensix mediante ttnn (bfloat8_b, bfloat4_b, TILE_LAYOUT, DRAM_MEMORY_CONFIG).
- Compatibilidad con transformers para inferencia en GPU/CPU en bf16 (carga con dtype="bfloat16").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.
- Modo thinking explícito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo se carga en NPU Tensix mediante ttnn con dtype bfloat8_b o bfloat4_b, lo que permite servir phi-4 en infraestructura no-NVIDIA usando tt-metal v0.81.1 y tt-transformers.
- Evaluación de cuantización en producción: comparar la variante BFP8 (KL 0,00071) frente a BFP4 (KL 0,02224) para decidir el compromiso entre 16,539 GB y 11,559 GB según la tolerancia a degradación.
- Asistente de razonamiento y matemáticas en inglés: al heredar las capacidades del phi-4 base, es adecuado para resolución de problemas paso a paso en entornos donde el idioma de trabajo sea el inglés.
- Generación de código asistida: phi-4 destaca en tareas de programación; esta variante permite integrarlo en flujos de autocompletado o revisión de código sobre hardware Tensix.
- Investigación en formatos block floating point: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y validar round-trip de matrices, útil para estudiar la fidelidad de bfloat8_b/bfloat4_b.
- Chat multi-turno con plantilla: usando apply_chat_template se pueden construir asistentes conversacionales; la ventana de contexto efectiva depende del modelo base y del backend de inferencia.
- Validación cruzada GPU/NPU: cargar la misma carpeta bfp8/ con transformers en bf16 y con ttnn en Tensix para comparar salidas y detectar desviaciones.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media a BF16 | Cobertura de la metrica |
|---|---|---|---|
| Xylolabs BFP8 (bfp8/) | 16,539 | 0,00071 | 16.280 posiciones de ingles y coreano (WikiText-2 test, Wikipedia coreana), texto plano y plantilla de chat |
| Xylolabs BFP4 (bfp4/) | 11,559 | 0,02224 | 16.280 posiciones de ingles y coreano (WikiText-2 test, Wikipedia coreana), texto plano y plantilla de chat |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta variante cuantizada. La model card remite a BENCHMARKS.md del repositorio para la comparación completa, pero su contenido no se ha proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16 (carga vía transformers): aproximadamente 29-30 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPU con 40 GB o más (A100 40GB/80GB, H100).
- Ejecución en Tensix: pensada para NPU Tenstorrent; el tamaño empaquetado es de 16,539 GB (BFP8) o 11,559 GB (BFP4), que debe caber en la memoria DRAM del dispositivo Tensix disponible.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16 completo; requeriría cuantización adicional no incluida en este repositorio.
- Opciones de despliegue: transformers (bf16, device_map="auto"), ttnn sobre tt-metal v0.81.1, tt-transformers con `--use_hf_rope` y configuraciones de precisión por capa (precision_cfg, fidelity_cfg).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona un test `simple_text_demo.py -k "performance and batch-1"` pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/phi-4-Tenstorrent-Tensix-BFP8 (esta ficha) | 14,66B | No disponible | bfloat8_b / bfloat4_b | MIT | Tensix (Tenstorrent) |
| microsoft/phi-4 (base) | 14,7B | No disponible | bf16 | MIT | GPU/CPU |
| Xylolabs/phi-4-Tenstorrent-Tensix-BFP4 | 14,66B | No disponible | bfloat4_b / bfloat8_b | MIT | Tensix (Tenstorrent) |

La comparación con otras familias (p. ej. Qwen2.5-14B, Llama-3.1-8B) no se incluye porque no se han proporcionado datos de rendimiento de tareas para esta variante y las cifras no serían comparables de forma rigurosa.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL media de 0,00071 en BFP8 y 0,02224 en BFP4 frente a BF16; BFP4 es sustancialmente más agresiva y puede afectar a tareas sensibles a precisión.
- El modelo está orientado a hardware Tensix; fuera de esa pila (tt-metal v0.81.1, ttnn, tt-transformers) solo se puede usar la carga en bf16 vía transformers, perdiendo el beneficio de tamaño.
- Idioma declarado: solo inglés en los metadatos; aunque las métricas KL cubren coreano, no hay garantía de calidad multilingüe general.
- Riesgo de alucinación inherente al modelo base phi-4; no se ha realizado una evaluación específica de factualidad sobre esta variante cuantizada.
- Sesgos: no disponibles en la informacion proporcionada; se heredan los del modelo base.
- Licencia MIT permite uso comercial, pero se debe citar microsoft/phi-4 y respetar el NOTICE con los cambios; pack_tensix.py y verify_grid.py son Apache-2.0 de Xylolabs.
- El repositorio es grande (56,6 GB) porque incluye ambas variantes; la descarga selectiva por carpeta (`--include "bfp8/*"`) es necesaria para un uso eficiente.
- No se publican cifras de latencia ni throughput en la información disponible, lo que impide estimar coste operativo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
- LICENSE: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix-BFP8/blob/main/LICENSE
