# Poij134/Qwen-Image-2.1-Uncensored-Abenzerps-GGUF

## Resumen

Qwen-Image-2.1-Uncensored-Abenzerps-GGUF es una redistribucion cuantizada del modelo de generacion de imagenes Qwen-Image-2.1 desarrollado por el equipo Qwen de Alibaba. El autor del repositorio, Poij134 (con enlaces a la cuenta abenzerps), publica versiones GGUF y safetensors del transformer de difusion, junto con el text encoder Qwen3-VL de 8B y el VAE, empaquetados para su uso en ComfyUI mediante el nodo ComfyUI-GGUF. El objetivo declarado es permitir la generacion local de imagenes en hardware de consumo, evitando la dependencia de APIs en la nube.

El modelo base es un sistema text-to-image de la familia Qwen-Image, con un transformer de difusion de aproximadamente 7.115 millones de parametros (7.115.124.736 segun el dato real de safetensors) y un text encoder multimodal Qwen3-VL de 8B. La variante "Uncensored" implica que el autor ha eliminado o relajado los filtros de seguridad del modelo original, algo que debe tenerse en cuenta por sus implicaciones legales y eticas.

La relevancia actual radica en la combinacion de un pipeline de difusion de alta calidad con cuantizaciones que caben en GPUs de consumo (desde 4.05 GB en Q4_0 hasta 14.23 GB en BF16), y en la integracion directa con ComfyUI, el entorno de referencia para flujos de generacion de imagenes open source. No obstante, el repositorio no incluye informacion sobre benchmarks propios, idiomas soportados ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (base Qwen-Image-2.1) + text encoder Qwen3-VL 8B + VAE |
| Parametros totales | 7.115.124.736 (transformer de difusion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8, INT8 ConvRot, NVFP4, MLX 4-bit, MLX 6-bit, MLX 8-bit, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other" en el repositorio) |
| Formato de pesos | GGUF y safetensors |
| Tamano del repo | 105.2 GB |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de difusion latente con un transformer como backbone (arquitectura tipo DiT, aunque el repositorio no detalla la variante exacta). El pipeline se compone de tres piezas: el transformer de difusion Qwen-Image-2.1 (7.115 millones de parametros), un text encoder Qwen3-VL de 8B que procesa las instrucciones de texto y el VAE que codifica y decodifica las imagenes en el espacio latente. El repositorio incluye el text encoder en BF16 (17.53 GB) e INT8 ConvRot (9.35 GB), y el VAE en BF16 (676 MB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un benchmark grafico (assets/Qwen-Image-2.1-Benchmark.png) pero no incluye los datos numericos ni la metodologia. La variante "Uncensored" sugiere que el autor ha modificado los pesos o los filtros de seguridad del modelo original, pero no se documenta el proceso de modificacion ni su alcance.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) mediante el pipeline de difusion.
- Procesamiento de prompts complejos gracias al text encoder Qwen3-VL de 8B, que aporta comprension multimodal del texto.
- Compatibilidad con ComfyUI y ComfyUI-GGUF para flujos de trabajo nodales y automatizacion.
- Cuantizaciones multiples que permiten ejecucion en GPUs de consumo y en Apple Silicon (variantes MLX).
- Capacidad de generar contenido sin los filtros de seguridad del modelo original (variante "Uncensored"), lo que amplia el rango de prompts aceptados pero conlleva riesgos.
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio.

## Casos de uso

- Generacion de ilustraciones para proyectos creativos personales: el modelo puede producir imagenes a partir de descripciones detalladas usando la cuantizacion Q4_K_M (4.60 GB), adecuada para GPUs de consumo con 8 GB de VRAM.
- Prototipado rapido de conceptos visuales en estudios de diseno: con el text encoder INT8 (9.35 GB) y el transformer Q8_0, se pueden iterar prompts en ComfyUI para explorar variaciones de estilo antes de producir assets finales.
- Creacion de datasets sinteticos de imagenes: el pipeline permite generar lotes de imagenes con caracteristicas controladas mediante prompts, util para aumentar datos de entrenamiento en tareas de vision por computador.
- Desarrollo de flujos de trabajo automatizados en ComfyUI: la integracion con nodos permite encadenar generacion, upscaling y postprocesado en un solo grafo, replicable en produccion.
- Investigacion sobre difusion y cuantizacion: las multiples variantes (GGUF, MLX, NVFP4) permiten comparar la calidad de generacion segun el nivel de compresion en un mismo hardware.
- Generacion de contenido artistico sin restricciones tematicas: la variante "Uncensored" permite explorar prompts que el modelo original rechazaria, util en contextos de investigacion sobre sesgos y seguridad en modelos generativos.
- Despliegue en Apple Silicon: las variantes MLX 4-bit (4.00 GB) y 6-bit (5.78 GB) permiten ejecutar el modelo en Macs con memoria unificada, sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye una imagen de benchmark (assets/Qwen-Image-2.1-Benchmark.png) pero no se proporcionan los valores, la metodologia ni los modelos comparados.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4.05 GB (Q4_0) y 14.23 GB (BF16) para el transformer de difusion, mas el text encoder (9.35 GB en INT8 o 17.53 GB en BF16) y el VAE (676 MB). El total puede oscilar entre aproximadamente 14 GB y 32 GB segun la combinacion elegida.
- GPU recomendadas: RTX 4090 (24 GB) para BF16 o FP8 con text encoder BF16; RTX 3080/4070 (10-12 GB) para Q4_K_M con text encoder INT8; A100/H100 para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_0, Q4_K_M o Q5_K_M y text encoder INT8. La combinacion Q4_K_M + INT8 requiere aproximadamente 14 GB de VRAM.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (fork de leejet), y variantes MLX para Apple Silicon. No se documenta soporte para vLLM, llama.cpp u Ollama, ya que es un modelo de difusion, no un LLM.
- Latencia y throughput: no disponibles. Dependen del hardware, la cuantizacion y el numero de pasos de difusion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored (este) | 7.115 M (transformer) | no disponible | qwen-research | GGUF, safetensors | Hugging Face |
| Qwen-Image-2.1 (base) | 7.115 M (transformer) | no disponible | qwen-research | safetensors | Hugging Face |
| FLUX.1-dev | no disponible | no disponible | no comercial | safetensors, GGUF | Hugging Face |
| Stable Diffusion 3.5 Large | no disponible | no disponible | stability-ai community | safetensors | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La variante "Uncensored" elimina o relaja los filtros de seguridad, lo que puede facilitar la generacion de contenido danino, ilegal o sexualmente explicito. El uso en produccion conlleva riesgos legales y reputacionales.
- La licencia qwen-research puede restringir el uso comercial. Es necesario revisar los terminos exactos del modelo base antes de desplegarlo en un producto.
- No se documentan los sesgos del modelo. Al derivar de un modelo entrenado con datos web a gran escala, es probable que reproduzca sesgos de genero, raza y cultura, pero no hay informacion cuantitativa.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar imagenes que no corresponden fielmente al prompt o que contienen artefactos.
- No se especifican los idiomas soportados por el text encoder en el contexto de generacion de imagenes; el rendimiento puede variar segun el idioma del prompt.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El tamano del repo (105.2 GB) incluye todas las cuantizaciones y archivos auxiliares; descargar el conjunto completo requiere espacio considerable.
- La integracion con ComfyUI depende de un fork especifico (leejet/ComfyUI-GGUF); versiones antiguas pueden fallar con el error "Unknown model architecture!".
- No hay informacion sobre el proceso de entrenamiento ni sobre la modificacion "Uncensored", lo que impide evaluar su calidad y seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Poij134/Qwen-Image-2.1-Uncensored-Abenzerps-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio del autor alternativo: https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-GGUF (fork recomendado): https://github.com/leejet/ComfyUI-GGUF
- ComfyUI-GGUF (original): https://github.com/city96/ComfyUI-GGUF
