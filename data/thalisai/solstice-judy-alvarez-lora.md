# ThalisAI/solstice-judy-alvarez-lora

## Resumen

Solstice Judy Alvarez LoRA es un adaptador LoRA de bajo rango para generacion de imagenes text-to-image, desarrollado por ThalisAI sobre su modelo base Solstice 62M Pixel Art. Genera sprites y retratos en pixel art de 32×32 del personaje Judy Alvarez (de *Cyberpunk 2077*), con seis conjuntos de ropa distintos y control de proporciones (game/film) y vistas (frontal, lateral, poses).

El adaptador se entrena con rank y alpha 16 sobre las capas de atencion y MLP, incluyendo los dos bloques de pixeles de 32×32 (`all+pix`), con un 50% de preservacion previa. Es compatible tanto con el modo Regular como con Turbo del modelo base, y se recomienda una fuerza de 0,75 con el token `Judy Alvarez` al inicio del prompt. Su relevancia practica reside en que demuestra un flujo completo de personalizacion de personajes sobre un modelo generativo pequeno (62M parametros), con pesos en safetensors y licencia Apache 2.0 para el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base text-to-image Solstice 62M Pixel Art |
| Parametros totales | No disponible (rank 16, alpha 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles) |
| Licencia | Apache 2.0 (solo pesos del adaptador) |
| Formato de pesos | safetensors (`judy-alvarez.safetensors` en fp32 y `judy-alvarez.bf16.safetensors`) |
| Resolucion de salida | 32×32 pixeles (sprites y retratos) |
| Rank / alpha | 16 / 16 |
| Paso de entrenamiento | 3.750 de 10.000 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M Pixel Art, incluyendo los dos bloques de pixeles de 32×32 (configuracion `all+pix`). Se entreno con un 50% de preservacion previa para reducir el olvido de capacidades del modelo base. Los datos de entrenamiento son sprites sinteticos generados con Krea 2, el LoRA de pixel art de ThalisAI y adaptadores de personaje de la comunidad para Krea 2, con un conjunto de validacion reservado; no se incluyen imagenes de origen del juego ni fotogramas de pelicula.

El entrenamiento se detuvo en el paso 3.750 de 10.000. A fuerza 0,75, la perdida sobre 256 sprites ordinarios sin el nombre del personaje aumento un +4,60% respecto al modelo base, metrica que el autor indica como medida de deriva y no de parecido. No se han publicado detalles sobre la composicion exacta del dataset, el optimizador, la tasa de aprendizaje ni el numero total de imagenes sinteticas.

## Capacidades

- Generacion de sprites y retratos en pixel art de 32×32 del personaje Judy Alvarez.
- Seis conjuntos de ropa predefinidos mediante prompts: tank top blanco y peto negro, chaleco negro y pantalones oscuros, cazadora bomber turquesa y vaqueros grises, sudadera morada y pantalon corto negro, minivestido de cuero negro y biquini azul de dos piezas.
- Control de proporciones: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Control de vistas y poses: frontal, lateral, de pie, cuerpo completo, retrato.
- Fidelidad del flequillo rosa y verde entre distintos conjuntos de ropa.
- Compatible con los modos Regular y Turbo del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de generacion de imagenes).

## Casos de uso

- Generacion de sprites para videojuegos indie: el adaptador produce sprites de 32×32 listos para usar en hojas de personajes, con vistas frontal y lateral y proporciones de juego (`game proportions`), lo que encaja en pipelines de arte pixelado de bajo coste.
- Creacion de retratos para dialogos: con el prompt de retrato y una de las seis variantes de ropa se obtienen bustos coherentes del personaje para cajas de dialogo o fichas de personaje.
- Prototipado rapido de personajes en game jams: al ser un modelo base de 62M y un LoRA ligero, la generacion es rapida y permite iterar sobre poses, ropa y semillas sin infraestructura de GPU de gama alta.
- Variacion de vestuario manteniendo la identidad: cambiando solo la descripcion de la ropa y conservando la semilla se obtienen variantes del mismo personaje con el flequillo rosa y verde consistente, util para sets de assets.
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar el adaptador en flujos de trabajo de generacion por lotes de sprites y retratos.
- Generacion por lotes via CLI: el script `generate.py` del modelo base permite automatizar la produccion de imagenes con `--lora`, `--lora-strength` y `--seed` para generar hojas de sprites reproducibles.
- Exploracion de prompts y embeddings: los atlas de LoRA y de embeddings de ThalisAI permiten inspeccionar el comportamiento del adaptador y comparar prompts antes de integrarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo proporcionado es la deriva de perdida: a fuerza 0,75, la perdida sobre 256 sprites ordinarios sin el nombre del personaje aumento un +4,60% respecto al modelo base, en el paso 3.750 de 10.000. El autor indica explicitamente que esta metrica mide deriva y no parecido con el personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un LoRA sobre un modelo base de 62M parametros, el requisito es bajo (del orden de unos pocos GB como maximo, incluso en fp32).
- GPU recomendadas: no disponibles; cualquier GPU consumer moderna es suficiente para un modelo de este tamano. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: si, con margen amplio, dado el tamano del modelo base (62M).
- Opciones de despliegue: script `generate.py` del modelo base con `--lora` y `--lora-strength`; nodo LoRA de ComfyUI en el repositorio `comfyui-pixel-art-nodes`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros LoRA de personajes o modelos text-to-image de pixel art en la informacion proporcionada. La unica referencia directa es el modelo base sobre el que se aplica:

| Modelo | Tipo | Parametros | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThalisAI/solstice-judy-alvarez-lora | LoRA sobre Solstice 62M | No disponible (base 62M) | 32×32 | Apache 2.0 (adaptador) | Hugging Face |
| ThalisAI/solstice-62m-pixel-art | Modelo base text-to-image | 62M | 32×32 | No disponible | Hugging Face |
| Otros LoRA de personaje para Krea 2 | Adaptadores de comunidad | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador se entreno solo hasta el paso 3.750 de 10.000, por lo que el parecido con el personaje puede ser limitado y la deriva sobre prompts no relacionados es de +4,60% en perdida.
- El retrato produce un busto y no un recorte ajustado de la cara; la tablet se lee mejor a la altura de la cintura.
- Los prompts estan en ingles y el modelo no tiene capacidades multilingues documentadas.
- Riesgo de alucinacion y sesgos: no se han documentado sesgos especificos, pero al ser un modelo generativo de pixel art de 62M entrenado con datos sinteticos, la fidelidad y coherencia de detalles finos es limitada.
- Restricciones de licencia: la licencia Apache 2.0 cubre unicamente los pesos del adaptador. Judy Alvarez es un personaje de *Cyberpunk 2077*; el repositorio no esta afiliado ni respaldado por CD PROJEKT RED y la licencia Apache no otorga derechos sobre el personaje, el nombre ni la imagen. Hay que revisar las normas aplicables, especialmente para uso comercial.
- Las licencias de Krea 2 y del LoRA de pixel art se aplican por separado a esas herramientas.
- No se incluyen imagenes de origen del juego ni fotogramas de pelicula en el repositorio; los datos de entrenamiento son sprites sinteticos.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo aparece como 0.0 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-judy-alvarez-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=judy-alvarez
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
