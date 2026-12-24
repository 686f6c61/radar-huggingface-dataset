# Xylolabs/Cosmos3-Nano-Text-MLX-4bit

## Resumen

Cosmos3-Nano-Text-MLX-4bit es una cuantización a 4 bits del modelo de texto nvidia/Cosmos3-Nano, publicada por Xylolabs para ejecutarse en Apple Silicon mediante la librería MLX (ml-explore/mlx-lm). El modelo base pertenece a la familia Cosmos3-Nano de NVIDIA, etiquetada como qwen3 (arquitectura transformer al estilo de la familia Qwen3), y esta versión concreta es una conversión cuantizada optimizada para hardware Apple con memoria unificada.

El interés de esta ficha radica en que ofrece un punto de entrada de bajo consumo de memoria (4,72 GB en disco) para ejecutar inferencia de texto generativa en MacBook Air, Mac mini y Mac Studio con solo 16 GB de memoria unificada, manteniendo una longitud de contexto declarada de 32K tokens. El autor la presenta como pareja de la variante de 8 bits (8,7 GB), permitiendo elegir entre tamaño y fidelidad.

La model card no proporciona documentación sobre datos de entrenamiento, idiomas ni licencias concretas más allá de la etiqueta "other", por lo que la ficha se limita a los datos verificables disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3, modelo base nvidia/Cosmos3-Nano) |
| Parámetros totales | No disponible (el recuento no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | No disponible (no se declara si es MoE) |
| Longitud de contexto | 32K tokens (según tabla de hardware del autor) |
| Tipos de cuantización | 4-bit mixta (4/6/8 bits) con affine group size 64 y normas, escalas y sesgos en BF16; existe variante 8-bit separada |
| Idiomas soportados | No disponible |
| Licencia | other (se remite a la del modelo base; sin detalle en la ficha) |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es nvidia/Cosmos3-Nano, etiquetado en el repositorio con la familia qwen3, lo que sugiere un transformer decoder-only con atención causal estándar. Esta versión concreta es una cuantización post-entrenamiento realizada por Xylolabs bajo el formato MLX, con una mezcla de precisión por capas (4, 6 y 8 bits) y group size de 64, manteniendo normas, escalas y sesgos en BF16. La técnica se denomina en la tabla "MLX 4-bit OBS".

No hay información sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO o innovaciones técnicas del modelo base en la información disponible. La cuantización se evalúa frente a la referencia BF16 mediante divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada: 0,023283 de KL y 92,75% de top-1 en WikiText-2, y 0,019598 de KL y 93,70% de top-1 en el conjunto reservado. La variante 8-bit del mismo autor alcanza 0,00139 de KL y 98,08% de top-1 en WikiText-2.

## Capacidades

- Generación de texto en pipeline text-generation, con orientación conversacional según los tags del repositorio (conversational).
- Razonamiento conversacional multi-turno posible con el contexto declarado de 32K tokens.
- Dimensionamiento compatible con ejecución local en Apple Silicon mediante mlx_lm.generate.
- No se documentan de forma explícita capacidades de visión, audio, tool calling, function calling, agentes, matemáticas o código en la información proporcionada.
- Capacidades multilingües no especificadas.
- Sin modo thinking documentado en la ficha.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar un chatbot multi-turno en MacBook Air con 16 GB de memoria unificada usando mlx_lm, aprovechando los 32K tokens de contexto y el tamaño de 4,72 GB del repositorio.
- Resumen de documentos largos en local: procesar artículos, actas o informes de hasta 32K tokens sin subir datos a la nube, adecuado por el contexto amplio y el bajo requisito de memoria.
- Prototipado de aplicaciones de texto en Apple Silicon: usar la variante 4-bit como modelo de desarrollo rápido y la 8-bit como referencia de mayor fidelidad en la misma máquina, comparando divergencia KL según la tabla del autor.
- Investigación sobre cuantización: servir de caso de estudio reproducible con métricas KL y top-1 frente a BF16 reportadas en WikiText-2 y un conjunto reservado.
- Despliegue en estaciones de trabajo de desarrollador con Mac Studio: ejecutar el modelo con contexto completo de 32K en máquinas de 48 GB o más sin GPU discreta.
- Integración en pipelines experimentales de generación de texto mediante la API de ml-lm, aprovechando que los pesos están en safetensors y con librería mlx.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización respecto a la referencia BF16, publicados por el autor:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 4,72 GB | 0,023283 | 92,75% | 0,019598 | 93,70% |
| Xylolabs MLX 8-bit | 8,7 GB | 0,001394 | 98,08% | 0,001197 | 98,31% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 16 GB en MacBook Air o Mac mini, según la tabla del autor, con contexto de 32K.
- Configuraciones recomendadas: MacBook Pro y Mac mini de 24, 36 o 48 GB; MacBook Pro y Mac Studio de 64 GB; Mac Studio de 128 GB y Mac Studio Ultra de 256 GB.
- Tamaño en disco del repositorio: 4,7 GB (variante 4-bit); la 8-bit ocupa 8,7 GB.
- No está diseñado para GPU NVIDIA discretas: la librería objetivo es MLX, orientada a Apple Silicon.
- Opciones de despliegue: mlx_lm (ml-explore/mlx-lm) y la plataforma Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Contexto | Fidelidad | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-MLX-4bit | 4-bit mixta affine g=64 | 4,72 GB | 32K | KL 0,0233 / top-1 92,75% (WikiText-2) | other | Hugging Face |
| Xylolabs/Cosmos3-Nano-Text-MLX-8bit | 8-bit | 8,7 GB | 32K | KL 0,00139 / top-1 98,08% (WikiText-2) | other | Hugging Face |
| nvidia/Cosmos3-Nano | BF16 (referencia) | No disponible | No disponible | Referencia | No disponible | Hugging Face |

No hay información sobre otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- La cuantización 4-bit introduce pérdida apreciable de fidelidad frente a BF16: KL de 0,023 frente a 0,0014 en la variante 8-bit, con caída de top-1 de 98,08% a 92,75% en WikiText-2.
- Licencia "other": no se detallan los términos ni las restricciones de uso comercial en la ficha; deben consultarse los del modelo base nvidia/Cosmos3-Nano.
- Idiomas soportados no especificados; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación no medido en la documentación disponible.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño real del modelo a partir del tamaño de los pesos.
- Requiere hardware Apple Silicon y la librería MLX; no es directamente ejecutable en CUDA ni en formatos como GGUF.
- Solo se han publicado métricas de fidelidad de cuantización (KL y top-1), no benchmarks de capacidad (razonamiento, código, matemáticas).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Variante 8-bit: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-text-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor usado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (relativo al repo): ./BENCHMARKS.md
