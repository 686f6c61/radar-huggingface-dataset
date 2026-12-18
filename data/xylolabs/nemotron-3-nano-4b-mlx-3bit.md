# Xylolabs/Nemotron-3-Nano-4B-MLX-3bit

## Resumen

Xylolabs/Nemotron-3-Nano-4B-MLX-3bit es una cuantizacion en 3 bits (formato MLX) del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, un SLM (small language model) desarrollado por NVIDIA y disenado como modelo unificado para tareas de razonamiento y no razonamiento. El modelo base fue entrenado desde cero y comprimido a partir de NVIDIA-Nemotron-Nano-9B-v2 mediante el framework Nemotron Elastic, empleando una arquitectura hibrida compuesta principalmente por capas Mamba-2 y MLP, complementadas con solo cuatro capas de atencion.

Esta variante concreta, publicada por Xylolabs, aplica cuantizacion OBS/GPTQ sobre los pesos BF16 originales para reducir el tamano del repositorio a 1,8 GB, lo que permite ejecutar el modelo en entornos con memoria limitada, especialmente en hardware Apple Silicon mediante la libreria MLX. La cuantizacion a 3 bits (por debajo de 4,5 bits por peso) prioriza la reduccion de memoria frente a la fidelidad numerica, con una degradacion medible respecto al modelo de referencia.

