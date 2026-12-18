# Nnow2024/qwen3-3.5-vision

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un paquete de exportación y configuración para compilar las torres de visión de varios modelos de la familia Qwen (Qwen3-VL en versiones 2B, 4B y 8B, y Qwen3.5 en versiones 2B y 4B) a formato ONNX y, posteriormente, a formato propietario `axmodel` mediante la herramienta pulsar2 9.0 para el acelerador AX8860. Lo publica el usuario Nnow2024 bajo licencia BSD-3-Clause, con un tamaño de repositorio de 16,7 GB.

El propósito declarado es servir como "paquete de entrega para revalidación": incluye los grafos ONNX exportados en fp32 con entrada estática, los ficheros de configuración de cuantización y compilación, un conjunto de calibración (imagenetval128.zip) y un manifiesto de sumas de comprobación. No incluye pesos del modelo de lenguaje ni del modelo multimodal completo, solo la torre visual.

Su relevancia es acotada y de nicho: resulta útil para ingenieros que despliegan modelos de visión de Qwen en hardware NPU AX8860, pero no es un modelo utilizable directamente con transformers, vLLM u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de visión (vision tower) de Qwen3-VL y Qwen3.5, exportada como grafo ONNX estático |
| Parametros totales | No disponible (el repositorio contiene ONNX de la torre visual, no los pesos completos del LLM) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica a la torre de visión) |
| Tipos de cuantizacion | U8 (MinMax, NPU4) y BF16; exportación ONNX en fp32 |
| Idiomas soportados | No disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (con `.onnx.data` externo en el caso de 8B) y `axmodel` (salida de pulsar2) |

## Arquitectura y entrenamiento

El repositorio agrupa exportaciones ONNX de las torres de visión de cinco modelos base: Qwen3-VL-2B-Instruct, Qwen3-VL-4B-Instruct, Qwen3-VL-8B-Instruct, Qwen3.5-2B y Qwen3.5-4B. Cada exportación es un grafo estático con batch fijo igual a 1 y dos resoluciones de entrada: 384x384 (salida [144, out_hidden_size]) y 512x512 (salida [256, out_hidden_size]). La dimensión de salida varía por modelo: 2048 para Qwen3.5-2B, 2560 para Qwen3-VL-4B y Qwen3.5-4B, 4096 para Qwen3-VL-8B y 8192 para Qwen3-VL-2B (según la tabla del autor, donde el campo de salida se expresa como [tokens, ancho]).

En el caso de la familia Qwen3-VL, la salida concatena a lo largo de la dimensión de características el vector `pooler` con tres salidas `deepstack_0`, `deepstack_1` y `deepstack_2`, cada una de anchura `out_hidden_size`. Qwen3.5 no emplea deepstack y produce una única salida. La normalización de entrada usa la media y desviación estándar CLIP de Qwen en dominio 0-255, ya incorporadas en los ficheros de configuración.

No hay información sobre datos de entrenamiento, número de tokens, ni procesos de RLHF o DPO, porque el repositorio no entrena ningún modelo: solo reempaqueta pesos ya publicados por Qwen. La cuantización se realiza con la herramienta pulsar2 9.0 sobre el acelerador AX8860, con calibración MinMax y `calibration_size: 1` (el autor indica que solo se usa la primera imagen de imagenetval128.zip). Para los modelos 8B, el ONNX supera los 2 GB en fp32 y se acompaña de un fichero `.onnx.data` externo que debe permanecer en el mismo directorio; la opción `onnxsim` está desactivada en la configuración correspondiente.

## Capacidades

- Exportación de torres de visión de Qwen3-VL (2B/4B/8B) y Qwen3.5 (2B/4B) a ONNX estático, listas para compilar con pulsar2 9.0.
- Generación de ficheros `axmodel` cuantizados en U8 o BF16 para el acelerador AX8860.
- Dos resoluciones de entrada por modelo: 384x384 y 512x512.
- Soporte de calibración MinMax con un único ejemplo de calibración.
- Manifiesto de sumas de comprobación (`MANIFEST.sha256`) para verificar la integridad de los ficheros.
- No incluye el modelo de lenguaje, ni tokenizador, ni pipeline de generación de texto, ni tool calling, ni capacidades de agente o multilingües. No es un modelo multimodal completo utilizable de extremo a extremo.

## Casos de uso

- Despliegue en hardware NPU AX8860: el paquete permite compilar directamente la torre visual de Qwen3-VL o Qwen3.5 a `axmodel` para integrarla en un pipeline de inferencia multimodal sobre ese acelerador.
- Revalidación de compilaciones: los ficheros de configuración y el manifiesto de sumas de comprobación permiten reproducir el build en otra máquina y comparar el `axmodel` resultante con el del autor, verificando que la cuantización no introduce regresiones.
- Integración en pipelines de visión embebida: la entrada estática de 384x384 con batch 1 encaja en escenarios de clasificación o extracción de características por imagen en dispositivos con recursos limitados.
- Benchmark de cuantización U8 frente a BF16: el paquete ofrece ambas variantes para los modelos Qwen3.5-4B, lo que permite medir el impacto en precisión y tamaño (el autor indica que BF16 ocupa aproximadamente el doble que U8).
- Evaluación de la torre visual aislada: investigadores que quieran analizar las representaciones de las torres de visión de Qwen3-VL (incluidos los deepstack) sin cargar el LLM completo pueden usar los ONNX directamente.
- Estudio de tiempos de compilación en pulsar2: la tabla de tiempos del autor (entre 21 y 72 minutos según modelo y resolución) sirve como referencia para planificar ventanas de compilación en máquinas de 80 núcleos x86.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor únicamente reporta tiempos de compilación y tamaños de `axmodel` en una máquina de 80 núcleos x86:

