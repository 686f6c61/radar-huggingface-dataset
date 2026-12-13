# ThalisAI/solstice-80m

## Resumen

Solstice 80M es un modelo de difusion texto-a-imagen especializado en la generacion de sprites de pixel art de 32×32 píxeles con canal alfa (RGBA). Lo desarrolla ThalisAI y se distribuye bajo licencia Apache 2.0. A diferencia de los modelos generativos de imagen de proposito general, Solstice dibuja el sprite directamente a su tamano real, con transparencia binaria limpia, sin reescalado ni eliminacion de fondo posterior. Esto lo hace especialmente adecuado para pipelines de videojuegos donde se necesitan assets pequenos y limpios de forma automatizada.

El modelo de difusion tiene 61,6 millones de parametros y sigue una formulacion de rectified flow sobre una arquitectura transformer, tomando como punto de partida Bhoidy/nyx-image-36m. Utiliza un codificador de texto congelado: por defecto T5Gemma-2b (google/t5gemma-2b-2b-ul2), aunque el autor ofrece alternativas propias mas ligeras de la familia Solstice Prism (60M y 140M) que reducen el consumo de VRAM de unos 6 GB a aproximadamente 1 GB.

La relevancia actual del modelo reside en su eficiencia y especializacion: la variante Turbo de 20 pasos genera un sprite en 0,4 segundos en una sola GPU con ONNX y alcanza unos 50 sprites por segundo en lotes. Ademas, incluye nueve LoRAs de estilo con el script de entrenamiento, un LoRA especifico para tilesets y soporte para ComfyUI y WebGPU en navegador. Se trata de un lanzamiento interino: el autor esta recaptionsionando los datos de entrenamiento a ojo y preve reentrenar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow (punto de partida: Bhoidy/nyx-image-36m) |
| Parametros totales | 61,6 M (modelo de difusion); el codificador de texto es externo (T5Gemma-2b por defecto, o Solstice Prism 60M/140M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponible (los prompts del ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Solstice 80M es un modelo de difusion con formulacion de rectified flow implementado sobre una arquitectura transformer, partiendo de Bhoidy/nyx-image-36m. Genera directamente imagenes RGBA de 32×32 con transparencia binaria, lo que evita el paso de reescalado y la eliminacion de fondo que requieren los modelos de imagen de proposito general. El codificador de texto esta congelado durante el entrenamiento: por defecto se usa T5Gemma-2b (google/t5gemma-2b-2b-ul2), aunque el autor proporciona codificadores alternativos Solstice Prism de 60M y 140M parametros que reducen drasticamente el consumo de memoria.

El modelo se distribuye en varias variantes de destilacion: Regular, Turbo 20 pasos, Turbo 10 pasos y Turbo 5 pasos, lo que permite intercambiar calidad por velocidad. Los datos de entrenamiento se generan parcialmente con Krea 2 y los LoRAs de pixel art del autor, y posteriormente se revisan y recaptionsionan a ojo antes de incorporarse al conjunto de entrenamiento. El autor advierte que esta es una version interina y que los pesos, prompts y ejemplos cambiaran tras el reentrenamiento con las nuevas captiones. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion texto-a-imagen de sprites de pixel art de 32×32 píxeles en formato RGBA con transparencia binaria.
- Generacion directa a tamano real, sin reescalado ni eliminacion de fondo posterior.
- Variantes de destilacion para distintos regimenes de velocidad: Regular, Turbo 20 pasos, Turbo 10 pasos y Turbo 5 pasos.
- Soporte de LoRAs de estilo: nueve LoRAs incluidos con el script de entrenamiento (entrenables en unos 15 minutos).
- Generacion de tilesets: el LoRA Solstice Tileset dibuja un conjunto de 16 tiles de terreno a partir de dos nombres de materiales.
- Integracion con ComfyUI mediante Pixel Art Nodes, con soporte de LoRAs y tilesets.
- Ejecucion en navegador mediante WebGPU.
- Exportacion a ONNX para inferencia optimizada.
- Generacion por lotes con alto throughput (unos 50 sprites por segundo en lotes).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Generacion automatizada de assets para videojuegos: el modelo produce sprites de 32×32 con alfa limpio directamente, lo que permite poblar bibliotecas de personajes, objetos y enemigos sin postprocesado manual.
- Creacion de tilesets para mapas: con el LoRA Solstice Tileset se genera un conjunto de 16 tiles de terreno a partir de dos nombres de materiales, agilizando el diseno de niveles.
- Prototipado rapido de estilos visuales: los nueve LoRAs de estilo y el entrenamiento en 15 minutos permiten a un estudio adaptar el modelo a su direccion artistica concreta y validar variaciones en ciclos cortos.
- Pipelines de contenido procedural: con unos 50 sprites por segundo en lotes y ONNX, el modelo puede integrarse en generadores procedurales que necesiten assets bajo demanda en tiempo de ejecucion o en preproduccion.
- Herramientas creativas en navegador: el Space WebGPU permite a artistas y disenadores probar prompts sin instalar nada, util para demos y evaluacion rapida.
- Integracion en flujos de ComfyUI: los Pixel Art Nodes permiten encadenar Solstice con otros nodos de un pipeline de arte 2D, incluyendo LoRAs y tilesets, para produccion de assets en estudio.
- Despliegue en hardware modesto: con el codificador Solstice Prism 60M o 140M el modelo cabe en aproximadamente 1 GB de VRAM, lo que habilita inferencia en GPUs de consumo y entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta datos de velocidad: 0,4 segundos por sprite con la variante Turbo 20 pasos en ONNX sobre una GPU, y aproximadamente 50 sprites por segundo en lotes. No se proporcionan metricas de calidad tipo FID, CLIP score ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB con el codificador T5Gemma-2b por defecto; aproximadamente 1 GB con los codificadores Solstice Prism 60M o 140M.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona "una GPU" para las mediciones de velocidad y el despliegue en WebGPU en navegador.
- Cabe en GPU de consumo: si, especialmente con los codificadores Prism ligeros (unos 1 GB de VRAM).
- Opciones de despliegue: PyTorch (generate.py), ONNX, ComfyUI (Pixel Art Nodes) y WebGPU en navegador.
- Latencia y throughput: 0,4 s por sprite con Turbo 20 pasos en ONNX; unos 50 sprites por segundo en lotes.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos de generacion de sprites de pixel art con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Lanzamiento interino: el autor advierte que los datos se estan recaptionsionando y que los pesos, prompts y ejemplos cambiaran tras el reentrenamiento.
- Especializacion estrecha: el modelo solo genera sprites de 32×32 en pixel art; no es un modelo de imagen de proposito general.
- El codificador de texto por defecto (T5Gemma-2b) esta sujeto a los terminos de Gemma y requiere aceptarlos y autenticarse en Hugging Face; existe la alternativa de usar los codificadores Prism para evitar la descarga con gating.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del codificador de texto T5Gemma-2b, que es un componente separado con su propia licencia.
- No se especifican limitaciones de contexto ni de idioma; los prompts de ejemplo estan en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-80m
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-80m-webgpu
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de tilesets: https://huggingface.co/ThalisAI/solstice-tileset-lora
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Codificador Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- LoRAs de pixel art Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Codificador de texto base: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Arquitectura de partida: https://huggingface.co/Bhoidy/nyx-image-36m
