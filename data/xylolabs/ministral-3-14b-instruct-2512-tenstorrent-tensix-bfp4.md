# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4 es una cuantización de los pesos del modelo Mistral AI Ministral-3-14B-Instruct-2512-BF16, realizada por Xylolabs y optimizada para los aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). El proyecto no redistribuye el modelo original en formato estándar, sino que lo adapta al formato de bloque flotante (block floating point, BFP) que consumen las unidades Tensix mediante el stack tt-metal, tt-NN y tt-forge. La torre de visión y su proyector han sido eliminados, por lo que se trata de un modelo exclusivamente de texto.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 14 mil millones de parámetros en hardware especializado de bajo consumo, con dos variantes de cuantización: una BFP4 (MLP en bfloat4_b, atención en bfloat8_b, resto en bf16) y una BFP8 (atención y MLP en bfloat8_b, resto en bf16). El modelo base soporta once idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe) y se distribuye bajo licencia Apache 2.0, aunque el autor añade restricciones adicionales sobre derechos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Mistral; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16) y BFP8 (atención y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 (con restricción adicional del modelo base sobre derechos de terceros) |
| Formato de pesos | Safetensors en cuadrícula tile-packed para Tenstorrent Tensix; se puede desempaquetar a safetensors BF16 para Transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Se trata de un transformer derivado de Mistral AI, cuantizado por Xylolabs mediante bloque flotante (block floating point) para su ejecución en NPUs Tensix. La cuantización BFP4 reduce el tamaño empaquetado a 10,593 GB, mientras que la BFP8 ocupa 15,627 GB. El proceso de cuantización fue validado con una métrica de divergencia KL media frente al modelo BF16 original: 0,01849 para BFP4 y 0,00046 para BFP8, evaluada sobre 12.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de 1,5 veces la referencia Q4_K_M.

No se especifican en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. El proceso de cuantización incluye una fase de "packing" por tiles que permite desempaquetar los pesos a una cuadrícula safetensors BF16 para su uso en Transformers mediante la herramienta `tensix_bfp.packed unpack`.

## Capacidades

- Generación de texto en once idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe).
- Razonamiento y generación de código (capacidades heredadas del modelo base Mistral, aunque no se detallan en la documentación disponible).
- Soporte de plantilla de chat (el modelo se evalúa tanto en texto plano como con la plantilla de chat).
- Ejecución en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal, tt-NN y tt-forge.
- No incluye torre de visión ni proyector: es un modelo exclusivamente de texto.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o modos de razonamiento extendido en la documentación proporcionada.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: el modelo está diseñado para ejecutarse en NPUs Tensix (Wormhole, Blackhole) mediante tt-metal y tt-NN, lo que permite desplegar un modelo de 14B en aceleradores de bajo consumo (76,1 W en decodificación según las mediciones en Blackhole p300c).
- Servicio de generación de texto multilingüe: con soporte para once idiomas, puede emplearse en aplicaciones de traducción, resumen o generación de contenido en entornos donde se disponga de hardware Tenstorrent.
- Evaluación de cuantización BFP: los dos formatos (BFP4 y BFP8) permiten comparar el compromiso entre tamaño (10,593 GB frente a 15,627 GB) y fidelidad (KL media 0,01849 frente a 0,00046), útil para investigaciones sobre cuantización en hardware especializado.
- Prototipado en entornos de investigación con NPUs: el repositorio incluye instrucciones para desempaquetar los pesos a BF16 y ejecutarlos en Transformers, lo que facilita la validación cruzada entre el hardware Tensix y el stack estándar.
- Despliegue en clústeres TT-QuietBox 2: las mediciones de rendimiento (prefill pp512 de 2.937 tok/s, decodificación tg128 de 20,4 tok/s y 19,6 tok/s a profundidad 4096) permiten planificar cargas de trabajo de inferencia por lotes en este tipo de infraestructura.
- Integración en pipelines de generación de texto con plantilla de chat: el modelo se evalúa con la plantilla de chat, lo que lo hace adecuado para asistentes conversacionales en los idiomas soportados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media BFP4 frente a BF16 | 0,01849 (12.104 posiciones, inglés y coreano) |
| KL media BFP8 frente a BF16 | 0,00046 (12.104 posiciones, inglés y coreano) |
| Prefill pp512 (Blackhole p300c, batch 1) | 2.937 tok/s |
| Primer token, prompt de 512 tokens | 174,3 ms |
| Decodificación tg128 | 20,4 tok/s |
| Decodificación a profundidad 4096 | 19,6 tok/s |
| Potencia en decodificación | 76,1 W |

Las mediciones se realizaron en Blackhole p300c, batch 1, decodificación trazada simple (MTP desactivado), con tensix-runner `5fd3503` sobre TT-NN 0.83.0. La salida greedy-32 coincide con Transformers. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU convencional; el modelo está empaquetado para NPUs Tensix. El tamaño empaquetado es de 10,593 GB (BFP4) y 15,627 GB (BFP8).
- GPU recomendadas: no aplica; el destino son NPUs Tenstorrent Wormhole y Blackhole.
- Cabe en consumer GPU: no disponible (el formato tile-packed no es directamente ejecutable en GPU; sería necesario desempaquetar a BF16, cuyo tamaño no se especifica).
- Opciones de despliegue: tt-metal v0.81.1 con `models/tt_transformers/demo/simple_text_demo.py --use_hf_rope` y `HF_MODEL=$WEIGHTS_DIR`; tt-transformers requiere tt-metal v0.81.1 y `--use_hf_rope`; tensix-runner para benchmarks; desempaquetado a safetensors BF16 para Transformers mediante `tensix_bfp.packed unpack`.
- Latencia y throughput: prefill pp512 de 2.937 tok/s, primer token en 174,3 ms para prompt de 512 tokens, decodificación de 20,4 tok/s (tg128) y 19,6 tok/s a profundidad 4096, con 76,1 W de potencia en decodificación (Blackhole p300c, batch 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Ministral-3-14B-Tenstix-BFP4 | No disponible | No disponible | Safetensors tile-packed Tensix | Apache 2.0 | Hugging Face (116 descargas) |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | No disponible | No disponible | Safetensors BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Xylolabs text-BFP8 (misma familia) | No disponible | No disponible | Safetensors tile-packed Tensix | Apache 2.0 | Incluido en el mismo repositorio |

No se dispone de datos de rendimiento en benchmarks estándar para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo no incluye torre de visión ni proyector: no admite entrada de imágenes.
- El formato de pesos está empaquetado por tiles para Tensix; su uso en GPU o en Transformers requiere desempaquetar a BF16, con el consiguiente aumento de tamaño no especificado.
- La cuantización BFP4 introduce una divergencia KL media de 0,01849 frente a BF16, mayor que la de BFP8 (0,00046), lo que puede afectar a la fidelidad en tareas sensibles.
- La licencia Apache 2.0 del modelo base incluye una restricción adicional: no se debe usar el modelo de forma que infrinja, apropie indebidamente o vulnere derechos de terceros, incluidos derechos de propiedad intelectual.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación, limitaciones de contexto o restricciones específicas de uso comercial más allá de las indicadas.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: ./BENCHMARKS.md (referenciado en la model card)
