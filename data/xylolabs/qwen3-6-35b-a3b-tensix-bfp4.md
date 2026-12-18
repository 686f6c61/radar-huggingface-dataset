# Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4 es una exportación cuantizada del modelo multimodal Qwen/Qwen3.6-35B-A3B, empaquetada en formato `bfloat4_b` (block floating point de 4 bits) y dispuesta en tiles específicos para las NPU Tensix de Tenstorrent. El objetivo es ejecutar un modelo de 35.000 millones de parámetros totales con activaciones de mezcla de expertos (A3B) sobre aceleradores Tenstorrent Blackhole, reduciendo el peso del repositorio a 23,586 GB mediante cuantización de atención, DeltaNet y expertos enrutados y compartidos, manteniendo el resto en `bf16`.

La ficha corresponde a un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., que requiere el runtime `tensix-runner` (commit `e4361257` o posterior) para su ejecución nativa. La cuantización reporta una divergencia KL media de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano). El modelo base conserva la licencia Apache 2.0.

Su relevancia radica en que demuestra que un modelo MoE multimodal de gran tamaño puede servirse en hardware de inferencia no-GPU con un consumo medido de 54,8 W en un solo chip Blackhole p300c, alcanzando 80,31 tok/s en decodificación y 1.958 tok/s en prefill (pp512).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas DeltaNet; exportación tile-packed para Tensix |
| Parametros totales | 35B segun el identificador del modelo base (recuento no verificado por el autor de la ficha) |
| Parametros activos | A3B, aproximadamente 3B activos segun el identificador del modelo base |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point de 4 bits) en atención, DeltaNet, expertos enrutados y expertos compartidos; resto en `bf16` |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`), descomprimibles a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos que activa una fracción reducida de sus parámetros por token (denominación A3B en el identificador). La model card menciona explícitamente capas de atención, capas DeltaNet (mecanismo de estado recurrente lineal) y expertos enrutados y compartidos, lo que sugiere una arquitectura híbrida atención lineal/atención completa. La exportación de Xylolabs no reentrena el modelo: aplica cuantización post-entrenamiento en formato block floating point de 4 bits (`bfloat4_b`) y reorganiza los pesos en tiles compatibles con las unidades Tensix de Tenstorrent.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La única métrica de calidad de la cuantización publicada es la divergencia KL media de 0,05013 frente al modelo en mayor precisión, medida sobre 8.188 posiciones de texto plano en inglés y coreano. El repositorio incluye un directorio `bfp4-packed/` de 23,586 GB y utilidades de descompresión (`python -m tensix_bfp.packed unpack`) para recuperar pesos `bf16` utilizables en Transformers.

## Capacidades

- Generación de texto y razonamiento multi-turno heredados del modelo base Qwen3.6-35B-A3B.
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`), con soporte de entrada `--image` en `tensix-runner` a partir del commit `75a66da`.
- Mezcla de expertos con activación dispersa, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Capas DeltaNet para modelado de secuencias largas con coste recurrente lineal.
- Capacidades multilingües: la evaluación de cuantización cubre inglés y coreano; el conjunto completo de idiomas del modelo base no está documentado en la información disponible.
- Soporte de tool calling, function calling y modo agente: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en servidores Tenstorrent Blackhole: el modelo se ejecuta de forma nativa sobre NPU Tensix mediante `tensix-runner`, con prefill de 1.958 tok/s y decodificación de 80,31 tok/s en un solo chip, lo que permite desplegar cargas de visión-lenguaje sin GPU.
- Despliegue de bajo consumo en borde: con 54,8 W medidos en un Blackhole p300c y 0,606 J/token, es adecuado para entornos con restricciones térmicas o de potencia donde una GPU de datacenter no es viable.
- Escalado por tensor paralelo en clústeres pequeños: la configuración TP4 alcanza 2.947 tok/s de prefill y 97,86 tok/s de decodificación sobre cuatro chips, útil para servir varios usuarios concurrentes en un TT-QuietBox 2.
- Evaluación de cuantización de 4 bits en producción: el repositorio publica KL media de 0,05013, lo que permite a investigadores medir el impacto de `bfloat4_b` frente a `bf16` antes de adoptar el formato en otros modelos.
- Investigación en arquitecturas híbridas MoE + DeltaNet: al ser un export funcional de Qwen3.6-35B-A3B, sirve como banco de pruebas para estudiar el comportamiento de capas recurrentes lineales bajo cuantización agresiva.
- Prototipado de asistentes de imagen y texto en entornos de desarrollo con hardware Tenstorrent: la entrada `--image` permite construir demos de descripción de imágenes o respuesta visual a preguntas sin depender de CUDA.
- Reempaquetado y conversión de pesos: el script `tensix_bfp.packed unpack` permite recuperar los pesos en `bf16` para ejecutar el modelo en Transformers, útil en pipelines de validación cruzada entre NPU y GPU.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, kernels trazados, batch 1, decodificación simple, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.947 | 97,86 | 96,02 | 167,2 | 1,712 |

