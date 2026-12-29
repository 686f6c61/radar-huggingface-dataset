# ThalisAI/solstice-snow-globe-lora

## Resumen

Solstice Snow Globe LoRA es un adaptador de bajo rango (LoRA) de estilo para el modelo de generación de imágenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su función es convertir la temática de las imágenes generadas: al anteponer el activador `snow globe` a cualquier caption, el sujeto descrito queda encerrado dentro de una bola de nieve, con una cúpula de cristal redonda, nieve cayendo y una base de madera torneada.

El adaptador tiene rango 4 y 0,63 millones de parámetros, se distribuye en formato safetensors y está orientado a la generación de sprites de 32×32 píxeles coherentes entre sí, de modo que una serie de sujetos distintos produce un conjunto emparejado de adornos navideños. Es relevante porque demuestra cómo un LoRA de muy pocos parámetros puede aplicar un efecto composicional prácticamente binario sobre un modelo base pequeño, sin necesidad de reentrenar el modelo completo.

La versión actual es d62-1224 (27 de diciembre de 2026), compatible con Solstice 62M 1.0. Existe una versión beta anterior en el subdirectorio `d62-1211/`, compatible solo con los pesos beta del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo text-to-image; rango 4 |
| Parámetros totales | 0,63 millones (solo el adaptador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantización | No disponible; se publican pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (los prompts están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`snow-globe.safetensors` en fp32 y `snow-globe.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 4 sobre el modelo base Solstice 62M, un generador de imágenes pixel art de 62 millones de parámetros. El adaptador pesa 0,63 millones de parámetros en fp32 y se aplica mediante el script `generate.py` del modelo base o a través del nodo LoRA de Pixel Art Nodes en ComfyUI.

Los datos de entrenamiento se obtuvieron a partir del propio conjunto de sprites del modelo base 1.0 (ThalisAI/solstice-prior-d62-1224-dataset). Cada sprite se amplió y se redibujó con el modelo de imágenes Krea 2 usando el LoRA de pixel art del mismo autor, en modo imagen a imagen con fuerza 0,9, con un prompt que describía una bola de nieve conteniendo una versión diminuta del sujeto. Después se releyó el resultado a 32×32 píxeles. Los redibujados que perdían o alteraban el sujeto se descartaron manualmente. El LoRA se entrenó sobre el sprite redibujado de cada par, con el caption original sin modificar, incluidos los términos de color. El archivo publicado corresponde al paso 3.000 sobre el conjunto previo. No se indica en la documentación disponible si se empleó RLHF, DPO u otra técnica de alineación.

## Capacidades

- Generación de imágenes pixel art de 32×32 píxeles con un efecto composicional de bola de nieve.
- Activación mediante el prefijo `snow globe, ` en el caption; el efecto ya está completo con fuerza 0.5.
- Conservación de los colores del sujeto descritos en el caption (manzana roja, pez azul, rana verde).
- Coherencia entre sujetos: la cúpula, la nieve y la base son idénticos en cada generación, lo que permite crear conjuntos emparejados de adornos.
- Control de intensidad del efecto entre 0.5 y 1.0, con efecto más marcado (cristal liláceo, más nieve, sujeto algo más pequeño) a fuerzas altas.
- Compatible con el nodo LoRA de Pixel Art Nodes en ComfyUI.
- Sin capacidades de texto, razonamiento, código, visión inversa ni tool calling: es exclusivamente un adaptador de estilo para texto-a-imagen.

## Casos de uso

- Creación de colecciones de adornos navideños coherentes: generar una serie de sprites de animales, objetos y plantas con el prefijo `snow globe` produce un conjunto visualmente emparejado, adecuado para videojuegos de temporada o catálogos de productos digitales.
- Ilustraciones de calendario de adviento o felicitaciones navideñas: cada día o mensaje puede llevar un sujeto distinto dentro de la misma bola de nieve, manteniendo uniformidad estética sin trabajo manual de composición.
- Assets para juegos pixel art temáticos: los sprites resultantes de 32×32 pueden exportarse como iconos de inventario, decoraciones de escenarios invernales o coleccionables.
- Prototipado rápido de merchandising: tarjetas, pegatinas o llaveros con un sujeto personalizado (mascota, personaje, objeto) dentro de una bola de nieve, generando variaciones con distintas semillas.
- Integración en pipelines de generación con ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar el adaptador a flujos existentes sobre Solstice 62M para producir lotes de sprites invernales automatizados.
- Exploración de estilos en investigación: el adaptador sirve como ejemplo de LoRA pequeño (rango 4, 0,63M parámetros) que impone una transformación composicional fuerte sobre un modelo de 62M, útil para estudiar control de estilo y efecto de la fuerza del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,63M parámetros en fp32 (y la mitad en bf16), por lo que su huella adicional es mínima; el requisito dominante es el del modelo base Solstice 62M.
- Según la model card, con el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`) la generación completa funciona en 1,0 a 1,4 GB de memoria GPU.
- Cabe en cualquier GPU de consumo con al menos 1,5 GB de VRAM libre, incluidas RTX 4090, RTX 3060 y GPUs integradas con suficiente memoria compartida; no se especifican GPUs de datacenter recomendadas.
- Despliegue: script `generate.py` del modelo base, o ComfyUI con el nodo LoRA de Pixel Art Nodes. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Snow Globe LoRA (este) | LoRA sobre Solstice 62M | 0,63M (adaptador) | No aplica | Apache 2.0 | Hugging Face |
| Solstice 62M (modelo base) | Text-to-image pixel art | 62M | No aplica | No disponible en la información | Hugging Face |
| Krea 2 Pixel Art LoRAs | LoRA de pixel art sobre Krea 2 | No disponible | No aplica | No disponible en la información | Hugging Face |
| Otros LoRAs para Solstice 62M | Adaptadores de estilo | Variable | No aplica | No disponible en la información | Hugging Face (colección de adaptadores del mismo base model) |

No se dispone de modelos comparables directos (LoRA de bolas de nieve para pixel art) en la información proporcionada.

## Limitaciones y advertencias

- Los sujetos pequeños pierden detalle: un escudo de caballero o un arco de arquero quedan reducidos a unos pocos píxeles dentro de la cúpula.
- A fuerza 1.0 el sujeto se encoge ligeramente y algunos globos (por ejemplo, la tetera o el gato) adquieren un tinte liláceo en el cristal y más nieve; se recomienda 0.5 a 0.75 para el globo azul más limpio.
- El efecto es casi binario: ya está completo a fuerza 0.5, por lo que fuerzas bajas intermedias tienen poco efecto adicional.
- En los modelos Turbo el efecto puede ser más intenso y sobrepasar la intención; hay que reducir la fuerza.
- Sin el activador `snow globe` el resultado se mantiene cercano al modelo base, aunque el modelo base con el activador y sin LoRA ya dibuja una cúpula laxa en aproximadamente la mitad de los sujetos.
- Los archivos publicados solo son compatibles con los pesos d62-1224 (1.0); la versión beta requiere los archivos de `d62-1211/`.
- El codificador de texto por defecto está restringido (gated); para evitarlo hay que usar `--text-encoder prism-60m`.
- Solo se documentan prompts en inglés; no hay información sobre soporte multilingüe.
- Riesgo de alucinación propio de modelos generativos: el sujeto puede deformarse o cambiar respecto a la descripción en sujetos de geometría compleja.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar además la licencia del modelo base Solstice 62M, que no consta en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-snow-globe-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Conjunto de datos previo: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Colección de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio del autor: https://github.com/thalismind
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=snow-globe
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
