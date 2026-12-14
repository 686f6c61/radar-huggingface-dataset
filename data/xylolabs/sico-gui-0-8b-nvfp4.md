# Xylolabs/Sico-GUI-0.8B-NVFP4

## Resumen

Sico-GUI-0.8B-NVFP4 es una versión cuantizada en NVFP4 del modelo multimodal microsoft/Sico-GUI-0.8B, publicada por Xylolabs. El modelo original, desarrollado por Microsoft, es un modelo de imagen-texto a texto (image-text-to-text) orientado a la generación de texto conversacional, con capacidad para procesar capturas de pantalla o imágenes de interfaces gráficas junto con instrucciones en lenguaje natural. Esta variante cuantizada reduce el peso de los pesos del transformer a FP4 (formato NVFP4 de NVIDIA ModelOpt) manteniendo la torre de visión y el proyector en BF16, lo que permite desplegarlo en hardware con soporte para FP4.

La relevancia de esta ficha radica en que ofrece una alternativa de muy bajo peso (el repositorio ocupa aproximadamente 1,0 GB) para ejecutar un modelo multimodal de 0,8B parámetros en entornos de producción con vLLM y aceleradores NVIDIA Hopper o Blackwell. La cuantización NVFP4 con group-16 y calibración OBS/GPTQ busca preservar la fidelidad respecto al modelo BF16 original, con métricas de divergencia KL y acuerdo top-1 publicadas por el autor.

La información disponible sobre el modelo base (arquitectura exacta, datos de entrenamiento, idiomas soportados y benchmarks estándar) es limitada en la model card proporcionada; se indica explícitamente cuando un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna del base no detallada en la información disponible (tag qwen3_5) |
| Parametros totales | 0,8B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa --max-model-len 1024 |
| Tipos de cuantizacion | NVFP4 (ModelOpt, group-16 FP4 E2M1); W4A16 y W4A4; visión y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo base declara MIT; aplica también la licencia del modelo Qwen subyacente) |
| Formato de pesos | safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint microsoft/Sico-GUI-0.8B (revisión 38c4a817a311). La cuantización se realizó con la técnica OBS/GPTQ sobre pesos en formato NVFP4 de NVIDIA ModelOpt, con granularidad de grupo 16 y tipo FP4 E2M1. Los pesos de la torre de visión y del proyector multimodal se mantienen en BF16 para preservar la calidad de la codificación visual. El tag qwen3_5 sugiere que el modelo base deriva de la familia Qwen 3.5, aunque la model card no detalla la arquitectura interna ni la composición del dataset de entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card tampoco describe innovaciones técnicas como decodificación especulativa o atención lineal. La cuantización admite dos modos: W4A16 (pesos en FP4, activaciones en BF16) en Hopper, y W4A4 (pesos y activaciones en FP4) que requiere hardware Blackwell para ejecución nativa; en Hopper, W4A4 se simula con activaciones FP4 simuladas.

## Capacidades

- Generación de texto conversacional a partir de entradas de imagen y texto (image-text-to-text).
- Procesamiento de capturas de pantalla e imágenes de interfaces gráficas (GUI) junto con instrucciones en lenguaje natural.
- Generación de texto y razonamiento conversacional multi-turno.
- Inferencia cuantizada en FP4 con vLLM mediante `--quantization modelopt_fp4`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas sobre interfaces gráficas: el modelo puede recibir una captura de pantalla y una instrucción en lenguaje natural para interpretar el estado de la UI y generar la siguiente acción o respuesta, gracias a su pipeline image-text-to-text.
- Asistentes de soporte técnico visual: un usuario envía una captura de pantalla de un error o de una pantalla de configuración y el modelo genera una explicación o pasos de resolución en texto, aprovechando la torre de visión en BF16.
- Generación de descripciones y resúmenes de pantallas para accesibilidad: el modelo puede transcribir y describir el contenido de una interfaz para usuarios con discapacidad visual, con un coste de inferencia reducido por el peso FP4.
- Despliegue en producción de bajo coste: con un repositorio de 1,0 GB y soporte en vLLM con `modelopt_fp4`, el modelo puede servirse en GPUs Hopper o Blackwell para cargas conversacionales multimodales con requisitos de memoria ajustados.
- Pruebas de regresión de calidad de cuantización: el modelo sirve como referencia para comparar la fidelidad NVFP4 W4A16 frente a W4A4 mediante las métricas KL y top-1 publicadas, útil en pipelines de evaluación de cuantización.
- Prototipado de agentes GUI en investigación: investigadores pueden integrar el modelo en bucles de interacción con entornos simulados para estudiar el comportamiento de modelos pequeños multimodales en tareas de comprensión de pantallas.
- Evaluación comparativa de cuantizaciones: el modelo permite medir el impacto de NVFP4 frente a GGUF u otros formatos en tareas de chat y texto retenido, según la comparativa incluida en BENCHMARKS.md.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización medidas en NVIDIA H200 (PyTorch) frente al modelo BF16, sobre WikiText-2, chat y texto retenido:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 0,991 GB | 0,055769 | 87,59% | 0,069118 | 87,63% | 0,088914 | 85,13% | 0,071267 | 17/33 + 3/7 |
| Xylolabs NVFP4-W4A4 | 0,991 GB | 0,191319 | 77,61% | 0,210720 | 78,91% | 0,251014 | 75,06% | 0,217685 | 16/33 + 2/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint cuantizado ocupa 0,991 GB; el repositorio completo es de 1,0 GB. La VRAM real depende de la longitud de contexto, el tamaño de lote y el backend; no disponible un valor oficial.
- GPU recomendadas: NVIDIA Hopper (H100, H200) para W4A16; NVIDIA Blackwell para W4A4 nativo. En Hopper, W4A4 se ejecuta con activaciones FP4 simuladas.
- ¿Cabe en GPU consumer? No disponible en la información proporcionada; el soporte de NVFP4 en GPUs consumer no se detalla en la model card.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`. Ejemplo de la model card: `vllm serve Xylolabs/Sico-GUI-0.8B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024 --max-num-batched-tokens 8192`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-NVFP4 | 0,8B (no verificado) | no disponible | NVFP4 (W4A16 / W4A4) | MIT | Hugging Face |
| microsoft/Sico-GUI-0.8B (base) | 0,8B | no disponible | BF16 | MIT | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (modelos multimodales pequeños orientados a GUI) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce divergencia respecto al modelo BF16: el KL medio es 0,071267 en W4A16 y 0,217685 en W4A4, con acuerdos top-1 del 85-88% y 75-79% respectivamente; W4A4 degrada notablemente más la fidelidad.
- En Hopper, W4A4 usa activaciones FP4 simuladas, por lo que el rendimiento y la fidelidad pueden diferir del comportamiento nativo en Blackwell.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación o limitaciones idiomáticas del modelo base en la model card proporcionada.
- La licencia es MIT según el modelo base, pero aplica también la licencia del modelo Qwen subyacente; conviene revisar ambas antes de uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El ejemplo de despliegue limita `--max-model-len` a 1024; no se documenta la longitud de contexto máxima real del modelo.
- La información sobre tool calling, agentes y multilingüismo no está disponible, lo que limita la evaluación para esos casos de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B/tree/38c4a817a311d8c823b45d3f3ef94050acdae9bd
- Model card del modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B/blob/38c4a817a311d8c823b45d3f3ef94050acdae9bd/README.md
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4/blob/main/BENCHMARKS.md
