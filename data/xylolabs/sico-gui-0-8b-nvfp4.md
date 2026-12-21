# Xylolabs/Sico-GUI-0.8B-NVFP4

## Resumen

Sico-GUI-0.8B-NVFP4 es una versión cuantizada en NVFP4 del modelo multimodal microsoft/Sico-GUI-0.8B, publicada por Xylolabs. Se trata de un modelo de 0,8 mil millones de parámetros orientado a tareas de interfaz gráfica (GUI) y conversión de imagen-texto a texto, por lo que combina entrada visual con generación de texto. La cuantización se ha realizado con OBS/GPTQ en formato NVFP4 (grupo-16, FP4 E2M1) mediante ModelOpt, dejando los pesos de visión y el proyector en BF16.

El interés de esta versión reside en su reducido tamaño de repositorio (1,0 GB) y en la posibilidad de ejecutarse en vLLM con cuantización `modelopt_fp4`, lo que facilita el despliegue en GPU Hopper (W4A16) o Blackwell (W4A4 nativo). Es una opción relevante para quienes necesitan un modelo ligero de comprensión de pantallas y generación de texto en entornos con memoria limitada, aunque la información publicada sobre el modelo base es escasa.

La ficha se basa únicamente en los datos disponibles en la model card y en la información de Hugging Face; los aspectos no documentados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto), base qwen3_5 según tags; detalles internos no disponibles |
| Parametros totales | 0,8B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de vLLM usa `--max-model-len 1024` |
| Tipos de cuantizacion | NVFP4 (ModelOpt, grupo-16 FP4 E2M1) con OBS/GPTQ; visión y proyector en BF16; soporta W4A16 y W4A4 |
| Idiomas soportados | No disponibles |
| Licencia | MIT (modelo base) y licencia del modelo Qwen subyacente |
| Formato de pesos | safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo base microsoft/Sico-GUI-0.8B (commit `38c4a817a311`). Según los tags de Hugging Face, la arquitectura subyacente corresponde a `qwen3_5` y el pipeline es `image-text-to-text`, lo que indica un modelo multimodal capaz de procesar imágenes y texto para generar texto. No se detalla en la información disponible el número de capas, dimensiones ocultas, mecanismo de atención ni la composición del dataset de entrenamiento del modelo original.

La cuantización se ha realizado con OBS/GPTQ en formato NVFP4 con grupo de 16 y tipo FP4 E2M1, usando ModelOpt. Los pesos de visión y el proyector se mantienen en BF16. La model card reporta métricas de fidelidad frente a BF16 medidas en NVIDIA H200 (con activaciones FP4 simuladas en Hopper para W4A4): para W4A16, KL medio de 0,071267 y Top-1 medio en torno al 86-88 %; para W4A4, KL medio de 0,217685 y Top-1 medio en torno al 75-79 %. No se documenta si el modelo base recibió RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), orientado a comprensión de interfaces gráficas.
- Cuantización NVFP4 con soporte de inferencia en vLLM mediante `--quantization modelopt_fp4`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Automatización de interfaces gráficas: el modelo puede recibir capturas de pantalla y texto para interpretar elementos de la GUI y generar respuestas o acciones descritas en texto, aprovechando su naturaleza image-text-to-text.
- Asistentes de accesibilidad: descripción de pantallas y elementos visuales en texto para usuarios con discapacidad visual, con un modelo de 0,8B que cabe en GPUs modestas.
- Agentes de escritorio ligeros: integración en pipelines que analizan pantallas y producen instrucciones textuales, con despliegue en vLLM y cuantización NVFP4 para reducir huella de memoria.
- Pruebas de UI automatizadas: generación de descripciones o comprobaciones textuales sobre capturas de interfaz en entornos de CI, donde el tamaño reducido del modelo facilita la ejecución en paralelo.
- Prototipado de asistentes conversacionales multimodales: uso como base para experimentos de chat con entrada de imagen en entornos de investigación con recursos limitados.
- Despliegue en GPU Hopper o Blackwell: servir el modelo con vLLM (`--quantization modelopt_fp4`) para cargas de inferencia de bajo coste, aprovechando W4A16 en Hopper y W4A4 nativo en Blackwell.
- Evaluación de cuantización: uso como referencia para comparar fidelidad NVFP4 frente a BF16 en tareas de visión y texto, dado que la model card publica métricas KL y Top-1.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a BF16, medidas en NVIDIA H200 (W4A4 con activaciones FP4 simuladas en Hopper):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Greedy answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 0,991 GB | 0,055769 | 87,59 % | 0,069118 | 87,63 % | 0,088914 | 85,13 % | 0,071267 | 17/33 + 3/7 |
| Xylolabs NVFP4-W4A4 | 0,991 GB | 0,191319 | 77,61 % | 0,210720 | 78,91 % | 0,251014 | 75,06 % | 0,217685 | 16/33 + 2/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card remite a BENCHMARKS.md para detalles de configuración y comparación con GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 1,0 GB; los pesos cuantizados ocupan 0,991 GB según la model card. La VRAM total dependerá del contexto y de los pesos de visión en BF16, no cuantificados en la información disponible.
- GPU recomendadas: NVIDIA Hopper (W4A16) y Blackwell (W4A4 nativo), según la model card. Las métricas se midieron en H200.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4` (ejemplo: `vllm serve Xylolabs/Sico-GUI-0.8B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024 --max-num-batched-tokens 8192`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoría en la información proporcionada. La model card menciona una comparación con GGUF en BENCHMARKS.md, pero no se incluyen los resultados en el material disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-NVFP4 | 0,8B (no verificado) | No disponible | MIT + licencia Qwen | Hugging Face, vLLM |
| microsoft/Sico-GUI-0.8B | 0,8B | No disponible | MIT | Hugging Face |
| Alternativas de 0,8B multimodales | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan análisis de sesgo.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo de 0,8B orientado a GUI, cabe esperar errores en interpretación de interfaces complejas, pero no hay datos publicados.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y el ejemplo de vLLM usa 1024 tokens; los idiomas soportados no se indican.
- Restricciones de licencia: el modelo base declara MIT, pero también aplica la licencia del modelo Qwen subyacente; conviene revisar ambas antes de uso comercial.
- Caveats para producción: la cuantización W4A4 reduce notablemente la fidelidad frente a W4A16 (Mean KL 0,217685 frente a 0,071267); el soporte nativo W4A4 requiere Blackwell. Los pesos de visión y el proyector permanecen en BF16, por lo que no se benefician de la cuantización. El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene pocas descargas (238) y ningún like en el momento de la consulta, lo que limita la evidencia comunitaria sobre su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B/tree/38c4a817a311d8c823b45d3f3ef94050acdae9bd
- Model card del modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B/blob/38c4a817a311d8c823b45d3f3ef94050acdae9bd/README.md
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
