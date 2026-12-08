# Neural-Labs/Durox-1.0

## Resumen

Durox 1.0 es un modelo de generación de vídeo texto-a-vídeo desarrollado por Neural-Labs. Se trata de un fine-tune del módulo de movimiento de AnimateDiff-Lightning, montado sobre el modelo de imagen fotorrealista epiCRealism (Stable Diffusion 1.5), y distribuido como LoRA de rango 16 sobre las capas de movimiento junto con un adaptador de movimiento listo para usar. Genera clips cortos de 2 a 4 segundos a 24 fps y resolución 384×256, orientados a escenas fotorrealistas de animales, personas y objetos.

El modelo no es un transformer de lenguaje ni un modelo multimodal general, sino un componente de difusión para vídeo. Su propuesta práctica es un entorno de aplicación (chat, imagen y vídeo) que se ejecuta en un notebook de Colab con GPU T4 gratuita, combinando un modelo de lenguaje pequeño (Qwen2.5-1.5B-Instruct) para convertir conversación en prompts detallados, el modelo base de imagen para generar fotogramas y el módulo de movimiento para animarlos. La interpolación de fotogramas se realiza con RIFE 4.26 para suavizar la reproducción a 24 fps.

Es relevante ahora porque demuestra un patrón de composición de modelos abiertos (SD 1.5 + AnimateDiff-Lightning + LoRA + interpolación aprendida + LLM pequeño) que cabe en hardware de consumo y se puede desplegar en minutos. La selección de opciones está acotada mediante un fichero `options.json` con 26 sujetos, 29 acciones, 13 fondos, condiciones de luz y tonos de color, lo que reduce combinaciones incoherentes y facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (Stable Diffusion 1.5) con módulo de movimiento AnimateDiff-Lightning; LoRA PEFT de rango 16 sobre capas de movimiento |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-vídeo; sin ventana de contexto de tokens) |
| Tipos de cuantizacion | no disponible (pesos en float16 en los ejemplos de la model card) |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos; sin lista oficial de idiomas) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (LoRA `durox-1.0.safetensors`, adaptador en `motion_adapter/`, `rife-4.26.safetensors`) |

## Arquitectura y entrenamiento

Durox 1.0 es un fine-tune únicamente del módulo de movimiento de AnimateDiff-Lightning, que actúa como adaptador sobre el UNet de un modelo de imagen Stable Diffusion 1.5 (epiCRealism). El resultado se empaqueta de dos formas: un adaptador de movimiento completo en `motion_adapter/` que cualquier pipeline AnimateDiff puede cargar, y un LoRA PEFT de rango 16 sobre las capas de movimiento (`durox-1.0.safetensors`), ya ajustado a su intensidad de release. La inferencia recomendada usa 4 pasos, guidance scale 1.0, scheduler Euler con `timestep_spacing="trailing"` y `beta_schedule="linear"`, coherente con el modelo Lightning de 4 pasos en el que se basa.

El entrenamiento se apoya en la base ByteDance/AnimateDiff-Lightning y en el modelo de imagen emilianJR/epiCRealism; la model card menciona DPO entre sus etiquetas, aunque no detalla el dataset, el número de tokens ni la composición de los datos de entrenamiento. La innovación destacable es la cadena de post-proceso: la interpolación de fotogramas se realiza con RIFE 4.26 (Huang et al., ECCV 2022, licencia MIT, pesos de hzwer/RIFE), lo que eleva la salida de 16 a 24 fps. Según la model card, en 32 clips reservados el método anterior de flujo óptico conservaba solo el 43 % de la nitidez de un fotograma real, mientras que RIFE conserva el 74 %, con un coste de aproximadamente 1 segundo por clip en CPU. El modo `--smooth flow` recupera el método antiguo a 16 fps.

## Capacidades

- Generación de vídeo texto-a-vídeo de 2 a 4 segundos a 24 fps y resolución 384×256, con estética fotorrealista.
- Control mediante menú de opciones acotado: 26 sujetos (gatos, perros, conejo, zorro, león, leona, tigre, jirafa, elefante, cebra, caballo, oso pardo, personas y objetos como pelota roja o coche de juguete).
- 29 acciones predefinidas, incluyendo caminar, correr, saltar, caer, sentarse, girarse, comer, beber, rugir, galopar, estirar el cuello (jirafa), rociar agua (elefante) y acciones humanas como saludar, bailar, aplaudir, leer, teclear, cocinar, tocar la guitarra, montar en bicicleta o cepillar el pelo.
- 13 fondos (césped de parque, playa, salón, nieve, bosque, calle de ciudad, jardín, sabana, orilla de río, pradera de montaña, cocina, oficina, cafetería), condiciones meteorológicas y de luz, y tonos de color.
- 16 prompts predefinidos y campo de texto libre para detalles adicionales o prompt propio.
- Control opcional de cámara: seguimiento, estática o primer plano.
- Filtrado de combinaciones incoherentes (por ejemplo, jirafa saltando, cocinar fuera de una cocina, elefante en una calle de ciudad).
- Generación de imagen con el mismo modelo base fotorrealista: cualquier prompt, 4 formas, hasta 4 imágenes.
- Interfaz de chat que convierte lenguaje natural en prompts detallados mediante Qwen2.5-1.5B-Instruct, con refinamiento multi-turno.
- Filtro de contenido explícito, sexual y gore mediante lista de palabras y el safety checker de Stable Diffusion aplicado a cada imagen y a los fotogramas de cada vídeo.
- Extensibilidad: todas las opciones viven en `options.json`, de modo que se pueden añadir sin cambios de código.

## Casos de uso

