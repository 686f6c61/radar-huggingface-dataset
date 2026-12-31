# ThalisAI/solstice-coral-reef-lora

## Resumen

Solstice Coral Reef LoRA es un adaptador de bajo rango (LoRA) de estilo para el modelo de generación de imágenes de píxeles Solstice 62M, desarrollado por ThalisAI (thalismind). Su función es transformar cualquier sprite generado por el modelo base en una escena subacuática de arrecife de coral: el sujeto original se mantiene centrado y con sus colores, mientras el fondo se rellena con corales, algas, abanicos marinos y arena en agua azul o turquesa. Se activa anteponiendo la palabra clave `coral reef` al prompt.

El adaptador tiene rango 4 y 0,63 millones de parámetros en fp32 (la mitad en bf16), y se distribuye en formato safetensors compatible con el script `generate.py` del modelo base y con nodos de ComfyUI. La versión d62-1224 (27 de diciembre de 2026) es la publicada para Solstice 62M 1.0; existe una versión beta previa en el subdirectorio `d62-1211/`.

Es relevante para desarrolladores de videojuegos y artistas de pixel art porque permite obtener fondos de escena coherentes a partir de sprites génicos sin reentrenar el modelo base, con un coste computacional reducido (el modelo completo, con el codificador de texto opcional Solstice Prism 60M, cabe en 1,0-1,4 GB de VRAM). El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión Solstice 62M pixel-art; rango 4 |
| Parámetros totales | 0,63 millones (LoRA); no disponible para el modelo base |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto-a-imagen, sin ventana de contexto de texto) |
| Tipos de cuantización | No se documentan cuantizaciones del LoRA; pesos en fp32 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`coral-reef.safetensors` en fp32, `coral-reef.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante inyección LoRA de rango 4 sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo text-to-image de 62 millones de parámetros especializado en sprites pixel art de 32×32. Los pesos del LoRA tienen 0,63 millones de parámetros, almacenados en fp32 y ofrecidos también en bf16 para reducir el tamaño a la mitad. La resolución de salida es de 32×32 píxeles por tile, y el script `generate.py` antepone automáticamente el prefijo `pixel art, 32px, ` al prompt.

El conjunto de entrenamiento se construyó a partir de los propios sprites del modelo base: concretamente, todos los sprites del conjunto público de referencia de la versión 1.0 (ThalisAI/solstice-prior-d62-1224-dataset, generados por d62-1224), descartando manualmente las redes que perdían o alteraban el sujeto. Cada sprite se amplió y redibujó con Krea 2 equipado con el LoRA pixel-art del equipo (ThalisAI/Krea-2-Pixel-Art-LoRAs), mediante image-to-image con fuerza 0,9, con prompts que describían cada escena como el sujeto bajo el agua sobre un arrecife colorido (corales ramificados rosas y naranjas, algas verdes, fondo de arena con conchas, abanicos morados y corales cerebro, agua azul profunda con rayos de sol o agua turquesa con burbujas), y posteriormente se releyó en 32×32. La versión publicada corresponde al paso 2.000 de entrenamiento. La versión beta se entrenó a partir de sprites planos generados por el modelo beta a partir de captions simples.

## Capacidades

- Generación de sprites pixel art de 32×32 con fondo de arrecife de coral activado por el marcador `coral reef` antepuesto al prompt.
- Conservación del sujeto: el sprite mantiene tamaño, posición centrada y colores originales, con el arrecife dispuesto alrededor.
- Variación del fondo según el sujeto: corales ramificados, algas, abanicos marinos y corales cerebro, con burbujas o rayos de sol en agua azul o turquesa.
- Control de intensidad mediante la fuerza del LoRA (0,5 a 1,0); a 0,75 y 1,0 el tile es completamente opaco y llena toda la escena.
- Compatibilidad con las variantes Regular y Turbo del modelo base (en Turbo el efecto puede ser más intenso y conviene bajar la fuerza).
- El marcador sin el LoRA aplicado solo desplaza algunos sujetos hacia tonos coral rosados y rojizos, sin crear escena.
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Reproducibilidad por semilla (las pruebas documentadas usan las semillas 42 y 43).
- No se documentan capacidades de visión, audio, tool calling ni agentes.

## Casos de uso

- Generación de fondos para videojuegos pixel art: a fuerza 0,75-1,0 el tile es opaco y llena el área, por lo que sirve como tarjeta de escena o fondo completo para escenas submarinas de un juego de 32×32.
- Creación de tarjetas de escena o iconos con fondo temático: anteponiendo `coral reef` a cualquier descripción de personaje u objeto se obtiene una ilustración autocontenida con temática marina, adecuada para menús, logros o inventario.
- Prototipado rápido de assets de temática oceánica: los prompts como `coral reef, red mushroom with white spots and a pale stem, front view` producen sprites listos para revisar en segundos, con la semilla fija para iterar variantes.
- Integración en pipelines de ComfyUI: el LoRA se carga con el nodo dedicado de Pixel Art Nodes, lo que permite encadenarlo con otros nodos de postprocesado o composición en flujos automatizados.
- Pruebas de estilización con el modelo base: Comparar el mismo prompt con y sin el marcador o con distintas fuerzas (0,5, 0,75, 1,0) permite ajustar la prominencia del arrecife sin modificar el sujeto, útil para estudios de consistencia de estilo.
- Entrenamiento de modelos derivados o dataset de estilo: el patrón de redibujado con imagen a imagen a fuerza 0,9 y lectura de vuelta a 32×32 documentado por el autor es reproducible para generar datos sintéticos de escenas marinas.
- Experimentación en GPU de consumo: junto con Solstice Prism 60M como codificador de texto, la inferencia cabe en 1,0-1,4 GB de memoria de GPU, lo que permite probar el LoRA en portátiles con GPU modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se documenta para el LoRA de forma aislada; la quickstart del autor indica que el modelo base con el codificador de texto Solstice Prism 60M (opción `--text-encoder prism-60m`) funciona en 1,0-1,4 GB de memoria de GPU. El codificador de texto por defecto está restringido (gated) y no se especifica su requisito de memoria.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de memoria descrito (1,0-1,4 GB), cualquier GPU con al menos esa VRAM debería poder ejecutar la configuración con el codificador Prism 60M.
- GPU de consumo: cabe en GPUs de consumo actuales (el requisito de memoria es inferior al de la mayoría de tarjetas dedicadas), aunque no se enumeran modelos concretos.
- Opciones de despliegue: script `generate.py` del repositorio base (con los flags `--lora`, `--lora-strength`, `--prompt`, `--seed`, `--output`); nodo LoRA de Pixel Art Nodes para ComfyUI. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (modelo de difusión de imágenes, no LLM).
- Latencia y throughput: no disponibles; el autor menciona únicamente los pasos de entrenamiento del adaptador (saved checkpoint a 2.000 pasos) y tiempos de ejecución no especificados.
- Tamaño en disco: `coral-reef.safetensors` en fp32 y su variante bf16 a la mitad; el tamaño del repositorio figura como 0,0 GB en la ficha de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parámetros LoRA | Base | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Coral Reef LoRA | 0,63 M (rango 4) | Solstice 62M (d62-1224) | Sprites 32×32 | Apache 2.0 | Hugging Face y atlas de LoRAs del proyecto |
| Otros LoRA de Solstice 62M | no disponible | Solstice 62M | Sprites 32×32 | Apache 2.0 (según cada ficha) | Listado en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |
| Krea-2-Pixel-Art-LoRAs | no disponible | Krea 2 | Imágenes ampliadas, redibujado image-to-image | no disponible | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |
| Versión beta Coral Reef (d62-1211) | 0,63 M (mismo formato) | Solstice 62M beta (d62-1211) | Sprites 32×32 | Apache 2.0 | Subdirectorio `d62-1211/` del mismo repositorio |

No se dispone de datos de parámetros, benchmarks ni licencias de los adaptadores alternativos más allá de lo indicado; no hay modelos de la misma categoría (LoRA de escena submarina para pixel art 32×32) con datos públicos en la información proporcionada.

## Limitaciones y advertencias

- A fuerza 0,75 o superior el sprite resultante es un tile opaco completo: no hay fondo transparente, por lo que no sirve como sprite recortable para capas de juego que requieran transparencia.
- A fuerza 0,5 algunos sujetos (según el autor, la tetera, el árbol y la silla con semilla 42) conservan fondos planos o parciales; solo 0,75 garantiza el llenado completo del tile.
- En los modelos Turbo el efecto puede ser más intenso de lo esperado y puede sobreexcitar el estilo; se recomienda reducir la fuerza del LoRA.
- Los archivos de este repositorio solo son compatibles con los pesos d62-1224 (1.0); la versión beta requiere los archivos de `d62-1211/`.
- Los resultados son de 32×32 píxeles; no se documenta soporte para resoluciones mayores.
- El codificador de texto por defecto del modelo base está restringido (gated) en Hugging Face; es necesario usar `--text-encoder prism-60m` para evitar la descarga con acceso restringido.
- El estilo queda sesgado a paletas coralinas (rosas, naranjas, turquesas y azules profundos) y a la fauna y flora del arrecife descritas en el entrenamiento; escenarios marinos distintos no están documentados.
- Riesgo de alucinación estructural: el autor señala que algunos sujetos pueden adquirir detalles no solicitados (por ejemplo, la tetera con patrón punteado azul al aplicar el LoRA a fuerza 1,0 sin marcador).
- No se documentan datos de sesgo demográfico, multilingüismo ni evaluación de robustez; el modelo es de imágenes y no procesa texto libre más allá de los captions de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codificador gated pueden tener condiciones propias que deben revisarse por separado.
- El repositorio no registra descargas ni interacciones en el momento de la consulta y el tamaño listado es 0,0 GB, lo que puede indicar que los archivos no están subidos o la ficha está incompleta; conviene verificar la disponibilidad real de los safetensors antes de integrarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-coral-reef-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Atlas de LoRAs (demo): https://thalismind.github.io/solstice-lora-atlas/#lora=coral-reef
- Atlas de embeddings de prompts (demo): https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI Pixel Art: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Dataset de sprites previos: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Perfil del autor en GitHub: https://github.com/thalismind
