# Vimoo-AI/Vimoo-1.0-ComfyUI

## Resumen

Vimoo-1.0-ComfyUI es el paquete de pesos para ComfyUI de la familia Vimoo-1.0, un conjunto de modelos de generacion de video a partir de texto (T2V) e imagen (I2V) desarrollado por Vimoo-AI. Incluye los pesos de los modelos base T2V e I2V, de aproximadamente 11.700 millones de parametros cada uno, junto con sus variantes destiladas, que permiten inferencia con menos pasos de muestreo. Todos los modelos comparten los codificadores de texto y el VAE, lo que reduce el coste de almacenamiento y despliegue.

El modelo resuelve la tarea de sintesis de video condicionada por prompt textual o por una imagen de referencia, y se distribuye especificamente empaquetado para el ecosistema ComfyUI mediante el repositorio de nodos ComfyUI-Vimoo. La relevancia actual radica en que ofrece una alternativa de pesos abiertos (licencia Apache 2.0) para generacion de video, con soporte tanto de inferencia en ComfyUI como de ejemplos en Diffusers y una variante MLX para Apple Silicon.

La informacion publica disponible no detalla la arquitectura interna mas alla de la referencia a un modelo de difusion con codificador de texto Qwen2.5-VL de 7B, un VAE derivado de Wan 2.2 TI2V y un codificador de vision SigLIP SO400M para la modalidad imagen-a-video. El repositorio completo ocupa 113,7 GB, lo que refleja la presencia de multiples variantes de pesos en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video (detalles internos no disponibles); codificador de texto Qwen2.5-VL 7B, VAE Wan 2.2 TI2V, codificador de vision SigLIP SO400M, codificador ByT5 (Glyph-SDXL-v2) |
| Parametros totales | ≈11,7 mil millones por modelo (T2V e I2V por separado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en bf16 y fp16/fp32 para componentes auxiliares; no se detallan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con ficheros de metadatos `.vimoo.json`), LoRA en safetensors para variantes destiladas |

## Arquitectura y entrenamiento

Vimoo-1.0 es un modelo de difusion para generacion de video que se distribuye en dos variantes funcionales, T2V (texto a video) e I2V (imagen a video), cada una con aproximadamente 11.700 millones de parametros. La canalizacion combina un codificador de texto basado en Qwen2.5-VL de 7B en bf16, un VAE derivado de Wan 2.2 TI2V en fp32 y, para la variante I2V, un codificador de vision SigLIP SO400M en fp16. Ademas, el modelo emplea un codificador ByT5 (Glyph-SDXL-v2) que requiere un paso de conversion especifico mediante la herramienta `convert_byt5.py` incluida en el repositorio de nodos.

Se ofrecen tambien variantes destiladas (T2V Distilled e I2V Distilled) que incluyen un LoRA adicional, orientadas a reducir el numero de pasos de muestreo necesarios en inferencia. La informacion publica no especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el informe tecnico se referencia en el sitio web del proyecto pero sus contenidos no estan incluidos en la informacion proporcionada. Los workflows de ComfyUI usan por defecto atencion SDPA de PyTorch, con soporte opcional para FA2, FA3, FA4 y SageAttention.

## Capacidades

