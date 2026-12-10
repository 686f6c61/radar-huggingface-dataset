# ThalisAI/solstice-80m

## Resumen

Solstice 80M es un modelo de difusion de texto a imagen especializado en la generacion de sprites de pixel art de 32x32 píxeles con canal alfa (RGBA). Lo desarrolla ThalisAI y se distribuye bajo licencia Apache 2.0. A diferencia de los modelos generativos de imagen de gran escala, Solstice dibuja el sprite directamente a su tamano final, con transparencia binaria limpia, sin reescalado ni eliminacion de fondo posterior. Esto lo hace especialmente practico para pipelines de videojuegos, donde el alfa correcto y la rejilla de pixeles son requisitos estrictos.

El modelo de difusion tiene 61,6 millones de parametros y utiliza una arquitectura transformer con formulacion de rectified flow. Se acompana de un codificador de texto congelado basado en T5Gemma-2b, aunque el autor ofrece alternativas ligeras (Solstice Prism de 60M y 140M) que reducen el consumo de VRAM de unos 6 GB a aproximadamente 1 GB manteniendo una calidad de salida muy similar. La variante Turbo de 20 pasos genera un sprite en 0,4 segundos en una sola GPU y alcanza unos 50 sprites por segundo en lotes.

La relevancia actual del modelo reside en su especializacion y eficiencia: no compite con modelos generativos de proposito general, sino que resuelve un problema concreto (generacion de assets pixel art con transparencia) con un coste computacional minimo, soporte ONNX y WebGPU para ejecucion en navegador, e integracion con ComfyUI mediante nodos dedicados. Se trata, ademas, de una release interina: el autor esta recaptionando los datos de entrenamiento y planea reentrenar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow |
| Parametros totales | 61,6 M (modelo de difusion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en texto; idioma de entrenamiento no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Solstice 80M es un modelo de difusion con arquitectura transformer y formulacion de rectified flow, cuyo punto de partida arquitectonico es Bhoidy/nyx-image-36m. El modelo de difusion propiamente dicho tiene 61,6 M de parametros y opera sobre imagenes de 32x32 píxeles con cuatro canales (RGBA), generando directamente la transparencia binaria sin postprocesado. El codificador de texto es google/t5gemma-2b-2b-ul2, que permanece congelado durante el entrenamiento; el autor ofrece variantes destiladas propias (Solstice Prism 60M y 140M) para reducir requisitos de memoria.

El modelo se distribuye en varias variantes de pasos (Regular y Turbo de 20, 10 y 5 pasos), lo que sugiere un proceso de destilacion por destilacion de pasos (step distillation) a partir del modelo base. Los datos de entrenamiento consisten en sprites de pixel art generados con Krea 2 y sus LoRAs de pixel art, revisados y recaptionados manualmente por el autor. La model card indica que se trata de una release interina y que los datos estan siendo recaptionados por ojo para un futuro reentrenamiento. Se incluyen nueve LoRAs de estilo con el script de entrenamiento, que permite entrenar una LoRA nueva en unos 15 minutos.

## Capacidades

- Generacion de texto a imagen especializada en sprites de pixel art de 32x32 píxeles en formato RGBA.
- Transparencia binaria nativa: el canal alfa se genera directamente, sin necesidad de eliminacion de fondo.
- Generacion a tamano real, sin reescalado ni downsizing posterior.
- Variantes Turbo de 20, 10 y 5 pasos para distintos compromisos entre velocidad y calidad.
- Soporte de LoRAs de estilo (nueve incluidas) para controlar la estetica de salida.
- Generacion de tilesets: la LoRA Solstice Tileset dibuja un conjunto de 16 tiles de terreno a partir de dos nombres de materiales.
- Ejecucion en navegador mediante WebGPU (Space oficial).
- Exportacion a ONNX para despliegue optimizado.
- Integracion con ComfyUI mediante el repositorio comfyui-pixel-art-nodes.
- No se documentan capacidades de tool calling, agentes, vision ni audio; es un modelo exclusivamente de generacion de imagen.

## Casos de uso

- Generacion de assets para videojuegos indie: el modelo produce sprites de 32x32 con alfa limpio directamente utilizables en motores como Godot o Unity, eliminando el trabajo manual de recorte y ajuste a la rejilla de pixeles.
- Prototipado rapido de personajes y objetos: con 0,4 s por sprite en la variante Turbo de 20 pasos, un disenador puede iterar decenas de variantes de un mismo concepto en segundos durante una sesion de ideacion.
- Creacion de tilesets para mapas: la LoRA Solstice Tileset genera un conjunto coherente de 16 tiles de terreno a partir de dos materiales, lo que acelera la construccion de escenarios con estilo consistente.
- Generacion por lotes en pipelines de contenido: con un throughput de unos 50 sprites por segundo, el modelo puede alimentar procesos automatizados de generacion de catalogos de assets o variaciones masivas para tiendas de recursos.
- Entrenamiento de LoRAs de estilo propio: el script incluido permite entrenar una LoRA nueva en unos 15 minutos, de modo que un estudio puede adaptar el modelo a su paleta y estetica concreta sin grandes recursos.
- Ejecucion en el navegador para demos y herramientas ligeras: el Space con WebGPU permite probar el modelo sin instalacion, util para herramientas de diseno accesibles o demos para clientes.
- Integracion en flujos de trabajo de ComfyUI: los nodos de pixel art permiten encadenar Solstice con otras etapas del pipeline (upscaling, composicion, etc.) dentro de la interfaz de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, etc.) en la informacion disponible. La model card incluye datos de velocidad: 0,4 s por sprite con la variante Turbo de 20 pasos en ONNX sobre una GPU, y aproximadamente 50 sprites por segundo en lotes. Tambien se documenta el consumo de memoria: unos 6 GB de VRAM con el codificador T5Gemma-2b y aproximadamente 1 GB con los codificadores Prism de 60M o 140M.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB con el codificador de texto T5Gemma-2b; aproximadamente 1 GB con los codificadores Solstice Prism de 60M o 140M.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para la configuracion completa; para la configuracion ligera, una GPU consumer de gama media es suficiente.
- Cabe en GPU consumer: si, tanto en la configuracion completa como en la ligera.
- Opciones de despliegue: PyTorch (script generate.py incluido), ONNX, WebGPU en navegador, ComfyUI mediante nodos dedicados.
- Latencia y throughput: 0,4 s por sprite con Turbo 20 pasos en ONNX; unos 50 sprites por segundo en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice 80M | 61,6 M (difusion) | Sprites 32x32 RGBA | Apache 2.0 | Hugging Face, ONNX, WebGPU |
| Bhoidy/nyx-image-36m | 36 M (punto de partida arquitectonico) | no disponible | no disponible | Hugging Face |
| Krea 2 (con LoRAs de pixel art) | no disponible | no disponible | no disponible | Usado para generar datos de entrenamiento |

