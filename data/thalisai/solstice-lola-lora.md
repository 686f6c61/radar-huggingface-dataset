# ThalisAI/solstice-lola-lora

## Resumen

Solstice Lola Bunny LoRA es un adaptador LoRA de bajo rango para generacion de imagenes de texto a imagen, entrenado sobre el modelo base ThalisAI/solstice-62m-pixel-art (version d62-1224, 1.0). Lo desarrolla ThalisAI (thalismind) y su proposito es especializar al modelo base en la generacion de sprites pixel-art de 32x32 del personaje Lola Bunny de Space Jam, con sus rasgos caracteristicos: flequillo crema, orejas largas de color canela, coleta y cinta azul en el pelo.

El adaptador se distribuye como un unico archivo safetensors de rango 16 en fp32 (con una variante en bf16 de la mitad de tamano) y el repositorio ocupa unos 0,1 GB. Funciona con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B) y se integra en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

Es relevante porque demuestra el uso de adaptadores ligeros para controlar personajes concretos en modelos de difusion pequenos (62M parametros) con control fino sobre proporciones, atuendo, pose y vista, y con una licencia Apache 2.0 para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rango 16) sobre el modelo base de difusion ThalisAI/solstice-62m-pixel-art |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a imagen; resuelto por los codificadores de texto) |
| Tipos de cuantizacion | fp32 y bf16 en los pesos del adaptador; no disponible informacion sobre cuantizaciones adicionales |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 para los pesos (ver "Sources and rights" para los derechos del personaje) |
| Formato de pesos | safetensors (`lola.safetensors` en fp32, `lola.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 acoplado al modelo base Solstice 62M (version d62-1224, 1.0, variante Regular), un modelo de difusion para generacion de pixel art de 32x32. El adaptador fue entrenado con espias sinteticos y es compatible con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B. Los archivos publicados corresponden a la version d62-1224 (2026-12-30), la primera version estable; el directorio `d62-1211/` contiene la version beta para el modelo base beta.

El LoRA aprende los rasgos del personaje (cara y pelo) y delega el atuendo en el prompt, de modo que el usuario puede describir prendas, poses, encuadres y direccion de vista. El entrenamiento incorpora dos palabras clave para controlar la proporcion del cuerpo: `game proportions` (cabeza grande y cuerpo corto, como en los sprites de videojuego clasicos) y `film proportions` (figura mas esbelta y cabeza mas pequena). Los retratos de cabeza y hombros se entrenaron sin ninguna de las dos palabras clave. El adaptador funciona tambien con las variantes Turbo del modelo base, donde el efecto puede ser mas intenso y conviene reducir la fuerza del LoRA si se sobrepasa.

## Capacidades

- Generacion de texto a imagen de sprites pixel-art de 32x32 centrados en el personaje Lola Bunny.
- Control de proporciones corporales mediante palabras clave (`game proportions`, `film proportions`).
- Control de atuendo, pose, encuadre y direccion de vista a traves del prompt.
- Generacion de vistas full-body (frontal, trasera) y retratos de cabeza y hombros.
- Compatibilidad con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se documentan capacidades de razonamiento, codigo, matematicas, tool calling, agentes, vision ni audio (no aplican a este tipo de modelo).

## Casos de uso

- Generacion de sprites para juegos 2D: el LoRA produce sprites de 32x32 con proporciones de videojuego clasico (`game proportions`) listos para hojas de sprites en motores como Godot o Unity.
- Creacion de variantes de personaje: con un mismo prompt base de `Lola Bunny` y distintos atuendos descritos en el prompt se pueden generar conjuntos coherentes de ropa para un mismo personaje.
- Generacion de retratos para interfaz: los retratos de cabeza y hombros funcionan en vistas de tres cuartos o laterales, utiles para avatares o dialogos en juegos.
- Prototipado rapido de assets: con el modelo Turbo de 20 pasos y Prism 60M se obtienen resultados en pocos pasos, lo que permite iterar sobre poses y encuadres.
- Automatizacion de hojas de personaje: combinando vistas frontales y traseras con semillas fijas (seed 0 y seed 1 en los ejemplos) se generan hojas de referencia de un mismo atuendo.
- Integracion en pipelines de ComfyUI: el adaptador se carga con el nodo LoRA de Pixel Art Nodes, lo que permite incorporarlo a flujos de generacion masivos por lotes.
- Experimentacion con adaptadores de bajo rango: sirve como ejemplo de LoRA de rango 16 sobre un modelo de difusion pequeno de 62M parametros para investigacion sobre control de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si es muy ligero: el repositorio ocupa 0,1 GB y el archivo en bf16 ocupa la mitad que el archivo en fp32 de rango 16.
- El requisito principal lo marca el modelo base Solstice 62M: 62M de parametros, muy inferior a los modelos de difusion convencionales.
- No se proporcionan estimaciones de VRAM, GPU recomendadas ni datos de latencia o throughput.
- Opciones de despliegue documentadas: script `generate.py` del modelo base (con `--text-encoder prism-60m` o `--text-encoder t5gemma` y `--lora`) y ComfyUI mediante Pixel Art Nodes.
- Dos configuraciones de inferencia documentadas: Turbo 20-step con Prism 60M (configuracion por defecto) y Regular con T5Gemma 2B (mayor calidad, mas lento y con descarga restringida del codificador de texto).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThalisAI/solstice-lola-lora | adaptador LoRA rango 16 sobre base de 62M | sprites 32x32 | Apache 2.0 (pesos) | Hugging Face |
| ThalisAI/solstice-62m-pixel-art (modelo base) | 62M | sprites 32x32 | no disponible | Hugging Face |
| Otros modelos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El LoRA esta limitado al personaje Lola Bunny y al dominio pixel-art de 32x32; no es un modelo generalista de texto a imagen.
- Los archivos publicados solo son compatibles con los pesos d62-1224 (1.0); los archivos de `d62-1211/` son para la version beta.
- En las variantes Turbo del modelo base el efecto del LoRA puede ser mas intenso y sobrepasar el estilo; se recomienda reducir la fuerza del adaptador.
- Las palabras clave de proporciones (`game proportions`, `film proportions`) no deben usarse en retratos: los retratos se entrenaron sin ellas.
- El LoRA no aprende atuendos: la ropa debe describirse explicitamente en el prompt.
- La licencia Apache 2.0 cubre los pesos, pero los derechos sobre el personaje se detallan en la seccion "Sources and rights" de la model card; conviene revisarla antes de un uso comercial.
- Los prompts de ejemplo y la documentacion estan en ingles; no se documentan idiomas soportados.
- No hay datos de benchmarks ni de rendimiento que permitan validar la calidad frente a alternativas.
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-lola-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lola
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia: https://huggingface.co/ThalisAI/solstice-lola-lora/blob/main/LICENSE