- Generacion de video a partir de texto (T2V) con prompts en ingles.
- Generacion de video a partir de una imagen de referencia (I2V) mediante el codificador SigLIP.
- Variantes destiladas con LoRA para inferencia acelerada con menos pasos.
- Integracion nativa con ComfyUI mediante nodos y plantillas de workflow.
- Compatibilidad con Diffusers para inferencia programatica (entornos separados por dependencias de Transformers).
- Variante MLX para ejecucion en Apple Silicon (repositorio Vimoo-1.0-MLX).
- API online disponible segun la documentacion del proyecto.
- Soporte de codificador ByT5 para renderizado de texto en el video (via Glyph-SDXL-v2).
- No se documentan capacidades de tool calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Prototipado rapido de video generativo en estudios pequenos: con ComfyUI 0.34.0 o superior y una GPU NVIDIA, el equipo puede generar clips a partir de prompts sin desarrollar infraestructura propia, usando las plantillas de workflow incluidas.
- Creacion de storyboards animados: la variante I2V permite partir de un fotograma clave o ilustracion y generar movimiento coherente, util para previsualizar secuencias antes de produccion.
- Generacion de contenido para redes sociales: las variantes destiladas reducen el numero de pasos de muestreo, lo que abarata la generacion por clip en entornos con GPUs de gama alta.
- Iteracion de diseno de producto: a partir de un render estatico, I2V puede producir una animacion de presentacion para validacion interna con stakeholders.
- Investigacion en difusion de video: al publicarse pesos en safetensors con licencia Apache 2.0, es posible hacer fine-tuning o experimentar con el VAE y el codificador de texto en pipelines de investigacion.
- Integracion en herramientas de creacion con API: el proyecto ofrece API online, lo que permite incorporar generacion de video a aplicaciones sin desplegar los 11,7B de parametros localmente.
- Desarrollo en macOS: la variante MLX permite probar el modelo en equipos Apple Silicon sin GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con pesos bf16 de ≈11,7B por modelo, la inferencia requiere en torno a 24 GB o mas solo para el modelo de difusion, a lo que se suma el codificador Qwen2.5-VL 7B y el VAE. El repositorio completo ocupa 113,7 GB en disco.
- GPU recomendadas: NVIDIA con CUDA 13.0 y driver compatible; la informacion no especifica modelos concretos, pero por volumen de pesos se orienta a GPUs de datacenter (A100, H100) o consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: no confirmado; las variantes destiladas reducen pasos de muestreo pero no el tamano de pesos.
- Despliegue: ComfyUI (0.34.0+) con el plugin ComfyUI-Vimoo, Diffusers (ejemplos oficiales) y MLX en Apple Silicon.
- Software: Python 3.10+, PyTorch 2.9.0 con CUDA 13.0, torchvision 0.24.0, torchaudio 2.9.0.
- Atencion: SDPA por defecto; FA2, FA3, FA4 o SageAttention opcionales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vimoo-1.0 (T2V/I2V) | ≈11,7B por variante | no disponible | texto/imagen a video | Apache 2.0 | pesos abiertos en HF |
| Vimoo-1.0-Lite | no disponible | no disponible | texto/imagen a video | no disponible en la informacion | pesos abiertos en HF (repo separado) |
| Wan 2.2 | no disponible | no disponible | texto/imagen a video | no disponible en la informacion | referenciado como base del VAE |

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Solo se declara soporte de ingles (`en`); el rendimiento en castellano no esta documentado.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que la calidad relativa frente a otros modelos no puede verificarse.
- Riesgo de alucinacion visual y de inconsistencias temporales inherente a los modelos de difusion de video; no cuantificado.
- Sesgos de generacion no documentados; el dataset de entrenamiento no se describe.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto depende de componentes de terceros (Qwen2.5-VL, Wan 2.2, SigLIP, Glyph-SDXL-v2) cuyas licencias deben verificarse por separado.
- Requiere CUDA 13.0 y PyTorch 2.9.0, lo que puede limitar el despliegue en infraestructuras con drivers mas antiguos.
- El proceso de conversion del codificador ByT5 anade complejidad al despliegue.
- Los entornos de ComfyUI y Diffusers deben mantenerse separados por conflictos de dependencias de Transformers.
- El modelo tiene 0 descargas en el momento de la consulta, lo que sugiere adopcion muy temprana y escasa validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Vimoo-AI/Vimoo-1.0-ComfyUI
- Modelo base: https://huggingface.co/Vimoo-AI/Vimoo-1.0-Video
- Variante Lite: https://huggingface.co/Vimoo-AI/Vimoo-1.0-Lite-ComfyUI
- Organizacion en Hugging Face: https://huggingface.co/Vimoo-AI
- Web oficial: https://vimoo.ai
- Informe tecnico: https://vimoo.ai/research
- Repositorio ComfyUI-Vimoo: https://github.com/Vimoo-AI/ComfyUI-Vimoo
- Repositorio Vimoo-1.0: https://github.com/Vimoo-AI/Vimoo-1.0
- Repositorio Vimoo-1.0-MLX: https://github.com/Vimoo-AI/Vimoo-1.0-MLX
- Opciones de rendimiento: https://github.com/Vimoo-AI/ComfyUI-Vimoo/blob/main/docs/performance.md
- Codificador Glyph-SDXL-v2: https://huggingface.co/nlpcvcode/Glyph-SDXL-v2
- ByT5 small: https://huggingface.co/google/byt5-small
