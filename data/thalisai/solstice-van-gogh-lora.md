# ThalisAI/solstice-van-gogh-lora

## Resumen

Solstice Van Gogh LoRA es un adaptador de estilo (LoRA, rank 16) para el modelo generativo de pixel-art Solstice 62M, desarrollado por ThalisAI (thalismind). Convierte sprites generados por el modelo base en versiones repintadas con trazos en espiral azul y amarillo propios de la pintura tardía de Vincent van Gogh, manteniendo la silueta, el contorno oscuro y el fondo transparente.

El adaptador se activa anteponiendo el disparador `van gogh painting` al pie de imagen. Funciona con el modelo Regular 1.0 (d62-1224) y con las variantes Turbo, y es compatible con tres codificadores de texto: Solstice Prism 60M, Solstice Prism 140M y T5Gemma 2B. Con un tamaño de solo 2,51 millones de parámetros (bf16 o fp32), se publica bajo licencia Apache 2.0.

Su relevancia es práctica: añade una estética pictórica concreta a un modelo de 62M de parámetros que cabe en GPU de consumo, mediante un LoRA ligero que admite integración en ComfyUI a través de nodos dedicados y ajuste fino mediante un parámetro de fuerza entre 0,5 y 1,0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre transformer text-to-image (Solstice 62M), rank 16 |
| Parametros totales | 2,51 millones (LoRA); modelo base: 62M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en fp32 y bf16 (no se documentan formatos GGUF ni cuantizaciones de enteros) |
| Idiomas soportados | No disponible (el modelo base usa captions en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`van-gogh.safetensors`, `van-gogh.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 montado sobre los pesos de Solstice 62M, un modelo text-to-image especializado en sprites de pixel-art. El entrenamiento utilizó pares de sprites creados con Krea 2, el LoRA de pixel-art del autor y un LoRA de estilo de terceros para Krea 2: cada sprite plano del prior set público del modelo base 1.0 se repintó para obtener el par de entrenamiento. La versión d62-1224 corresponde al guardado de 2.500 pasos sobre el conjunto previo; existe una versión beta (d62-1211) en la carpeta `d62-1211/`.

El adaptador se condiciona al disparador `van gogh painting` y el script `generate.py` añade automáticamente el prefijo `pixel art, 32px, `. Funciona con los codificadores Prism 60M, Prism 140M y T5Gemma 2B (entrenado con los tres). En los modelos Turbo el efecto puede ser más intenso, por lo que se recomienda reducir la fuerza del LoRA si se sobrepasa.

## Capacidades

- Generación text-to-image de sprites de pixel-art en estilo Van Gogh al anteponer `van gogh painting` al caption.
- Transferencia de estilo selectiva: conserva silueta, pose, contorno oscuro y fondo transparente, aplicando trazos azul y amarillo con espirales.
- Control de intensidad mediante `--lora-strength`, con rango recomendado de 0,75 a 1,0 (a 0,5 aparecen parches azules y amarillos en muchos sujetos).
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M 1.0 (d62-1224).
- Compatibilidad con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B.
- Integración en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Generación de sprites estilizados para videojuegos: anteponer `van gogh painting` al caption produce sprites 32px con estética pictórica sin rehacer la línea base ni el canal alfa, listos para motores 2D.
- Prototipado rápido de assets: el modelo base de 62M y el LoRA de 2,51M caben en GPU de consumo, por lo que se pueden iterar variantes de estilo en minutos durante la preproducción.
- Tuberías de generación por lotes en servidor: con `generate.py` y el modelo Turbo de 20 pasos se pueden procesar cientos de captions con `--lora-strength 0.75` para un catálogo coherente.
- Integración en ComfyUI: artistas y equipos que ya usan flujos de nodos pueden cargar el LoRA con Pixel Art Nodes y ajustar la fuerza como control de estilo sin modificar el flujo del modelo base.
- Investigación sobre control de estilo en modelos pequeños: el LoRA publicado permite reproducir experimentos de transferencia de estilo con el modelo base a la vista y el dataset descrito.
- Explotación de la paleta para dirección de arte: al atenerse la paleta a azul y amarillo, sirve para ilustraciones con paleta restringida y fondo transparente, como iconos o retratos de personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card documenta observaciones cualitativas (fuerza 0,5/0,75/1,0 con semillas 42 y 43), no métricas cuantitativas como FID o CLIP score.

## Requisitos de hardware

- El LoRA no añade requisitos propios apreciables: 2,51M parámetros en fp32 o bf16, del orden de 5-10 MB de pesos.
- La VRAM real depende de Solstice 62M, del codificador de texto y del backend; no se publican cifras de VRAM en la información disponible.
- Opciones de despliegue documentadas: script `generate.py` del repositorio base (PyTorch safetensors), modelo Turbo student-20-step o Regular teacher, y ComfyUI mediante Pixel Art Nodes.
- No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; el camino Turbo de 20 pasos es el más rápido de los recomendados.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información disponible. El propio repositorio enlaza con la colección de todos los LoRA para Solstice 62M, que serían la referencia más cercana (mismo modelo base y misma arquitectura de adaptador), pero no se ofrecen datos de rendimiento de ninguno.

## Limitaciones y advertencias

- La paleta se inclina hacia el azul y el amarillo: sujetos verdes o grises (caballero, bota, rana, árbol) pierden su color original y a fuerza 1,0 el azul domina. Los sujetos rojos y naranjas conservan parte de su color.
- A fuerza 0,5 el efecto es débil en algunos sujetos (gato, pato, seta apenas cambian).
- Los archivos `d62-1224` solo encajan con los pesos 1.0 del modelo base; los de `d62-1211/` son exclusivos para la beta. No son intercambiables.
- En modelos Turbo el efecto puede sobrepasarse; se recomienda bajar la fuerza.
- Los captions sin `van gogh painting` permanecen cerca del modelo base: el disparador es necesario para el estilo.
- Se pierden pequeños detalles, como el arma y el escudo del caballero.
- El codificador T5Gemma 2B es una descarga con acceso restringido (gated).
- No se han documentado sesgos ni evaluaciones de idiomas; los ejemplos son captions en inglés.
- Licencia Apache 2.0: el uso comercial está permitido según los términos de la licencia, que conviene revisar junto con las condiciones de los datos derivados de Krea 2 empleados en el entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-van-gogh-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador Solstice Prism 60M / T5Gemma2B: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Atlas de LoRA de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=van-gogh
- Atlas de embeddings: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Colección de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
