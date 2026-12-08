# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP es una versión cuantizada del modelo de razonamiento Phi-4-reasoning-plus de Microsoft, adaptada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent mediante el stack tt-metal y la librería ttnn. La cuantización la ha realizado Xylolabs, que aplica su propia técnica de block floating point (BFP) con formatos bfloat4_b y bfloat8_b, integrada en el repositorio tensix-bfp-gptq. El objetivo es reducir el peso del modelo y hacerlo ejecutable en hardware de inferencia especializado distinto de las GPU convencionales.

El modelo base es un transformer denso de 14.659.507.200 parámetros (unos 14,7 mil millones) orientado a tareas de razonamiento, con capacidad de generar un bloque de pensamiento antes de la respuesta final. Esta variante concreta mantiene las capas MLP en bfloat4_b, la atención en bfloat8_b y el resto de componentes en bf16, lo que reduce el tamaño empaquetado a 11,03 GB frente al modelo original en bf16. La divergencia respecto a bf16, medida como KL media sobre 14.528 posiciones de una referencia en inglés y coreano, es de 0,0211821047483.

La relevancia de esta ficha radica en que es un ejemplo de cuantización orientada a hardware no-GPU: no está pensada para llama.cpp ni para GPUs de consumo, sino para las NPU Tensix de Tenstorrent. Está publicada bajo licencia MIT, heredada del modelo original, y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en microsoft/Phi-4-reasoning-plus) |
| Parametros totales | 14.659.507.200 (14,7 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP, bfloat8_b en atencion, bf16 en el resto) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado para ttnn, layout TILE) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Phi-4-reasoning-plus de Microsoft, un transformer denso de aproximadamente 14,7 mil millones de parámetros con un modo de razonamiento que emite un bloque de pensamiento antes de la respuesta. Esta variante no reentrena el modelo: aplica una cuantización post-entrenamiento mediante la herramienta tensix-bfp-gptq v0.1.0 de Xylolabs, que convierte los pesos a formatos block floating point compatibles con ttnn. En concreto, las capas MLP (por ejemplo, `model.layers.0.mlp.down_proj.weight`) se almacenan en bfloat4_b, las capas de atención en bfloat8_b y el resto de tensores permanecen en bf16.

Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, etapas de RLHF o DPO) no se documentan en la información disponible; la model card remite al modelo base de Microsoft para cualquier dato de entrenamiento. La innovación técnica de esta ficha es la propia cuantización BFP para Tensix: el repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar el round-trip de los valores, y la carga se realiza con `ttnn.as_tensor` usando `ttnn.bfloat4_b` o `ttnn.bfloat8_b` con layout TILE y memoria DRAM.

## Capacidades

- Generación de texto y razonamiento multi-paso, con emisión de un bloque de pensamiento antes de la respuesta final.
- Razonamiento matemático y resolución de problemas, heredado del modelo base Phi-4-reasoning-plus.
- Generación de código, como capacidad propia de la familia Phi-4.
- Ejecución sobre NPU Tensix de Tenstorrent mediante ttnn, con pesos ya empaquetados en formatos BFP4/BFP8.
- Compatibilidad con el pipeline de transformers (`AutoModelForCausalLM`, `AutoTokenizer`) para carga en bf16 y ejecución en GPU/CPU.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones con roles.
- Capacidades multilingües limitadas: el idioma declarado es únicamente inglés.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Inferencia en NPU Tensix: desplegar el modelo en hardware de Tenstorrent aprovechando los pesos ya empaquetados en bfloat4_b y bfloat8_b, con un script de carga directa vía ttnn y sin necesidad de recuantizar.
- Evaluación de cuantización BFP: usar el modelo como referencia para medir la degradación (KL media de 0,0212 frente a bf16) al aplicar block floating point en capas MLP y atención.
- Investigación en hardware no-GPU: comparar el rendimiento y la fidelidad de la inferencia en Tensix frente a GPU convencionales con el mismo modelo base.
- Razonamiento asistido por lotes: procesar consultas de razonamiento en inglés con el bloque de pensamiento activado, ajustando `max_new_tokens` a 4096 como en el ejemplo de la model card.
- Prototipado de pipelines de transformers: cargar el checkpoint en bf16 con `device_map="auto"` para validar respuestas antes de portar la inferencia a Tensix.
- Verificación de empaquetado: emplear `pack_tensix.py` y `verify_grid.py` para validar el round-trip de matrices empaquetadas en un entorno de integración continua.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (BFP4) | 11,03 GB |
| KL media frente a BF16 | 0,0211821047483 |
| Cobertura de la medida KL | 14.528 posiciones de una referencia ingles/coreano de 16 secuencias |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparación completa, pero no se incluyen cifras de rendimiento en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint empaquetado ocupa 11,03 GB; en bf16 el modelo de 14,7 mil millones de parámetros requiere aproximadamente 29,3 GB (tamaño del repo), por lo que la cuantización reduce sustancialmente el espacio.
- GPU recomendadas para la ruta transformers en bf16: A100 40/80 GB, H100, o GPUs de 24 GB con cuantización adicional; el repo de 29,3 GB no cabe en GPUs de consumo de 24 GB en bf16 sin recortes.
- Hardware objetivo principal: NPU Tensix de Tenstorrent, con el stack tt-metal y ttnn; no está pensado para llama.cpp ni Ollama.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (bf16) y ttnn para la ejecución empaquetada en Tensix; no se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP (esta ficha) | 14,7 mil millones | no disponible | BFP4/BFP8 | MIT | NPU Tensix |
| microsoft/Phi-4-reasoning-plus | 14,7 mil millones | no disponible | bf16 | MIT | GPU/CPU |
| Otras variantes cuantizadas de Phi-4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría (modelos de razonamiento de ~14B) no está disponible en la información proporcionada; solo se conoce el modelo base del que deriva.

## Limitaciones y advertencias

- La cuantización introduce una divergencia medible frente a bf16 (KL media de 0,0212), que puede afectar a tareas sensibles a la precisión numérica.
- El modelo solo declara soporte de inglés; el uso en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente al modelo base de razonamiento, no mitigado por la cuantización.
- La licencia es MIT, heredada del modelo original, pero los scripts `pack_tensix.py` y `verify_grid.py` se distribuyen bajo Apache 2.0, por lo que conviene revisar ambas licencias en uso comercial.
- El despliegue está atado al stack ttnn/tt-metal y al hardware Tensix; no es portable a llama.cpp, Ollama o vLLM sin trabajo adicional.
- La longitud de contexto no se documenta en esta ficha; conviene consultar la model card del modelo base antes de usarlo con contextos largos.
- El ejemplo de la model card usa `dtype="bfloat16"` en transformers, lo que implica cargar el modelo en bf16 y no en el formato BFP4 empaquetado; para aprovechar la cuantización hay que usar la ruta ttnn.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks (referenciado en la model card): BENCHMARKS.md dentro del repositorio del modelo