No se dispone de datos de benchmarks comparativos con estos u otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Release interina: el autor advierte que los pesos, prompts y ejemplos pueden cambiar, y que el modelo sera reentrenado sobre nuevas captions.
- Dominio muy restringido: solo genera sprites de pixel art de 32x32; no es un modelo generativo de imagen de proposito general.
- El codificador de texto T5Gemma-2b esta sujeto a los terminos de Gemma y requiere aceptacion previa y autenticacion en Hugging Face; las alternativas Prism evitan esta restriccion.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un modelo de imagen, el riesgo principal es la generacion de sprites incoherentes o fuera de estilo.
- No se especifican los idiomas de los prompts soportados; la model card solo muestra ejemplos en ingles.
- La licencia Apache 2.0 permite uso comercial, pero el codificador T5Gemma subyacente tiene sus propios terminos que deben verificarse por separado.
- El rendimiento de 0,4 s por sprite y 50 sprites/s corresponde a la variante Turbo de 20 pasos en ONNX sobre una GPU no especificada; los tiempos pueden variar segun el hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-80m
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-80m-webgpu
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Tileset: https://huggingface.co/ThalisAI/solstice-tileset-lora
- Codificador Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Codificador Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- LoRAs de pixel art Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Punto de partida arquitectonico: https://huggingface.co/Bhoidy/nyx-image-36m
- Codificador de texto: https://huggingface.co/google/t5gemma-2b-2b-ul2
