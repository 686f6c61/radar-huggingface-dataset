# Xylolabs/flint-Tenstorrent-Tensix-BFP4

## Resumen

flint-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo base RecursiveSI/flint, adaptada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La desarrolla Xylolabs, que aplica su propio pipeline de cuantización de punto flotante por bloques (block floating point, BFP4) mediante GPTQ, y publica los pesos resultantes en formato safetensors listos para cargar con ttnn y tt-metal. No es un modelo nuevo: es una distribución de pesos del mismo modelo base, con 39.785.287.456 parámetros totales, reempaquetados para hardware de inferencia no convencional.

El interés de esta ficha es doble. Por un lado, documenta el modelo flint en su variante ejecutable en NPU, lo que permite desplegarlo fuera del ecosistema CUDA. Por otro, es un ejemplo práctico de cuantización BFP4 (bfloat4_b) aplicada a atención, MLP y expertos (routed y shared), dejando el resto de capas en bf16, con una divergencia medida de KL media de 0,374 frente a BF16 sobre 16.320 posiciones de texto en inglés y coreano.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 79,6 GB (23,299 GB empaquetados en la carpeta `bfp4/`). Se recomienda Transformers 5.22.2 o superior para el arranque rápido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles en la información proporcionada) |
| Parámetros totales | 39.785.287.456 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (bfloat4_b) en atención, MLP y expertos routed/shared; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado ttnn/tt-metal) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base RecursiveSI/flint más allá de que es un modelo de generación de texto. La model card de esta variante se centra en el proceso de cuantización, no en el preentrenamiento. Los pesos originales se han transformado con un pipeline GPTQ de punto flotante por bloques (tensix-bfp-gptq) que convierte a bfloat4_b las matrices de atención, MLP y los expertos routed y shared, manteniendo el resto en bf16.

El resultado se empaqueta para Tensix: cada matriz se transpone, se convierte a `ttnn.TILE_LAYOUT` y se distribuye en DRAM del dispositivo. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar el round-trip de los valores empaquetados. La evaluación de calidad se hace por divergencia KL frente a BF16 sobre 16.320 posiciones de WikiText-2 (test) y Wikipedia en coreano, en texto plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto autorregresiva con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta conversacional multi-turno (heredado del modelo base; sin detalles adicionales en la información disponible).
- Ejecución en NPU Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Carga alternativa en Transformers con `dtype="bfloat16"` y `device_map="auto"`.
- Capacidades multilingües: la evaluación KL incluye inglés y coreano; el resto de idiomas no está documentado.
- Tool calling, function calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en clústeres con NPU Tenstorrent: el modelo se empaqueta directamente para Tensix, lo que permite servirlo en Wormhole o Blackhole sin GPU NVIDIA, útil en entornos con restricciones de suministro o de coste energético.
- Investigación en cuantización de bajo bit: sirve como referencia reproducible de BFP4 con GPTQ sobre un modelo de ~40B, con métrica KL publicada y scripts de verificación incluidos.
- Inferencia de texto en inglés y coreano: la evaluación de calidad cubre ambos idiomas, por lo que es adecuado para asistentes y generación de contenido en esos mercados.
- Prototipado con Transformers: la carga en bf16 con `device_map="auto"` permite validar el comportamiento del modelo antes de pasar a la NPU.
- Evaluación comparativa de hardware: útil para medir latencia y throughput de un modelo de 40B en Tensix frente a alternativas en GPU.
- Integración en pipelines de generación con plantilla de chat: el formato de mensajes está soportado de forma nativa, lo que facilita su uso en aplicaciones conversacionales.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| KL media frente a BF16 (16.320 posiciones, inglés y coreano) | 0,374 |
| Límite de aceptación (1,5 × Q4_K_M) | Referencia declarada; valor numérico no disponible |
| Tamaño empaquetado | 23,299 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM: 23,299 GB empaquetados en BFP4; el repositorio completo ocupa 79,6 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole).
- GPU consumer: no está pensado para GPU; la carga en Transformers en bf16 requeriría memoria muy superior a la de una RTX 4090 (24 GB), por lo que no cabe en consumer GPU de forma completa.
- Despliegue: ttnn/tt-metal (recomendado), Transformers 5.22.2+ con `device_map="auto"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flint-Tenstorrent-Tensix-BFP4 | 39,8B | no disponible | BFP4 + bf16 | Apache 2.0 | Hugging Face |
| RecursiveSI/flint (base) | 39,8B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Alternativas de ~40B en BFP4 para Tensix | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce degradación: KL media de 0,374 frente a BF16, aceptable según el autor pero no nula.
- No hay benchmarks de tareas publicados; el rendimiento real en razonamiento, código o matemáticas no está documentado.
- Idiomas soportados no declarados formalmente; solo inglés y coreano están cubiertos por la evaluación.
- Longitud de contexto no disponible; no se debe asumir una ventana larga sin verificarla.
- Requiere hardware Tenstorrent para aprovechar el formato; en GPU el modelo debe cargarse en bf16 con requisitos de memoria elevados.
- Riesgo de alucinación y sesgos del modelo base no documentados en esta variante.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE por los cambios introducidos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
