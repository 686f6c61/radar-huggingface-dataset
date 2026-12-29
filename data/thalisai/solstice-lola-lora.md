# ThalisAI/solstice-lola-lora

## Resumen

Solstice Lola Bunny LoRA es un adaptador LoRA de rango 6 entrenado por ThalisAI (thalismind) para el modelo base Solstice 62M, un generador de imágenes de texto a sprite de 32×32 píxeles. El adaptador especializa al modelo base en la generación de sprites de Lola Bunny (personaje de Space Jam) en formato pixel-art, controlando pelaje, peinado, proporciones y vestimenta mediante indicaciones textuales.

El problema que resuelve es la generación consistente de un personaje concreto en un dominio muy restringido (sprites de 32×32), donde el modelo base carece de conocimiento específico del personaje. La LoRA añade ese conocimiento con un coste de almacenamiento de solo 0,1 GB de repositorio, manteniendo los requisitos de memoria del modelo base (entre 1,0 y 1,4 GB de VRAM con el codificador de texto Prism 60M).

Es relevante como ejemplo de adaptación ligera sobre modelos pequeños especializados en pixel-art, publicada bajo licencia Apache 2.0 para los pesos, con versiones beta y estable separadas por compatibilidad de pesos (d62-1211 y d62-1224).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image (Solstice 62M) |
| Parametros totales | LoRA de rango 6; parametros exactos no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); derechos del personaje en seccion Sources and rights |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 6 sobre el modelo base Solstice 62M 1.0 (release d62-1224), un modelo text-to-image de 62 millones de parametros orientado a pixel-art de 32×32. Los pesos se distribuyen en dos variantes: `lola.safetensors` en fp32 y `lola.bf16.safetensors` en bf16 (la mitad de tamano). Existe una version beta para los pesos d62-1211 en el directorio `d62-1211/`.

El entrenamiento se realizo sobre sprites sinteticos. La model card indica que la LoRA aprendio el rostro y el peinado del personaje, mientras que la ropa se toma del prompt; las prendas vistas durante el entrenamiento incluyen seis conjuntos concretos (camiseta de baloncesto blanca con ribetes azul y rojo, uniforme teal y naranja, top amarillo con pantalon morado, vestido lavanda, top deportivo blanco con pantalon azul y peto vaquero azul). La LoRA tambien aprende dos palabras clave de proporciones: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura esbelta de unas siete cabezas de altura). Compatible tambien con las variantes Turbo del modelo base, donde el efecto puede ser mas fuerte y conviene reducir la fuerza. No se dispone de datos sobre el numero de pasos, el dataset exacto ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de sprites de 32×32 de Lola Bunny a partir de texto, en vistas frontales, tres cuartos, laterales y traseras.
- Control de proporciones mediante palabras clave (`game proportions` y `film proportions`).
- Generacion de cuerpo completo y retratos de cabeza y hombros.
- Control de vestimenta y poses mediante descripcion textual; acepta prendas no vistas en entrenamiento.
- Compatibilidad con el modelo base Solstice 62M Regular y Turbo (ajustando la fuerza del adaptador).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, agentes ni capacidades de vision, audio o razonamiento multilingue, al no ser un modelo de lenguaje.

## Casos de uso

- Generacion de assets de videojuegos retro: el adaptador produce sprites de 32×32 en vistas frontales, laterales y traseras listos para hojas de sprites, adecuados para juegos con estetica pixel-art.
- Prototipado de personajes: permite obtener variaciones de vestuario y proporciones de un personaje concreto en minutos, sin reentrenar el modelo base.
- Ilustracion para contenido de fans: genera retratos y figuras de cuerpo completo en poses y ropa especificadas por prompt.
- Poblado de datasets sinteticos: al aceptar prendas nuevas y vistas, sirve para generar conjuntos de sprites etiquetados para entrenar otros adaptadores.
- Integracion en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar este adaptador con el modelo base en flujos de trabajo de generacion por lotes.
- Educacion y demostracion de LoRA: con rango 6 y dos ficheros safetensors, es un caso didactico para mostrar como una adaptacion ligera especializa un modelo de difusion pequeno en un personaje.
- Generacion rapida en entornos con poca VRAM: con el codificador Prism 60M el conjunto consume entre 1,0 y 1,4 GB de memoria de GPU, lo que permite ejecutarlo en tarjetas consumer y en cuadernos con GPU integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,0 y 1,4 GB de GPU usando el codificador de texto Prism 60M (`--text-encoder prism-60m`). El codificador por defecto es gated y sus requisitos no estan detallados.
- GPU recomendadas: no se indica un modelo concreto; con 1,4 GB de VRAM cabe en practicamente cualquier GPU moderna, incluidas tarjetas consumer (RTX 4090, RTX 3060, GPUs integradas) y GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: si, con margen amplio al usar Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M, ComfyUI con el nodo LoRA de Pixel Art Nodes (github.com/thalismind/comfyui-pixel-art-nodes). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: 0,1 GB para el repositorio; los ficheros pesan la mitad en bf16 que en fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Lola Bunny LoRA | LoRA rango 6 sobre base de 62M | no disponible | benchmarks no disponibles | Apache 2.0 (pesos) | Hugging Face, 12 likes, 0 descargas |
| Solstice 62M (base) | 62M | no disponible | benchmarks no disponibles | no disponible en la informacion | Hugging Face |
| Solstice Prism 60M | 60M (codificador de texto) | no disponible | no disponible | no disponible | Hugging Face |
| Otras LoRAs para Solstice 62M | no disponible | no disponible | no disponible | no disponible | Hugging Face (filtro por base_model:adapter) |

No se dispone de otros modelos comparables de pixel-art con las mismas caracteristicas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo funciona con los pesos d62-1224 (1.0); los ficheros del directorio `d62-1211/` corresponden a la version beta y no son intercambiables.
- La vista y la pose pueden variar segun la semilla; la direccion no esta garantizada por el prompt.
- La palabra clave de proporciones no debe usarse en retratos, ya que el entrenamiento de retratos se hizo sin ella.
- En las variantes Turbo del modelo base el efecto puede ser demasiado intenso y hay que reducir la fuerza del adaptador.
- En `film proportions` la cara ocupa solo unos pocos pixeles, lo que limita el detalle facial.
- Riesgo de alucinacion y sesgos del modelo base: no hay datos publicados en la informacion disponible.
- Aunque los pesos se publican bajo Apache 2.0, la model card remite a la seccion Sources and rights para los derechos del personaje; el uso comercial del personaje puede estar restringido por derechos de terceros.
- El codificador de texto por defecto es gated, lo que anade un paso de acceso a la descarga.
- No hay benchmarking publico que permita evaluar la calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-lola-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Galeria LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lola
- Galeria Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Nodos LoRA para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
