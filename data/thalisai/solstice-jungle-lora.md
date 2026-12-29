# ThalisAI/solstice-jungle-lora

## Resumen

Solstice Jungle LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de estilo pixel art, desarrollado por ThalisAI (thalismind) sobre su modelo base Solstice 62M (release d62-1224, versión 1.0). Su función es convertir cualquier prompt de sprite en una escena completa ambientada en una selva tropical densa: hojas grandes, lianas colgantes, helechos, troncos, rayos de luz entre el dosel, sombra verde o una noche oscura con luciérnagas, ocupando todo el mosaico de 32×32 píxeles. El sujeto original se mantiene centrado con su forma y colores propios, mientras el fondo se rellena con el entorno selvático.

El adaptador se activa anteponiendo la palabra «jungle» a la descripción, sin necesidad de reescribir el prompt. Es relevante para flujos de trabajo de videojuegos y pixel art porque añade fondos escénicos coherentes a sprites ya generados por el modelo base, con solo 0,63 millones de parámetros y un rango 4, lo que reduce drásticamente el coste de ajuste frente a entrenar un modelo completo. La versión d62-1224 (2026-12-27) es la estable; existe una versión beta anterior para d62-1211 en la carpeta `d62-1211/`.

La arquitectura subyacente es la del modelo base Solstice 62M, un modelo de difusión de texto a imagen de 62 millones de parámetros orientado a sprites de 32×32 píxeles. El LoRA se distribuye en formato safetensors (fp32 y bf16) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 4) sobre modelo de difusion texto-a-imagen Solstice 62M |
| Parametros totales | 0,63 M (LoRA); base: 62 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | fp32 y bf16 (archivos `jungle.safetensors` y `jungle.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en ingles segun ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Version | d62-1224 (2026-12-27), para Solstice 62M 1.0 |
| Pipeline | text-to-image |
| Trigger | Palabra «jungle» al inicio del prompt |
| Resolucion de salida | 32×32 píxeles (mosaico completo, opaco) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre el modelo base Solstice 62M, un modelo de difusión de texto a imagen especializado en sprites de 32×32. El adaptador tiene rango 4 y 0,63 millones de parámetros, lo que supone aproximadamente el 1 % de los parámetros del modelo base. Se distribuye en dos variantes de precisión: fp32 (el mismo formato que los LoRA propios del release de Solstice 62M) y bf16 (la mitad de tamaño).

Los datos de entrenamiento se obtuvieron redibujando los propios sprites del modelo base con un modelo de imagen externo: cada sprite del conjunto público prior de Solstice 62M 1.0 (ThalisAI/solstice-prior-d62-1224-dataset, generado por d62-1224) se amplió y se redibujó con Krea 2 y su LoRA de pixel art de ThalisAI mediante image-to-image con fuerza 0,9, con prompts que describían el sujeto situado en una selva tropical verde y densa (hojas gigantes y lianas colgantes). Se descartaron a ojo los redibujados que perdían el sujeto entre las hojas o lo alteraban. La versión beta se entrenó con sprites simples generados por el modelo beta. No se indica número de pasos de entrenamiento ni composición exacta del dataset; la model card menciona que este archivo corresponde al guardado en el paso 3.000 sobre el conjunto anterior.

## Capacidades

- Generación de escenas pixel art de 32×32 píxeles: transforma un sprite descrito en el prompt en una escena completa con fondo de selva tropical.
- Activación mediante trigger: anteponer «jungle,» al prompt activa el estilo; sin el trigger, el sprite permanece prácticamente igual al modelo base y mantiene el fondo transparente.
- Relleno de fondo variable según el sujeto: hojas y lianas, troncos y helechos, rayos de sol a través del dosel, sombra brumosa, resplandor naranja o noche azul oscura.
- Preservación del sujeto: a fuerza 0,75 el sujeto queda centrado con sus propios colores; a 1,0 se reduce ligeramente de tamaño y se oscurece.
- Control de intensidad: la fuerza del LoRA oscila entre 0,5 y 1,0; a 0,75 se obtiene una escena completa y opaca; a 0,5 algunos sujetos conservan fondo gris con algunas hojas.
- Cierre de transparencia: a 0,75 o más, el sprite pasa a ser un mosaico opaco, útil como tarjeta de escena o icono con fondo.
- Compatible con los modelos Turbo de Solstice 62M, donde el efecto puede ser más intenso y conviene reducir la fuerza.
- Sin capacidades de texto, razonamiento, código, tool calling, agentes ni visión; es un adaptador exclusivamente de generación de imagen.

## Casos de uso

- Fondos de escenas para videojuegos pixel art: al generar sprites con Solstice 62M, aplicar este LoRA con fuerza 0,75 produce iconos o tarjetas de escena ambientados en selva para menús, inventarios o pantallas de carga.
- Generación de assets para juegos de temática tropical o aventura: prompts como «jungle, red mushroom with white spots and a pale stem, front view» devuelven el objeto en una escena selvática coherente, reduciendo el trabajo manual de composición de fondos en 32×32.
- Prototipado rápido de escenarios: con descripciones simples de personajes (por ejemplo, un anciano con barba blanca y túnica azul) se obtienen escenas completas que sirven para evaluar paletas y composiciones antes de encargar arte final.
- Integración en pipelines de ComfyUI: el LoRA se carga con el nodo LoRA del proyecto Pixel Art Nodes de ThalisAI, lo que permite encadenarlo a flujos de generación y posprocesado de sprites existentes.
- Creación de tarjetas de personaje o iconos con fondo: gracias a que el mosaico es opaco por encima de 0,75, los resultados sirven directamente como retratos de personaje con ambientación sin necesidad de añadir un fondo posterior.
- Exploración de variedad estilística por sujeto: los distintos sujetos generan variantes de fondo (rayos de luz, noche con luciérnagas, resplandor naranja), útil para probar ambientaciones alternativas de un mismo personaje variando solo la semilla.
- Automatización de datasets ilustrados: generar lotes de sprites ambientados en selva para documentación, demos o catálogos del propio modelo, mediante scripts que llaman a `generate.py` con `--lora` y `--lora-strength`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe cualitativamente el efecto del LoRA con hojas de contacto de semilla fija (seed 42 y seed 43) a fuerzas 0,5, 0,75 y 1,0, pero no aporta métricas cuantitativas (FID, CLIP score ni similares) ni comparaciones numéricas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada: entre 1,0 y 1,4 GB de memoria de GPU en el quickstart oficial, usando el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`) para evitar la descarga con acceso restringido del codificador por defecto.
- El LoRA en sí ocupa 0,63 M de parámetros en fp32 (la variante bf16 ocupa la mitad); el grueso de la memoria corresponde al modelo base de 62 M y al codificador de texto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva; cabe en GPU de consumo como GTX 1050 Ti, RTX 3060, RTX 4060, RTX 4090, así como en A100/H100 para lotes grandes.
- Despliegue: script `generate.py` del repositorio de Solstice 62M con las opciones `--lora` y `--lora-strength`, y nodo LoRA en ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño reducido del modelo base y la resolución de 32×32 sugieren tiempos de generación bajos, pero no hay cifras oficiales.
- El repositorio del adaptador tiene un tamaño de 0,0 GB en Hugging Face; el download principal es el conjunto de archivos de Solstice 62M (`generate.py`, `model.py`, `config.json`, `configs/` y `pytorch/d62-1224/teacher.safetensors`).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion | Trigger / estilo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Jungle LoRA (d62-1224) | LoRA sobre Solstice 62M | 0,63 M (LoRA) | 32×32 | «jungle», selva tropical | Apache 2.0 | Hugging Face, ComfyUI (Pixel Art Nodes) |
| Solstice Jungle LoRA beta (d62-1211) | LoRA sobre Solstice 62M beta | No disponible | 32×32 | «jungle» | Apache 2.0 | Carpeta `d62-1211/` del mismo repo |
| Solstice 62M (base) | Modelo de difusion completo | 62 M | 32×32 | Sin trigger de selva | Apache 2.0 | Hugging Face |
| Krea 2 + Pixel Art LoRAs de ThalisAI | Modelo de imagen + LoRA de pixel art | No disponible | No disponible | Estilo pixel art | No disponible | Hugging Face |

