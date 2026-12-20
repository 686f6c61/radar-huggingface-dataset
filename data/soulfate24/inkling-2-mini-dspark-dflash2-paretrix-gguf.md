# Soulfate24/Inkling-2-Mini-DSpark-DFlash2-Paretrix-GGUF

## Resumen

Inkling-2-Mini-DSpark-DFlash2-Paretrix-GGUF es un paquete de cuantizaciones GGUF en formato híbrido (Paretrix) del modelo multimodal Inkling-2-Mini de Thinking Machines, publicado por el usuario Soulfate24. El modelo base es un transformer MoE de aproximadamente 26.070 millones de parámetros totales con pipeline image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto. La cuantización se ha realizado con la suite Paretrix, que combina cuantización con imatrix, cuantización híbrida por tensores y una selección de "escalones" (rungs) optimizados en la frontera de Pareto entre tamaño, perplejidad y divergencia KL.

El paquete incluye además dos modelos borrador (draft) para decodificación especulativa: DFlash2 de Inco AI y DSpark de intuit, ambos cuantizados con Paretrix-Balanced. El objetivo es ofrecer versiones del modelo que quepan en GPU de consumo (desde 12 GB de VRAM con el escalón Zepto-18pc) manteniendo una calidad de logits cercana a la referencia NVFP4 del modelo. La relevancia actual reside en que demuestra que un MoE de 26B puede desplegarse en hardware modesto con pérdidas de perplejidad controladas (ΔPPL de +0.25 en el escalón más agresivo, Zepto-18pc) y con aceleración por decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal image-text-to-text |
| Parametros totales | 26.070.390.272 (~26,07 B) |
| Parametros activos | no disponible (se menciona que cada token lee 8 de sus 128 expertos) |
| Longitud de contexto | no disponible en la información proporcionada (los benchmarks usan ctx 4096×8) |
| Tipos de cuantizacion | GGUF híbrida Paretrix: Q8_0, Q6_K-imx, Mini-30pc, Q5_K_M-imx, Nano-27pc, IQ4_XS-imx, Pico-24pc, IQ3_M-imx, Femto-21pc, Atto-19.5pc, IQ2_M-imx, Zepto-18pc |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se publica en NVFP4 y MXFP8 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales (image-text-to-text), según los tags del repositorio. El autor indica que cada token activa 8 de sus 128 expertos, lo que confirma una arquitectura MoE dispersa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La innovación técnica destacable de esta publicación no está en el modelo base sino en el proceso de cuantización: la suite Paretrix genera escalones de cuantización híbrida que combinan distintos tipos de cuantización por tensor (imatrix, cuantización híbrida) y selecciona, para cada tamaño, el punto de la frontera de Pareto con mejor relación calidad/tamaño. Además, se incluyen dos borradores para decodificación especulativa (DFlash2 y DSpark) cuantizados con Paretrix-Balanced, que se integran en llama.cpp mediante los tipos `draft-dflash` y `draft-dspark`. Según las mediciones del autor, DFlash2 alcanza un 47,8% de aceptación con longitud media de 3,40 tokens por paso de drafting (n_max 5), y DSpark un 44,0% con longitud 3,22.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Procesamiento multimodal image-text-to-text: acepta imágenes y texto como entrada.
- Razonamiento y generación de código: no se detalla explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Decodificación especulativa acelerada mediante los borradores DFlash2 y DSpark incluidos en el repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.

## Casos de uso

- Despliegue en GPU de consumo: con 12 GB de VRAM se puede ejecutar el escalón Zepto-18pc completo (9391 MiB en GPU, 9872 MiB de archivo), lo que permite usar un MoE de 26B en tarjetas como RTX 3060 12GB o RTX 4070. En 8 GB se puede ejecutar con `-fit on` (por defecto en llama.cpp), repartiendo expertos entre GPU y RAM.
- Atención al cliente multimodal: el pipeline image-text-to-text permite gestionar conversaciones multi-turno donde el usuario adjunta capturas o imágenes, con el modelo respondiendo en texto; el formato GGUF facilita el despliegue en servidores con llama-server.
- Aceleración de inferencia en producción: los borradores DFlash2 y DSpark incluidos permiten activar decodificación especulativa con `--spec-type draft-dflash` o `--spec-type draft-dspark`, reduciendo la latencia por token cuando la GPU puede alojar el escalón y el borrador (por ejemplo, Atto-19.5pc 10124 MiB + 336 MiB).
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 escalones con métricas de PPL, ΔPPL, KLD, RMS Δp y top-p, lo que permite a investigadores seleccionar el punto de la frontera de Pareto adecuado para su presupuesto de VRAM.
- Investigación en cuantización híbrida: los datos publicados (KLD contra el NVFP4 de referencia, top-p por escalón) sirven como referencia para validar técnicas de cuantización imatrix y Paretrix en modelos MoE multimodales.
- Prototipado de asistentes con visión en local: al ser Apache-2.0 y compatible con llama.cpp, se puede integrar en aplicaciones de escritorio o edge que necesiten procesar imágenes y texto sin depender de APIs externas.
- Servidores de inferencia con endpoints compatibles: el tag `endpoints_compatible` indica que el modelo puede servirse en infraestructuras de endpoints estándar, útil para equipos que despliegan modelos GGUF en clústeres.

## Benchmarks y rendimiento

El autor publica métricas de calidad de cuantización (perplejidad y divergencia KL contra el GGUF NVFP4 de referencia, con KV cache q8_0, contexto 4096×8 sobre `wiki.test.raw`, build 13145 de llama.cpp):

