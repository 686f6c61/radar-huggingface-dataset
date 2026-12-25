# pskeough/Pinax

## Resumen

Pinax es una versión cuantizada y aligerada de FLUX.2 [klein] 4B, el modelo de generación de imágenes de Black Forest Labs, publicada por el usuario pskeough como release independiente y no afiliada a Black Forest Labs. Su objetivo es reducir de forma drástica el peso en disco y el consumo de VRAM para poder ejecutar generación y edición de imágenes en ComfyUI sobre GPUs de consumo, manteniendo un compromiso razonable de calidad.

El paquete sustituye el codificador de texto Qwen3-4B (8,04 GB) por Qwen3-0.6B más un traductor entrenado específicamente (748,9 MB), reemplaza el VAE completo por el decodificador TAEF2 (5,36 MB) y almacena 80 capas del modelo de imagen en 4 bits mientras el resto permanece en bf16. El resultado son 3,2 GB de repositorio frente a los cerca de 15 GB del stack original.

Es relevante ahora porque permite generar y repintar imágenes con calidad de modelo fundacional en tarjetas de 16 GB —el autor reporta 4,9 GB de pico frente a 10,4 GB del original en una RTX 5060 Ti— con latencias de 1,3 a 2,1 segundos por imagen. La licencia es Apache 2.0 y el modelo base es de tipo texto-a-imagen e imagen-a-imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de FLUX.2 [klein] 4B modificado (80 capas en int4, resto en bf16); codificador de texto Qwen3-0.6B mas traductor; decodificador TAEF2 |
| Parametros totales | No disponible en numero de parametros; el modelo base es FLUX.2 [klein] 4B. Peso del modelo de imagen: 2.464.249.672 bytes |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (no aplica como ventana de contexto textual; el prompt lo procesa Qwen3-0.6B, cuya longitud de contexto no se especifica) |
| Tipos de cuantizacion | int4 (w4a8 en el modelo de imagen, 80 capas en 4 bits); resto de capas en bf16 |
| Idiomas soportados | No disponible (las etiquetas del repo no indican idiomas; los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; workflows en formato API de ComfyUI (JSON) |

## Arquitectura y entrenamiento

Pinax es un modelo de difusión derivado de FLUX.2 [klein] 4B. La modificación afecta a cuatro componentes. En primer lugar, el modelo de imagen pasa de 7.751.109.744 bytes en bf16 a 2.464.249.672 bytes, con 80 capas almacenadas en 4 bits y el resto en bf16; el autor indica que este componente solo se almacenó con menos bits y no se reentrenó. En segundo lugar, el codificador de texto Qwen3-4B se reemplaza por Qwen3-0.6B (sin cambios) más un traductor entrenado, que mapea las representaciones del modelo pequeño a las del original. En tercer lugar, el decodificador VAE completo se sustituye por TAEF2 (5,36 MB), manteniéndose el VAE completo únicamente para leer la imagen de entrada en el modo paint-over. Por último, el proceso de muestreo se reemplaza por un esquema en dos fases: dibujo a media resolución durante 2 o 3 pasos, upscale latente 2x y un paso final a resolución completa.

El traductor se entrenó partiendo de gafr1/translator en dos rondas, la segunda iniciada desde el mejor fichero de la primera, usando como objetivo la salida del modelo original (la model card se corta en este punto, por lo que no se detallan más datos como número de tokens o composición del dataset). No se describe entrenamiento con RLHF o DPO. Los pesos fueron creados y probados con ComfyUI 0.37.0, comfy-kitchen 0.2.35 y PyTorch 2.14.0 con CUDA 13.0; versiones anteriores de ComfyUI podrían no leer el formato de 4 bits.

## Capacidades

- Generación de imágenes a partir de una frase (prompt-only), equivalente a texto-a-imagen.
- Edición y repintado de imágenes de entrada (paint-over), equivalente a imagen-a-imagen con instrucción textual.
- Edición guiada por prompt sobre escenas 3D renderizadas: convierte una escena 3D en pintura al oleo o en fotografía según el prompt.
- Modificación de escenas, como cambio de día a noche, con la misma composición de la imagen de entrada.
- Integración nativa en ComfyUI mediante workflows en formato API (envío a `/prompt`) y nodos propios en `custom_nodes/pinax_nodes/`, sin paquetes Python extra.
- Dos rutas de inferencia configurables: normal (3 pasos a media resolución, 0,25 MP de entrada) y fast (2 pasos, 0,125 MP), con menor fidelidad a la imagen original en la ruta rápida.
- Control de resolución (dimensiones finales divisibles por 32) y de semilla por paso.
- No tiene capacidades de visión, audio, tool calling ni razonamiento de agentes; es un modelo generativo de imagen.

## Casos de uso

- Generacion de ilustraciones en estacion de trabajo de consumo: con 4,9 GB de pico de VRAM y 1,3-1,5 segundos por imagen en una RTX 5060 Ti de 16 GB, permite iterar prompts localmente en ComfyUI sin GPU de datacenter.
- Repintado de escenas 3D para previsualizacion de estilo: el modo paint-over convierte un render de bloqueo en una pintura al oleo o una fotografia que sirve de guia artistica antes de producir el render final.
- Edicion rapida de imagenes en pipelines de contenido: cambio de iluminacion (dia a noche) o de ambiente manteniendo las proporciones de entrada, con el workflow en formato API enviado a `/prompt` de un ComfyUI en servicio.
- Prototipado de variaciones visuales con la ruta fast: 1,3 segundos por imagen en prompt-only permite explorar decenas de variantes por prompt antes de fijar una semilla y resolver el resultado en la ruta normal.
- Produccion automatizada en batch: los ficheros de workflow JSON y los nodos propios permiten scriptear lotes de imagenes a partir de una lista de prompts y tamano fijo, con semillas controladas por nodo.
- Prototipado artistico conceptual a partir de una frase: el modo prompt-only a 1344 x 768 genera imagenes de referencia en menos de 2 segundos, util para moodboards y seleccion de conceptos.
- Integracion como herramienta de conversion estilo-foto para marketing inmobiliario o de producto: se parte de una escena simple y se repinta como fotografia con el prompt adecuado, sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, etc.) en la informacion disponible. El autor sí reporta mediciones de tiempo y memoria en una RTX 5060 Ti de 16 GB con el modelo ya cargado, comparando el original (`flux-2-klein-4b-fp8.safetensors`, 4,07 GB, con codificador Qwen3-4B int4 de 3,85 GB y cuatro pasos a tamano completo) frente a Pinax:

