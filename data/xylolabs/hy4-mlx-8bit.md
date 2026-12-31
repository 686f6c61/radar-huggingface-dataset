# Xylolabs/Hy4-MLX-8bit

## Resumen

Hy4-MLX-8bit es una cuantización a 8 bits del modelo multimodal tencent/Hy4, realizada por Xylolabs y distribuida en formato MLX para su ejecución con `mlx-lm` en hardware Apple Silicon. El modelo base es un Mixture-of-Experts (MoE) de 770.000 millones de parámetros totales con 49.000 millones activos por token, capaz de procesar entradas de imagen y texto y generar respuestas conversacionales en inglés y chino.

La conversión incluye únicamente el generador de texto; la torre de visión y el drafter DFly2 (utilizable para decodificación especulativa) se distribuyen como ficheros separados dentro del mismo repositorio. El repositorio ocupa 828,68 GB, lo que refleja el tamaño de un MoE de 770B cuantizado a 8 bits, y se publica bajo la licencia Tencent Hy License 1.0.

Es relevante porque permite ejecutar localmente, sobre chips Apple Silicon, un modelo de escala frontera con cuantización de precisión intermedia que, según los datos del propio autor, mantiene un 94,12 % de acuerdo top-1 con BF16 en WikiText-2. Además, la disponibilidad de un drafter DFly2 compatible facilita acelerar la generación mediante decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); modelo base tencent/Hy4, con torre de vision separada |
| Parametros totales | 770B (segun la model card del modelo base) |
| Parametros activos | 49B (segun la model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Punto flotante de 8 bits; conversion realizada con el pipeline propio de Xylolabs (tensix-bfp-gptq) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (identificador `other` / `tencent-hy-license`) |
| Formato de pesos | Safetensors en formato MLX (requiere `mlx-lm` y `--trust-remote-code`); vision tower y drafter DFly2 en ficheros separados |

## Arquitectura y entrenamiento

El modelo es una cuantización de tencent/Hy4, un Mixture-of-Experts de 770B parámetros totales y 49B activos. El repositorio contiene la conversión a MLX del generador de texto, con el fichero `hy_v4.py` que implementa la arquitectura en `mlx-lm` (incluye código de Transformers y de mlx-lm, segun las notas de licencia). Se distribuyen además dos componentes separados: la torre de visión, necesaria para el pipeline `image-text-to-text`, y el drafter `dfly` (DFly2), que habilita decodificación especulativa a través del módulo `speculative_v4` incluido en el repositorio.

La cuantización se ha realizado a 8 bits mediante herramientas de Xylolabs (`tensix-bfp-gptq`). La model card documenta la fidelidad frente a BF16: en WikiText-2, KL de 0,03863 y 94,12 % de acuerdo top-1; en un conjunto de chat, KL de 0,11985 y 93,57 % top-1; en un conjunto held-out, KL de 0,01651 y 96,09 % top-1. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, con el modo chat de `mlx-lm`.
- Comprensión de imagen junto con texto (pipeline `image-text-to-text`), mediante la torre de visión suministrada como archivo separado.
- Generación acelerada mediante decodificación especulativa con el drafter DFly2 incluido.
- Soporte multilingüe limitado a inglés y chino.
- No hay información disponible sobre soporte de tool calling, razonamiento multi-paso orientado a agentes, matemáticas, código o modo de razonamiento explícito.
- Servidor HTTP local mediante `mlx_lm.server` para integrar el modelo en aplicaciones.

## Casos de uso

- Inferencia local en Apple Silicon: con `mlx-lm` y `--trust-remote-code` se puede servir el modelo en una máquina con chip Apple de gama alta (Ultra con memoria unificada muy amplia), evitando dependencias de GPU NVIDIA y de servicios en la nube.
- Asistentes conversacionales en inglés y chino: el repositorio expone `mlx_lm.chat` y `mlx_lm.server`, por lo que puede montarse un endpoint compatible con el formato de chat de mlx-lm para aplicaciones de preguntas y respuestas o soporte interno.
- Análisis de documentos con imágenes: al incluir la torre de visión y declarar el pipeline `image-text-to-text`, es apto para tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados y diálogo sobre imágenes.
- Evaluación de cuantizaciones: los datos de KL y acuerdo top-1 frente a BF16 (por ejemplo, 94,12 % top-1 en WikiText-2 a 8 bits frente a 88,55 % a 4 bits) lo convierten en una referencia práctica para estudiar el compromiso entre tamaño y fidelidad en MoEs de gran escala.
- Prototipado de decodificación especulativa: el drafter DFly2 y el módulo `speculative_v4` permiten medir la ganancia de throughput de la decodificación especulativa sobre un modelo real de 770B en MLX.
- Integración en flujos de agentes de código: la model card propone un prompt listo para que un agente de programación instale y ejecute el modelo en `mlx-lm`, lo que resulta útil para entornos de desarrollo reproducibles.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantización frente a BF16 publicados en la model card:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 828,68 GB | 0,03863 | 94,12 % | 0,11985 | 93,57 % | 0,01651 | 96,09 % |
| Xylolabs MLX 4-bit | 456,63 GB | 0,14253 | 88,55 % | 0,19301 | 90,13 % | 0,06619 | 92,36 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card remite a un fichero `BENCHMARKS.md` del repositorio para datos adicionales.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 828,68 GB; la carga completa del modelo exige una cantidad de memoria unificada del mismo orden (más margen para la caché KV), por lo que no cabe en equipos Apple convencionales.
- Hardware objetivo: chips Apple Silicon con memoria unificada muy elevada (gama Mac Studio / Mac Pro con chip Ultra). No está destinado a GPUs NVIDIA, ya que los pesos están en formato MLX.
- Inferencia en GPU de consumo: no es viable para el modelo completo (el tamaño de pesos supera con holgura la VRAM de cualquier GPU de consumo).
- Opciones de despliegue: `mlx-lm` 0.32.2 como librería; `mlx_lm.generate`, `mlx_lm.chat` y `mlx_lm.server`; decodificación especulativa con el drafter DFly2.
- Latencia y throughput: no disponible; la model card no publica cifras y apunta a métricas adicionales en `BENCHMARKS.md`.
- La torre de visión y el drafter DFly2 se cargan como ficheros separados, lo que añade requisitos de memoria adicionales si se usan ambos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy4-MLX-8bit | 770B totales / 49B activos | no disponible | Tencent Hy License 1.0 | MLX, 828,68 GB | 8 bits; 94,12 % top-1 en WikiText-2 frente a BF16 |
| Xylolabs/Hy4-MLX-4bit | 770B totales / 49B activos | no disponible | Tencent Hy License 1.0 | MLX, 456,63 GB | 4 bits; 88,55 % top-1 en WikiText-2; menos memoria, más deriva |
| tencent/Hy4 (BF16) | 770B totales / 49B activos | no disponible | Tencent Hy License 1.0 | Pesos originales | Referencia de precisión frente a la cual se mide la cuantización |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos MoE de categoría similar.

## Limitaciones y advertencias

- Licencia Tencent Hy License 1.0: es una licencia propia con condiciones adicionales; debe revisarse antes de cualquier uso comercial.
- Idiomas: solo inglés y chino; no hay soporte declarado de castellano.
- Formato MLX: la ejecución requiere `mlx-lm` y `--trust-remote-code`, lo que implica ejecutar código del repositorio (`hy_v4.py`); conviene auditar ese código antes de desplegarlo en producción.
- La cuantización a 8 bits introduce deriva respecto a BF16, especialmente en el conjunto de chat (KL 0,11985, top-1 93,57 %), mayor que en los conjuntos de texto y held-out.
- Se desconocen sesgos, tasa de alucinación y comportamiento en contextos largos, ya que no hay información publicada al respecto en la información disponible.
- El tamaño de pesos (828,68 GB) hace inviable su uso fuera de equipos con memoria unificada muy alta, lo que limita su despliegue a un conjunto reducido de máquinas.
- El pipeline declarado es `image-text-to-text`, pero el repositorio separa la torre de visión; un uso solo de texto puede no requerirla, aunque la documentación disponible no detalla el procedimiento de carga.
- Los datos de fidelidad son autoinformados por Xylolabs y remiten a ficheros del repositorio no incluidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Variante 4 bits: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/hy4-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` (en el repositorio de Hugging Face)
- Licencia: `LICENSE` (en el repositorio de Hugging Face)
