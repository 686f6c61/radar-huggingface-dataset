# Xylolabs/Hy4-MLX-8bit

## Resumen

Hy4 MLX 8-bit es una cuantización a 8 bits en formato MLX del modelo multimodal tencent/Hy4, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un MoE de 770.000 millones de parámetros totales con 49.000 millones activos por token, orientado a generación de texto e imagen-texto-a-texto. La conversión conserva la torre de visión y el drafter DFly2 como archivos separados, y añade soporte de decodificación especulativa mediante un módulo `dfly_v4`.

La relevancia práctica de esta ficha está en que permite ejecutar un MoE de 770B en un Mac con memoria unificada suficiente, con una pérdida de calidad medida frente a BF16 muy contenida: KL de 0,0386 en WikiText-2 y 96,088 % de acuerdo top-1 en el conjunto held-out. Frente a la variante de 4 bits del mismo autor, el 8-bit reduce la divergencia KL aproximadamente un factor 3-4 a cambio de casi duplicar el tamaño del repositorio (828,681 GB frente a 456,63 GB).

El modelo soporta inglés y chino, se distribuye bajo la Tencent Hy License 1.0 y su pipeline declarado es `image-text-to-text`. Es una opción a considerar cuando se necesita alta fidelidad respecto al BF16 original en inferencia local sobre Apple Silicon, siempre que la memoria unificada disponible sea muy elevada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (texto + torre de visión), con drafter DFly2 separado |
| Parametros totales | 770B (según model card del autor de la conversión, referido al modelo base) |
| Parametros activos | 49B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe variante oficial del mismo autor en 4 bits |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (`tencent-hy-license`, marcada como `other` en HF) |
| Formato de pesos | safetensors en formato MLX; torre de visión y drafter DFly2 en archivos separados |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4` es un transformer con mezcla de expertos (MoE): 770.000 millones de parámetros totales y 49.000 millones activos por token, lo que fija un coste de cómputo por token equivalente a un modelo denso de ~49B mientras mantiene la capacidad de un modelo mucho mayor. Incorpora una torre de visión que habilita el pipeline `image-text-to-text`, y el paquete MLX añade un drafter DFly2 (familia de borradores tipos DFly) para decodificación especulativa, expuesto a través de los módulos `dfly_v4` y `speculative_v4`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron etapas de RLHF, DPO u otros ajustes por preferencias. La conversión realizada por Xylolabs consiste en cuantizar los pesos a 8 bits y portarlos a MLX; el código `hy_v4.py` incluye fragmentos procedentes de Transformers (`LICENSE.transformers`) y de mlx-lm (`NOTICE`). Tampoco se detalla la configuración exacta de cuantización (group size, esquema de escalas) más allá de la indicación de 8 bits y de los ficheros de precisión comparativa publicados en `BENCHMARKS.md`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`, con torre de visión servida como archivos independientes).
- Razonamiento y generación de código: el autor propone explícitamente un flujo "quickstart with agents" para usar el modelo como backend de un agente de programación.
- Decodificación especulativa nativa con el drafter DFly2 (`load_drafter`, `SpecStats`, `stream_generate`).
- Despliegue como servidor HTTP compatible mediante `mlx_lm.server`, útil para integrarlo en pipelines locales.
- No consta soporte explícito de tool calling, function calling ni de modo thinking en la información disponible.

## Casos de uso

- Asistente de programación local en Mac: el modelo se carga con `mlx_lm.chat --trust-remote-code` y se usa como backend de un agente de código; los 49B parámetros activos mantienen el coste por token acotado pese a los 770B totales.
- Generación de texto de alta fidelidad frente al BF16: para tareas donde una cuantización agresiva degrada la salida, el 8-bit ofrece un KL de 0,0386 en WikiText-2 y 93,565 % de acuerdo top-1 en chat, valores muy superiores a la variante 4-bit.
- Servidor de inferencia privado en red local: `mlx_lm.server` expone una API HTTP sin salida a la nube, adecuada para prototipos y evaluación interna con datos sensibles.
- Procesamiento de documentación técnica con imágenes: al ser un modelo image-text-to-text, puede recibir capturas de diagramas o figuras junto con texto para resumir o responder preguntas sobre manuales técnicos.
- Evaluación de cuantizaciones y de decodificación especulativa: los módulos `dfly_v4` y `speculative_v4` y los ficheros `BENCHMARKS.md` permiten reproducir medidas de KL y acuerdo top-1 frente a BF16 en distintos conjuntos (WikiText-2, chat y held-out).
- Atención bilingüe inglés-chino en soporte interno: el modelo cubre ambos idiomas declarados, útil para equipos que trabajan con documentación en inglés y chino en un mismo flujo.

