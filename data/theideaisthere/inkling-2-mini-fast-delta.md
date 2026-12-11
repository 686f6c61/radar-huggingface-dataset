# theideaisthere/Inkling-2-Mini-Fast-Delta

## Resumen

Inkling-2-Mini-Fast-Delta es un artefacto de pesos en formato delta publicado por el usuario theideaisthere. No es un modelo completo, sino un conjunto de 24 tensores que codifican la diferencia entre la proyección de salida de atención (`attn.wo_ud`) de un checkpoint modificado (LuceLoop-26B-Fast, de Lucebox) y el checkpoint original de Inkling-2-Mini, desarrollado por Thinking Machines. El delta se aplica sobre los pesos BF16 del modelo base para reproducir el comportamiento de "razonamiento conciso" del build Fast, sin necesidad de redistribuir el modelo entero.

El interés técnico reside en su tamaño y precisión: el delta ocupa 0,68 GB en F32 y afecta únicamente a una matriz por capa, de forma `(2304, 3072)`, en las 24 capas del transformer. Según la model card, la aplicación de este delta reduce los tokens de pensamiento a la mitad (mediana de 515 frente a 1.255 por pregunta) y estabiliza la ruta de tool calling de un adaptador LoRA concreto.

Es relevante para quienes trabajan con el ecosistema MLX en Apple Silicon y quieren experimentar con merges quirúrgicos de pesos, ya que el repo incluye un script `apply_delta.py` que aplica el delta sobre un clon del directorio BF16 sin alterar el resto de tensores ni los ficheros auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini, layout `inkling2_loop` en mlx-lm); el delta afecta solo a `attn.wo_ud` |
| Parametros totales | no disponible (el delta contiene 24 tensores de forma `(2304, 3072)`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Delta almacenado en F32; merge a BF16; los expertos del modelo base son NVFP4/MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (NumPy, delta); aplicable sobre safetensors BF16 del modelo base |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de 24 capas con dimensión oculta 2304 y una proyección de salida de atención de forma `(2304, 3072)`. Según la model card, los expertos del modelo base están cuantizados en NVFP4/MXFP8, lo que sugiere una arquitectura de mezcla de expertos (MoE), aunque el número de parámetros totales y activos no se detalla en la información disponible.

El delta se extrae restando, capa por capa, el tensor `attn_output` del GGUF `LuceLoop-26B-Fast-UD-Q8_K_XL.gguf` (build Fast de Lucebox) menos el tensor `wo_ud` del checkpoint release de Thinking Machines. La extracción usa `fast_delta.py`, que descarga por rangos cada tensor del GGUF, lo desquantiza, verifica la forma contra el release (invirtiendo las dimensiones por el layout col-major del GGUF) y guarda la diferencia en F32. El merge se realiza una sola vez con redondeo nearest-even a BF16: `merged = BF16(target(W) + delta[W])`. La norma relativa del delta crece con la profundidad (0,025 → 0,074), lo que según el autor es la firma del cambio de bucle Fast: las capas finales comprimen más su proyección de salida.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento conciso (el delta reduce los tokens de pensamiento aproximadamente a la mitad).
- Razonamiento multi-paso estabilizado según la model card, que menciona que el delta "estabiliza la ruta de tool-call del adaptador pi".
- Compatibilidad con el layout `inkling2_loop` de mlx-lm para ejecución en Apple Silicon.
- Aplicable sobre checkpoints BF16 que ya incluyan otros merges (por ejemplo, la ablación RL nokeepai v3.1 o el LoRA pi de harness-hub).
- No aporta capacidades nuevas por sí mismo: es un artefacto de pesos, no un modelo autónomo.

## Casos de uso

- Investigación en merging de pesos: permite estudiar cómo un cambio en una sola matriz por capa altera el comportamiento de razonamiento del modelo, aislando el efecto del delta del resto de pesos.
- Reproducción del build Fast sin redistribuir el modelo completo: aplicando el delta sobre un clon del checkpoint BF16 se obtiene el comportamiento de LuceLoop-26B-Fast con 0,68 GB adicionales en lugar de decenas de gigabytes.
- Pipeline de merges encadenados: el delta se aplica sobre checkpoints que ya contienen otros merges (RL, LoRA), lo que facilita construir variantes combinadas manteniendo trazabilidad de cada ingrediente.
- Despliegue en Apple Silicon con MLX: el resultado del merge se empaqueta en el layout `inkling2_loop` y se sirve con mlx-lm, aprovechando la memoria unificada de los chips M-series.
- Reducción de coste de inferencia en agentes: al recortar los tokens de pensamiento, el delta disminuye la latencia y el consumo en flujos de razonamiento multi-paso con tool calling.
- Auditoría de procedencia de pesos: el repo documenta los commits exactos del GGUF y del release, lo que permite verificar la cadena de custodia de cada tensor en entornos de investigación reproducibles.
- Experimentación con cuantizaciones mixtas: el delta convive con expertos en NVFP4/MXFP8 y permite probar combinaciones de precisión sin tocar esas capas.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento aportado es la reducción de tokens de pensamiento:

| Metrica | Valor |
|---|---|
| Tokens de pensamiento (mediana, por pregunta) | 515 con delta Fast frente a 1.255 sin delta |
| Reduccion aproximada | ~59 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- El delta en sí ocupa 0,68 GB en F32 y se aplica offline; no requiere GPU para el merge, solo espacio en disco para el clon del checkpoint BF16.
- El modelo base Inkling-2-Mini no tiene requisitos de VRAM documentados en la información disponible; al ser un modelo con expertos cuantizados en NVFP4/MXFP8, está pensado para despliegue eficiente en memoria.
- El repo está etiquetado como `mlx`, por lo que el destino principal es Apple Silicon (chips M1/M2/M3/M4 con memoria unificada). No se documentan requisitos para GPU NVIDIA.
- Opciones de despliegue: mlx-lm con el layout `inkling2_loop`; el resultado del merge se usa en el repo `Inkling-2-Mini-Unbound-v3.1-Fast-pi-MLX-Serve-8bit`, empaquetado a 8 bits.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Fast-Delta (este repo) | Delta de pesos | 24 tensores (0,68 GB) | no disponible | Apache 2.0 | Solo `attn.wo_ud` por capa |
| thinkingmachines/Inkling-2-Mini | Modelo base | no disponible | no disponible | Apache 2.0 | Checkpoint release BF16 |
| Lucebox/LuceLoop-26B-Fast-GGUF | Modelo completo GGUF | 26B (por nombre) | no disponible | no disponible | Build Fast con razonamiento conciso |
| theideaisthere/Inkling-2-Mini-Unbound-v3.1-Fast-pi-MLX-Serve-8bit | Merge triple | no disponible | no disponible | no disponible | Usa este delta como ingrediente |

## Limitaciones y advertencias

- No es un modelo ejecutable: es un delta que debe aplicarse sobre un checkpoint BF16 de Inkling-2-Mini en el layout de Thinking Machines; sin ese checkpoint no sirve.
- El merge debe aplicarse una sola vez sobre pesos frescos; reaplicarlo sobre un directorio ya mergeado corrompe los pesos, tal como advierte la model card.
- El delta se extrajo de un GGUF Q8_K_XL; aunque el autor afirma que el tensor `attn_output` es BF16-lossless en ese build, cualquier error de desquantización se propagaría al merge.
- Depende del layout exacto del modelo base (nombres de tensores `model.llm.layers.N.attn.wo_ud.weight` y formas `(2304, 3072)`); cambios en el checkpoint release invalidarían el delta.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática del modelo base en la información proporcionada.
- La licencia Apache 2.0 se hereda del modelo base y del build Fast; conviene verificar la licencia de LuceLoop-26B-Fast-GGUF antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theideaisthere/Inkling-2-Mini-Fast-Delta
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fuente Fast (GGUF): https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Merge que usa este delta: https://huggingface.co/theideaisthere/Inkling-2-Mini-Unbound-v3.1-Fast-pi-MLX-Serve-8bit
- Delta hermano para Qwen4: https://huggingface.co/theideaisthere/qwen4-35b-fast
