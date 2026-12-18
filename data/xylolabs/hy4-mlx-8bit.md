# Xylolabs/Hy4-MLX-8bit

## Resumen

Hy4 MLX 8-bit es una conversión cuantizada a 8 bits del modelo Hy4 de Tencent (770.000 millones de parámetros totales, 49.000 millones activos), empaquetada en formato MLX y safetensors para su uso con la librería `mlx-lm` en hardware Apple Silicon. La ficha corresponde a la variante publicada por Xylolabs, que además incluye la torre de visión y el borrador DFly2 como ficheros separados para decodificación especulativa.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidades de generación de texto, conversación y visión, entrenado para inglés y chino. Esta versión 8-bit ocupa 828,681 GB en el repositorio y mantiene una divergencia KL frente a BF16 de 0,038634 en WikiText-2, con un 94,118 % de acuerdo top-1, lo que la sitúa como una opción de alta fidelidad numérica dentro de las conversiones MLX disponibles.

Es relevante ahora porque permite ejecutar un modelo MoE de escala de cientos de miles de millones de parámetros en Macs con memoria unificada, algo inviable con las versiones en punto flotante completa, y porque la inclusión del borrador DFly2 habilita decodificación especulativa para reducir la latencia de generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parámetros totales | 770.000 millones (según model card) |
| Parámetros activos | 49.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit (MLX); existe versión 4-bit del mismo autor |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | safetensors (formato MLX) |
| Librería | mlx-lm (versión recomendada 0.32.2) |
| Tamaño del repositorio | 828,681 GB |
| Componentes adicionales | torre de visión y borrador DFly2 en ficheros separados |

## Arquitectura y entrenamiento

El modelo base Hy4 emplea una arquitectura Mixture of Experts con 770.000 millones de parámetros totales y 49.000 millones activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamaño. La conversión de Xylolabs mantiene la estructura MoE y aplica cuantización de 8 bits sobre los pesos, preservando el grafo de la arquitectura original mediante código personalizado (`hy_v4.py`) que reutiliza implementaciones de Transformers y mlx-lm.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta conversión es la separación de la torre de visión y del borrador DFly2 en ficheros independientes, lo que permite activar decodificación especulativa con `speculative_v4.stream_generate` y medir estadísticas de aceptación mediante `SpecStats`.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento y respuesta a instrucciones (pipeline `text-generation`, tag `conversational`).
- Capacidades de visión mediante la torre de visión incluida como fichero separado.
- Decodificación especulativa mediante el borrador DFly2, con API de streaming y estadísticas de aceptación.
- Ejecución local en Apple Silicon mediante `mlx-lm` en modo generación, chat y servidor.
- Soporte de código personalizado (`--trust-remote-code`) para cargar la arquitectura MoE.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno en inglés y chino ejecutándose íntegramente en memoria unificada de Apple Silicon, sin depender de servicios en la nube, gracias a la cuantización 8-bit que reduce el peso a 828,681 GB.
- Servidor de inferencia privado: `mlx_lm.server` expone una API compatible con el flujo de `mlx-lm`, adecuada para desplegar un endpoint interno de generación de texto en una estación de trabajo con memoria unificada suficiente.
- Generación de texto de alta fidelidad: con una divergencia KL de 0,038634 frente a BF16 en WikiText-2 y un 94,118 % de acuerdo top-1, la variante 8-bit es adecuada para tareas donde la fidelidad numérica respecto al modelo original es prioritaria sobre el ahorro de memoria.
- Aceleración de inferencia con decodificación especulativa: el borrador DFly2 permite generar varios tokens por paso del modelo principal, reduciendo la latencia en aplicaciones interactivas de chat o streaming.
- Procesamiento de imágenes con descripción textual: la torre de visión separada permite combinar entrada visual con generación de texto en inglés o chino para tareas de captioning o respuesta visual.
- Evaluación y benchmarking de cuantizaciones: el repositorio incluye métricas de KL y top-1 frente a BF16, lo que facilita comparar la pérdida de calidad de la cuantización 8-bit frente a la 4-bit del mismo autor en pipelines de investigación.

## Benchmarks y rendimiento

Métricas de fidelidad frente a BF16 publicadas en la model card:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 828,681 GB | 0,038634 | 94,118 % | 0,119845 | 93,565 % | 0,016506 | 96,088 % |
| Xylolabs MLX 4-bit | 456,629788217 GB | 0,1425278112316929 | 88,54901960784314 % | 0,19301077975582598 | 90,1256913021619 % | 0,06618458081589519 | 92,36274509803921 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 828,681 GB en 8-bit, por lo que se requiere un equipo con al menos esa cantidad de memoria unificada más margen para el contexto y las activaciones; no se especifica el margen exacto.
- Hardware objetivo: Apple Silicon con memoria unificada de gran capacidad (Mac Studio o Mac Pro con configuración de memoria elevada); no se documentan GPU NVIDIA compatibles con `mlx-lm`.
- No cabe en GPU de consumo convencionales (RTX 4090, 24 GB) ni en GPUs de centro de datos individuales de 80 GB, dado el tamaño del repositorio.
- Opciones de despliegue: `mlx-lm` 0.32.2 en modo generación (`mlx_lm.generate`), chat (`mlx_lm.chat`) y servidor (`mlx_lm.server`), siempre con `--trust-remote-code`.
- Decodificación especulativa opcional con el borrador DFly2 mediante `dfly_v4.load_drafter` y `speculative_v4.stream_generate`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Tamaño en disco |
|---|---|---|---|---|---|
| Xylolabs Hy4 MLX 8-bit | 770B totales / 49B activos | 8-bit MLX | no disponible | tencent-hy-license | 828,681 GB |
| Xylolabs Hy4 MLX 4-bit | 770B totales / 49B activos | 4-bit MLX | no disponible | tencent-hy-license | 456,629788217 GB |
| tencent/Hy4 (base) | 770B totales / 49B activos | BF16 | no disponible | tencent-hy-license | no disponible |

La comparativa directa con modelos de otros autores de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- La licencia Tencent Hy License, Version 1.0 es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el fichero `LICENSE` antes de desplegar en producción.
- Requiere `--trust-remote-code`, lo que implica ejecutar código Python personalizado (`hy_v4.py`) no auditado por el usuario.
- El tamaño de 828,681 GB restringe el despliegue a equipos con memoria unificada muy elevada; no es viable en GPUs de consumo.
- La torre de visión y el borrador DFly2 se distribuyen como ficheros separados, por lo que las capacidades visuales y la decodificación especulativa requieren pasos de carga adicionales.
- La cuantización 8-bit introduce una divergencia medible frente a BF16 (KL de 0,038634 en WikiText-2 y 0,119845 en Chat), que puede afectar a tareas sensibles a la precisión numérica.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar cargas de trabajo con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Versión 4-bit: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Benchmarks detallados: BENCHMARKS.md (en el repositorio del modelo)
