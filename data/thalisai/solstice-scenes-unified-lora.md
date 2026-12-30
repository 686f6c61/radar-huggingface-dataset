# ThalisAI/solstice-scenes-unified-lora

## Resumen

Solstice Scenes Unified LoRA es un adaptador de bajo rango (LoRA) de caracter experimental desarrollado por ThalisAI (thalismind) para el modelo de generacion de imagenes pixel art Solstice 62M. Fusiona en un unico fichero quince LoRA de fondos y estilos —ocho paisajes, seis estilos de poster y un marco cuadrado tipo casilla de inventario— de modo que, anteponiendo un trigger al caption habitual, el sujeto representado aparece integrado en esa escena a resolucion de tile de 32×32 pixeles.

El adaptador tiene rango 8 y 1,3 millones de parametros, se distribuye en safetensors (fp32 y bf16) bajo licencia Apache 2.0 y solo es compatible con los pesos d62-1224 (version 1.0) del modelo base, con una version beta para d62-1211 en el subdirectorio `d62-1211/`. Es relevante porque demuestra que un modelo base de solo 62 millones de parametros puede especializarse mediante LoRA de forma modular y ligera (el fichero ocupa una fraccion de gigabyte y el repo completo figura con 0.0 GB), y porque el autor declara capacidad de generalizacion a escenas no entrenadas como `beach at sunset`, `cave interior` o `wheat field`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 1,3 millones (adaptador, rango 8) |
| Parametros activos | no disponible (no es modelo MoE) |
| Longitud de contexto | no disponible (no aplica a generacion de imagen; tile de salida 32×32) |
| Tipos de cuantizacion | no disponible; artefactos en fp32 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |
| Modelo base | ThalisAI/solstice-62m-pixel-art (d62-1224, 1.0) |
| Version del adaptador | d62-1224 (2026-12-28) |
| Pipeline | text-to-image |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Solstice 62M, un modelo de generacion de imagenes en pixel art de 62 millones de parametros; el fichero LoRA tiene rango 8 y 1,3 millones de parametros entrenables, en el mismo formato que los LoRA propios del release del modelo base. El resultado es un unico adaptador que agrupa quince especializaciones de fondo: ocho paisajes (`snowy landscape`, `desert landscape`, `coral reef`, `night sky landscape`, `autumn forest`, `jungle`, `city background`, `outer space`), seis estilos de poster (`art deco poster`, `constructivist poster`, `national park poster`, `psychedelic poster`, `retro space poster`, `woodblock print`) y un `square frame`. Cada trigger ocupa la totalidad del tile de 32×32 pixeles y el sujeto permanece centrado con su forma y colores originales, tomados del caption.

La model card no detalla el proceso de entrenamiento (dataset, numero de pasos, funcion objetivo ni regularizacion) mas alla de indicar que es un merge de quince LoRA individuales y que se recomienda una fuerza de 0,75 a 1,0 para casi todos los triggers (1,0 para `square frame`). El autor indica que el adaptador tambien funciona sobre las variantes Turbo del modelo base, donde el efecto puede ser mas intenso y conviene reducir la fuerza. El prompt recomendado mantiene la forma del caption sin LoRA y antepone un trigger; el script `generate.py` anade automaticamente el prefijo `pixel art, 32px, `. La version beta para los pesos d62-1211 se conserva en `d62-1211/`.

## Capacidades

- Generacion de imagenes pixel art 32×32 condicionada por texto (text-to-image) sobre Solstice 62M.
- Composicion de sujeto y fondo: el trigger define la escena y el caption define la identidad y la pose del sujeto.
- Quince triggers disponibles: ocho paisajes, seis estilos de poster y un marco cuadrado de inventario.
- Generalizacion declarada a escenas no vistas en entrenamiento: `beach at sunset`, `cave interior`, `wheat field`.
- Modulacion por era en el trigger de ciudad (`medieval 13th century`, `modern 21st century`).
- Prompts sin trigger mantienen el comportamiento del modelo base, por lo que el adaptador puede permanecer cargado para otros sprites.
- Compatibilidad con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Compatibilidad con las variantes Regular (1.0) y Turbo del modelo base.
- Tool calling, agentes y capacidades multilingues: no disponibles (no aplica).

## Casos de uso

