# Sneha-subbu/data266-lab2-p2-lora_r4

## Resumen

`Sneha-subbu/data266-lab2-p2-lora_r4` es un adaptador LoRA de rango 4 entrenado sobre Stable Diffusion 1.5 para generación de imágenes texto-a-imagen con un estilo cartoon concreto, derivado del conjunto de datos Pokemon BLIP captions. Lo desarrollan Sneha Singh y Ritika Neema en el marco de la asignatura DATA 266 Lab 2, Parte 2 (equipo 05), y se publica como artefacto académico, no como modelo de producción. Su relevancia es limitada: sirve como ejemplo reproducible de ajuste fino eficiente (797.184 parámetros entrenables, 0,2401 GPU-horas en una NVIDIA L4) y de evaluación rigurosa con KID, CLIP score, LPIPS y juicio humano ciego.

Técnicamente es un adaptador de bajo rango acoplado a la U-Net de Stable Diffusion 1.5, no un modelo completo. El repositorio ocupa 0,0 GB y el pipeline declarado es `text-to-image` bajo la librería `diffusers`. El entrenamiento usó 750 imágenes de entrenamiento y 83 de test a 512 px, 1500 pasos, batch 4 y learning rate 0,0001, con un pico de memoria GPU de 4,22 GB.

La model card restringe explícitamente el uso a investigación no comercial y a trabajos de curso, porque las imágenes de entrenamiento contienen personajes con derechos de autor. No hay información sobre idiomas soportados ni sobre rendimiento en tareas fuera del dominio evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 4) sobre la U-Net de Stable Diffusion 1.5 (difusión latente, transformer convolucional) |
| Parametros totales | 797.184 parámetros entrenables en el adaptador; el modelo base SD 1.5 no se reporta en la información disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; prompts de texto, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea `torch.float16`) |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL-M, con restricción adicional del autor a uso no comercial e investigación |
| Formato de pesos | pesos LoRA para `diffusers` (carga mediante `load_lora_weights`); formatos concretos de fichero no disponibles |
| Resolución de entrenamiento | 512 px |
| Dataset | `reach-vb/pokemon-blip-captions` (750 train / 83 test, semilla 266) |
| Pasos de entrenamiento | 1500, batch 4, learning rate 0,0001 |
| Coste de entrenamiento | 0,2401 GPU-horas, pico de 4,22 GB de VRAM (NVIDIA L4) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 inyectado en las capas de atención del modelo base Stable Diffusion 1.5, que es un modelo de difusión latente con U-Net y codificador de texto CLIP. El ajuste fino congela los pesos del modelo base y entrena únicamente 797.184 parámetros, lo que explica el bajo coste computacional: 0,2401 GPU-horas y un pico de 4,22 GB de memoria en una NVIDIA L4. La resolución de entrenamiento es 512 px, con 1500 pasos, batch 4 y learning rate 0,0001 sobre 750 imágenes de entrenamiento y 83 de test (semilla 266) del dataset Pokemon BLIP captions.

No se documenta en la información disponible el número de tokens de texto vistos, la composición exacta del dataset más allá de su origen, ni si hubo etapas de RLHF o DPO (no aplicables de forma habitual en difusión). La innovación destacable no es arquitectónica sino metodológica: la model card incluye una evaluación con 20 prompts fijos, semillas 0 y 1, 30 pasos y guidance 7.5, además de un estudio humano ciego con 25 pares, 3 evaluadores y 75 votos, y una comprobación de CLIP más distancia por teselas sobre 10 generaciones para descartar copias cercanas de las imágenes de entrenamiento.

## Capacidades

- Generación de imágenes texto-a-imagen a 512 px con un estilo cartoon consistente, derivado del dataset Pokemon BLIP captions.
- Adaptación de estilo sobre Stable Diffusion 1.5 sin modificar los pesos del modelo base, lo que permite cargar y descargar el adaptador con `load_lora_weights`.
- Composición con el modelo base mediante `diffusers` y `StableDiffusionPipeline` en precisión `float16`.
- Evaluación cuantitativa reproducible: KID, CLIP score y diversidad LPIPS sobre prompts y semillas fijos.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el codificador de texto es el CLIP de SD 1.5, orientado a inglés.
- No dispone de modo thinking, visión de entrada, audio ni otras capacidades especiales.

## Casos de uso

