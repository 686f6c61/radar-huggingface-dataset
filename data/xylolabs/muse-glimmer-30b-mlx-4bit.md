# Xylolabs/Muse-Glimmer-30B-MLX-4bit

## Resumen

Muse-Glimmer-30B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo base meta-models/Muse-Glimmer-30B, publicada por Xylolabs para ejecución en Apple Silicon mediante la librería mlx-lm. El problema que resuelve es el de permitir inferencia local de un modelo de 30.000 millones de parámetros en equipos con memoria unificada limitada, reduciendo el peso del repositorio a 16,1 GB frente a los 29,6 GB de la variante de 8 bits del mismo autor.

La cuantización emplea una mezcla de precisión 4-bit/6-bit/8-bit con cuantización affine y grupo de 64, manteniendo normas, escalas y sesgos en BF16, técnica que el autor denomina OBS. Frente a la referencia en BF16, la variante de 4 bits presenta una divergencia KL media de 0,019384 en WikiText-2 y una tasa de acuerdo top-1 del 94,56 %, lo que la sitúa como una opción viable para despliegues locales con pérdida controlada de calidad.

El modelo se distribuye bajo licencia Apache 2.0, con pipeline de generación de texto y orientación conversacional, y está pensado para su uso con la librería MLX en macOS. Los idiomas soportados y los detalles de arquitectura del modelo base no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base meta-models/Muse-Glimmer-30B) |
| Parametros totales | no disponible (el identificador indica 30B, no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixed affine, grupo g=64, BF16 en normas, escalas y sesgos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base meta-models/Muse-Glimmer-30B: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de capas, cabezas de atención o dimensión de las representaciones. Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF, DPO u otro ajuste por refuerzo.

La innovación técnica documentada reside en el proceso de cuantización realizado por Xylolabs. La variante de 4 bits utiliza una asignación mixta de precisión (4, 6 y 8 bits) con cuantización affine y tamaño de grupo 64, dejando normas, escalas y sesgos en BF16. El autor reporta la divergencia KL media y el acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, métricas que permiten evaluar la degradación introducida por la cuantización. Se publica además una variante de 8 bits de 29,6 GB con métricas de referencia.

## Capacidades

- Generación de texto y uso conversacional, según el pipeline declarado (text-generation, conversational).
- No se documenta soporte explícito de tool calling o function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.
- Ejecución nativa en Apple Silicon mediante MLX y mlx-lm.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: la cuantización de 4 bits reduce el peso a 16,1 GB, lo que permite ejecutar un modelo de 30B en equipos con memoria unificada de 24-32 GB mediante mlx_lm.generate.
- Prototipado de asistentes conversacionales en escritorio: el pipeline conversacional y la integración con mlx-lm permiten levantar un chat local sin infraestructura de servidor.
- Evaluación comparativa de cuantizaciones: las métricas de divergencia KL y acuerdo top-1 frente a BF16 permiten a investigadores medir el impacto de la cuantización en sus propios conjuntos de datos.
- Generación de texto en entornos sin conexión: al ejecutarse localmente con MLX, el modelo es apto para flujos de trabajo con requisitos de privacidad o sin acceso a red.
- Desarrollo de agentes de codificación con MLX: la model card incluye un prompt de arranque pensado para agentes de codificación que ejecutan el modelo con mlx-lm.
- Experimentación académica con modelos cuantizados: la disponibilidad de pesos safetensors en formato MLX facilita reproducir las mediciones de precisión publicadas (WikiText-2 y prosa reservada).

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 16,07 GB | 0,019384 | 94,56 % | 0,019767 | 94,45 % |
| Xylolabs MLX 8-bit | 29,6 GB | 0,001147 | 98,63 % | 0,001155 | 98,68 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 16,1 GB en disco; se requiere memoria unificada suficiente para los pesos más la caché KV, que no está cuantificada en la información disponible.
- GPU recomendadas: Apple Silicon (series M) con memoria unificada de al menos 24 GB, preferiblemente 32 GB o superior para contexto largo.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no está diseñado para GPU NVIDIA, ya que el formato es MLX.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate), con guía de ejecución en el Model Zoo de Xylolabs.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Licencia | Notas |
|---|---:|---|---|---|
| Xylolabs/Muse-Glimmer-30B-MLX-4bit | 16,07 GB | MLX safetensors | Apache 2.0 | Objeto de esta ficha; KL 0,019384 |
| Xylolabs/Muse-Glimmer-30B-MLX-8bit | 29,6 GB | MLX safetensors | Apache 2.0 | Misma familia; KL 0,001147 |
| meta-models/Muse-Glimmer-30B | no disponible | no disponible | no disponible | Modelo base en BF16 |

No se dispone de información sobre otros modelos comparables de la misma categoría en el material proporcionado.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce una divergencia KL media de 0,019384 y reduce el acuerdo top-1 al 94,56 % frente a BF16, por lo que puede degradar tareas sensibles a la precisión.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento en dominios específicos.
- Riesgo de alucinación: no documentado en la información disponible.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar el rendimiento multilingüe o en contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene licencia no documentada en la información disponible, por lo que conviene verificar la licencia de meta-models/Muse-Glimmer-30B antes de un despliegue comercial.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPU NVIDIA ni en servidores x86 convencionales sin conversión.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante de 8 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-30b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit/blob/main/BENCHMARKS.md
