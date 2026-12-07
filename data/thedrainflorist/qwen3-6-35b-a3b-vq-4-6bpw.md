# TheDrainFlorist/Qwen3.6-35B-A3B-VQ-4.6bpw

## Resumen

Qwen3.6-35B-A3B-VQ-4.6bpw es una cuantización vectorial (vector quantization, VQ) del modelo Qwen3.6-35B-A3B de Alibaba Qwen, publicada por el usuario independiente TheDrainFlorist. El objetivo no es otro que reducir drásticamente el peso en disco y en memoria de un modelo MoE multimodal de 35.000 millones de parámetros totales hasta unos 18,7 GiB, manteniendo la fidelidad respecto al teacher en bf16. Está empaquetada específicamente para Apple Silicon mediante la librería MLX y funciona con `mlx-lm` estándar, sin parches.

La relevancia de esta build es que se sitúa en un punto poco habitual: según la model card, alcanza 0,991x de perplejidad respecto a bf16 en wikitext y 1,004x en código, es decir, prácticamente paridad, con un tamaño inferior al de la cuantización affine de 4 bits de la comunidad (19 GiB) y claramente por debajo del bf16 (65,4 GiB). El autor insiste en que la métrica correcta para juzgar estas builds es la divergencia KL contra los logits del teacher, no la perplejidad, porque en esta familia la perplejidad no es monótona en calidad.

El repositorio incluye además una cabeza de decodificación especulativa (multi-token prediction, MTP) cuantizada a 6 bits y un `model.py` propio que implementa el runtime VQ. Es, por tanto, una pieza de infraestructura orientada a ejecutar un MoE grande en un Mac de 32 GB, no un modelo nuevo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), multimodal con torre de visión; runtime VQ sobre MLX |
| Parametros totales | 7.488.028.016 según safetensors del repo (el nombre del modelo base indica 35B-A3B; discrepancia no aclarada en la información disponible) |
| Parametros activos | no disponible (el nombre del base sugiere ~3B activos, sin confirmar en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vector quantization a 4,6 bits por peso (build principal); cabeza MTP a 6 bits, group size 32; la familia incluye rungs de 3,4 / 3,8 / 4,6 / 5,4 bpw y una variante de 8 bits |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), más `mtp-head-q6.safetensors`; sin GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidad multimodal, tal como reflejan los tags `qwen3_5_moe` y `multimodal` y la mención a una torre de visión incluida en los 18,7 GiB. Esta publicación no entrena el modelo: aplica cuantización vectorial sobre los pesos del release bf16 de Qwen3.6-35B-A3B. La VQ sustituye la cuantización affine habitual por códigos vectoriales, lo que permite geometrías de codebook distintas según la capa; el bundle incorpora kernels específicos para expertos MoE (cargas de código uint32 para la geometría d2, dispatch especializado sin templates) y un memo de routing que acelera el prefill.

