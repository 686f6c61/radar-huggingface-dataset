# ThalisAI/solstice-festive-lights-lora

## Resumen

Solstice Festive Lights LoRA es un adaptador de estilo (LoRA) de rango 4 con 0,63 millones de parámetros entrenado sobre el modelo de generación de imágenes Solstice 62M, un modelo de pixel art de 32×32 píxeles desarrollado por ThalisAI. El adaptador añade un motivo festivo concreto: al anteponer la etiqueta de activación `festive lights` a cualquier descripción, el sujeto representado aparece decorado con una cadena de bombillas navideñas rojas, verdes, amarillas y azules, sin alterar la forma ni los colores propios del sprite.

El modelo resuelve un problema de estilización condicional en un dominio muy restringido (pixel art de baja resolución): permite generar variantes temáticas de Navidad de sprites existentes mediante una única palabra de activación, manteniendo la fidelidad al sujeto original. Es relevante ahora porque se publica el 15 de diciembre de 2026 como parte del ecosistema Solstice 62M (versión d62-1224, 1.0), con soporte para ComfyUI mediante el nodo de LoRA de Pixel Art Nodes y licencia Apache 2.0, lo que facilita su integración en flujos de generación de assets para videojuegos y contenido estacional.

El adaptador está pensado para aplicarse sobre los pesos de Solstice 62M en su versión d62-1224 (1.0), con una fuerza recomendada de 0,75 a 1,0. Los archivos de la carpeta `d62-1211/` corresponden a la versión beta y no son compatibles con los pesos 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión text-to-image de pixel art (Solstice 62M) |
| Parametros totales | 0,63 millones de parámetros (rango 4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generación de imágenes) |
| Tipos de cuantizacion | fp32 y bf16 (archivos `festive-lights.safetensors` y `festive-lights.bf16.safetensors`) |
| Idiomas soportados | No disponible (las etiquetas de idioma no se especifican; las descripciones de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 (0,63 millones de parámetros) que se inyecta sobre el modelo base Solstice 62M, un generador text-to-image especializado en sprites de pixel art de 32×32 píxeles. La versión publicada corresponde a d62-1224 (2026-12-27) para Solstice 62M 1.0; la carpeta `d62-1211/` contiene la versión beta para pesos anteriores. El adaptador funciona también sobre los modelos Turbo de Solstice 62M, donde el efecto puede ser más intenso y conviene reducir la fuerza.

El entrenamiento partió de los propios sprites del modelo base: se tomaron todos los sprites del conjunto de datos público previo de la versión 1.0 (`ThalisAI/solstice-prior-d62-1224-dataset`) y se redibujaron con cadenas de luces mediante el modelo de imágenes Krea 2 y el LoRA de pixel art del autor, con image-to-image a fuerza 0,9 y un prompt que decoraba el caption con una cadena de luces navideñas de colores; después se releyeron a 32×32 píxeles. Los redibujados que perdían o cambiaban el sujeto se descartaron manualmente. El LoRA se entrenó emparejando el sprite redibujado con el caption original sin la etiqueta de activación. No se menciona uso de RLHF ni DPO; el texto de la model card se corta en esa parte y no detalla hiperparámetros de entrenamiento más allá de las 3.000 iteraciones de la versión descrita.

## Capacidades

- Generación de sprites de pixel art de 32×32 píxeles condicionada por descripción textual.
- Aplicación de un estilo festivo mediante la etiqueta de activación `festive lights` antepuesta al caption.
- Preservación de la forma, la pose, los accesorios y los colores del sujeto descrito.
- Aplicación de una cadena de bombillas rojas, verdes, amarillas y azules en formato de dígitos de color individuales, con una línea oscura entre ellos en sujetos grandes.
- Control de intensidad del efecto mediante el parámetro de fuerza del LoRA (recomendado entre 0,75 y 1,0).
- Integración en flujos de ComfyUI mediante el nodo LoRA del proyecto Pixel Art Nodes.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio ni multilingüismo; es un adaptador de estilización de imagen.

## Casos de uso

- **Generación de assets estacionales para videojuegos**: aplicar el LoRA sobre descripciones de sprites existentes para obtener variantes navideñas (por ejemplo, un pato amarillo, una tetera o un caballero) sin rediseñar el asset original, gracias a que el sujeto conserva su forma y colores.
- **Banners y promociones de temporada**: producir sprites temáticos en lote a partir de un catálogo de descripciones ya redactadas, manteniendo la coherencia visual de 32×32 píxeles con la fuerza del LoRA fijada en un rango constante.
- **Prototipado rápido de contenido festivo en ComfyUI**: cargar el LoRA con el nodo de Pixel Art Nodes y experimentar con fuerzas de 0,5 a 1,0 sobre captions coloreados para evaluar cuánta densidad de bombillas conviene en cada sujeto.
- **Ilustración retro para mercadotecnia digital**: generar iconos pixelados de objetos cotidianos (frutas, teteras, árboles) decorados con luces para redes sociales y web, aprovechando que el modelo base trabaja en 32×32 y se puede escalar después.
- **Investigación sobre adaptadores de estilo de bajo rango**: el LoRA (rango 4, 0,63 M de parámetros) sirve como caso práctico para estudiar cómo un adaptador mínimo modifica un atributo concreto de un modelo de difusión sin reentrenar el modelo base.
- **Generación de variantes de un mismo personaje con seed fijo**: el autor documenta pruebas con las semillas 42 y 43; fijar la semilla permite comparar sprites con y sin el efecto festivo sobre el mismo sujeto, útil para control de calidad de assets.
- **Composición de decoración temática sobre sprites de animales y personajes**: el LoRA mantiene la pose y los accesorios (bastón, arco) mientras enrolla las luces por el cuerpo, lo que permite decorar personajes sin alterar su silueta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita para el LoRA; el quickstart del modelo base indica que, usando el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`), la ejecución completa cabe en 1,0 a 1,4 GB de GPU.
- GPU recomendadas: no disponible; con el rango de memoria citado (1,0-1,4 GB) el modelo base y el adaptador caben en GPUs de consumo muy modestas.
- Compatibilidad con GPU de consumo: sí, según el dato de 1,0-1,4 GB indicado en el quickstart del modelo base cuando se evita el codificador de texto restringido.
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M con las banderas `--lora`, `--lora-strength`, `--prompt`, `--seed` y `--output`; nodo LoRA en ComfyUI mediante Pixel Art Nodes; el codificador de texto por defecto está restringido (gated) y puede sustituirse por Solstice Prism 60M.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores LoRA de estilo comparables en la documentación proporcionada; los únicos datos disponibles son las propias variantes beta y 1.0 del mismo adaptador.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Festive Lights LoRA (d62-1224) | 0,63 M (LoRA rango 4) | No aplica | No disponible | Apache 2.0 | Hugging Face |
| Solstice Festive Lights LoRA (d62-1211, beta) | No disponible | No aplica | No disponible | Apache 2.0 | Carpeta dentro del mismo repo |
| Otros LoRA de Solstice 62M | No disponible | No aplica | No disponible | No disponible | Listado en Hugging Face |

## Limitaciones y advertencias

- Compatibilidad limitada por versión: los archivos de la raíz solo funcionan con los pesos d62-1224 (1.0); los de `d62-1211/` son para la beta. Usar los archivos equivocados producirá un efecto incorrecto.
- Sobre los modelos Turbo el efecto puede ser más fuerte y conviene bajar la fuerza del LoRA; no se detalla el valor recomendado.
- En sujetos pequeños (la calavera, el caballero, la espada) a fuerza 1,0 las bombillas empiezan a tapar detalles del sprite.
- Los colores de las bombillas son siempre una mezcla de rojo, verde, amarillo y azul; las bombillas rojas se pierden sobre sujetos rojos (manzana, cangrejo) y las verdes sobre sujetos verdes (rana, arquero).
- El efecto se lee mejor en sujetos lisos, claros u oscuros y peor en sujetos muy recargados.
- El cable de la cadena de luces apenas se insinúa: a 32 píxeles se percibe como una cadena de píxeles de color individuales, con una línea oscura entre ellos solo en sujetos grandes.
- Sin la etiqueta de activación y con el LoRA aplicado, los sprites coinciden con los del modelo base (el efecto desaparece); con la etiqueta y sin el LoRA, el modelo base añade algunos puntos de color o destellos rosas o dorados, pero no cadenas de luces.
- La model card no especifica sesgos, tasas de alucinación ni comportamiento en idiomas distintos del inglés para los captions; esta información es no disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales documentadas, pero el codificador de texto por defecto del modelo base está restringido (gated), lo que puede afectar al despliegue.
- El tamaño del repositorio aparece como 0,0 GB en los metadatos, y las descargas y likes son 0 en el momento de la consulta; la disponibilidad de los pesos debe verificarse antes de integrarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-festive-lights-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Conjunto de datos de la versión previa: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio del autor: https://github.com/thalismind
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=festive-lights
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