## Benchmarks y rendimiento

Precisión frente a BF16, según la model card del autor:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 828,681 GB | 0,038634 | 94,118 % | 0,119845 | 93,565 % | 0,016506 | 96,088 % |
| Xylolabs MLX 4-bit | 456,629 GB | 0,142528 | 88,549 % | 0,193011 | 90,126 % | 0,066185 | 92,363 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Para el detalle completo de ficheros y comparativas, el autor remite a `BENCHMARKS.md` y a las gráficas `accuracy-kl-dark.png` y `accuracy-top1-dark.png` del repositorio.

## Requisitos de hardware

- El repositorio ocupa 828,681 GB; ejecutar el 8-bit requiere memoria unificada disponible en ese orden de magnitud, muy por encima de lo habitual en GPU de consumo.
- No cabe en GPU de consumo con memoria discretizada (RTX 4090, 24 GB) ni en tarjetas de 80 GB como A100 o H100: el tamaño de pesos lo impide. El formato MLX está pensado para Apple Silicon (Mac Studio / Mac Pro con memoria unificada de gran capacidad).
- Opciones de despliegue: `mlx-lm` 0.32.2 como librería de referencia, con `mlx_lm.generate`, `mlx_lm.chat` y `mlx_lm.server`. La decodificación especulativa se activa cargando el drafter DFly2 desde la subcarpeta `dfly`.
- Es necesario pasar `--trust-remote-code` para cargar `hy_v4.py`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- La variante 4-bit del mismo autor (456,63 GB) es la alternativa si la memoria disponible no llega a los ~830 GB del 8-bit.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Precisión vs BF16 |
|---|---|---|---|---|---|---|
| Xylolabs/Hy4-MLX-8bit | 770B | 49B | no disponible | Tencent Hy License 1.0 | MLX (safetensors) | KL 0,0386 en WikiText-2 |
| Xylolabs/Hy4-MLX-4bit | 770B | 49B | no disponible | Tencent Hy License 1.0 | MLX (safetensors) | KL 0,1425 en WikiText-2 |
| tencent/Hy4 (BF16) | 770B | 49B | no disponible | Tencent Hy License 1.0 | Transformers | referencia |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada, por lo que no se incluye una comparación cruzada de arquitecturas alternativas.

## Limitaciones y advertencias

- El tamaño de 828,681 GB impide cualquier despliegue fuera de sistemas con memoria unificada muy alta; no es viable en GPU discreta de consumo ni en servidores habituales de 8x80 GB sin estrategias adicionales no documentadas aquí.
- Sólo se declaran inglés y chino; no hay información sobre rendimiento en castellano.
- No se han publicado resultados de benchmarks de tareas estándar; la única evidencia de calidad es la divergencia frente a BF16 en WikiText-2, chat y held-out, que mide fidelidad de la cuantización, no la capacidad del modelo base.
- Licencia Tencent Hy License 1.0: hay que revisar `LICENSE` antes de cualquier uso comercial, ya que las condiciones específicas no se detallan en la información disponible.
- La carga requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio (`hy_v4.py`) con fragmentos de Transformers y mlx-lm; conviene auditar ese archivo antes de desplegarlo.
- Riesgo de alucinación y sesgos: no hay datos publicados en la información disponible; son aplicables las precauciones habituales de un modelo generativo multimodal sin evaluación de seguridad documentada.
- La torre de visión y el drafter DFly2 se sirven como archivos separados: un despliegue incompleto del repositorio deja sin capacidades de imagen o de decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/hy4-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto de cuantización (assets de marca): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Librería MLX: https://github.com/ml-explore/mlx
- Ficheros de referencia del repo: `LICENSE`, `LICENSE.transformers`, `NOTICE`, `BENCHMARKS.md`, `accuracy-kl-dark.png`, `accuracy-top1-dark.png`