| key | tiempo de compilación | tamaño axmodel |
|---|---|---|
| qwen3.5-2b_npu4_384 | 21 min | 336 MB |
| qwen3.5-2b_npu4_512 | 46 min | 343 MB |
| qwen3.5-4b_npu4_384 | 23 min | 338 MB |
| qwen3.5-4b_npu4_512 | 47 min | 345 MB |
| qwen3.5-4b_npu4_384_bf16 | 34 min | 676 MB |
| qwen3.5-4b_npu4_512_bf16 | 70 min | 685 MB |
| qwen3-vl-2b_npu4_384 | 21 min | 394 MB |
| qwen3-vl-2b_npu4_512 | 48 min | 419 MB |
| qwen3-vl-4b_npu4_384 | 29 min | 402 MB |
| qwen3-vl-4b_npu4_512 | 48 min | 427 MB |
| qwen3-vl-8b_npu4_384 | 40 min | 586 MB |
| qwen3-vl-8b_npu4_512 | 72 min | 595 MB |

## Requisitos de hardware

- Almacenamiento: 16,7 GB para el repositorio completo; el fichero ONNX de Qwen3-VL-8B supera los 2 GB en fp32 y requiere su `.onnx.data` junto a él.
- CPU para compilación: el autor reporta compilaciones en una máquina de 80 núcleos x86; no se especifica memoria RAM mínima.
- Acelerador de destino: NPU AX8860, con la herramienta pulsar2 9.0 como único backend de compilación documentado.
- No se indica VRAM ni requisitos de GPU para inferencia: los artefactos no están pensados para ejecutarse en GPU con vLLM, llama.cpp, Ollama o TGI.
- No se proporcionan datos de latencia ni throughput en el acelerador.
- No es posible ejecutar estos ONNX con el pipeline estándar de transformers, porque son grafos de la torre visual con entrada y salida fijas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nnow2024/qwen3-3.5-vision (este repo) | No disponible (solo torre visual) | No disponible | BSD-3-Clause | ONNX + configs pulsar2 para AX8860 |
| Qwen/Qwen3-VL-2B-Instruct | 2B (modelo multimodal completo) | No disponible en la información | No disponible en la información | Pesos completos en Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | 4B | No disponible en la información | No disponible en la información | Pesos completos en Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8B | No disponible en la información | No disponible en la información | Pesos completos en Hugging Face |
| Qwen/Qwen3.5-2B | 2B | No disponible en la información | No disponible en la información | Pesos completos en Hugging Face |
| Qwen/Qwen3.5-4B | 4B | No disponible en la información | No disponible en la información | Pesos completos en Hugging Face |

La comparación relevante es frente a los modelos originales de Qwen citados como fuente: este repositorio no ofrece un modelo alternativo, sino una reempaquetación de sus torres visuales para un acelerador concreto.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje: no puede usarse para generación de texto, razonamiento, código, tool calling ni agentes.
- No incluye tokenizador ni pipeline de inferencia; requiere un stack propio para alimentar los ONNX y consumir sus salidas.
- Los grafos son estáticos con batch igual a 1: no admiten lotes mayores ni resoluciones distintas de 384x384 o 512x512.
- La calibración usa un único ejemplo (`calibration_size: 1`), lo que puede degradar la precisión de la cuantización U8 en dominios alejados de esa imagen.
- El ONNX de Qwen3-VL-8B depende de un `.onnx.data` externo que debe copiarse junto al grafo; la configuración tiene `onnxsim` desactivado y el autor advierte de no activarlo.
- El formato de salida `axmodel` está ligado al acelerador AX8860 y a pulsar2 9.0; no es portable a otras plataformas.
- La licencia BSD-3-Clause cubre este paquete, pero los pesos originales de Qwen tienen sus propias condiciones, no detalladas en la información disponible; conviene verificarlas antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del contenido.
- No se han publicado benchmarks de precisión ni de rendimiento en el acelerador; los únicos datos son tiempos de compilación y tamaños de fichero.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nnow2024/qwen3-3.5-vision
- Modelos fuente citados por el autor (referencias en la model card, sin URL explícita):
  - Qwen/Qwen3-VL-2B-Instruct
  - Qwen/Qwen3-VL-4B-Instruct
  - Qwen/Qwen3-VL-8B-Instruct
  - Qwen/Qwen3.5-2B
  - Qwen/Qwen3.5-4B