| Escalón | GPU MiB | Archivo MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 16331 | 16811 | 5,8122 | +0,0019 | 0,0032 | 1,41% | 97,8% |
| Q6_K-imx (stock) | 15447 | 15820 | 5,8124 | +0,0021 | 0,0040 | 1,59% | 97,3% |
| Mini-30pc | 15090 | 15570 | 5,8158 | +0,0055 | 0,0035 | 1,46% | 97,7% |
| Q5_K_M-imx (stock) | 14822 | 15137 | 5,8217 | +0,0114 | 0,0063 | 1,97% | 96,8% |
| Nano-27pc | 13719 | 14200 | 5,8252 | +0,0148 | 0,0070 | 2,08% | 96,6% |
| IQ4_XS-imx (stock) | 13466 | 13712 | 5,8587 | +0,0483 | 0,0162 | 3,29% | 94,6% |
| Pico-24pc | 12325 | 12805 | 5,8677 | +0,0574 | 0,0150 | 3,04% | 94,9% |
| IQ3_M-imx (stock) | 11853 | 12054 | 5,9316 | +0,1213 | 0,0297 | 4,43% | 92,8% |
| Femto-21pc | 10858 | 11339 | 5,8951 | +0,0847 | 0,0287 | 4,25% | 92,9% |
| Atto-19.5pc (recomendado) | 10124 | 10605 | 5,9881 | +0,1777 | 0,0433 | 5,47% | 91,8% |
| IQ2_M-imx (stock) | 10028 | 10229 | 6,1394 | +0,3291 | 0,0733 | 7,29% | 88,7% |
| Zepto-18pc | 9391 | 9872 | 6,0588 | +0,2485 | 0,0619 | 6,83% | 89,9% |

Rendimiento de los borradores de decodificación especulativa (sobre Atto-19.5pc, build 13145, prefijo de 16.000 tokens, 512 tokens por prueba, KV q8_0):

| Borrador | Módulo | n_max 5 | n_max 7 |
|---|---:|---:|---:|
| DFlash2 (Inco AI) | 336 MiB | 47,8% · len 3,40 | 44,8% · len 4,08 |
| DSpark (intuit) | 254 MiB | 44,0% · len 3,22 | 37,3% · len 3,61 |
| DSpark del checkpoint | 254 MiB | 35,9% · len 2,84 | 27,2% · len 2,90 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 9391 MiB (Zepto-18pc) hasta 16331 MiB (Q8_0), según el escalón elegido.
- GPU recomendadas: el autor indica que desde 12 GB de VRAM se ejecuta Zepto-18pc completo; para el escalón recomendado Atto-19.5pc se necesitan 10124 MiB, lo que encaja en GPUs de 12 GB (RTX 3060 12GB, RTX 4070) y superiores. En 8 GB se debe dejar `-ngl` sin fijar para que llama.cpp reparta el modelo entre GPU y RAM.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con el escalón Zepto-18pc; en 8 GB con reparto a RAM.
- Opciones de despliegue: llama.cpp (llama-server, con soporte de `--spec-type draft-dflash` y `--spec-type draft-dspark`), y en general cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con infraestructuras de endpoints.
- Latencia y throughput estimados: el autor mide 14,1 t/s con DFlash2 en 8 GB compartiendo con RAM, pero advierte que en ese escenario el borrador ralentiza el modelo (×0,67 con KV q8_0, ×0,70 con q5_1). En una GPU que aloje el escalón y el borrador, la velocidad no se ha medido en la información disponible. El modelo base BF16 nominal ocupa 49,8 GiB, y el escalón Atto-19.5pc es ×4,8 más pequeño.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única comparación interna disponible es entre los propios escalones de cuantización del repositorio (ver tabla de benchmarks) y entre los dos borradores de decodificación especulativa (DFlash2 frente a DSpark y frente al DSpark del checkpoint). El modelo base (Inkling-2-Mini de Thinking Machines) no tiene datos de benchmarks ni de modelos alternativos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; al ser un modelo conversacional multimodal, el riesgo existe pero no está cuantificado.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada en la información disponible; los idiomas soportados tampoco. Los benchmarks se realizaron con contexto 4096×8, lo que no implica que ese sea el máximo.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo base (thinkingmachines/Inkling-2-Mini) y de los borradores (incoai/Inkling-2-Mini-DFlash2, intuit/Inkling-2-Mini-dspark), ya que el repositorio es una cuantización derivada.
- Caveats para producción: los escalones por debajo de Atto-19.5pc (IQ2_M-imx, Zepto-18pc) presentan ΔPPL de +0,25 a +0,33 y top-p por debajo del 90%, lo que puede degradar la calidad en tareas sensibles. El escalón recomendado (Atto-19.5pc) tiene ΔPPL de +0,1777 y KLD de 0,0433. La decodificación especulativa con borradores solo es rentable si la GPU aloja el escalón y el borrador; en 8 GB compartiendo con RAM, los borradores ralentizan la inferencia (×0,62 a ×0,89). El repositorio no incluye el DSpark del checkpoint original (mtp.safetensors), solo los borradores cuantizados de Inco AI e intuit. El tamaño del repo es de 79,1 GB, lo que implica descargar todos los escalones si no se selecciona un archivo concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Inkling-2-Mini-DSpark-DFlash2-Paretrix-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador DFlash2 (Inco AI): https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Borrador DSpark (intuit): https://huggingface.co/intuit/Inkling-2-Mini-dspark
- Suite Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Motor llama.cpp: https://github.com/ggml-org/llama.cpp