- Prototipado rápido de vídeo generativo en investigación: el adaptador se carga en un pipeline AnimateDiff estándar con 4 pasos y guidance 1.0, lo que permite experimentar con movimiento sobre SD 1.5 en una GPU T4 sin infraestructura dedicada.
- Generación de clips de stock para redes sociales: escenas cortas de animales o personas en entornos concretos (por ejemplo, "husky corriendo bajo la nieve") a 24 fps y 384×256, adecuadas para formatos verticales u horizontales de baja resolución.
- Demostraciones educativas de difusión: el notebook de Colab arranca la aplicación completa en unos tres minutos con GPU gratuita, lo que sirve para enseñar el pipeline texto-a-imagen-a-vídeo con interpolación aprendida.
- Creación de variantes de movimiento sobre modelos de imagen propios: al ser un fine-tune solo del módulo de movimiento, se puede sustituir epiCRealism por otro modelo SD 1.5 para obtener un estilo distinto manteniendo la dinámica aprendida.
- Entrenamiento de LoRA sobre Durox: la model card indica que se puede entrenar un LoRA encima con los scripts de AnimateDiff/LoRA de diffusers, útil para adaptar el movimiento a dominios específicos (por ejemplo, animación de producto).
- Asistente conversacional para generación de vídeo: el chat con Qwen2.5-1.5B-Instruct traduce peticiones en lenguaje natural a prompts detallados y permite refinamientos sucesivos ("hazlo de noche con auroras boreales", "ahora un vídeo de ello caminando").
- Filtrado y moderación de contenido generado: el doble filtro (lista de palabras y safety checker por fotograma) sirve como referencia para pipelines que necesitan bloquear contenido explícito antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta una métrica interna de nitidez de interpolación: en 32 clips reservados, el método de flujo óptico anterior conservaba el 43 % de la nitidez de un fotograma real frente al 74 % de RIFE 4.26.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el notebook solicita automáticamente una GPU T4 gratuita de Colab, lo que sugiere que el pipeline completo cabe en 16 GB de VRAM en float16.
- GPU recomendadas: NVIDIA T4 (entorno oficial del notebook), así como A100, H100 o RTX 4090 para mayor throughput; cualquier GPU con al menos 16 GB es un punto de partida razonable.
- Cabe en GPU de consumo: sí, según el diseño del notebook para T4; en tarjetas con menos VRAM que una T4 no está confirmado.
- Opciones de despliegue: diffusers con `AnimateDiffPipeline` y `MotionAdapter`; el notebook de Colab propio; integración en pipelines AnimateDiff existentes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma numérica; la interpolación RIFE añade aproximadamente 1 segundo por clip en CPU, y el arranque del notebook en Colab tarda unos 3 minutos según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución / duración | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Durox 1.0 | Fine-tune de módulo de movimiento sobre SD 1.5 (AnimateDiff-Lightning) | 384×256, 2-4 s, 24 fps | 4 | creativeml-openrail-m | Hugging Face + notebook Colab |
| ByteDance/AnimateDiff-Lightning | Módulo de movimiento base | no disponible | 4 | no disponible en la información | Hugging Face |
| emilianJR/epiCRealism | Modelo de imagen SD 1.5 | imagen fija | no aplica | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a la relación de dependencia y al tipo de tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo fotorrealista de Stable Diffusion 1.5, es probable que herede sesgos de representación de personas y escenas del dataset original.
- Riesgo de alucinación visual: como modelo generativo de difusión, puede producir anatomías incorrectas, movimiento incoherente entre fotogramas o artefactos, especialmente en combinaciones no contempladas en el menú de opciones.
- Limitaciones de resolución y duración: clips de solo 2 a 4 segundos a 384×256 y 24 fps; no está pensado para vídeo largo ni alta resolución.
- Estilo: la base es fotorrealista, por lo que las peticiones de estilo dibujo animado o pintura funcionan peor según la propia model card.
- Idioma: no hay lista oficial de idiomas soportados; los ejemplos y prompts predefinidos están en inglés.
- Restricciones de licencia: creativeml-openrail-m impone condiciones de uso (incluidas cláusulas sobre uso comercial y contenido) que deben revisarse antes de producción; además, el modelo base epiCRealism y AnimateDiff-Lightning tienen sus propias licencias que hay que respetar.
- Dependencia de componentes externos: RIFE 4.26 se distribuye con licencia MIT, pero su inclusión como `rife-4.26.safetensors` debe verificarse en cuanto a atribución.
- Moderación: el filtro de contenido se basa en lista de palabras y safety checker de Stable Diffusion, lo que no garantiza una cobertura completa de contenido sensible.
- Entrenamiento no documentado: no se detallan dataset, número de tokens ni procedimiento de DPO, lo que dificulta evaluar reproducibilidad y sesgos.
- Advertencia de despliegue: los botones "Deploy" e "Inference Providers" de la página de Hugging Face no ejecutan Durox según la model card; el uso previsto es el notebook de Colab.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neural-Labs/Durox-1.0
- Notebook de Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/Neural-Labs/Durox-1.0/resolve/main/durox.ipynb
- Fichero del notebook: https://huggingface.co/Neural-Labs/Durox-1.0/resolve/main/durox.ipynb
- Space con muestras y selector de opciones: https://huggingface.co/spaces/Neural-Labs/Neural-Labs
- Modelo base de imagen: https://huggingface.co/emilianJR/epiCRealism
- Modelo base de movimiento: https://huggingface.co/ByteDance/AnimateDiff-Lightning
- Modelo de lenguaje del chat: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Pesos de RIFE: https://huggingface.co/hzwer/RIFE