- Docencia y reproducibilidad de ajuste fino eficiente: sirve como ejemplo de entrenamiento LoRA de rango 4 con coste inferior a 0,25 GPU-horas, útil para enseñar pipelines de `diffusers` y evaluación con KID y CLIP score.
- Experimentos de adaptación de estilo: permite estudiar cómo un adaptador de 797.184 parámetros desplaza la distribución de salida de SD 1.5 hacia un estilo cartoon concreto, comparando KID frente al modelo base (0,02671 frente a 0,06024).
- Investigación en evaluación de modelos generativos: la model card aporta un protocolo completo (20 prompts fijos, dos semillas, juicio humano ciego) reutilizable como plantilla para comparar adaptadores.
- Pruebas de detección de memorización: el chequeo con CLIP y distancia por teselas sobre 10 generaciones sirve de base para estudiar si adaptadores pequeños reproducen imágenes de entrenamiento.
- Generación de ilustraciones de prototipo no comerciales: para maquetas, demos internas o material de curso donde el estilo cartoon sea aceptable y no haya uso comercial.
- Análisis de fallos en prompts composicionales: útil para estudiar la pérdida de objetos, atributos y recuentos en modelos de difusión con adaptadores de bajo rango, con una tasa de victoria humana de 0,278 en prompts composicionales.

## Benchmarks y rendimiento

Evaluación con 20 prompts fijos, semillas 0 y 1, 512 px, 30 pasos y guidance 7.5:

| Modelo | KID (menor es mejor) | CLIP score | Diversidad LPIPS |
|---|---|---|---|
| Base (SD 1.5) | 0,06024 +/- 0,00852 | 0,3220 | 0,7349 |
| lora_r4 | 0,02671 +/- 0,00617 | 0,3110 | 0,7178 |

Evaluación humana ciega (25 pares, 3 evaluadores, 75 votos): el rango 16 ganó 29 de 75 comparaciones (tasa de victoria 0,387; IC 95 % de 0,285 a 0,5). Por evaluador: Rajesh 0,4; Ritika Neema 0,44; Sneha Singh 0,32. Por tipo de prompt: en dominio 0,41 (39 votos), fuera de dominio 0,444 (18 votos) y composicional 0,278 (18 votos).

## Requisitos de hardware

- VRAM estimada para inferencia: no se reporta en la información disponible; el pico durante el entrenamiento fue de 4,22 GB en una NVIDIA L4, por lo que la inferencia en `float16` a 512 px debería quedar en un orden similar al de SD 1.5.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento); cualquier GPU compatible con SD 1.5 en `float16` es suficiente en la práctica.
- GPU de consumo: cabe en tarjetas de consumo con al menos 6-8 GB de VRAM para SD 1.5 en `float16`, aunque el dato exacto no está publicado.
- Opciones de despliegue: `diffusers` con `StableDiffusionPipeline` y `load_lora_weights`, tal como indica la model card; otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a un modelo de difusión y no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lora_r4 (este) | 797.184 entrenables (LoRA r4 sobre SD 1.5) | 512 px | KID 0,02671; CLIP 0,3110; victoria humana 0,387 | CreativeML Open RAIL-M con restricción no comercial del autor | Hugging Face, 17 descargas |
| Stable Diffusion 1.5 (base) | no disponible en la información | 512 px | KID 0,06024; CLIP 0,3220 | CreativeML Open RAIL-M | Hugging Face |
| LoRA de rango superior (mismo experimento) | no disponible | 512 px | victoria humana del rango 16: 0,387 frente a este adaptador | no disponible | no disponible en la información |
| Otros adaptadores de estilo para SD 1.5 | no disponible | 512 px | no disponible | variable | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador arrastra los sesgos del dataset Pokemon BLIP captions y del modelo base SD 1.5; no se documenta un análisis específico de sesgos.
- Alucinación y fallos composicionales: los prompts composicionales pierden con frecuencia objetos, atributos o recuentos; la tasa de victoria humana en esa categoría es de 0,278.
- Repetición de estilo: la misma apariencia de criatura se repite en prompts no relacionados, lo que indica sobreajuste al estilo del dataset.
- Deriva fuera de dominio: los prompts fuera de dominio tienden hacia el estilo cartoon, con una tasa de victoria de 0,444.
- Restricciones de licencia: la licencia CreativeML Open RAIL-M se ve además restringida por el autor a investigación no comercial y trabajos de curso; las imágenes de entrenamiento muestran personajes con derechos de autor.
- Riesgo de memorización: la comprobación con CLIP y distancia por teselas sobre 10 generaciones no encontró copias cercanas, pero la muestra es pequeña.
- Idiomas: no hay información sobre cobertura multilingüe; el codificador CLIP de SD 1.5 está orientado a inglés.
- Escala del estudio: 75 votos humanos de 3 evaluadores y 20 prompts fijos limitan la solidez estadística de las conclusiones.
- Producción: no es un modelo pensado para uso comercial ni para cargas de producción; el repositorio ocupa 0,0 GB y tiene 17 descargas y 0 likes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sneha-subbu/data266-lab2-p2-lora_r4
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/reach-vb/pokemon-blip-captions
- Librería `diffusers`: https://github.com/huggingface/diffusers
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
