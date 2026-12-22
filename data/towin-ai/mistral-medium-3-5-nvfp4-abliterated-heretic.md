# TOWIN-AI/Mistral-Medium-3.5-NVFP4-abliterated-heretic

## Resumen

TOWIN-AI/Mistral-Medium-3.5-NVFP4-abliterated-heretic es un checkpoint cuantizado a NVFP4 W4A16 del modelo Mistral Medium 3.5 (aproximadamente 128B parámetros), publicado por TOWIN-AI (Enmanuel Torras Mata) bajo licencia Apache 2.0. Sobre el modelo base se ha aplicado una técnica de abliteración (variante v34) destinada a reducir los comportamientos de rechazo, y después se ha cuantizado a pesos de 4 bits con activaciones de 16 bits en formato `safetensors` dividido en 93 shards, con un tamaño total en disco de unos 80,3 GB.

El checkpoint está empaquetado para ejecutarse en GPUs con soporte NVFP4 (Blackwell y, según el runtime, Ada) y utiliza un esquema de tensores no estándar (`weight_packed`, `weight_scale`, `weight_global_scale`) que no carga directamente con `AutoModelForCausalLM` de `transformers` sin un runtime adaptado. Su relevancia radica en que permite desplegar un modelo de escala 128B en un único nodo de 96 GB de VRAM gracias a la cuantización de 4 bits, aunque el propio autor advierte de que el modelo no ha sido probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral Medium 3.5 (transformer; detalles internos no disponibles) |
| Parametros totales | ~128B (según model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4-bit, activaciones 16-bit, escalas por bloque y global) |
| Idiomas soportados | en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (93 shards, `weight_packed` / `weight_scale` / `weight_global_scale`) |

## Arquitectura y entrenamiento

El modelo deriva de Mistral Medium 3.5, un transformer de aproximadamente 128B parámetros cuya arquitectura interna, número de capas, dimensiones y mecanismos de atención no se detallan en la información disponible. Sobre ese modelo base se ha aplicado una abliteración en su variante v34, una modificación de pesos orientada a suprimir direcciones de activación asociadas a los rechazos, y posteriormente una cuantización NVFP4 W4A16 con escalas por bloque y una escala global por tensor.

No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre el procedimiento exacto de abliteración o de cuantización. El autor indica explícitamente que el checkpoint no ha sido probado: no se ha ejecutado inferencia ni validado la calidad de respuesta, por lo que no hay evidencia de que la cuantización o la abliteración preserven las capacidades del modelo original.

## Capacidades

- Generación de texto conversacional en inglés y español, según los idiomas declarados en la model card.
- Razonamiento y generación de código: capacidades heredadas del modelo base Mistral Medium 3.5, no verificadas en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés y español según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Comportamiento reducido de rechazo por la abliteración v34, lo que amplía el rango de respuestas generadas a costa de posibles efectos sobre calidad y seguridad.

## Casos de uso

- Evaluación de cuantización NVFP4: el checkpoint sirve como caso de estudio para medir la degradación de calidad de un modelo de 128B al pasar a pesos de 4 bits, comparando respuestas frente al modelo original en tareas de razonamiento y generación de código.
- Despliegue en un único nodo de 96 GB: al ocupar unos 80,3 GB en disco, el modelo puede cargarse en GPUs Blackwell como la RTX 6000 Blackwell de 96 GB, lo que permite servir un modelo de escala 128B sin paralelismo de tensor.
- Investigación sobre abliteración: útil para estudiar el efecto de la variante v34 sobre la tasa de rechazos, la coherencia y la fidelidad factual en comparación con el modelo base sin modificar.
- Generación de texto en inglés y español: aplicación conversacional en entornos controlados donde se acepte el riesgo de un checkpoint no validado.
- Integración en pipelines con TensorRT-LLM, vLLM o SGLang: el formato NVFP4A16 está pensado para runtimes con kernels FP4, de modo que el modelo puede servir como banco de pruebas para validar la carga de checkpoints NVFP4 en esos motores.
- Base para ajuste fino o destilación: al estar bajo Apache 2.0, puede utilizarse como punto de partida para experimentos de adaptación, siempre que se valide previamente su coherencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 96 GB recomendados por el autor, considerando los 80,3 GB del checkpoint más caché KV, contexto y buffers del runtime.
- GPUs recomendadas: NVIDIA RTX 6000 Blackwell (96 GB), H100 (80/96 GB), H200, B200.
- GPU de consumo: no cabe en GPUs de consumo actuales (24 GB o menos) sin offload parcial o ejecución distribuida.
- Soporte NVFP4 requerido tanto en la GPU como en el runtime (kernels FP4 en Blackwell y, según el runtime, Ada).
- Opciones de despliegue: TensorRT-LLM, vLLM o SGLang con soporte NVFP4A16 y el esquema de nombres `weight_packed` / `weight_scale` / `weight_global_scale`. No es compatible con `transformers` estándar sin adaptación.
- Latencia y throughput estimados: no disponibles; el modelo no ha sido probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| TOWIN-AI/Mistral-Medium-3.5-NVFP4-abliterated-heretic | ~128B | no disponible | NVFP4 W4A16 | Apache 2.0 | No probado |
| Mistral Medium 3.5 (original) | ~128B | no disponible | BF16/FP16 (según distribución oficial) | licencia de Mistral AI (no disponible en esta ficha) | Modelo de referencia |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | ~128B | no disponible | 4-8 bit | según autor | no disponible |

La comparación con alternativas concretas no está disponible en la información proporcionada. La diferencia principal frente al modelo base es la cuantización NVFP4 y la abliteración v34, ambas sin validación publicada.

## Limitaciones y advertencias

- Modelo no probado: el autor no ha ejecutado inferencia ni validado la calidad de respuesta; no se garantiza que cargue, que genere texto coherente ni que la cuantización preserve la calidad.
- Abliteración v34: la supresión de rechazos puede degradar la coherencia, la fidelidad factual y la seguridad de las respuestas; debe evaluarse para cada caso de uso.
- Cuantización NVFP4 W4A16: la precisión de 4 bits puede introducir degradación en tareas sensibles a precisión numérica o factual.
- Formato no estándar: requiere un runtime compatible con NVFP4A16 y el esquema de tensores empaquetados; `AutoModelForCausalLM` no lo cargará sin adaptación.
- Idiomas limitados a inglés y español según los metadatos.
- Licencia Apache 2.0 sin garantías de ningún tipo; el autor no se responsabiliza del uso por terceros.
- No emplear en decisiones críticas sin validación adicional.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al no haber sido probado, no hay datos.

## Enlaces

- Hugging Face: https://huggingface.co/TOWIN-AI/Mistral-Medium-3.5-NVFP4-abliterated-heretic
- Organización TOWIN-AI: https://huggingface.co/TOWIN-AI
- Web del autor: https://towinia.es
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio referenciado en el ejemplo de descarga: https://huggingface.co/TOWIN-AI/Mistral-Medium-3.5-NVFP4
