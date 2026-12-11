# Xylolabs/Nemotron-3-Nano-4B-MLX-6bit

## Resumen

Nemotron-3-Nano-4B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, desarrollado por el laboratorio Xylolabs a partir de los pesos originales de NVIDIA. El modelo base pertenece a la familia Nemotron 3 de NVIDIA y emplea la arquitectura `nemotron_h`, un diseno hibrido propietario orientado a generacion de texto conversacional. Con 3.973.556.832 parametros totales (aproximadamente 3,97 mil millones) y un tamano de repositorio de 3,2 GB, esta pensado para ejecutarse en hardware Apple Silicon mediante el framework MLX.

La relevancia de esta ficha concreta reside en la tecnica de cuantizacion aplicada: Xylolabs utiliza un esquema Full-Hessian Block-OBS combinado con GPTQ intra-bloque, incluyendo un refit de la capa `lm_head`. Segun la model card, esta tecnica preserva la fidelidad del modelo original con una divergencia KL muy baja frente a la referencia BF16 en GPU completa, lo que permite desplegar el modelo en entornos con memoria unificada limitada sin una perdida apreciable de calidad.

El modelo esta publicado bajo la NVIDIA Nemotron Open Model License, una licencia de tipo "other" con terminos propios de NVIDIA, y se distribuye en formato safetensors cuantizado a 6 bits. La informacion sobre idiomas soportados no esta disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (hibrida, segun el identificador de arquitectura del modelo base) |
| Parametros totales | 3.973.556.832 (aproximadamente 3,97 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX), con variantes publicadas de 4 bits y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license (NVIDIA Nemotron Open Model License); los ficheros de codigo `configuration_nemotron_h.py` y `modeling_nemotron_h.py` estan bajo Apache-2.0 |
| Formato de pesos | safetensors (MLX, cuantizado a 6 bits) |
| Tamano del repositorio | 3,2 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (commit `dfaf35de`) |
| Libreria | MLX |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `nemotron_h`, identificada como tal en los tags y en los ficheros de modelado del repositorio (`configuration_nemotron_h.py`, `modeling_nemotron_h.py`). Se trata de un diseno hibrido de NVIDIA para la familia Nemotron 3, orientado a generacion de texto y conversacion. La model card de esta cuantizacion no detalla la composicion interna de la arquitectura (atencion, capas recurrentes o mezcla de expertos), ni el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Esa informacion corresponde al modelo base y no se reproduce en la ficha de la version cuantizada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: Full-Hessian Block-OBS combinado con GPTQ intra-bloque, aplicado tambien a la capa `lm_head` mediante refit. El autor reporta metricas de fidelidad medidas contra la referencia BF16 en GPU completa, con un control de auto-KL de `0.000000`. Los resultados de la cuantizacion a 6 bits son una divergencia KL de 0,001836 en WikiText-2 (top-1 del 97,63%), 0,001770 en el conjunto de chat (top-1 del 98,28%) y 0,001746 en el conjunto held-out (top-1 del 97,82%), con una comprobacion de respuesta de 7/7.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- El modelo base es de tipo "Nano" dentro de la familia Nemotron 3, lo que sugiere un enfoque en eficiencia para despliegue en dispositivos con recursos limitados.
- Capacidades especificas de razonamiento, codigo, matematicas, vision o audio: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 3,2 GB permiten cargar el modelo en Macs con memoria unificada de 8 GB o superior, lo que facilita prototipado y desarrollo sin GPU dedicada.
- Asistentes conversacionales en el dispositivo: al ser un modelo conversacional de menos de 4 mil millones de parametros, es adecuado para chatbots de escritorio o aplicaciones locales donde la privacidad impide enviar datos a la nube.
- Evaluacion de tecnicas de cuantizacion: los datos de KL y top-1 publicados lo convierten en una referencia practica para comparar esquemas de cuantizacion (4, 6 y 8 bits) sobre el mismo modelo base.
- Generacion de texto en pipelines de bajo consumo: su tamano reducido permite ejecutarlo en entornos con memoria limitada donde un modelo BF16 completo no cabria.
- Investigacion sobre fidelidad de cuantizacion: la metodologia Full-Hessian Block-OBS + GPTQ intra-bloque puede replicarse o compararse en estudios sobre preservacion de calidad en modelos pequenos.
- Despliegue en entornos de desarrollo con MLX: integrable en flujos de trabajo de ciencia de datos en macOS mediante la libreria MLX, sin necesidad de CUDA.
- Filtrado y clasificacion de texto ligera: para tareas de generacion corta donde el coste computacional es critico, el modelo ofrece un equilibrio entre calidad y recursos.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos disponibles:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63% | 0,001770 | 98,28% | 0,001746 | 97,82% | 7/7 |
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65% | 0,020367 | 93,30% | 0,018886 | 92,78% | 7/7 |
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51% | 0,000598 | 99,02% | 0,000621 | 98,77% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,2 GB para los pesos en 6 bits; con overhead de runtime MLX, se recomienda al menos 4-6 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada suficiente. El formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Cabe en GPU consumer: si, en Macs con memoria unificada de 8 GB o mas. No aplica a GPUs consumer NVIDIA/AMD en este formato.
- Opciones de despliegue: runtime MLX (libreria `mlx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B-MLX-6bit | 3,97 mil millones | no disponible | safetensors MLX 6-bit | NVIDIA Nemotron Open Model License | Hugging Face (43 descargas) |
| Xylolabs Nemotron-3-Nano-4B-MLX-4bit | 3,97 mil millones (base) | no disponible | safetensors MLX 4-bit | NVIDIA Nemotron Open Model License | Hugging Face |
| Xylolabs Nemotron-3-Nano-4B-MLX-8bit | 3,97 mil millones (base) | no disponible | safetensors MLX 8-bit | NVIDIA Nemotron Open Model License | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 3,97 mil millones | no disponible | safetensors BF16 | NVIDIA Nemotron Open Model License | Hugging Face |

Las tres variantes cuantizadas comparten el mismo modelo base y licencia; difieren en tamano y fidelidad. La variante de 6 bits ofrece un equilibrio entre la de 4 bits (mas pequena, mayor perdida de calidad) y la de 8 bits (mas grande, mayor fidelidad). No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto o idioma del modelo base; esa informacion debe consultarse en la ficha de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16.
- La licencia NVIDIA Nemotron Open Model License no es una licencia open source estandar; es necesario revisar sus terminos antes de un uso comercial, ya que puede imponer restricciones adicionales.
- El modelo esta cuantizado a 6 bits, lo que introduce una divergencia KL no nula (aunque baja) respecto a la referencia BF16; para aplicaciones donde la fidelidad exacta sea critica, considerar la variante de 8 bits.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA o AMD sin reconversion.
- El numero de descargas (43) y de likes (0) es bajo, lo que sugiere poca validacion comunitaria hasta la fecha.
- No se dispone de informacion sobre el contexto maximo, los idiomas soportados ni las capacidades de tool calling, lo que dificulta evaluar su idoneidad para produccion sin pruebas adicionales.
- La fecha de creacion del repositorio (2026-12-07) y la de actualizacion (2026-12-10) son recientes; el modelo puede no haber sido sometido a validacion extensa por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4 bits: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio de la herramienta de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit/blob/main/BENCHMARKS.md
