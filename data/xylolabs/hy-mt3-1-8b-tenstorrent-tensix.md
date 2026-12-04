# Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix

## Resumen

Hy-MT3-1.8B-Tenstorrent-Tensix es una versión cuantizada del modelo base tencent/Hy-MT3-1.8B, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix mediante el stack TT-Metal y TT-NN. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: pesos en safetensors BF16 cuyas matrices lineales cuantizadas encajan de forma bit-exacta en la rejilla de bloque flotante `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, de modo que TT-NN los empaqueta sin pérdida adicional de cuantización.

El repositorio ofrece dos carpetas con distintos compromisos de precisión y tamaño: `bfp4/` (MLP y expertos en bfloat4_b, atención en bfloat8_b, normas y embeddings en bf16) con 1,531 GB empaquetados, y `bfp8/` (capas lineales del decodificador en bfloat8_b) con 2,135 GB. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de 1,8B parámetros en hardware Tenstorrent (por ejemplo, tarjetas Grayskull o Wormhole) sin necesidad de GPU NVIDIA, con métricas de fidelidad frente a BF16 publicadas por el autor (KL medio y top-1). El repo ocupa 7,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de tencent/Hy-MT3-1.8B; no se detalla en la model card) |
| Parametros totales | 1,8B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b (block-floating-point), bf16 para normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 con matrices lineales en rejilla bfloat4_b / bfloat8_b) |

## Arquitectura y entrenamiento

El modelo base es tencent/Hy-MT3-1.8B, del que esta publicación es una cuantización (relación `base_model_relation: quantized`, commit `3e6f986e`). La model card no describe la arquitectura interna del modelo original (número de capas, cabezas, tipo de atención, composición del dataset de entrenamiento ni si hubo RLHF o DPO), por lo que esos datos deben consultarse en la ficha del modelo base.

La innovación técnica de esta publicación reside en el proceso de cuantización: según el autor, se aplicó GPTQ con estimador OBS basado en Hessiano y descenso por coordenadas para calibrar los pesos, de forma que las matrices cuantizadas caen exactamente sobre la rejilla de bloque flotante de TT-NN. Esto evita la cuantización adicional que TT-NN aplicaría por defecto y preserva la fidelidad respecto a BF16. El autor publica métricas de divergencia: para `bfp4/`, KL medio de 0,090841 y top-1 del 84,73 %; para `bfp8/`, KL medio de 0,001485 y top-1 del 97,98 %.

## Capacidades

- Generación de texto: pipeline declarado `text-generation`, heredado del modelo base.
- Capacidades específicas del modelo base (razonamiento, código, matemáticas, visión, tool calling, agentes, multilingüismo): no disponibles en la información proporcionada; deben verificarse en la ficha de tencent/Hy-MT3-1.8B.
- Ejecución en hardware Tenstorrent Tensix mediante TT-NN (`ttnn.bfloat4_b` / `ttnn.bfloat8_b`) y las herramientas tensix-bfp-gptq y tensix-runner.
- Carga directa con `transformers` de los safetensors publicados.
- Dos perfiles de precisión seleccionables según el compromiso entre huella de memoria y fidelidad (bfp4 frente a bfp8).

## Casos de uso

- Despliegue en aceleradores Tenstorrent: ejecutar un modelo de 1,8B en tarjetas Grayskull o Wormhole usando TT-Metal, sin depender de CUDA ni de GPUs NVIDIA, aprovechando el empaquetado nativo bfloat4_b/bfloat8_b.
- Inferencia de bajo consumo en el borde: la carpeta `bfp4/` ocupa 1,531 GB empaquetados, lo que permite alojar el modelo en memorias limitadas de aceleradores o sistemas embebidos con presupuesto de memoria ajustado.
- Evaluación de fidelidad de cuantización: usar las métricas KL y top-1 publicadas para decidir entre `bfp4/` y `bfp8/` según la tolerancia a degradación en una aplicación concreta (por ejemplo, generación creativa frente a extracción de datos estructurados).
- Prototipado de pipelines de generación de texto en entornos de investigación con hardware Tenstorrent, cargando los pesos con `transformers` para validar comportamiento antes de portar a TT-NN.
- Integración en flujos de traducción o generación asistida si el modelo base Hy-MT3 demuestra capacidades multilingües adecuadas (no verificadas en esta ficha).
- Comparación de stacks de cuantización: servir como referencia reproducible para medir el impacto de bfloat4_b frente a bfloat8_b en tareas de generación con el mismo modelo base.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio a BF16 | Top-1 |
|---|---|---:|---:|---:|
| `bfp4/` | MLP/expertos bfloat4_b, atención bfloat8_b, normas/embeddings bf16 | 1,531 | 0,090841 | 84,73 % |
| `bfp8/` | Capas lineales del decodificador bfloat8_b, normas/embeddings bf16 | 2,135 | 0,001485 | 97,98 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria del acelerador: al menos 1,531 GB para `bfp4/` y 2,135 GB para `bfp8/`, según los tamaños empaquetados declarados; el repo completo ocupa 7,2 GB.
- Hardware objetivo: aceleradores Tenstorrent Tensix (Grayskull, Wormhole) con soporte de `ttnn.bfloat4_b` y `ttnn.bfloat8_b` a través de TT-Metal y TT-NN.
- GPU consumer: no se documenta soporte específico; los safetensors pueden cargarse con `transformers`, pero la ventaja de empaquetado solo se materializa en TT-NN.
- Opciones de despliegue: TT-NN con tensix-bfp-gptq y tensix-runner; carga directa con `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-Tenstorrent-Tensix (esta ficha) | 1,8B | no disponible | bfloat4_b / bfloat8_b | apache-2.0 | Tenstorrent Tensix |
| tencent/Hy-MT3-1.8B (base) | 1,8B | no disponible | BF16 | no disponible en esta ficha | GPU convencional |
| Otras cuantizaciones del mismo base (p. ej. GGUF/AWQ) | 1,8B | no disponible | variable | según autor | CPU/GPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La carpeta `bfp4/` degrada la fidelidad de forma notable: top-1 del 84,73 % y KL medio de 0,090841 frente a BF16; no es adecuada para tareas que exijan precisión alta.
- El modelo está pensado para hardware Tenstorrent; fuera de TT-NN se pierde la ventaja de empaquetado bit-exacto y el rendimiento puede no ser representativo.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base en esta ficha; deben consultarse en la model card de tencent/Hy-MT3-1.8B.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse por separado.
- El repositorio no registra descargas ni likes, y la model card es mínima: no hay garantías de mantenimiento ni de soporte.
- No se especifican requisitos de versión de TT-Metal, TT-NN ni de las herramientas tensix-bfp-gptq/tensix-runner.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
