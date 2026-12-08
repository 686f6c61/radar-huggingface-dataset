# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4

## Resumen

Gemma 4 E2B es un modelo multimodal any-to-any desarrollado por Google (Gemma Team) y publicado en 2026. Esta ficha concreta corresponde a la variante cuantizada por Xylolabs para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole), empaquetada en formatos de bloque de coma flotante (BFP4 y BFP8) compatibles con la pila tt-metal/ttnn. El repositorio contiene los pesos en dos carpetas independientes, cada una con su propia política de cuantización.

La relevancia de esta publicación es la adaptación de un modelo de 5.525.831.235 parámetros totales al hardware de aceleración abierta de Tenstorrent, un ecosistema alternativo a GPU que necesita pesos preempaquetados en formatos nativos (bfloat4_b, bfloat8_b). Xylolabs aplica una estrategia mixta: cuantiza a BFP4 las capas MLP y a BFP8 las de atención, manteniendo el resto en bf16, con una pérdida de fidelidad medida en KL respecto a la referencia BF16.

El modelo base es de tipo any-to-any (entrada y salida multimodal) y se distribuye como modelo preentrenado, sin plantilla de chat. La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial y su integración en pipelines de inferencia sobre NPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 E2B; no disponible el detalle interno) |
| Parámetros totales | 5.525.831.235 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16); BFP8 (atención y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix con ttnn) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B es un transformer multimodal any-to-any del Gemma Team, descrito en el informe técnico arXiv:2607.02770. No se dispone en la información proporcionada de detalles sobre la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

La aportación de Xylolabs es una cuantización de bloque de coma flotante orientada a las NPU Tensix. En la variante BFP4, las capas MLP usan bfloat4_b y las de atención bfloat8_b, con el resto en bf16; la variante BFP8 lleva atención y MLP a bfloat8_b. Los pesos se empaquetan con las utilidades `pack_tensix.py` y `verify_grid.py`, que permiten verificar el round-trip de los valores empaquetados contra los tensores originales. La fidelidad se mide como KL media frente a BF16 sobre 8.176 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto y continuación de texto (modelo preentrenado, sin plantilla de chat).
- Modalidad any-to-any según el pipeline declarado del modelo base (entrada y salida multimodal); no se detallan las modalidades concretas en la información disponible.
- Inferencia sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn.
- Ejecución también en transformers con `dtype="bfloat16"` y `device_map="auto"`.
- Capacidades multilingües: la evaluación cubre inglés y coreano; el resto de idiomas no está documentado.
- No se documentan tool calling, function calling ni modos de razonamiento explícitos en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: usar los pesos BFP4 o BFP8 para ejecutar Gemma 4 E2B en NPU Wormhole o Blackhole sin reconvertir pesos manualmente, gracias a los scripts de empaquetado incluidos.
- Investigación en cuantización: comparar la pérdida de fidelidad (KL media 0,03708 en BFP4 frente a 0,00151 en BFP8) para estudiar el impacto del bloque de coma flotante en modelos multimodales.
- Prototipado de inferencia multimodal: emplear el pipeline any-to-any en transformers para experimentar con entradas y salidas multimodales antes de portar a NPU.
- Generación de texto en inglés y coreano: la evaluación KL cubre ambos idiomas, por lo que es adecuado para tareas de continuación y generación en esos idiomas.
- Benchmarking de hardware alternativo: medir throughput y latencia de un modelo de 5,5 mil millones de parámetros en Tensix frente a GPU.
- Verificación de pipelines de cuantización: usar `verify_grid.py` con `--device` para validar el round-trip de pesos empaquetados en producción.
- Fine-tuning sobre pesos cuantizados: partir de la variante BFP8 (menor KL) como base para ajuste posterior en entornos con recursos limitados.

## Benchmarks y rendimiento

| Variante | Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP bfloat4_b; atención bfloat8_b; resto bf16 | 6,778 | 0,03708 |
| Xylolabs BFP8 | Atención y MLP bfloat8_b; resto bf16 | 7,556 | 0,00151 |

La KL se calcula sobre 8.176 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), con límite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos empaquetados ocupan 6,778 GB (BFP4) y 7,556 GB (BFP8); en transformers con bf16 se requiere espacio adicional para activaciones y caché.
- GPU recomendadas: no especificadas; el destino principal son NPU Tenstorrent Tensix (Wormhole, Blackhole).
- GPU de consumo: no se documenta compatibilidad específica; el tamaño de pesos permite manejarlo en GPUs con 12-16 GB de memoria en bf16, aunque no está verificado en la información.
- Opciones de despliegue: ttnn/tt-metal en Tensix; transformers con `AutoModelForCausalLM` en bf16; scripts `pack_tensix.py` y `verify_grid.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E2B-Tenstorrent-Tensix (BFP4/BFP8) | 5.525.831.235 | no disponible | BFP4, BFP8 | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B (base) | no disponible | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo preentrenado: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no debe usarse directamente como asistente conversacional.
- La cuantización BFP4 introduce una pérdida de fidelidad notable (KL media 0,03708, unas 24 veces mayor que BFP8); para tareas sensibles conviene usar BFP8.
- La evaluación de fidelidad solo cubre inglés y coreano; el comportamiento en otros idiomas no está verificado.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE y las condiciones del modelo base.
- El soporte de hardware está orientado a NPU Tensix; en GPU el rendimiento no está validado en la información proporcionada.
- El repositorio se reorganizó el 2026-11-27: los antiguos repos BFP4 y BFP8 se unificaron, lo que puede romper enlaces previos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Informe técnico Gemma 4: https://arxiv.org/abs/2607.02770
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix/blob/main/LICENSE
