# Neural-Labs/Durox-1.0

## Resumen

Durox 1.0 es un modelo de generación de vídeo texto-a-vídeo (text-to-video) desarrollado por Neural-Labs. Se trata de un fine-tune del módulo de movimiento de AnimateDiff-Lightning sobre el modelo de imagen fotorrealista Stable Diffusion 1.5 emilianJR/epiCRealism. El modelo genera clips cortos de 2 a 4 segundos a 24 fps con resolución de 384x256 píxeles, orientados a escenas realistas de animales, personas y objetos en distintos entornos.

La propuesta del modelo no es un modelo fundacional de vídeo de gran escala, sino una adaptación práctica y ligera (1,0 GB en el repositorio) que se distribuye con una aplicación de chat, imagen y vídeo construida alrededor, ejecutable en una GPU T4 gratuita de Google Colab en unos tres minutos. Incluye un catálogo estructurado de opciones (26 sujetos, 29 acciones, 13 fondos, condiciones de luz y tonos de color) definido en un fichero `options.json`, lo que permite generar vídeos coherentes sin necesidad de escribir prompts complejos.

Es relevante ahora porque demuestra un enfoque de producto sobre difusión de vídeo: combina un modelo base de imagen consolidado (SD 1.5), un adaptador de movimiento destilado (AnimateDiff-Lightning, 4 pasos de inferencia) y un modelo de lenguaje pequeño (Qwen2.5-1.5B-Instruct) para traducir conversación a prompts detallados, todo con licencia CreativeML OpenRAIL-M y despliegue accesible en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (Stable Diffusion 1.5) con adaptador de movimiento AnimateDiff-Lightning; interpolación de fotogramas con RIFE 4.26 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en float16 en los ejemplos de uso) |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos de la model card) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (adaptador en `motion_adapter/`, pesos RIFE en `rife-4.26.safetensors`) |

## Arquitectura y entrenamiento

Durox 1.0 modifica únicamente el módulo de movimiento de AnimateDiff-Lightning, un adaptador temporal que se acopla a un modelo de difusión de imagen Stable Diffusion 1.5 (en este caso, emilianJR/epiCRealism, de estética fotorrealista). El pipeline es un `AnimateDiffPipeline` de la librería diffusers con scheduler EulerDiscrete y `timestep_spacing="trailing"`, `beta_schedule="linear"`, configurado para 4 pasos de inferencia con `guidance_scale=1.0` y 16 fotogramas a 384x256. La generación de vídeo se complementa con RIFE 4.26, un modelo aprendido de interpolación de fotogramas (Huang et al., ECCV 2022, licencia MIT), que eleva la salida de 16 a 24 fps manteniendo nitidez: según la model card, en 32 clips de validación los fotogramas intermedios conservan el 74 % de la nitidez de un fotograma real, frente al 43 % del método anterior basado en flujo óptico.

El autor etiqueta el modelo con `dpo` (optimización por preferencias directas), aunque la model card no detalla el dataset, el número de tokens ni el procedimiento de entrenamiento. No se especifican datos sobre el corpus de entrenamiento, la composición del dataset ni si hubo RLHF. La innovación técnica destacable es la modularidad: el adaptador se puede cargar como un `MotionAdapter` estándar en cualquier pipeline de AnimateDiff, se puede combinar con otros modelos SD 1.5 para cambiar el aspecto visual, y admite entrenamiento de LoRAs adicionales sobre él.

## Capacidades

- Generación de vídeo texto-a-vídeo de clips cortos de 2 a 4 segundos a 24 fps y resolución 384x256.
- Generación de imágenes fotorrealistas mediante el modelo base epiCRealism (hasta 4 imágenes, 4 formatos distintos).
- Conversión de chat a prompt detallado mediante Qwen2.5-1.5B-Instruct, con refinamiento iterativo de la petición.
- Catálogo estructurado de opciones: 26 sujetos (animales, personas, objetos), 29 acciones, 13 fondos, condiciones meteorológicas y de luz, y 8 tonos de color.
- 16 prompts predefinidos listos para usar.
- Control de cámara opcional (seguimiento, estática, primer plano).
- Detección y bloqueo de combinaciones incoherentes (por ejemplo, una jirafa saltando o un elefante en una calle de ciudad).
- Filtro de contenido explícito, sexual y gore mediante filtro de palabras y el safety checker de Stable Diffusion aplicado a cada imagen y a los fotogramas de cada vídeo.
- Interpolación de fotogramas con RIFE para reproducción más fluida.
- No dispone de tool calling ni de razonamiento multi-paso como capacidades del modelo de vídeo; el componente conversacional recae en Qwen2.5-1.5B-Instruct.

## Casos de uso

