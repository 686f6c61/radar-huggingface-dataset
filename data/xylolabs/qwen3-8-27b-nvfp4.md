# Xylolabs/Qwen3.8-27B-NVFP4

## Resumen

Qwen3.8-27B-NVFP4 es una cuantización de precisión de 4 bits en formato NVFP4 del modelo multimodal Qwen/Qwen3.8-27B, publicada por Xylolabs. Está pensada para servir el modelo base mediante vLLM con cuantización `modelopt_fp4`, reduciendo el peso del repositorio a 20,59 GB frente al BF16 equivalente y manteniendo un acuerdo de top-1 del 93,65% con la versión BF16 en su configuración W4A16.

La ficha cubre únicamente la versión cuantizada. El modelo subyacente es un modelo imagen-texto a texto de la familia Qwen3.8, con 27B en el nombre comercial y pipeline `image-text-to-text`; los detalles de arquitectura, entrenamiento y parametrización del original no están documentados en esta model card y se remiten a la ficha del modelo base. La cuantización emplea OBS/GPTQ con escalas de grupo 16 en FP4 E2M1, lo que permite cargar el modelo en una NVIDIA DGX Spark con 32K de contexto.

Su relevancia actual es práctica: es una de las pocas versiones NVFP4 de este tamaño publicadas con métricas de degradación explícitas (divergencia KL y acuerdo top-1 frente a BF16) y con correcciones de shards publicadas en su changelog.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto); detalles de arquitectura no disponibles en la model card |
| Parametros totales | 27B (según el nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens en la configuración de ejemplo de vLLM; máximo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt, FP4 E2M1 con escalas de grupo 16, OBS/GPTQ); configuraciones W4A16 y W4A4; etiqueta 8-bit en HF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 20,6 GB, 6 shards) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Qwen/Qwen3.8-27B ni sus datos de entrenamiento. Lo que sí documenta es el proceso de cuantización: los pesos BF16 del original se convierten a NVFP4 mediante `ModelOpt` con escalas de grupo 16 en formato FP4 E2M1, usando una estrategia OBS/GPTQ (Optimization-Based Quantization / GPTQ) para compensar el error de redondeo de los pesos.

El procedimiento se publica con dos variantes de cuantización: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4). vLLM aplica las escalas de peso al servir el modelo, y las métricas de precisión se midieron precisamente con esas escalas activas. El 23 de diciembre de 2026 se reemplazaron los shards 1 a 5 de 6 para corregir la configuración, de modo que las capas que vLLM fusiona comparten una única escala; los archivos anteriores son incorrectos.

## Capacidades

- Generación de texto conversacional en modo multi-turno (etiqueta `conversational`).
- Comprensión de imágenes y conversión a texto (`image-text-to-text`), heredada del modelo base.
- Ejecución en vLLM con el backend de cuantización `modelopt_fp4`.
- Compatible con endpoints estándar de Hugging Face (etiqueta `endpoints_compatible`).
- Razonamiento, código y matemáticas: no documentado en la información disponible.
- Tool calling o function calling: no documentado.
- Capacidades de agente o razonamiento multi-paso: no documentado.
- Cobertura multilingüe: no disponible.
- Modo thinking o etiquetas think: no documentado.

## Casos de uso