El trabajo de ingeniería se concentra en el runtime. El `model.py` empaquetado incluye un kernel para geometrías de codebook grande (hasta 1,46x de mejora en prefill en los rungs afectados), una relajación de subvectores irregulares (hasta 1,34x) y un brazo fusionado d8, con la garantía de que los cambios son bit-idénticos o equivalentes a 1 ULP y que el memo de routing es bit-idéntico (checksum de logits verificado). El bundle carga tanto bajo `mlx-lm` como bajo `mlx_vlm`. La cabeza MTP es la capa `mtp.*` propia del release bf16, extraída, cuantizada a 6 bits y publicada como sidecar para decodificación especulativa.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo, con pipeline `text-generation`.
- Procesamiento multimodal de imágenes mediante la torre de visión incluida en el bundle.
- Capacidad de código: el autor evalúa explícitamente sobre un corpus de código público y reporta 1,004x de perplejidad frente a bf16, lo que indica preservación del comportamiento en ese dominio.
- Decodificación especulativa mediante la cabeza MTP de 6 bits incluida en el repo.
- Ejecución en Apple Silicon con `mlx-lm` estándar, sin parches, y compatibilidad con `mlx_vlm`.
- Soporte multilingüe: limitado a inglés según el campo `language` de la model card.
- Tool calling, function calling, modo thinking y razonamiento multi-paso: no disponibles como capacidades declaradas en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en un Mac de 32 GB: el caso de uso central. Un equipo con 32 GB de memoria unificada puede cargar los 18,7 GiB del bundle y ejecutar generación de texto con una fidelidad respecto a bf16 prácticamente indistinguible en perplejidad, algo inviable con el release bf16 de 65,4 GiB.
- Prototipado y evaluación de modelos en estación de trabajo Apple: investigadores que necesitan comparar comportamientos del Qwen3.6-35B-A3B sin depender de GPUs NVIDIA pueden usar esta build como sustituto fiel del teacher en experimentos de prompting y evaluación cualitativa.
- Asistentes de código en local: dado que la build mantiene 1,004x de perplejidad en corpus de código y ocupa menos que la cuantización de 4 bits de la comunidad, es adecuada para autocompletado y generación de funciones en entornos sin conectividad, siempre que se acepte el límite de idioma inglés.
- Tareas con entrada visual en local: la torre de visión va incluida en el bundle, de modo que se pueden procesar imágenes y generar descripciones o respuestas sobre ellas en hardware Apple sin servicios externos.
- Servicio de baja concurrencia en un solo nodo: con la cabeza MTP activa se obtiene decodificación especulativa, útil para reducir latencia en un único flujo de peticiones; el propio autor advierte de que con MTP habilitado el servido es secuencial.
- Investigación sobre cuantización vectorial: el repo publica una escalera completa de rungs (3,4 / 3,8 / 4,6 / 5,4 bpw) medida con el mismo instrumento de KL sobre tres corpus, lo que lo convierte en un material útil para estudiar el compromiso tamaño-fidelidad en MoEs multimodales.
- Despliegue multi-Mac con exo: el autor documenta instrucciones de ejecución multi-nodo, aunque señala que exo ya no es la ruta de servido recomendada en la revisión más reciente.

## Benchmarks y rendimiento

Perplejidad sobre corpus de referencia, ventanas de 2048 tokens, contra el teacher bf16 con `mlx-lm` sin modificar:

| Build | Tamano | Perplejidad | vs bf16 | Top-1 agreement |
|---|---|---|---|---|
| bf16 | 65,4 GiB | 4,7215 | 1,000x | 100% |
| mlx-community 8-bit | 35 GiB | 4,7150 | 0,999x | 96,18% |
| **esta build (VQ-4.6bpw)** | **18,7 GiB** | **4,6812** | **0,991x** | 90,75% |
| mlx-community 4-bit | 19 GiB | 4,9154 | 1,041x | 85,61% |

Divergencia KL contra el teacher bf16 (top-64 cacheado), 12288 tokens, en milinats por token; menor es mejor:

| Build | GiB | Prosa | Código | Literario | Media | Top-1 |
|---|---|---|---|---|---|---|
| VQ-3.4bpw | 13,8 | 73,3 | 520,2 | 207,5 | 267,0 | 89,4% |
| VQ-3.8bpw | 15,7 | 44,5 | 423,6 | 101,4 | 189,8 | 91,4% |
| **VQ-4.6bpw** | **18,7** | **33,7** | **409,2** | **58,3** | **167,1** | 92,7% |
| VQ-5.4bpw | 22,2 | 21,6 | 345,1 | 33,5 | 133,4 | 94,0% |

