# Xylolabs/Hy4-MLX-4bit

## Resumen

Hy4 MLX 4-bit es una cuantización a 4 bits en formato MLX del modelo base tencent/Hy4, desarrollada por Xylolabs y publicada en Hugging Face. El modelo original es un transformer de arquitectura MoE (mixture of experts) con 770.000 millones de parámetros totales y 49.000 millones activos, orientado a generación de texto conversacional en inglés y chino. Esta versión convierte los pesos para su ejecución con la librería `mlx-lm` en hardware Apple Silicon, e incluye la torre de visión y un drafter DFly2 como ficheros separados para decodificación especulativa.

La relevancia de esta ficha radica en que permite ejecutar un MoE de escala extrema en equipos con memoria unificada de Apple, algo inviable con cuantizaciones estándar. El repositorio ocupa 456,63 GB, por lo que el despliegue real exige estaciones de trabajo con memoria unificada muy alta (Mac Studio o Mac Pro con 512 GB o más). La cuantización 4-bit mantiene una divergencia KL media frente a BF16 de 0,142 en WikiText-2 y una tasa de coincidencia top-1 del 88,55 %, según los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 770.000 millones (770B) |
| Parametros activos | 49.000 millones (49B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other") |
| Formato de pesos | safetensors (MLX), con torre de vision y drafter DFly2 en ficheros separados |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4 emplea una arquitectura de mezcla de expertos con 770B de parámetros totales y 49B activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso de tamaño equivalente. Esta versión de Xylolabs no modifica la arquitectura: convierte los pesos a MLX y los cuantiza a 4 bits, manteniendo el código de `hy_v4.py` derivado de Transformers y `mlx-lm` (con sus avisos de licencia en `ORIGINS.md`).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Sí se documenta la existencia de un drafter DFly2 para decodificación especulativa, que acelera la generación al proponer tokens que el modelo principal verifica en paralelo. La torre de visión se distribuye como fichero aparte, lo que indica que el modelo base soporta entrada multimodal aunque esta cuantización MLX se etiqueta como `text-generation`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta multi-turno (pipeline `text-generation`, tag `conversational`).
- Decodificación especulativa mediante el drafter DFly2 incluido, con API de streaming y estadísticas (`SpecStats`, `stream_generate`).
- Capacidad multimodal potencial: la torre de visión se proporciona como fichero separado, aunque la cuantización está etiquetada como texto.
- Ejecución local en Apple Silicon mediante `mlx-lm` (comandos `generate`, `chat` y `server`).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistente conversacional local en inglés y chino: el modelo puede mantener diálogos multi-turno en una estación de trabajo Apple con memoria unificada alta, sin depender de la nube, usando `mlx_lm.chat`.
- Servidor de inferencia privado: `mlx_lm.server` expone una API compatible con el ecosistema de chat, útil para entornos con requisitos de soberanía de datos donde no se puede enviar tráfico a proveedores externos.
- Generación de texto de alta calidad con decodificación especulativa: el drafter DFly2 reduce la latencia percibida en streaming, adecuado para aplicaciones interactivas donde el tiempo hasta el primer token importa.
- Evaluación de cuantizaciones: el repositorio publica métricas KL y top-1 frente a BF16, lo que lo convierte en una referencia práctica para estudiar el impacto de la cuantización 4-bit en modelos MoE de gran escala.
- Investigación en modelos MoE: con 49B parámetros activos sobre 770B totales, es un caso de estudio para analizar el enrutamiento de expertos y el comportamiento de la cuantización en capas MoE.
- Prototipado multimodal: al incluir la torre de visión como fichero separado, permite experimentar con entrada de imagen en MLX aunque la etiqueta principal sea texto.
- Benchmarking de hardware Apple: el tamaño de 456,63 GB lo convierte en una prueba de estrés para medir ancho de banda de memoria y rendimiento de MLX en configuraciones de memoria unificada muy alta.

## Benchmarks y rendimiento

Datos de precisión publicados por el autor frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 456,63 GB | 0,142528 | 88,549 % | 0,193011 | 90,126 % | 0,066185 | 92,363 % |
| Xylolabs MLX 8-bit | 828,68 GB | 0,038634 | 94,118 % | 0,119845 | 93,565 % | 0,016506 | 96,088 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 456,63 GB en pesos 4-bit, por lo que la inferencia requiere al menos esa cantidad de memoria más overhead de contexto y KV cache; en la práctica, se necesita una máquina con 512 GB de memoria unificada o más.
- GPU recomendadas: hardware Apple Silicon con memoria unificada alta (Mac Studio o Mac Pro con 512 GB). No es ejecutable en GPUs NVIDIA convencionales con MLX; para esas plataformas habría que usar el modelo base tencent/Hy4 en otro formato.
- Cabe en GPU de consumidor: no. Un modelo de 456,63 GB en 4-bit excede cualquier GPU de consumo (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: `mlx-lm` 0.32.2 con `--trust-remote-code` (`mlx_lm.generate`, `mlx_lm.chat`, `mlx_lm.server`); decodificación especulativa con `dfly_v4` y `speculative_v4`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy4-MLX-4bit | 770B totales / 49B activos | no disponible | 4-bit MLX | Tencent Hy License 1.0 | Hugging Face, MLX |
| Xylolabs/Hy4-MLX-8bit | 770B totales / 49B activos | no disponible | 8-bit MLX | Tencent Hy License 1.0 | Hugging Face, MLX |
| tencent/Hy4 (base) | 770B totales / 49B activos | no disponible | BF16 | Tencent Hy License 1.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye otros modelos de la misma categoría (MoE de escala extrema en MLX). La diferencia clave entre las tres versiones es el equilibrio precisión/tamaño: la 4-bit reduce el tamaño a 456,63 GB con una caída de top-1 de aproximadamente 5,6 puntos frente a la 8-bit en WikiText-2.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; no se han publicado evaluaciones de fidelidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Tencent Hy License, Version 1.0, con condiciones específicas de uso comercial que deben revisarse en el fichero `LICENSE` antes de desplegar en producción.
- Requisito de `--trust-remote-code` en `mlx-lm`, lo que implica ejecutar código del repositorio; conviene auditar `hy_v4.py` y las dependencias antes de usarlo en entornos sensibles.
- Tamaño extremo (456,63 GB): inviable en la mayoría de infraestructuras; restringe el despliegue a estaciones Apple Silicon con memoria unificada muy alta.
- La longitud de contexto no está documentada en la información disponible, por lo que no se puede planificar el uso en tareas de contexto largo sin verificar la configuración del modelo base.
- La cuantización 4-bit introduce degradación medible frente a BF16 (KL de 0,1425 en WikiText-2), relevante en tareas sensibles a la precisión.
- La torre de visión y el drafter se distribuyen como ficheros separados; su integración requiere código adicional y no está cubierta por los comandos básicos de `mlx-lm`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Variante 8-bit: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face.
