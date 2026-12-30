# VladAndreiLazar28/garfield-sdxl-lora

## Resumen

Garfield SDXL LoRA es un adaptador LoRA para Stable Diffusion XL desarrollado por VladAndreiLazar28 que genera viñetas de cómic con el estilo visual de Garfield. El modelo no es un generador de imágenes independiente: se carga sobre `stabilityai/stable-diffusion-xl-base-1.0` y se activa con la palabra disparadora `grfld`. Forma parte de una tesis de grado cuyo objetivo es una aplicación que convierte una idea corta en una tira cómic de tres paneles.

El adaptador está entrenado sobre 20.445 paneles anotados a 768×768 píxeles, con descripciones generadas por Qwen3-VL-8B. El repositorio (0,2 GB) solo contiene pesos LoRA, no embeddings ni pipeline completo, y se distribuye bajo licencia OpenRAIL++ con la limitación explícita de que su uso previsto es académico, no comercial, dado que los personajes de Garfield tienen derechos de autor de terceros.

Su relevancia técnica es limitada pero concreta: demuestra un flujo completo de generation de tiras cómicas con consistencia entre paneles mediante Consistent Self-Attention (heredado de StoryDiffusion), un patrón reproducible para proyectos de generación de cómic o storyboarding con SDXL. No hay descargas ni likes registrados en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre U-Net y text encoders de Stable Diffusion XL (difusión latente) |
| Parametros totales | No disponible (el LoRA se especifica por rango, no por recuento de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de imagen); resolución de entrenamiento 768×768 |
| Tipos de cuantizacion | No disponible; el ejemplo usa `torch_dtype=torch.bfloat16` con variante `fp16` del modelo base |
| Idiomas soportados | Inglés (`en`) en los prompts |
| Licencia | OpenRAIL++ |
| Formato de pesos | Pesos LoRA para la librería `diffusers` (no se especifica formato de fichero; tamaño del repo: 0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 en las capas de atención de la U-Net y rango 8 en ambos text encoders de SDXL. El entrenamiento usó un learning rate de 1e-4 para la U-Net y 5e-6 para los text encoders con decaimiento coseno, batch size efectivo de 8 (2 con 4 pasos de acumulación), 6 épocas, pérdida con ponderación Min-SNR (γ = 5) y un A100 de NVIDIA. Los personajes raros se sobremuestrearon hasta 15 veces para compensar el desequilibrio del dataset.

El dataset son 20.445 paneles con descripción textual generada por Qwen3-VL-8B. El formato de prompt que produce el modelo está estructurado en campos: palabra disparadora, nombre, descripción física, expresión ocular y bucal (tres opciones de ojos y cuatro de boca), acción y lugar. El repositorio incluye en GitHub una implementación de Consistent Self-Attention —método descrito en StoryDiffusion (arXiv:2405.01434)— que genera los tres paneles del cómic de forma conjunta para mantener consistencia de colores y mobiliario; la inferencia panel a panel produce deriva visual.

## Capacidades

- Generación de texto a imagen de viñetas estilo cómic Garfield con un modelo base SDXL.
- Control fino de expresiones faciales (ojos cerrados, abiertos, entreabiertos; boca sonriente, neutra, enfadada, abierta) mediante tokens de prompt.
- Seis personajes entrenados: Garfield, Jon, Odie, Liz, Arlene y Nermal.
- Consistencia entre paneles mediante Consistent Self-Attention (en la implementación de GitHub, no en los pesos).
- Prompts negativos efectivos para evitar paneles múltiples, texto, marcas de agua y deformaciones.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Generación automática de tiras cómicas de tres paneles: la aplicación de la tesis combina este LoRA con Consistent Self-Attention para dibujar los tres paneles de forma coherente a partir de una idea corta.
- Storyboarding editorial con estilo Garfield: útil para prototipar cómics de autor antes de redibujarlos, con el formato de prompt estructurado que permite fijar expresiones personaje a personaje.
- Investigación sobre consistencia entre imágenes: sirve como ejemplo reproducible de cómo integrar StoryDiffusion en un pipeline SDXL + LoRA.
- Generación de assets temáticos para proyectos de fans de Garfield.
- Docencia en fine-tuning de LoRA sobre SDXL, con la configuración de hiperparámetros y Min-SNR documentada en la model card.
- Evaluación de desplazamiento de dominio: comparar el LoRA con SDXL base sobre prompts de cómic confirma el efecto del adaptador, aunque la licencia restringe el uso a investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio LoRA ocupa 0,2 GB; el modelo base SDXL añade aproximadamente 6,9 GB en fp16.
- El ejemplo de inferencia ejecuta con 768×768, 50 pasos y `guidance_scale=7.0`; no se publican latencias ni throughput.
- Entrenamiento realizado con una NVIDIA A100; la inferencia cabe en GPU consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) usando el ejemplo con `variant="fp16"`.
- Integrable vía `diffusers` (`StableDiffusionXLPipeline` + `load_lora_weights`); no se documentan exportaciones GGUF.
- No se documentan cifras de latencia, VRAM pico ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Garfield SDXL LoRA | LoRA de estilo cómic | SDXL 1.0 | OpenRAIL++ (uso académico declarado) | Hugging Face, 0 descargas |
| SDXL 1.0 base | Modelo de texto a imagen general | — | OpenRAIL++ | Hugging Face |
| Otros LoRA de cómic estilo Cartoon | No disponible | SDXL | No disponible | No disponible |

Los benchmarks comparativos entre ambos no están publicados en la información disponible.

## Limitaciones y advertencias

- Riesgo legal para uso comercial: los personajes de Garfield pertenecen a sus titulares; la model card indica explícitamente que el modelo es investigación académica y no está destinado a uso comercial, aunque la licencia declarada sea OpenRAIL++.
- Las expresiones faciales pueden salir equivocadas (por ejemplo, sonrisa en lugar de cara neutra).
- Paneles con tres o más personajes presentan errores de dibujo.
- El modelo dibuja fragmentos de texto o de firma en los bordes del panel, sin significado y sin valor de autoría.
- La generación panel a panel deriva en color y mobiliario; sin Consistent Self-Attention la tira no es coherente.
- El formato de prompt es estricto (campos de ojos y boca entre un conjunto fijo de valores); prompts fuera de formato no controlan la expresión.
- Sin datos de descargas ni likes: no hay evidencia pública de robustez en producción.
- Olvido de la palabra disparadora `grfld` hace degenerar el estilo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VladAndreiLazar28/garfield-sdxl-lora
- Código, aplicación y tesis: https://github.com/VladLazarVVVLLL50/garfield-comic-generator
- Paper de referencia StoryDiffusion: https://arxiv.org/abs/2405.01434
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