- **Servicio multimodal en una DGX Spark**: el modelo se presenta explícitamente como ejecutable en una única NVIDIA DGX Spark con `--max-model-len 32768` y `--gpu-memory-utilization 0.8`; encaja en escenarios de inferencia local con memoria compartida entre CPU y GPU.
- **Asistentes conversacionales sobre imágenes**: al mantener el pipeline `image-text-to-text` tras la cuantización, permite construir chat que recibe capturas, documentos escaneados o fotografías junto con texto y responde con un contexto de 32K tokens.
- **Reducción de coste de inferencia**: los 20,59 GB de pesos frente a BF16 permiten atender el modelo con menos memoria por réplica, aumentando el número de instancias por nodo en clústeres con GPUs de memoria propia.
- **Despliegue en entornos con restricciones de memoria**: la configuración W4A16 con 93,65% de acuerdo top-1 frente a BF16 es la opción por defecto razonable cuando el presupuesto de memoria es el factor limitante.
- **Integración en pipelines vLLM existentes**: el repositorio documenta el comando de arranque con `--quantization modelopt_fp4`, lo que permite sustituir el original BF16 en un servicio vLLM ya operativo cambiando únicamente el identificador del modelo.
- **Evaluación comparativa de cuantizaciones**: el repositorio publica `BENCHMARKS.md` y `accuracy-by-size.csv` con KL, top-1 y perplejidad por tamaño de archivo, útiles para decidir entre W4A16 y W4A4 según la tolerancia a degradación.
- **Uso en aplicaciones de licencia permisiva**: al estar bajo Apache 2.0, la cuantización puede incorporarse a productos comerciales sin obligaciones de licencia restrictivas del modelo derivado.

## Benchmarks y rendimiento

Métricas publicadas por el autor: divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out, todas de 512 tokens, aplicando las escalas de peso que usa vLLM.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 20,59 GB | 0,01907 | 0,05525 | 0,03056 | 0,03496 | 93,65% | 7/7 (BF16 7/7) |
| Xylolabs NVFP4 (W4A4) | 20,59 GB | 0,04870 | 0,09967 | 0,07346 | 0,07394 | 90,15% | 7/7 (BF16 7/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 9,8 | 12,8 |
| BF16, NVIDIA DGX Spark | - | 9,5 | 12,4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 20,59 GB de pesos en NVFP4; en una DGX Spark se recomienda `--gpu-memory-utilization 0.8` con `--max-model-len 32768`, dejando el resto de la memoria al CPU que comparte con la GPU en ese equipo.
- GPU recomendadas: NVIDIA DGX Spark (configuración validada por el autor). El formato NVFP4 exige GPUs NVIDIA con soporte para FP4 de 4.ª generación (arquitectura Blackwell); en GPUs con memoria propia el límite de utilización de memoria puede omitirse.
- GPU de consumo: no disponible; la información no confirma compatibilidad con tarjetas de escritorio sin FP4 nativo.
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4`), probado en vLLM 0.35.0rc1.dev1031. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-NVFP4 | 27B (nombre base, no verificado) | 32768 en la configuración de ejemplo | NVFP4, W4A16 y W4A4 | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 | no disponible en esta ficha | Hugging Face |
| Otras cuantizaciones de Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinación: no evaluado en la model card; la degradación medida es de distribución de salida (KL), no de veracidad factual.
- Pérdida de precisión: W4A16 elevada la KL media a 0,03496 y W4A4 a 0,07394 frente a BF16; la perplejidad en WikiText-2 sube de 9,5 a 9,8.
- W4A4 degrada significativamente más que W4A16 (top-1 90,15% frente a 93,65%); no debe usarse sin verificar el caso de aplicación.
- Archivos obsoletos: los shards 1 a 5 anteriores al 23 de diciembre de 2026 contienen una configuración errónea en las capas fusionadas por vLLM; hay que descargar de nuevo si la copia local es anterior.
- Compatibilidad de hardware: NVFP4 requiere GPUs NVIDIA con soporte FP4 nativo; no se confirma funcionamiento en GPUs de generaciones anteriores ni en CPU.
- Idiomas y sesgos: no documentados para la versión cuantizada; heredables del modelo base, pero sin datos publicados.
- Tamaño de parámetros: el recuento de 27B proviene del nombre del modelo base y no está verificado en esta ficha.
- Licencia: Apache 2.0 permite uso comercial; el autor remite a `LICENSE` y atribuye la conversión a Qwen/Qwen3.8-27B.

## Enlaces

- https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4
- https://huggingface.co/Qwen/Qwen3.8-27B
- https://modelzoo.xylolabs.com/m/qwen3.8-27b-nvfp4/
- https://github.com/vllm-project/vllm
- https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
