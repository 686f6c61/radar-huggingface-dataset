# toxicdog/HiDream-O1-Image-Dev-INT8-ConvRot

## Resumen

HiDream-O1-Image-Dev-INT8-ConvRot es una cuantizacion experimental en INT8 del modelo de difusion HiDream-O1-Image-Dev de HiDream.ai, realizada por el usuario toxicdog y publicada en formato MLX para Apple Silicon. El modelo original es un diffusion transformer capaz de generar imagenes a partir de texto y de editar imagenes existentes mediante una unica red que procesa el prompt, las imagenes de referencia y los pixeles ruidosos, prediciendo la imagen en parches de 32 x 32 pixeles sin VAE ni codificador de texto separado.

Esta version cuantizada reduce el peso de 16,4 GB (BF16) a aproximadamente 9,4 GB mediante cuantizacion simetrica INT8 con rotacion de Hadamard (ConvRot, group size 256) en las 36 capas del transformer, manteniendo las normas en FP32 y los embeddings y el vision tower en BF16. Su relevancia radica en que permite ejecutar generacion y edicion de imagenes de forma local en macOS sobre Apple Silicon con un motor de inferencia propio en C++/MLX, sin Python, PyTorch ni ComfyUI.

Se trata de una release experimental orientada a pruebas en la aplicacion Radiant Canvas del autor, no a un despliegue estandar en Diffusers o ComfyUI, ya que los tensores estan divididos por capas y renombrados para el motor especifico de dicha aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (36 capas) con vision tower para imagenes de referencia; sin VAE ni text encoder separado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | INT8 simetrico con ConvRot (group size 256) en matrices qkv, o, gate_up y down; normas en FP32; embeddings, embedders, capa final y vision tower en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors divididos por capas (layer-0 a layer-35, words, shared, vision), formato MLX para Radiant Canvas |

## Arquitectura y entrenamiento

El modelo base HiDream-O1-Image-Dev es un diffusion transformer en el que una unica red procesa conjuntamente el prompt textual, las imagenes de referencia y los pixeles ruidosos, y predice la imagen resultante en parches de 32 x 32 pixeles. No emplea VAE ni un codificador de texto independiente, lo que simplifica el pipeline de inferencia. La version cuantizada conserva las 36 capas del transformer, con cuatro matrices INT8 por capa (qkv combinada, o, gate_up combinada y down), escala simetrica por fila de salida y rotacion de Hadamard en el lado de entrada de cada peso, lo que exige aplicar la misma rotacion a las activaciones en tiempo de ejecucion.