- Generacion de fondos para sprites de videojuego: anteponiendo `snowy landscape`, `jungle` o `coral reef` al caption del personaje se obtiene un tile 32×32 con fondo y sujeto centrado, listo para integrarse en un atlas de sprites.
- Creacion de inventarios y UI: el trigger `square frame` genera casillas oscuras con marco claro para iconos de inventario, reutilizando el mismo pipeline de generacion de items.
- Prototipado rapido de escenarios: los ocho triggers de paisaje cubren entornos invernales, deserticos, submarinos, nocturnos, otonales, selvaticos, urbanos y espaciales sin entrenar adaptadores separados.
- Diseno de carteles y portadas retro: los seis estilos de poster (art deco, constructivista, parque nacional, psicodelico, espacial retro y xilografia) permiten generar composiciones tematicas coherentes con un objeto o personaje central.
- Almacenamiento y despliegue en entornos con recursos limitados: con el text encoder Solstice Prism 60M el pipeline se ejecuta en 1,0 a 1,4 GB de memoria de GPU, viable en GPU de consumo para generacion masiva por lotes.
- Integracion en flujos de trabajo de ComfyUI: mediante Pixel Art Nodes se encadenan prompts, triggers y fuerzas sin escribir codigo, util para artistas tecnicos que iteran sobre variantes de fondo.
- Pruebas de concepto de adaptacion de modelos pequenos: util como caso de estudio de LoRA rank 8 sobre un base de 62M para investigadores que evaluan eficiencia de fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una comparacion cualitativa con los LoRA individuales originales: la mayoria de triggers se aproximan a su LoRA unitario, pero el trigger `square frame` es mas debil que su LoRA individual y el fondo de ciudad presenta un aspecto ligeramente distinto.

## Requisitos de hardware

- Memoria de GPU: 1,0 a 1,4 GB usando el text encoder Solstice Prism 60M (`--text-encoder prism-60m`); con el encoder de texto por defecto, gated, no se especifica cifra.
- GPU: cualquier GPU con al menos ~2 GB de VRAM disponible; el modelo base son 62M de parametros y el adaptador 1,3M, por lo que cabe en GPU de consumo (RTX 3060, RTX 4060, RTX 4090, entre otras).
- Despliegue: script `generate.py` del repo base y nodo LoRA de ComfyUI mediante Pixel Art Nodes; vLLM, llama.cpp, Ollama y TGI no son aplicables a un modelo de difusion.
- Latencia y throughput: no disponibles.
- Almacenamiento: adaptador de 1,3M parametros en fp32 (version bf16 a la mitad de tamano); el repo figura con 0.0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Scenes Unified LoRA (este) | 1,3M (adaptador, rango 8) sobre base de 62M | tile 32×32 | cualitativo; sin benchmarks publicados | Apache 2.0 | Hugging Face |
| LoRA individuales de Solstice 62M | no disponibles por fichero | tile 32×32 | mejor fidelidad por trigger segun el autor | Apache 2.0 (segun repo) | Hugging Face |
| Solstice 62M base sin LoRA | 62M | tile 32×32 | sin benchmarks publicados | no disponible en la informacion | Hugging Face |
| Alternativas de pixel art de gran tamano (p. ej. modelos de difusion de cientos de millones de parametros) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria y tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Etiqueta experimental: el autor advierte que el fichero es experimental y que, si se busca el mejor resultado de un estilo concreto, conviene usar el LoRA individual correspondiente.
- `square frame` rinde peor que su LoRA unitario y `city background` produce un aspecto ligeramente distinto al del LoRA de ciudad original.
- Solo debe usarse un trigger por prompt; la mezcla de dos triggers no ha sido probada.
- Compatibilidad estricta de version: los ficheros de este repo solo encajan con los pesos d62-1224 (1.0); la version beta para d62-1211 esta en `d62-1211/`.
- Sobre las variantes Turbo el efecto puede amplificarse y requiere bajar la fuerza del LoRA.
- Sin informacion sobre idiomas soportados por el encoder de texto ni sobre sesgos del modelo base.
- Riesgo de alucinacion y artefactos propios de un modelo de difusion de 62M con resolucion de 32×32: no se documentan metricas de fidelidad.
- El text encoder por defecto esta gated; sin el, hay que usar Solstice Prism 60M.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben verificarse en su propio repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-scenes-unified-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=scenes-unified
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia: https://huggingface.co/ThalisAI/solstice-scenes-unified-lora/blob/main/LICENSE
