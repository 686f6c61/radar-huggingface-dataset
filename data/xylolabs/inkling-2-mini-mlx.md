# Xylolabs/Inkling-2-Mini-MLX

## Resumen

Inkling-2-Mini-MLX es una conversión cuantizada al formato MLX del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por Xylolabs. Se trata de una arquitectura denominada `inkling2_loop` con mezcla de expertos (MoE) y capacidades multimodales (incluye pesos de visión), distribuida en dos variantes de precisión mixta: `native` (19,59 GB) y `q8` (18,12 GB). El objetivo de esta conversión es permitir la ejecución eficiente del modelo en hardware Apple Silicon mediante el framework MLX.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada con precisión mixta NVFP4/MXFP8 para capas de expertos y cuantización afín de 8 bits para atención, embeddings y LM head, manteniendo una divergencia KL muy baja respecto a los pesos F32 (0,0022–0,0208 según el conjunto de evaluación). El repositorio no incluye el drafter MTP del modelo original.

El modelo está orientado a generación de texto en inglés (`en`), se distribuye bajo licencia Apache 2.0 y requiere una rama no fusionada de `mlx-lm` para su ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (MoE, con capas de visión) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (capas 0-19), MXFP8 (capas 20-23), bf16, 8-bit affine (group 64) en variante `q8` |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (sujeta además a Thinking Machines Lab Model Acceptable Use Policy) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) identificada como `inkling2_loop`, con 24 capas en las que las capas 0-19 usan cuantización NVFP4 y las capas 20-23 usan MXFP8 para los expertos. En la variante `q8`, la atención, los embeddings y el LM head se cuantizan a 8 bits afín con grupo 64, mientras que los pesos de visión se mantienen en bf16. El modelo base incluye un drafter MTP (multi-token prediction) que esta conversión no incorpora.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta publicación es la estrategia de cuantización mixta por capas, que reduce el tamaño del repositorio a 37,7 GB totales (19,59 GB en `native`, 18,12 GB en `q8`) manteniendo una fidelidad alta respecto a los pesos F32.

## Capacidades

- Generación de texto en inglés.
- Razonamiento y conversación multi-turno (evaluado sobre conjuntos de chat).
- Capacidades multimodales: el repositorio incluye pesos de visión en bf16, aunque no se detallan las tareas concretas soportadas.
- Ejecución en Apple Silicon mediante MLX.
- No se indica soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo puede ejecutarse con `mlx_lm.generate` en equipos con memoria unificada suficiente para alojar los 18,12–19,59 GB de pesos, lo que permite prototipado y desarrollo sin GPU dedicada.
- Evaluación de cuantización: investigadores pueden comparar las variantes `native` y `q8` frente a los pesos F32 usando las métricas de divergencia KL y acuerdo top-1 publicadas, para decidir el compromiso entre tamaño y fidelidad.
- Chat conversacional en inglés: el modelo ha sido evaluado sobre un conjunto de chat (40 chunks de 512 tokens) con acuerdo top-1 del 96,94–97,34 %, lo que lo hace adecuado para asistentes conversacionales en inglés en entornos locales.
- Generación de texto general: con una divergencia KL de 0,0022–0,0028 en WikiText-2 y texto retenido, es apto para tareas de continuación y generación de texto con calidad cercana a la del modelo en F32.
- Integración en pipelines de investigación con MLX: al estar empaquetado como librería `mlx`, puede incorporarse a flujos de experimentación en Python sobre macOS.
- Aplicaciones multimodales experimentales: la presencia de pesos de visión en bf16 permite explorar tareas de visión-lenguaje, aunque la model card no detalla las capacidades concretas.

## Benchmarks y rendimiento

Métricas de fidelidad frente a los pesos F32 en MLX (divergencia KL media y acuerdo top-1, chunks de 512 tokens):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs native (`native`) | 19,59 GB | 0,0025 | 97,86 % | 0,0190 | 97,34 % | 0,0022 | 98,08 % |
| Xylolabs Q8 (`q8`) | 18,12 GB | 0,0028 | 97,69 % | 0,0208 | 96,94 % | 0,0027 | 98,05 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 18,12 GB para la variante `q8` y 19,59 GB para `native`, más el overhead de ejecución de MLX.
- Hardware recomendado: equipos Apple Silicon con memoria unificada de 24 GB o superior (por ejemplo, Mac con M2/M3/M4 Pro o Max de 24–32 GB o más).
- No está pensado para GPU NVIDIA/AMD: el formato es MLX y requiere el framework de Apple.
- Despliegue: `mlx-lm` instalado desde la rama `inkling2-mini` del PR 2086 (no fusionado), más `hf download` para obtener los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX (`native`/`q8`) | no disponible (MoE) | no disponible | MLX safetensors | Apache 2.0 | Cuantización mixta NVFP4/MXFP8; sin drafter MTP |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | safetensors | Apache 2.0 | Modelo original, incluye drafter MTP |
| Otros modelos MoE comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparar |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se documenta multilingüismo.
- La arquitectura `inkling2_loop` requiere una rama no fusionada de `mlx-lm` (PR 2086), lo que implica riesgo de cambios de API y menor estabilidad en producción.
- El repositorio no incluye el drafter MTP del modelo base, por lo que no se puede aprovechar la decodificación especulativa original.
- La licencia Apache 2.0 se complementa con la Thinking Machines Lab Model Acceptable Use Policy, que restringe ciertos usos derivados; es necesario revisarla antes de un despliegue comercial.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos no documentados.
- La cuantización introduce una divergencia no nula respecto a F32 (KL hasta 0,0208 en chat para `q8`), relevante en tareas sensibles a la precisión.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su soporte en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2086
- Rama de instalación: https://github.com/jundot/mlx-lm/tree/inkling2-mini
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
