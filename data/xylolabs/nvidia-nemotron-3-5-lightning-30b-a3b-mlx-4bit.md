# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit es una cuantización en 4 bits para MLX (el framework de Apple Silicon) del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs. El modelo base es un transformer de tipo MoE (Mixture of Experts) con 30B parámetros totales y 3B activos por token, según la nomenclatura "30B-A3B", orientado a generación de texto y conversación.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 30B parámetros en ordenadores Mac con memoria unificada desde 36 GB, gracias a la cuantización mixta 4/6/8 bits con calibración OBS (Hessian-based) y a la decodificación especulativa MTP (Multi-Token Prediction) soportada en oMLX. El repositorio ocupa 20,3 GB y la cuantización se evaluó frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 en WikiText-2 y prosa reservada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `nemotron_h`), según tag del repositorio |
| Parametros totales | 30B (según nomenclatura del modelo base; no verificado) |
| Parametros activos | 3B (según nomenclatura "A3B"; no verificado) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit mixto (4-bit/6-bit/8-bit affine, group size 64, normas/escalas/sesgos en BF16); existe también versión MLX 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE identificada en los tags como `nemotron_h`, con 30B parámetros totales y 3B activos por token. La cuantización de Xylolabs emplea una estrategia mixta de 4, 6 y 8 bits con cuantización affine de grupo 64, manteniendo normas, escalas y sesgos en BF16, calibrada con OBS basado en Hessiano (Hessian OBS). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica destacable de esta publicación es la decodificación especulativa MTP (Multi-Token Prediction), habilitable mediante `mtp_enabled = true` en oMLX >= 0.8.6rc1, que acelera la generación aprovechando las cabezas de predicción multi-token del modelo. La model card reporta métricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,019470 y acuerdo top-1 del 94,25 % en WikiText-2, y KL de 0,019010 con top-1 del 94,65 % en prosa reservada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código: capacidades esperables de un modelo de 30B parámetros, aunque no se documentan benchmarks específicos en la información disponible.
- Decodificación especulativa MTP para acelerar la inferencia en oMLX.
- Ejecución nativa en Apple Silicon mediante MLX y `mlx-lm`.
- Soporte multilingüe: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno con hasta 32K tokens de contexto en un MacBook Pro de 36 GB de memoria unificada, sin depender de la nube ni de GPU dedicada.
- Generación de código en estaciones de trabajo Apple: con 3B parámetros activos por token, la inferencia es más rápida que un modelo denso de 30B, lo que lo hace adecuado para autocompletado y revisión de código en entornos de desarrollo sobre macOS.
- Procesamiento de documentos largos: la ventana de 32K permite resumir, extraer información y responder preguntas sobre contratos, informes o artículos extensos en local.
- Prototipado de aplicaciones de IA en Apple Silicon: integrable vía `mlx-lm` u oMLX para validar pipelines de generación de texto y agentes antes de pasar a producción en servidor.
- Investigación en cuantización: la publicación incluye métricas KL y top-1 frente a BF16, lo que la convierte en una referencia útil para estudiar el impacto de la cuantización mixta 4/6/8 bits en modelos MoE.
- Despliegue privado con requisitos de confidencialidad: al ejecutarse íntegramente en local, es apto para entornos donde los datos no pueden salir del dispositivo, como análisis de documentación interna o datos clínicos o legales.
- Evaluación comparativa de cuantizaciones: el par 4-bit (20,29 GB) y 8-bit (34,98 GB) del mismo autor permite medir el compromiso entre calidad y memoria en hardware concreto.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 20,29 GB | 0,019470 | 94,25 % | 0,019010 | 94,65 % |
| Xylolabs MLX 8-bit | 34,98 GB | 0,004752 | 97,17 % | 0,005568 | 97,06 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 36 GB en MacBook Pro para la versión 4-bit con contexto de 32K, según la tabla del autor.
- Configuraciones recomendadas por el autor: 48 GB (MacBook Pro / Mac mini), 64 GB (MacBook Pro / Mac Studio), 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra), todas con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; esta cuantización es específica de MLX para Apple Silicon. Para GPU NVIDIA habría que usar el modelo base BF16 o cuantizaciones GGUF/AWQ no incluidas en esta ficha.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y oMLX (>= 0.8.6rc1 para decodificación especulativa MTP con `mtp_enabled = true`).
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa MTP está pensada para reducir la latencia de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NVIDIA-Nemotron-3.5-Lightning-30B-A3B MLX 4-bit | 30B totales / 3B activos (no verificado) | 32K | MLX safetensors 4-bit mixto, 20,29 GB | other | Hugging Face (535 descargas) |
| Xylolabs NVIDIA-Nemotron-3.5-Lightning-30B-A3B MLX 8-bit | 30B totales / 3B activos (no verificado) | 32K | MLX safetensors 8-bit, 34,98 GB | other | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos (no verificado) | no disponible | safetensors BF16 | other | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 4-bit introduce pérdida de fidelidad: acuerdo top-1 del 94,25 % frente a BF16 en WikiText-2, lo que puede degradar tareas sensibles a la precisión como matemáticas o código.
- La licencia es "other" y hereda las condiciones del modelo base NVIDIA; es imprescindible revisar los términos originales antes de cualquier uso comercial.
- El modelo está pensado exclusivamente para MLX en Apple Silicon; no es directamente ejecutable en GPU NVIDIA ni en CPU x86 sin reconversión.
- La información sobre idiomas soportados, sesgos, riesgo de alucinación y capacidades de tool calling no está disponible en la model card.
- Los parámetros "30B totales / 3B activos" provienen de la nomenclatura del modelo base y no están verificados en el repositorio.
- El contexto máximo documentado es de 32K; no se especifica si el modelo base soporta ventanas mayores.
- Al ser una cuantización de terceros (Xylolabs), no cuenta con el respaldo oficial de NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Versión MLX 8-bit del mismo autor: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