- Generación rápida de prototipos de vídeo para previsualización creativa: un equipo de diseño puede describir una escena en lenguaje natural y obtener un clip de 2 a 4 segundos en una GPU T4, útil para validar ideas antes de producir contenido final.
- Creación de contenido para redes sociales: los 16 prompts predefinidos y el catálogo de opciones permiten producir clips cortos y coherentes de animales o personas en entornos reconocibles sin escribir prompts complejos.
- Demostraciones educativas de difusión de vídeo: el notebook de Colab y la app integrada permiten mostrar el funcionamiento de AnimateDiff, la interpolación con RIFE y la traducción de chat a prompt en un entorno reproducible.
- Base para fine-tuning personalizado: al ser un adaptador de movimiento cargable como `MotionAdapter`, un equipo puede entrenar una LoRA sobre Durox 1.0 para un estilo o dominio concreto (por ejemplo, un producto o una marca) sin partir de cero.
- Sustitución del modelo de imagen para variar la estética: al cambiar `emilianJR/epiCRealism` por otro modelo SD 1.5 se obtiene el mismo movimiento con un aspecto visual distinto, lo que sirve para experimentar con estilos.
- Asistente conversacional de generación visual: la pestaña de chat, apoyada en Qwen2.5-1.5B-Instruct, permite refinar una idea de forma iterativa ("un zorro rojo en la nieve" → "hazlo de noche con auroras boreales" → "ahora un vídeo de él caminando"), adecuado para usuarios no técnicos.
- Filtrado de contenido en producción: el doble filtro (palabras y safety checker sobre imágenes y fotogramas) lo hace apto para entornos donde se requiere moderación automática de contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente aporta una métrica interna de nitidez de interpolación: en 32 clips de validación, los fotogramas intermedios generados con RIFE 4.26 conservan el 74 % de la nitidez de un fotograma real, frente al 43 % del método anterior de flujo óptico. No se proporcionan datos de MMLU, HumanEval, GSM8K ni métricas de calidad de vídeo (FVD, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo se ejecuta en una GPU T4 gratuita de Google Colab (16 GB de VRAM), lo que sugiere un requisito moderado, coherente con un pipeline SD 1.5 en float16.
- GPU recomendadas: NVIDIA T4 (entorno validado por el autor en Colab); previsiblemente cualquier GPU con al menos 8-16 GB de VRAM.
- Cabe en GPU de consumo: sí, es probable en tarjetas como RTX 3060, 4060, 4070 o superiores, aunque el autor no lo confirma.
- Opciones de despliegue: diffusers (AnimateDiffPipeline con MotionAdapter), notebook de Colab proporcionado por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: el autor indica que la app tarda unos 3 minutos en arrancar en Colab; la interpolación con RIFE añade aproximadamente 1 segundo por clip en CPU. No se especifica el tiempo de generación por clip en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Durox 1.0 | Fine-tune de adaptador de movimiento (AnimateDiff-Lightning + SD 1.5) | no disponible | 2-4 s a 24 fps | 384x256 | creativeml-openrail-m | Hugging Face, Colab |
| AnimateDiff-Lightning (ByteDance) | Adaptador de movimiento destilado | no disponible | clips cortos, 4 pasos | depende del SD base | no disponible en la informacion | Hugging Face |
| epiCRealism (emilianJR) | Modelo de imagen SD 1.5 | no disponible | no aplica (imagen) | depende del pipeline | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de SD 1.5 y epiCRealism, es previsible que herede sesgos de representación del dataset original de Stable Diffusion.
- Riesgo de alucinación: no aplica en el sentido de texto, pero el modelo puede generar movimientos o escenas incoherentes pese al bloqueo de combinaciones; el autor reconoce que los estilos de dibujo o pintura funcionan peor que el fotorrealismo.
- Limitaciones de resolución y duración: solo genera clips de 2 a 4 segundos a 384x256, insuficientes para producción de vídeo de alta calidad.
- Limitaciones de idioma: los ejemplos y prompts de la model card están en inglés; no se confirma soporte multilingüe en la generación.
- Restricciones de licencia: CreativeML OpenRAIL-M impone restricciones de uso (prohibición de usos dañinos, obligación de incluir las restricciones en redistribuciones); conviene revisar los términos antes de uso comercial.
- El autor advierte que los botones "Deploy" e "Inference Providers" de la página de Hugging Face no ejecutan Durox; el despliegue validado es el notebook de Colab.
- El fine-tune solo afecta al movimiento; la calidad visual depende del modelo SD 1.5 base, y el uso con otros modelos SD 1.5 no ha sido probado por el autor.
- No se documentan datos de entrenamiento, número de tokens ni procedimiento DPO, lo que dificulta evaluar la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neural-Labs/Durox-1.0
- Demo en Spaces: https://huggingface.co/spaces/Neural-Labs/Durox
- Página del autor con muestras y selector de opciones: https://huggingface.co/spaces/Neural-Labs/Neural-Labs
- Notebook de Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/Neural-Labs/Durox-1.0/resolve/main/durox.ipynb
- Notebook descargable: https://huggingface.co/Neural-Labs/Durox-1.0/resolve/main/durox.ipynb
- Modelo base de imagen: https://huggingface.co/emilianJR/epiCRealism
- Modelo base de movimiento: https://huggingface.co/ByteDance/AnimateDiff-Lightning
- Pesos de RIFE: https://huggingface.co/hzwer/RIFE
- Modelo de lenguaje del chat: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