Los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion se genero a partir de `checkpoints/hidream_o1_image_dev_bf16.safetensors` del repositorio Comfy-Org/HiDream-O1-Image (revision 7b75f4cd7e757d55d9bd1d30fb40375fb446f38c), y el tokenizer se mantiene sin cambios respecto al modelo original. Las tres capas DeepStack merger del vision tower no se incluyen porque el archivo fuente no las contiene.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en parches de 32 x 32 pixeles.
- Edicion de imagenes: redibuja la imagen completa a partir de una o varias imagenes de referencia (hasta 3 en la configuracion de Radiant Canvas).
- Procesamiento conjunto de prompt, imagenes de referencia y pixeles ruidosos en una sola red, sin VAE ni text encoder separado.
- Generacion de texto dentro de la imagen, con mejor resultado a 2048 x 2048 que a 1024 x 1024 segun las pruebas del autor.
- Inferencia local en Apple Silicon mediante MLX y el motor C++/MLX de Radiant Canvas, sin Python, PyTorch ni ComfyUI.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Generacion local de imagenes en macOS: el modelo se integra en Radiant Canvas para crear imagenes a partir de prompts en Apple Silicon, aprovechando la cuantizacion INT8 para reducir el peso a 9,4 GB y ejecutar sin dependencias de Python ni PyTorch.
- Edicion de imagenes con referencias: el modelo acepta hasta 3 imagenes de referencia y redibuja la imagen completa, util para variaciones estilisticas o composiciones guiadas por imagenes de ejemplo.
- Prototipado de pipelines text-to-image en entornos Apple: investigadores que necesitan probar generacion de imagenes en un Mac pueden usar este formato con el motor MLX en lugar de montar un stack completo de Diffusers o ComfyUI.
- Generacion de imagenes con texto integrado a alta resolucion: segun el autor, a 2048 x 2048 el modelo maneja mejor el texto dentro de la imagen, adecuado para carteles o graficos con rotulos.
- Evaluacion de cuantizacion INT8 ConvRot: el repositorio sirve como referencia para medir el impacto de la cuantizacion INT8 con rotacion de Hadamard en un diffusion transformer, comparando con los pesos BF16 originales.
- Experimentacion con resoluciones variables: el modelo admite lados de 512 pixeles o mas en multiplos de 32 hasta aproximadamente 4 megapixeles, util para probar distintos formatos y relaciones de aspecto.
- Integracion en aplicaciones de escritorio nativas: el formato de archivos por capas y los nombres de tensor estan pensados para motores C++/MLX, lo que facilita incrustar la inferencia en apps de escritorio sin runtime de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa aproximadamente 9,4 GB en disco; la memoria necesaria en inferencia no esta documentada, pero al estar orientado a Apple Silicon se ejecuta sobre memoria unificada del Mac.
- GPU recomendadas: Apple Silicon con MLX; no se documentan requisitos para GPU NVIDIA ni AMD.
- Cabe en consumer GPU: no aplica en el formato publicado, ya que los archivos estan preparados para el motor MLX de Radiant Canvas y no cargan en ComfyUI ni Diffusers.
- Opciones de despliegue: Radiant Canvas (motor C++/MLX propio) en macOS; para ComfyUI se indica usar Comfy-Org/HiDream-O1-Image en su lugar.
- Latencia y throughput: no disponibles; la model card menciona 16 pasos de muestreo (frente a 28 del original) con guidance 1 y sin prompt negativo en la configuracion de Radiant Canvas, pero sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiDream-O1-Image-Dev-INT8-ConvRot (este) | no disponible (9,4 GB en INT8) | no aplica | sin benchmarks publicados | MIT | MLX, solo Radiant Canvas |
| HiDream-O1-Image-Dev (original) | no disponible (16,4 GB en BF16) | no aplica | sin benchmarks publicados | MIT | Hugging Face, HiDream.ai |
| Comfy-Org/HiDream-O1-Image | no disponible | no aplica | sin benchmarks publicados | MIT (heredada) | ComfyUI, formato repackaged |

No se dispone de datos de benchmarks ni de comparativas con otros modelos de generacion de imagen en la informacion proporcionada.

## Limitaciones y advertencias

- Las areas lisas pueden mostrar un patron de tejido tenue; los pesos BF16 tambien lo presentan y la cuantizacion INT8 anade algo de grano.
- El texto largo dentro de la imagen suele tener letras incorrectas a 1024 x 1024; el autor recomienda 2048 x 2048 para texto.
- La edicion redibuja la imagen completa, por lo que los detalles fuera del area editada pueden cambiar.
- Los archivos no cargan en ComfyUI ni Diffusers: usan nombres de tensor y division por capas especificos de Radiant Canvas.
- Las tres capas DeepStack merger del vision tower no estan incluidas porque el archivo fuente no las contiene.
- Es una release experimental: el autor recomienda verificar las salidas con prompts propios antes de confiar en ella.
- No es una release oficial de HiDream.ai.
- No se documentan sesgos conocidos ni limitaciones de idioma.
- La licencia MIT permite uso comercial, pero al ser una modificacion no oficial conviene revisar el repositorio original para condiciones adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/toxicdog/HiDream-O1-Image-Dev-INT8-ConvRot
- Modelo base: https://huggingface.co/HiDream-ai/HiDream-O1-Image-Dev
- Repositorio Comfy-Org (fuente de los pesos BF16): https://huggingface.co/Comfy-Org/HiDream-O1-Image
- Radiant Canvas en la Mac App Store: https://apps.apple.com/us/app/radiant-canvas-ai-image-gen/id6802973075