Su relevancia actual radica en que permite desplegar un modelo con capacidad de razonamiento y trazas de pensamiento controlables por prompt de sistema en equipos de consumo, manteniendo una licencia abierta para uso comercial (NVIDIA Nemotron Open Model License).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 + MLP con 4 capas de atencion (familia nemotron_h) |
| Parametros totales | 4B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (OBS/GPTQ, formato MLX); el autor publica tambien 4, 6 y 8 bits |
| Idiomas soportados | Ingles (segun la model card del modelo base) |
| Licencia | NVIDIA Nemotron Open Model License (codigo de configuracion y modelado bajo Apache-2.0) |
| Formato de pesos | MLX safetensors (custom_code, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 emplea una arquitectura hibrida que combina capas Mamba-2 (modelos de espacio de estados) y capas MLP, con unicamente cuatro capas de atencion. Esta configuracion busca reducir el coste computacional y de memoria asociado a la atencion clasica en contextos largos, manteniendo capacidad de modelado. El modelo fue entrenado desde cero por NVIDIA y posteriormente comprimido desde NVIDIA-Nemotron-Nano-9B-v2 usando el framework Nemotron Elastic, documentado en el articulo arXiv:2511.16664.

El modelo esta disenado como un modelo unificado de razonamiento y no razonamiento: genera primero una traza de razonamiento (etiquetas think) y despues la respuesta final, comportamiento que puede controlarse mediante prompt de sistema. Desactivar el razonamiento reduce ligeramente la precision en tareas dificiles. La model card del modelo base indica que el cutoff de datos de preentrenamiento es septiembre de 2024 y que el modelo se mejoro usando Qwen. Esta variante de Xylolabs aplica cuantizacion OBS/GPTQ a 3 bits sobre los pesos BF16 del modelo base (revision `dfaf35de3e30`).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con trazas de pensamiento controlables por prompt de sistema (etiquetas think), activables o desactivables.
- Modo no razonamiento para respuestas directas con menor latencia.
- Capacidad de razonamiento multi-paso orientada a tareas complejas cuando se habilita la traza.
- Ejecucion local en Apple Silicon mediante MLX (`mlx_lm.generate`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: limitadas al ingles segun la model card del modelo base.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede ejecutarse con `mlx_lm.generate` en un Mac con memoria unificada, ocupando solo 1,8 GB de pesos, lo que lo hace adecuado para prototipos y demos sin GPU dedicada.
- Razonamiento en dispositivos con memoria limitada: la cuantizacion a 3 bits permite mantener la capacidad de generar trazas de razonamiento en equipos donde una version BF16 de 4B no cabria comodamente.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de divergencia KL y acuerdo top-1 frente al BF16, por lo que este modelo sirve como referencia para estudiar el impacto de la cuantizacion agresiva en la calidad.
- Generacion de texto en pipelines de prototipado rapido: integrable en scripts de Python con MLX para tareas de generacion y clasificacion textual en ingles.
- Experimentacion academica con arquitecturas hibridas Mamba-2: al ser un modelo pequeno y de pesos abiertos, permite estudiar el comportamiento de arquitecturas SSM hibridas en tareas de razonamiento.
- Despliegue en entornos de desarrollo con recursos restringidos: util para pruebas de integracion de modelos de lenguaje en portatiles Apple donde no se dispone de GPUs NVIDIA.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 en `mlx-lm`, medidas sobre WikiText-2 (80x512), chat (37x512) y held-out (40x512), ademas de una comprobacion greedy de 7 preguntas (BF16 obtiene 6/7):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1,741 | 0,092511 | 83,89% | 0,102855 | 85,31% | 0,092186 | 84,03% | 6/7 |
| Xylolabs MLX 4-bit | 2,237 | 0,020118 | 91,87% | 0,021866 | 92,60% | 0,019649 | 91,97% | 6/7 |
| Xylolabs MLX 6-bit | 3,230 | 0,001872 | 97,41% | 0,001837 | 97,96% | 0,001803 | 97,65% | 6/7 |
| Xylolabs MLX 8-bit | 4,223 | 0,000697 | 98,41% | 0,000639 | 98,88% | 0,000662 | 98,55% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,8 GB para los pesos en 3 bits; el pico real depende de la longitud de contexto y de los buffers de ejecucion, no disponible en la informacion proporcionada.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4) con memoria unificada, dado que el formato es MLX. No se indica compatibilidad con GPUs NVIDIA en esta variante.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada (estimacion basada en el tamano de pesos de 1,8 GB).
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/Nemotron-3-Nano-4B-MLX-3bit --prompt "Hello"`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no son compatibles directamente con pesos MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Nemotron-3-Nano-4B-MLX-3bit | 4B | no disponible | 3-bit MLX | NVIDIA Nemotron Open Model License | Hugging Face (MLX) |
| Xylolabs/Nemotron-3-Nano-4B-MLX-4bit | 4B | no disponible | 4-bit MLX | NVIDIA Nemotron Open Model License | Hugging Face (MLX) |
| Xylolabs/Nemotron-3-Nano-4B-MLX-8bit | 4B | no disponible | 8-bit MLX | NVIDIA Nemotron Open Model License | Hugging Face (MLX) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | BF16 | NVIDIA Nemotron Open Model License | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor, ya que no se proporcionan datos de modelos alternativos de otras familias.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una degradacion notable frente al BF16: el acuerdo top-1 baja al 83,89-85,31% y la divergencia KL es de aproximadamente 0,09-0,10, muy superior a la de las variantes de 4, 6 y 8 bits. No es recomendable para tareas que requieran alta fidelidad numerica.
- Idioma: el modelo base solo soporta ingles segun la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje pequenos; la traza de razonamiento puede aumentar la latencia y no elimina el riesgo.
- Restricciones de licencia: el uso se rige por la NVIDIA Nemotron Open Model License, que debe revisarse antes de un despliegue comercial; el codigo de configuracion y modelado esta bajo Apache-2.0.
- Compatibilidad: los pesos estan en formato MLX y requieren la libreria `mlx`; no son directamente utilizables en ecosistemas como vLLM, llama.cpp o TGI sin conversion.
- Fecha de corte de datos: septiembre de 2024, por lo que el conocimiento del modelo no cubre eventos posteriores.
- El recuento de parametros no esta verificado por la plataforma y no debe inferirse el tamano de pesos o VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Nemotron Elastic (arXiv:2511.16664): https://arxiv.org/pdf/2511.16664
- Nemotron-H tech report (arXiv:2504.03624): https://arxiv.org/abs/2504.03624
- Referencias adicionales citadas en tags: arXiv:2512.20856, arXiv:2512.20848, arXiv:2412.02595
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Coleccion de datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Coleccion de datasets de postentrenamiento v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
