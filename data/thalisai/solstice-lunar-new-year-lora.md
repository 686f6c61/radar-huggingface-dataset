# ThalisAI/solstice-lunar-new-year-lora

## Resumen

Solstice Lunar New Year LoRA es un adaptador de estilo (LoRA) para el modelo generador de pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es anadir decoracion tematica del Año Nuevo Lunar a cualquier imagen generada: farolillos rojos con borlas doradas junto al sujeto y emblemas rojo-dorados sobre superficies planas, sin alterar la forma ni los colores originales del sujeto. Se activa anteponiendo el disparador `lunar new year` al pie de imagen (caption) habitual.

El adaptador tiene rango 16 y 2,51 millones de parametros en fp32, y se distribuye en formato safetensors (con una variante bf16 de la mitad de tamano). Es compatible con los tres codificadores de texto del ecosistema Solstice (Prism 60M, Prism 140M y T5Gemma 2B) y con los modelos Regular y Turbo del modelo base. Su publicacion es reciente (version d62-1224, 30 de diciembre de 2026) y esta pensada para flujos de generacion de sprites y assets pixel art con tematica navidena y festiva.

Es relevante porque demuestra el enfoque de adaptadores ligeros aplicado a modelos de difusion de pixel art de muy bajo parametraje (62M), permitiendo personalizacion estilistica sin reentrenar el modelo base y con integracion directa en ComfyUI y en el script `generate.py` del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusion text-to-image Solstice 62M |
| Parametros totales | 2,51 millones (rango 16, fp32) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; depende del codificador de texto) |
| Tipos de cuantizacion | fp32 y bf16 (pesos del LoRA); el modelo base dispone de variantes Regular y Turbo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`lunar-new-year.safetensors`, `lunar-new-year.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 2,51 millones de parametros, disenado como adaptador de estilo sobre el modelo base ThalisAI/solstice-62m-pixel-art (version 1.0, release d62-1224). Funciona con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B, y el autor indica que fue entrenado con los tres. Tambien es compatible con las variantes Turbo del modelo base, donde el efecto puede ser mas intenso y conviene reducir la fuerza.

En cuanto a los datos de entrenamiento, la version 1.0 se construyo a partir de todos los sprites del conjunto de datos publico del modelo base ([ThalisAI/solstice-prior-d62-1224-dataset](https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset)), generados por d62-1224, que fueron ampliados y redibujados con Krea 2 usando un LoRA de pixel art propio; los redibujados que perdian o alteraban el sujeto se descartaron por revision visual. La version beta se entreno de forma analoga con sprites del modelo beta. No se detalla el numero de pasos de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de alineacion como RLHF o DPO (no disponible).

## Capacidades

- Generacion de imagenes pixel art con tematica del Año Nuevo Lunar: farolillos rojos con sombrerete y borlas dorados, emblemas circulares rojo-dorados y ribetes decorativos.
- Preservacion de la forma y los colores originales del sujeto: el LoRA anade rojo y dorado en lugar de sustituirlos (un pez azul o una rana verde conservan su color).
- Disparador textual explicito: el prefijo `lunar new year` activa el estilo; sin el disparador, las imagenes se mantienen cercanas al modelo base.
- Control de intensidad mediante fuerza del LoRA: 0,5 anade emblemas pequenos o pocos farolillos; 0,75 anade farolillos a la mayoria de sujetos; 1,0 anade uno o dos farolillos grandes sin ocultar el sujeto.
- Compatibilidad con tres codificadores de texto (Prism 60M, Prism 140M y T5Gemma 2B).
- Compatibilidad con el modelo base Regular (calidad maxima) y Turbo (20 pasos, mas rapido).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Soporte de generacion reproducible por semilla (seed).
- No tiene capacidades de tool calling, agentes, razonamiento multi-paso ni vision; es exclusivamente text-to-image.

## Casos de uso

- Generacion de sprites festivos para videojuegos: anteponer `lunar new year` al pie de imagen habitual produce versiones del propios sprite (tetera, gato, rana, caballero) decoradas con farolillos y emblemas rojo-dorados sin cambiar la silueta ni los colores, lo que permite crear variantes festivas dentro de un mismo set de assets.
- Produccion de iconos y decoraciones para interfaz de juegos moviles: el LoRA anade emblemas circulares sobre superficies planas (escudos, respaldos de silla, vientres de tetera), util para tejas de evento o iconos de temporada con bajo coste de generacion (20 pasos en Turbo).
- Prototipado rapido en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite probar la estetica tematica sobre un lote de captions y elegir los mejores resultados antes de exportar los sprites finales.
- Exploracion estilistica y estudio de adaptadores: el repositorio incluye hojas de contactos con semilla fija (seed 42 y seed 43) a fuerzas 0,5, 0,75 y 1,0, lo que sirve para evaluar el comportamiento del LoRA y como referencia metodologica para entrenar otros adaptadores.
- Generacion de material grafico para eventos y redes: assets pixel art de tematica lunar para portadas, banners o avatares, con control fino de intensidad (0,5 a 1,0) segun cuanto se quiera decorar la escena.
- Reproduccion y comparacion de resultados en investigacion: al ser un LoRA pequeno (2,51M parametros) con licencia Apache 2.0 y pesos en safetensors, permite reproducir experimentos de adaptacion estilistica sobre un modelo base de 62M en hardware modesto.
- Demos y ejemplos reproducibles con el script `generate.py`: el quickstart documentado (Turbo 20 pasos con Prism 60M o Regular con T5Gemma 2B) sirve para validar la integracion del adaptador en una linea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el comportamiento cualitativo por fuerza del LoRA (0,5 / 0,75 / 1,0) y mediante hojas de contacto con semilla fija, pero no aporta metricas numericas como FID, CLIP score u otras.

## Requisitos de hardware

- No se especifica VRAM concreta en la informacion disponible. El modelo base tiene 62 millones de parametros, por lo que la inferencia es muy ligera en comparacion con modelos de difusion de gran escala.
- El LoRA ocupa 2,51 millones de parametros en fp32 y la variante bf16 ocupa la mitad, por lo que el adaptador en si es despreciable en terminos de memoria.
- No se detallan GPU recomendadas (A100, H100, RTX 4090, etc.); no disponible.
- Por el tamano del modelo base (62M), es previsible que quepa en GPU de consumo, aunque la informacion proporcionada no lo confirma de forma explicita.
- Opciones de despliegue documentadas: script `generate.py` del modelo base (con flags `--text-encoder`, `--lora`, `--lora-strength`, `--prompt`, `--seed`, `--output`) y ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables al ser un modelo de difusion text-to-image).
- Latencia y throughput: no disponible. El quickstart usa el modelo Turbo en 20 pasos y el Regular con T5Gemma 2B para calidad maxima (descrito como mas lento), sin cifras concretas.
- El codificador T5Gemma 2B es una descarga con acceso restringido (gated download), segun la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThalisAI/solstice-lunar-new-year-lora | LoRA de estilo (Año Nuevo Lunar) | 2,51M (rango 16) | Solstice 62M (d62-1224) | Apache 2.0 | Hugging Face; version beta en `d62-1211/` |
| ThalisAI/solstice-prior-d62-1224-dataset | Conjunto de datos de sprites | no disponible | Generado por d62-1224 | no disponible | Hugging Face Datasets |
| ThalisAI/solstice-62m-pixel-art | Modelo base text-to-image pixel art | 62M | - | no disponible | Hugging Face |
| ThalisAI/solstice-prism-60m-t5gemma2b | Codificador de texto | 60M (Prism) | - | no disponible | Hugging Face |

No se dispone de otros LoRAs de tematica similar para comparar en la informacion proporcionada; el autor enlaza el indice completo de LoRAs para Solstice 62M en Hugging Face.

## Limitaciones y advertencias

- El efecto depende completamente del disparador `lunar new year`: sin el, el LoRA a fuerza 1,0 deja los sprites muy cercanos al modelo base, aunque puede introducir cambios menores (por ejemplo, que el escudo de un caballero se vuelva dorado o que la tapa de una tetera cambie de color en alguna semilla).
- El modelo base por si solo no dibuja farolillos a partir de las palabras: con el disparador y sin LoRA el cambio es minimo y no aparecen farolillos.
- En las variantes Turbo el efecto puede sobrepasar la intensidad deseada; la model card recomienda reducir la fuerza del LoRA.
- Los archivos de esta version (d62-1224) solo encajan con los pesos 1.0 del modelo base; para la version beta hay que usar los archivos de `d62-1211/`.
- Los farolillos siempre son rojos con sombrerete y borlas dorados; no hay control sobre su color, posicion exacta o cantidad mas alla de la fuerza del LoRA.
- Los resultados se documentan sobre las 3.000 pasos del guardado sobre el set anterior, con hojas de semilla fija; no hay metricas cuantitativas publicadas.
- Riesgo de alucinacion y sesgos: no se documenta informacion especifica sobre sesgos en la model card.
- No se indica soporte multilingue ni idiomas de los prompts; el ejemplo de la model card esta en ingles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codificador T5Gemma 2B tienen sus propias condiciones; T5Gemma 2B requiere solicitud de acceso (gated).
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en comunidad ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-lunar-new-year-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Dataset del prior set: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lunar-new-year
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