El autor advierte explícitamente de que las dos tablas no son comparables fila a fila: la primera es solo prosa, a 2048 tokens y con un instrumento anterior; la segunda cubre tres corpus a 12288 tokens. También señala que esta build queda a 44,573 mnats (wiki) y 34,363 mnats (código) del teacher, frente a 7,449 y 4,708 de la build de 8 bits. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 18,7 GiB para el bundle principal con torre de visión; añadir 0,70 GiB si se carga la cabeza MTP de 6 bits. El autor indica que funciona en un Mac de 32 GB.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (32 GB o más). El runtime es MLX, por lo que no aplica a A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en Macs de 32 GB; no está pensado para GPUs de consumo NVIDIA al no publicarse pesos GGUF.
- Opciones de despliegue: `mlx-lm` (ruta principal, sin parches), `mlx_vlm` (el bundle carga en ambos), Knurlogic como herramienta de ejecución y borrado especulativo, y exo para despliegue multi-Mac (el autor indica que exo ya no es la ruta de servido en la revisión actual).
- Latencia y throughput: no se publican cifras absolutas. Sí se documentan mejoras relativas de prefill en el refresh de 2026-09-09: hasta 1,46x en geometrías de codebook grande, hasta 1,34x con la relajación de subvectores y aproximadamente un 2% por el memo de routing, aplicables solo donde la geometría activa esas rutas.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Fidelidad vs bf16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (VQ-4.6bpw) | 7,49B en safetensors (base nominal 35B-A3B) | 18,7 GiB | no disponible | 0,991x ppl (wiki), 1,004x (código) | apache-2.0 | MLX, Apple Silicon |
| mlx-community 4-bit (mismo base) | mismo base | 19 GiB | no disponible | 1,041x / 1,046x | apache-2.0 | MLX |
| mlx-community 8-bit (mismo base) | mismo base | 35 GiB | no disponible | 0,999x en ambos corpus | apache-2.0 | MLX |
| Qwen3.6-35B-A3B bf16 (base) | 35B-A3B | 65,4 GiB | no disponible | referencia | apache-2.0 | MLX y otros |

La comparación relevante es interna a la familia: esta build ocupa menos que la cuantización de 4 bits de la comunidad y queda más cerca del teacher en perplejidad (0,991x frente a 1,041x), aunque la de 8 bits sigue siendo más fiel a costa de casi duplicar el tamaño. No se dispone de datos para comparar con modelos de otras familias en la misma categoría.

## Limitaciones y advertencias

- Solo inglés: el campo `language` de la model card declara únicamente `en`, por lo que el rendimiento en castellano no está garantizado ni evaluado.
- La fidelidad medida depende del corpus: 0,991x en wikitext pero 1,004x en código. El propio autor pide leerlo como paridad, no como mejora sobre bf16.
- La perplejidad no es una métrica fiable en esta familia según el autor; quien evalúe la build debería usar KL contra los logits del teacher o evaluaciones de tarea.
- La brecha en KL frente al teacher es notablemente mayor que la de la build de 8 bits (44,573 frente a 7,449 mnats en wiki), lo que puede manifestarse en tareas sensibles a la distribución exacta.
- Riesgo de alucinación: no cuantificado en la información disponible; es una cuantización de un modelo generativo, por lo que hereda los riesgos del base.
- Sesgos: no documentados en la información proporcionada.
- Licencia apache-2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B antes de desplegar en producción.
- La ejecución con MTP habilitado sirve peticiones de forma secuencial, por lo que no es adecuada para cargas concurrentes o multiagente.
- Dependencia de Apple Silicon: el runtime es MLX y no hay pesos GGUF, de modo que no es desplegable en GPUs NVIDIA sin conversión adicional.
- El repo tiene 49 descargas y 0 likes, con un único mantenedor independiente; la madurez y el soporte a largo plazo son limitados.
- Existe una discrepancia entre el nombre del modelo (35B-A3B) y el recuento de safetensors del repo (7,49B parámetros), no aclarada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.6-35B-A3B-VQ-4.6bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Knurlogic (runtime y borrado especulativo): https://github.com/noahzelezny/Knurlogic
- Fork de exo con soporte MTP: https://github.com/noahzelezny/exo
