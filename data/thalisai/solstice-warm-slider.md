# ThalisAI/solstice-warm-slider

## Resumen

Solstice Warm Slider es un adaptador LoRA de doble dirección para el modelo de generación de imágenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su función es actuar como un control de balance de blancos sobre el sprite generado: con fuerzas negativas enfría la paleta hacia tonos azulados, y con fuerzas positivas la calienta hacia tonos naranjas y dorados, manteniendo la luminosidad, la forma y el contorno del dibujo original.

El adaptador se entrenó sobre pares de imágenes del propio modelo base, cada una editada mediante una transformación exacta de color en un espacio perceptual, sin alterar la posición de ningún píxel. Es relevante porque ofrece un control continuo y determinista sobre el tono de un modelo de difusión pequeño (62M parámetros), algo poco habitual en adaptadores LoRA, que suelen requerir palabras clave de activación.

No utiliza trigger word: la intensidad del adaptador es el único control. El rango documentado va de -1,5 a +1,5, siendo 0 el modelo base sin modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Solstice 62M |
| Parametros totales | 2,5M (rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de texto) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 2,5M parámetros que se aplica sobre el modelo base Solstice 62M (versión d62-1224, modelo teacher Regular). Se distribuye en dos ficheros: `warm-slider.safetensors` en fp32 y `warm-slider.bf16.safetensors` en bf16, con el mismo formato que los LoRA propios del lanzamiento base.

El entrenamiento se realizó con un único adaptador sobre ambos extremos: los sprites cálidos se entrenaron con el adaptador a +1 y los fríos a -1. Los datos provienen de los sprites del propio modelo base para 239 sujetos, redibujados por la versión 1.0 (d62-1224) a partir de los mismos captions y semillas, y editados dos veces mediante una transformación exacta de color: cada color del sprite se mapea a un nuevo color desplazado hacia azul o naranja en un espacio perceptual, con un desplazamiento creciente según la luminosidad (de modo que los contornos negros permanecen neutros) y manteniendo la luminosidad constante. Cada par difiere solo en el tono y ningún píxel cambia de posición. Se reservaron 24 sujetos para validación y ninguno de los 16 sujetos mostrados en las imágenes de ejemplo pertenece al conjunto de entrenamiento.

## Capacidades

- Control continuo de tono cromático en sprites pixel art mediante la fuerza del LoRA, en rango de -1,5 a +1,5.
- Dirección fría (valores negativos): blancos que viran a cian helado, acero azulado, rojos a rosa apagado, marrones a gris.
- Dirección cálida (valores positivos): blancos que viran a crema, verdes a oliva, azules a gris, marrones y rojos a naranja-rojo.
- Conservación de forma, contorno y luminosidad del sprite original entre -1 y +1.
- Sin trigger word: la fuerza del adaptador controla el efecto en cualquier prompt.
- Compatibilidad con ComfyUI mediante el nodo LoRA de Pixel Art Nodes (rango de fuerza -8 a 8).
- Compatible con el script `generate.py` de Solstice 62M con los parámetros `--lora` y `--lora-strength`.

## Casos de uso

- Variaciones estacionales de sprites: dado un conjunto de sprites generados con el modelo base, aplicar fuerza -1 para obtener una versión invernal o nocturna y +1 para una versión de tarde o luz de vela, sin regenerar el dibujo ni perder la semilla.
- Coherencia cromática en escenarios: generar personajes y objetos con el modelo base y ajustar el tono de todos ellos con la misma fuerza para simular una fuente de luz común (por ejemplo, luz dorada al atardecer en varios sprites de un mismo nivel).
- Producción de tilesets y assets de videojuego: integrar el LoRA en un pipeline de generación en lote donde cada sprite se renderiza en tres variantes (fría, neutra, cálida) con la misma semilla para ofrecer paletas alternativas al diseñador.
- Edición de paleta en ComfyUI: en un flujo visual, insertar el nodo LoRA entre el cargador de modelo y el sampler y ajustar la fuerza de forma interactiva para explorar el rango -1,5 a 1,5 sobre una imagen concreta.
- Prototipado de iluminación: usar fuerza ±0,5 cuando se quiere un cambio sutil que conserve los colores del prompt, y reservar ±1 para un cambio de luz claramente perceptible.
- Generación de iconos e ilustraciones de interfaz con paleta controlada: fijar una fuerza determinada para alinear el tono de los sprites generados con la gama cromática de una interfaz existente.
- Pruebas de consistencia de modelo: comparar con la misma semilla y el mismo caption las salidas a -1,5, -1, -0,5, 0, 0,5, 1 y 1,5 para auditar que la forma se mantiene estable dentro de ±1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye comprobaciones cualitativas sobre hojas de 16 captions con dos semillas, pero no métricas cuantitativas (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa 2,5M parámetros (el fichero bf16 tiene la mitad de tamaño que el fp32), y debe cargarse junto al modelo base Solstice 62M y un codificador de texto (por defecto el codificador gated del lanzamiento, o Solstice Prism 60M como alternativa).
- GPU recomendadas: no disponible. Al tratarse de un modelo base de 62M parámetros, no se indican GPU concretas en la documentación.
- Encaje en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M (con `--lora` y `--lora-strength`); ComfyUI con el nodo LoRA de Pixel Art Nodes en `models/loras`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de control de color para modelos text-to-image de pixel art).

## Limitaciones y advertencias

- Los ficheros de la versión d62-1224 solo son compatibles con los pesos 1.0 de Solstice 62M; los del directorio `d62-1211/` corresponden a la versión beta y no son intercambiables.
- En ±1,5 algunos detalles del dibujo cambian (por ejemplo, la armadura del caballero vira a azul a -1,5). Para ediciones finas se recomienda permanecer dentro de ±1.
- No hay trigger word: cualquier fuerza distinta de 0 modifica todos los prompts, por lo que conviene cargar el adaptador solo cuando se desea el cambio.
- Los colores opuestos al tono aplicado se apagan, como ocurre bajo luz coloreada: un pez o una túnica azul pasan a gris en el extremo cálido y una manzana o un cangrejo rojo pasan a rosa en el extremo frío. A ±0,5 los colores del prompt se conservan.
- Los modelos Turbo no fueron comprobados con el fichero 1.0; si un modelo student sobrepasa el efecto, hay que reducir la fuerza.
- El codificador de texto por defecto está gated; para evitar la descarga con control de acceso hay que añadir `--text-encoder prism-60m`.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni evaluación cuantitativa de calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset asociados.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ThalisAI/solstice-warm-slider)
- [Modelo base: Solstice 62M](https://huggingface.co/ThalisAI/solstice-62m-pixel-art)
- [Dataset de entrenamiento](https://huggingface.co/datasets/ThalisAI/solstice-warm-slider-dataset)
- [Solstice LoRA Atlas](https://thalismind.github.io/solstice-lora-atlas/#lora=warm)
- [Solstice Embedding Atlas](https://thalismind.github.io/solstice-embedding-atlas/)
- [ComfyUI Pixel Art Nodes](https://github.com/thalismind/comfyui-pixel-art-nodes)
- [Perfil de thalimind en GitHub](https://github.com/thalismind)
- [Todos los LoRA para Solstice 62M](https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art)
- [Solstice Prism 60M](https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b)
- [Licencia Apache 2.0](https://huggingface.co/ThalisAI/solstice-warm-slider/blob/main/LICENSE)