Calidad de cuantización:

| Metrica | Valor |
|---|---|
| Divergencia KL media (`bfp4-packed/`) | 0,05013 |
| Posiciones evaluadas | 8.188 (WikiText-2 y Wikipedia en coreano) |
| Tamaño del directorio | 23,586 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c); el modelo está empaquetado en tiles Tensix y no está pensado para ejecutarse directamente en GPU.
- VRAM estimada: no aplica en su formato nativo; el directorio `bfp4-packed/` ocupa 23,586 GB. Tras descomprimir a `bf16` para Transformers, el peso sería sustancialmente mayor, aunque no se proporciona la cifra exacta.
- GPU recomendadas: no disponible; el modelo no está orientado a CUDA.
- Cabe en GPU de consumo: no disponible; el formato nativo requiere NPU Tensix.
- Opciones de despliegue: `tensix-runner` (commit `e4361257` o posterior para texto; `75a66da` o posterior para imagen) sobre Blackhole; descompresión a `bf16` con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq` para usar en Transformers.
- Latencia y throughput: 80,31 tok/s de decodificación y 1.958 tok/s de prefill en 1 chip; 97,85 tok/s y 2.521 tok/s en TP2; 97,86 tok/s y 2.947 tok/s en TP4. Energía por token de 0,606 J en 1 chip, 0,952 J en TP2 y 1,712 J en TP4.
- Consumo: 54,8 W (1 chip), 103,1 W (TP2) y 167,2 W (TP4) medidos en Blackhole p300c.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4 | 35B totales / ~3B activos (identificador) | no disponible | Apache 2.0 | NPU Tenstorrent Tensix | Hugging Face, 222 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos (identificador) | no disponible | Apache 2.0 | GPU (formato original) | Hugging Face |
| Modelos MoE de ~30-35B en 4 bits para GPU | no disponible | no disponible | no disponible | GPU CUDA | no disponible |

No se dispone de datos de benchmarks de tareas del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y plataforma de ejecución.

## Limitaciones y advertencias

- La cuantización `bfloat4_b` introduce una divergencia KL media de 0,05013 frente al modelo en mayor precisión; puede degradar tareas sensibles a precisión numérica como matemáticas o código.
- La evaluación de calidad de la cuantización solo cubre inglés y coreano; el comportamiento en otros idiomas no está verificado.
- El modelo está empaquetado en tiles Tensix y requiere `tensix-runner` con una versión mínima concreta (`e4361257`); no es ejecutable directamente en GPU sin descomprimir a `bf16`.
- El soporte de imagen requiere una versión más reciente del runtime (`75a66da` o posterior), lo que añade una dependencia de versión para cargas multimodales.
- El recuento de parámetros de 35B y 3B activos procede del identificador del modelo base y no ha sido verificado por el autor de la ficha.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; los cambios respecto al original se documentan en el archivo `NOTICE`.
- No se han publicado datos sobre sesgos, tasas de alucinación ni límites de contexto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