El adaptador se distingue por ser un LoRA diminuto (0,63 M parámetros) específico de ambientación selvática sobre un modelo base de 62 M optimizado para sprites de 32×32; la model card no ofrece comparativas de rendimiento frente a otros adaptadores de estilo.

## Limitaciones y advertencias

- Los sujetos verdes o finos (árbol, rana, arquera) se funden con las hojas, y los sujetos oscuros se pierden en la sombra; la model card recomienda fuerza 0,75 en lugar de 1,0.
- A fuerza 1,0 el sujeto se reduce y oscurece; en el caso de la arquera con capa verde, se hunde entre las hojas.
- El mosaico resultante es completamente opaco a fuerza 0,75 o superior: no sirve como sprite recortable con fondo transparente, sino como tarjeta de escena o icono con fondo.
- Las luciérnagas y pequeñas flores rojas aparecen solo en algunas escenas a 1,0; el resplandor naranja en la parte superior del mosaico es raro en este archivo.
- Sin el trigger, el sprite se mantiene muy cerca del modelo base (fondo transparente) y el teapot gana algunas marcas azules; el trigger sin LoRA solo añade musgo verde y manchas de hojas a algunos sujetos, sin crear escena.
- Los archivos de esta versión solo encajan con los pesos d62-1224 (1.0); los de `d62-1211/` corresponden a la beta y no son intercambiables.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones de idioma; los ejemplos de prompts están en inglés.
- En los modelos Turbo el efecto puede ser más fuerte y sobrepasar el estilo esperado; hay que bajar la fuerza.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y conservación de avisos; no se indican restricciones adicionales.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; es un proyecto con poca adopción pública y sin validación externa conocida.
- El tamaño del repositorio se muestra como 0,0 GB, por lo que conviene verificar la integridad de los archivos tras la descarga.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-jungle-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Dataset prior de Solstice 62M 1.0: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRAs de pixel art de Krea 2 de ThalisAI: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Catálogo de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=jungle
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Imagen de muestra (showcase): images/showcase.png dentro del repositorio
- Hoja de semilla 43: images/showcase-seed43.png dentro del repositorio
- Imagen sin trigger: images/untriggered.png dentro del repositorio