| Tarea (mediana) | Original (s) | Pinax normal (s) | Pinax fast (s) |
|---|---|---|---|
| Pintar desde una frase (8 prompts) | 3,9 | 1,5 | 1,3 |
| Editar una imagen (5 prompts) | 7,6 | 2,1 | 1,7 |
| Repintar una escena 3D (6 prompts) | 7,6 | 2,0 | 1,6 |

Pico de memoria al repintar a 1344 x 768: 10,4 GB en el original y 4,9 GB en Pinax. No se midio el codificador completo de 8,04 GB.

## Requisitos de hardware

- VRAM estimada: 4,9 GB de pico medida en repintado a 1344 x 768; inferencia texto-a-imagen con tamaño similar deberia quedar por debajo de ese valor, aunque no se reporta cifra exacta.
- GPU recomendadas: la unica tarjeta probada es una RTX 5060 Ti de 16 GB, en la que cabe holgadamente. Por el pico medido, cualquier GPU de consumo con al menos 8 GB de VRAM deberia ser suficiente, aunque el autor no lo ha verificado.
- No ha sido probada en A100, H100 ni RTX 4090 segun la model card.
- Opciones de despliegue: ComfyUI 0.37.0 (version de referencia), con comfy-kitchen 0.2.35, PyTorch 2.14.0 y CUDA 13.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. Los workflows se ejecutan en formato API contra el endpoint `/prompt`.
- Latencia y throughput: 1,3-1,5 s por imagen en prompt-only, 1,7-2,1 s en edicion/paint-over en RTX 5060 Ti 16 GB; la primera imagen tras arrancar ComfyUI tarda mas.
- Requiere descargar de terceros `qwen3_0.6b.safetensors` (Qwen/Qwen3-0.6B), `flow_upscaler.safetensors` (TensorForger/FlowUpscaler) y, para paint-over, el VAE de black-forest-labs/FLUX.2-klein-4B, ademas de los propios ficheros del repositorio (3,2 GB).

## Comparativa con modelos similares

| Modelo | Peso del stack | Pico VRAM probado | Latencia por imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinax (este) | 3,2 GB de repo; modelo de imagen 2,46 GB | 4,9 GB (RTX 5060 Ti, repintado 1344x768) | 1,3-2,1 s | Apache 2.0 | Hugging Face, ComfyUI |
| FLUX.2 [klein] 4B (original) | Modelo de imagen 7,75 GB bf16; codificador 8,04 GB | 10,4 GB en la misma prueba con FP8 + codificador int4 | 3,9-7,6 s en la misma prueba | no disponible en la informacion proporcionada | black-forest-labs/FLUX.2-klein-4B |
| Qwen3-0.6B | 1,5 GB (codificador, no generador de imagen) | no aplica | no aplica | no disponible en la informacion proporcionada | Componente del stack, no alternativa |

No se han encontrado en la informacion otras alternativas de imagen-a-imagen comparables con datos de rendimiento; la comparativa se limita al modelo base y a los componentes del stack.

## Limitaciones y advertencias

- El texto que aparece en las imagenes (letreros, etiquetas, firmas) suele salir ilegible y puede generar escritura falsa incluso sin pedirla en el prompt.
- La ruta fast modifica la imagen de entrada mas que la ruta normal; no es adecuada cuando se requiere fidelidad alta respecto al original.
- Las personas derivan mas que los lugares: caras, pelo y ropa se alejan de la entrada o de lo que dibuja el modelo original.
- El codificador de texto pequeno puede interpretar el prompt de forma distinta al original, por lo que la misma semilla no produce la misma imagen que FLUX.2 [klein] 4B.
- No incluye filtro de seguridad; aplican las limitaciones y usos fuera de alcance de la model card del modelo base.
- El modelo de imagen solo se cuantizo, no se reentreno; las capacidades y sesgos del modelo base se heredan.
- La cuantizacion int4 exige ComfyUI 0.37.0 o posterior segun las pruebas del autor; la version minima exacta compatible no esta documentada.
- El modelo de texto Qwen3-0.6B debe descargarse por separado y renombrarse, y el paquete necesita tres ficheros externos adicionales para funcionar.
- El modelo es un release independiente: no esta hecho, patrocinado ni respaldado por Black Forest Labs.
- No hay informacion sobre idiomas soportados ni sobre uso comercial mas alla de la licencia Apache 2.0 declarada en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pskeough/Pinax
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Codificador de texto: https://huggingface.co/Qwen/Qwen3-0.6B
- Upscaler latente: https://huggingface.co/TensorForger/FlowUpscaler
- Traductor base: https://huggingface.co/gafr1/translator
- Documentacion del repositorio: `FILES.md`, `METHODS.md`, `AGENTS.md` y carpeta `nodes/pinax_nodes/` dentro del repositorio
