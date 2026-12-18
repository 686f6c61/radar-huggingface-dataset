# Tonic/halo-ws-f-materialized-gemma4e2b

## Resumen

`Tonic/halo-ws-f-materialized-gemma4e2b` es un checkpoint derivado de `google/gemma-4-E2B-it` generado mediante la técnica "weight-space" del proyecto Halo (track `ft-hf`). Un adaptador LoRA entrenado con SFT, denominado F (weight-bit-writer), emite los bits crudos de bloques de pesos a partir de sus coordenadas y estadísticas; esos bloques se parsean y materializan en un checkpoint completo. El objetivo declarado es demostrar que la rama F del método transfiere a una segunda familia de modelos distinta de la original.

El modelo conserva la arquitectura y el tamaño del ancestro (5.123.178.051 parámetros según metadatos del Hub, 10,247 GB de pesos) y se distribuye en formato safetensors con licencia Apache 2.0. Su relevancia es experimental: sirve como evidencia reproducible de que la escritura de pesos por bits generados por un LLM puede reconstruir un modelo funcional con perplejidad prácticamente idéntica al original (ratio 1,0001) y una mejora marginal en MMLU (+0,010 sobre 300 ejemplos).

No es un modelo pensado para producción, sino un artefacto de investigación dentro de la colección EuskalQuant de Tonic, orientado a validar la viabilidad del track weight-space en competiciones de Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4 E2B |
| Parametros totales | 5.123.178.051 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 10,3 GB; pesos de 10,247 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-4-E2B-it`, un modelo multimodal de la familia Gemma 4 en su variante E2B (aproximadamente 5,1 mil millones de parámetros según los metadatos). Sobre ese ancestro se entrenaron dos adaptadores LoRA mediante SFT con trayectorias generadas por el propio pipeline Halo: el adaptador W (kernel-writer), que emite kernels CUDA para primitivas de GPU, y el adaptador F (weight-bit-writer), que recibe coordenadas de bloque y estadísticas y emite los bits crudos de un bloque de pesos. En este repositorio se materializa únicamente la rama F.

El proceso de materialización parsea los bits generados por F (con una tasa de parseo cercana al 100 % en modo stats-prompt) y los ensambla en un checkpoint completo del ancestro. No hay información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO. La innovación técnica es metodológica: demostrar que un modelo puede "escribir" pesos de otro modelo en el espacio de pesos, con fidelidad medida por perplejidad y MMLU frente al ancestro correcto bajo el mismo harness.

## Capacidades

- Generación de texto conversacional (hereda las capacidades del ancestro `gemma-4-E2B-it`).
- Procesamiento image-text-to-text según el pipeline declarado en el Hub.
- Razonamiento y respuesta a preguntas evaluado en MMLU (0,397 sobre 300 ejemplos de validación QA).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles más allá del pipeline image-text-to-text declarado.

## Casos de uso

- Investigación reproducible en weight-space learning: el checkpoint permite replicar el experimento de materialización de la rama F sobre Gemma 4 E2B y verificar los deltas publicados (perplejidad 1,2870 frente a 1,2869 del ancestro; MMLU 0,397 frente a 0,387).
- Validación de transferencia entre familias: sirve para comprobar que el escritor F entrenado en una familia transfiere a Gemma 4 sin degradar el modelo resultante, comparando head-to-head con el ancestro bajo el mismo harness.
- Benchmarking de pipelines de materialización: útil como caso de prueba para herramientas que parsean bits generados por LLM y los ensamblan en checkpoints, incluyendo la EuskalQuant Space.
- Estudio de fidelidad de reconstrucción: la coincidencia de tamaño (10,247 GB idénticos) y perplejidad (ratio 1,0001) lo convierte en una referencia para medir cuánto se desvía un checkpoint materializado de su origen.
- Base para experimentos combinados W+F: el autor reporta que la variante `halo-wf-materialized-gemma4e2b` alcanza perplejidad ratio 0,8606, MMLU +0,026 y un tamaño 0,78x menor, por lo que este checkpoint F-only actúa como control.
- Evaluación de modelos multimodales en tareas image-text-to-text dentro de un entorno de investigación controlado, siempre que se acepte que no hay benchmarks publicados de visión.

## Benchmarks y rendimiento

| Metrica | Materializado (este repo) | Ancestro (gemma-4-E2B-it) | Delta |
|---|---|---|---|
| Perplejidad | 1,2870 | 1,2869 | ratio 1,0001 |
| MMLU val QA (n=300) | 0,397 | 0,387 | +0,010 |
| Tamano de pesos | 10,247 GB | 10,247 GB | idéntico |

Condiciones de evaluación: mismo harness, mismo conjunto de semillas, comparación head-to-head frente al ancestro de la familia. Los JSON están en el dataset `Tonic/halo-demo-v1`. Como referencia adicional, la variante W+F sobre la misma base reporta perplejidad ratio 0,8606, MMLU +0,026 y un tamaño 0,78x menor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 10-11 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 16 GB o más para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con margen; RTX 3090 (24 GB) también es viable.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 4080 (16 GB) con cuantización o contexto corto; en GPUs de 8-12 GB requeriría cuantización agresiva no publicada en el repo.
- Opciones de despliegue: `transformers` con `device_map="auto"` (ejemplo oficial de la model card); vLLM, TGI, llama.cpp u Ollama no están documentados para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tonic/halo-ws-f-materialized-gemma4e2b` | 5,12 B | no disponible | MMLU 0,397 (n=300), ppl 1,2870 | Apache 2.0 | Hugging Face (443 descargas) |
| `google/gemma-4-E2B-it` (ancestro) | ~5,1 B | no disponible | MMLU 0,387 (n=300), ppl 1,2869 | Gemma Terms (según ancestro) | Hugging Face |
| `halo-wf-materialized-gemma4e2b` (W+F) | no disponible | no disponible | MMLU +0,026 vs ancestro, ppl ratio 0,8606 | no disponible | Hugging Face (colección EuskalQuant) |

Nota: el ancestro `google/gemma-4-E2B-it` se distribuye bajo los términos de Gemma, no Apache 2.0; conviene verificar la licencia aplicable al uso derivado. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: no está pensado para producción ni cuenta con benchmarks exhaustivos (solo MMLU n=300 y perplejidad).
- Riesgo de alucinación: heredado del ancestro; no hay evaluación específica de factualidad ni de seguridad.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de lo que herede el ancestro.
- Longitud de contexto no disponible: no se puede planificar uso con ventanas largas sin verificar contra la documentación del ancestro.
- Restricciones de licencia: el repo declara Apache 2.0, pero al derivar de un modelo Gemma conviene revisar los términos del ancestro antes de uso comercial.
- Caveat de producción: el checkpoint se ha materializado a partir de bits generados por un LLM; aunque la perplejidad y MMLU coinciden con el ancestro, no hay garantía de que todas las capas o cabezas se comporten de forma idéntica en tareas no evaluadas.
- Soporte de tool calling, agentes y multimodalidad no documentado en la model card; el pipeline image-text-to-text del Hub no viene acompañado de evaluación de visión.
- Tasa de descargas baja (443) y ausencia de likes: ecosistema mínimo, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-gemma4e2b
- Dataset de evaluación: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Colección EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Space EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Código y explainer (repositorio Halo): https://github.com/Josephrp/halo-1/tree/submission
- Explicación detallada: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Escritor F (LoRA): https://huggingface.co/Tonic/halo-ws-f-sft-gemma4e2b
