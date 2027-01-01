# ThalisAI/solstice-cloud-strife-lora

## Resumen

Solstice Cloud Strife LoRA es un adaptador LoRA de bajo rango para generacion de imagenes en pixel art, desarrollado por ThalisAI sobre su modelo base Solstice 62M Pixel Art. El adaptador especializa al modelo base para generar sprites y retratos del personaje Cloud Strife (Final Fantasy VII) en estilo pixel art de 32 px de resolucion nominal, permitiendo controlar proporciones (game proportions o film proportions) y distintos atuendos mediante indicaciones textuales.

El LoRA utiliza rango 16 y se distribuye en safetensors en fp32 y bf16, y es compatible con las variantes Regular y Turbo del modelo base, asi como con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B. Su relevancia radica en que demuestra un flujo de personalizacion ligera (fine-tuning con LoRA) sobre modelos de difusion pequenos de dominio especifico (62M de parametros) orientados a pixel art, con integracion en ComfyUI mediante nodos dedicados.

La ficha se apoya en la informacion publicada en Hugging Face (repo, model card y enlaces asociados). No se han publicado resultados de benchmarks ni datos cuantitativos de rendimiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; rango 16 |
| Parametros totales | no disponible (el adaptador se describe como rango 16; el modelo base tiene 62M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; el contexto depende del codificador de texto) |
| Tipos de cuantizacion | fp32, bf16 (segundo archivo `cloud.bf16.safetensors`, mitad de tamano) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 para los pesos (el personaje tiene derechos propios; consultar Sources and rights) |
| Formato de pesos | safetensors (`cloud.safetensors`, `cloud.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo base Solstice 62M Pixel Art, un modelo de difusion de 62 millones de parametros orientado a la generacion de imagenes en pixel art de 32 px. El LoRA se distribuye en dos precisiones (fp32 y bf16) y mantiene el mismo formato que los LoRA propios del release base, lo que facilita su carga en el pipeline de generacion.

La version publicada es la d62-1224 (fecha 2026-12-30), compatible con Solstice 62M 1.0. Existe una version beta previa en el directorio `d62-1211/` para los pesos beta. El adaptador es compatible con las variantes Regular y Turbo del modelo base, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B. No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo text-to-image). La model card indica que las imagenes de muestra se han generado con Turbo de 20 pasos y el codificador Prism 60M, y que el modelo Regular con T5Gemma 2B se usa para maxima calidad (mas lento y con descarga restringida del codificador).

## Capacidades

- Generacion de imagenes en pixel art de 32 px (el script `generate.py` anade el prefijo `pixel art, 32px, ` automaticamente).
- Especializacion en el personaje Cloud Strife de Final Fantasy VII: sprites de cuerpo completo y retratos.
- Control de proporciones mediante indicaciones: `game proportions` (cabeza mas grande, cuerpo mas corto) o `film proportions` (figura mas alta); si se omiten ambas, se generan retratos.
- Control de atuendos mediante prompts (sudadera, abrigo, traje de la pelicula, etc.).
- Compatibilidad con multiples codificadores de texto (Prism 60M, Prism 140M, T5Gemma 2B).
- Compatibilidad con las variantes Regular y Turbo del modelo base; en Turbo hay que reducir la fuerza del LoRA si se exagera el efecto.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No es una capacidad del modelo la generacion de texto, razonamiento, codigo, soporte de tool calling ni agentes: es un modelo text-to-image.

## Casos de uso

- Generacion de sprites para prototipado de videojuegos: el LoRA permite obtener sprites de Cloud Strife en cuatro atuendos y dos sistemas de proporciones, listos para usar como placeholders o assets en un RPG 2D.
- Creacion de hojas de personaje (character sheets): con una semilla fija y prompts por vista (frontal, trasera, retrato) se pueden generar diferentes angulos y variantes del mismo personaje para documentacion de diseño.
- Integracion en ComfyUI para artistas pixel art: cargando el LoRA en el nodo de Pixel Art Nodes se puede iterar rapidamente sobre poses y atuendos sin entrenar un modelo completo.
- Pruebas de concepto de finetuning ligero: el LoRA sirve como ejemplo reproducible para equipos que quieran especializar un modelo de difusion pequeno (62M) en un personaje concreto con coste computacional bajo.
- Generacion de material promocional o fan art en formato pixel art: con prompts descriptivos de vestuario y encuadre se obtienen imagenes coherentes para redes o presentaciones.
- Comparacion de codificadores de texto: al ser compatible con Prism 60M, Prism 140M y T5Gemma 2B, permite evaluar el impacto del codificador en la calidad final de la imagen.
- Demos interactivas: el modelo se puede servir en una interfaz web o notebook para mostrar como un prompt controla proporciones y vestuario del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa muy poco (dos archivos: fp32 y bf16), pero el requisito real depende del modelo base Solstice 62M y del codificador de texto elegido.
- El modelo base de 62M de parametros es pequeno; no se dispone de cifras de VRAM publicadas en la informacion disponible.
- Con el codificador Prism 60M (60M de parametros) el despliegue es ligero; con T5Gemma 2B el consumo de VRAM aumenta notablemente y el codificador requiere una descarga con acceso restringido.
- Opciones de despliegue: script `generate.py` del repo base, y ComfyUI mediante Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles; la model card indica que el modo Regular con T5Gemma 2B es mas lento que Turbo de 20 pasos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (LoRA de pixel art sobre modelos de difusion pequenos). No disponible.

## Limitaciones y advertencias

- Es un adaptador especializado en un unico personaje (Cloud Strife); no es un modelo generalista de generacion de imagenes.
- Riesgo de sobreajuste al personaje y a los atuendos descritos en los prompts; fuera de esos patrones la calidad puede degradarse.
- La licencia Apache 2.0 cubre los pesos, pero el personaje tiene derechos de propiedad intelectual propios (la model card remite a Sources and rights); su uso comercial puede estar sujeto a restricciones adicionales.
- El LoRA solo es compatible con los pesos d62-1224 (1.0); el directorio `d62-1211/` contiene la version beta incompatible con los pesos 1.0.
- En modo Turbo puede exagerar el efecto del LoRA; la model card recomienda reducir la fuerza.
- No hay datos sobre sesgos, idiomas soportados ni evaluacion de alucinacion (no aplica en sentido estricto a un modelo de difusion).
- El codificador T5Gemma 2B es una descarga restringida, lo que puede complicar el despliegue productivo.
- No se han publicado benchmarks ni metricas de calidad objetivas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-cloud-strife-lora
- Peso fp32: https://huggingface.co/ThalisAI/solstice-cloud-strife-lora/resolve/main/cloud.safetensors
- Peso bf16: https://huggingface.co/ThalisAI/solstice-cloud-strife-lora/resolve/main/cloud.bf16.safetensors
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=cloud
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Autor en GitHub: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
