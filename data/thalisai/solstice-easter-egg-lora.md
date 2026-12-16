# ThalisAI/solstice-easter-egg-lora

## Resumen

Solstice Easter Egg Pattern LoRA es un adaptador de bajo rango (LoRA) de estilo para el modelo generativo de pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es aplicar un patron decorativo de huevo de Pascua —bandas pastel en rosa, menta, amarillo y lila, con zigzags y puntos— sobre la superficie de cualquier sujeto descrito en el prompt, manteniendo la forma original del objeto. Es un adaptador especializado, no un modelo independiente: requiere cargarse sobre el modelo base Solstice 62M.

El LoRA tiene rango 16, 2,5 millones de parametros en fp32 (con una variante bf16 de la mitad de tamano) y se activa anteponiendo el disparador `easter egg pattern` a cualquier caption. Fue entrenado sobre sprites del propio modelo base redibujados por un modelo de imagen (Krea 2) con un LoRA de pixel art, filtrando las imagenes en las que el sujeto se convertia en huevo para que el adaptador aprenda solo la pintura. Es relevante como ejemplo de adaptacion de estilo ligera y controlable sobre un modelo pequeno de 62M, con licencia Apache 2.0 y despliegue viable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 M (rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (formatos publicados del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`easter-egg-pattern.safetensors`, `easter-egg-pattern.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base, Solstice 62M (release d62-1211), es un generador text-to-image de pixel art de 62 millones de parametros; el LoRA es compatible con la version Regular y con las versiones Turbo (donde el efecto puede ser mas intenso y conviene bajar la fuerza).

El entrenamiento uso sprites generados por el propio modelo base, ampliados y redibujados por Krea 2 mediante image-to-image (strength 0.9) con el LoRA de pixel art de ThalisAI, pidiendo el caption pintado como huevo de Pascua decorado en bandas pastel, zigzags y puntos, y releyendo el resultado a 32x32. Se descartaron los redibujados en los que el sujeto se transformaba en huevo. La receta: AdamW a 2e-4, batch 16, 1.500 pasos, mirroring activado, con la mitad de cada batch compuesta por sprites planos sin el disparador (conjunto prior) para preservar el comportamiento del modelo base. Un 10% de los pares se reservo para validacion. La perdida de validacion bajo de 0.1638 (modelo base) a 0.1418 en el paso 750 y se mantuvo entre 0.1412 y 0.1423 hasta 1.500; se eligio el checkpoint de 750 pasos por criterio visual, ya que el de 1.500 convierte sujetos redondeados (pez, craneo) en huevos. Sobre sprites ordinarios sin disparador, la perdida del LoRA es un 2,1% superior a la del modelo base.

## Capacidades

- Generacion de imagenes text-to-image en estilo pixel art de 32x32 pixeles, heredada del modelo base Solstice 62M.
- Aplicacion de un estilo decorativo de huevo de Pascua (bandas pastel, zigzags, puntos) sobre el sujeto del prompt mediante el disparador `easter egg pattern`.
- Control de intensidad del estilo mediante el parametro `--lora-strength`: a 0.5 aparecen unas pocas bandas pastel, a 0.75 se pinta aproximadamente la mitad de la superficie y a 1.0 la mayor parte (rango recomendado 1.0-1.25).
- Preservacion de la forma del sujeto en objetos, animales y personas; muebles, botas, animales y ropajes absorben mejor el patron.
- Comportamiento contenido sin disparador: los prompts sin la etiqueta se mantienen cercanos al modelo base.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas (es un adaptador de imagen).

## Casos de uso

- Generacion de sprites tematicos de Pascua para videojuegos: anteponiendo `easter egg pattern` a captions de objetos o personajes se obtienen assets de 32x32 con decoracion pastel coherente, utiles para eventos estacionales en juegos indie.
- Prototipado rapido de variantes de estilo: con el slider de fuerza (0.5 a 1.25) se pueden producir distintas intensidades del patron sobre un mismo sujeto y semilla, lo que facilita explorar direcciones artisticas sin reentrenar.
- Creacion de ilustraciones decorativas para merchandising o tarjetas: objetos cotidianos (tazas, botas, sillas) pintados con bandas pastel sirven como base para disenos de producto o material promocional.
- Automatizacion de pipelines de assets en ComfyUI: el LoRA se carga con el nodo de Pixel Art Nodes y puede encadenarse en flujos por lotes para generar conjuntos de sprites con el mismo tema.
- Educacion y demostracion de tecnicas LoRA: el adaptador es un caso documentado y reproducible (receta, configuracion y validacion publicadas) para explicar ajuste fino ligero y control de deriva sobre un modelo pequeno.
- Experimentacion con modelos de 62M en GPU de consumo: al requerir solo 1,0-1,4 GB de VRAM con el text encoder Prism 60M, permite iterar rapido en equipos modestos para generar variaciones de estilo.
- Generacion de fondos o patrones repetibles: el motivo de bandas y puntos puede emplearse para texturas decorativas en proyectos web o interfaces con estetica pastel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son de entrenamiento: perdida de validacion de 0.1418 en el paso 750 frente a 0.1638 del modelo base, y un incremento del 2,1% en la perdida sobre sprites sin disparador respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU con el text encoder Prism 60M (`--text-encoder prism-60m`); el text encoder por defecto es gated y no se especifica su requisito de memoria.
- GPU recomendadas: cualquier GPU con al menos ~1,5 GB de VRAM libre; el modelo base de 62M es lo bastante pequeno para GPUs de consumo (por ejemplo, series RTX 30/40 de gama media y baja).
- Cabe en GPU de consumo: si, con el text encoder Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; ComfyUI mediante el nodo LoRA de Pixel Art Nodes; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un generador de imagenes de este tipo).
- Latencia y throughput estimados: no disponible. La configuracion de muestreo documentada es de 30 pasos Heun con guidance 4.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Easter Egg Pattern LoRA | LoRA de estilo sobre Solstice 62M | 2,5 M (adaptador) | no disponible | perdida de validacion 0.1418 (paso 750) | Apache 2.0 | Hugging Face (ThalisAI) |
| Solstice 62M (modelo base) | text-to-image pixel art | 62 M | no disponible | perdida de validacion 0.1638 | no disponible en la informacion | Hugging Face (ThalisAI) |
| Krea 2 Pixel Art LoRAs | LoRA de pixel art sobre Krea 2 | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (ThalisAI) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada; la comparativa se limita a tipo, parametros y licencia cuando constan.

## Limitaciones y advertencias

- Sujetos de color rojo fuerte o blanco puro cambian menos: una manzana roja o una tetera blanca reciben solo unas pocas bandas pastel en lugar de una cobertura completa.
- Los sujetos redondeados (pez, craneo) pueden volverse con forma de huevo a fuerza 1.25; se recomienda reducir la fuerza o usar el checkpoint de 750 pasos, que fue el elegido por este motivo.
- El LoRA solo encaja con los pesos de la release d62-1211 de Solstice 62M; no es compatible con otras versiones.
- El efecto es mas fuerte en los modelos Turbo y puede sobrepasarse si no se reduce la fuerza.
- El text encoder por defecto del modelo base es gated; para evitar la descarga restringida hay que usar Prism 60M.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un generador de imagenes, la fidelidad al prompt depende del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del text encoder empleados.
- El adaptador no anade capacidades de texto, codigo ni razonamiento; cualquier uso fuera de generacion de imagenes pixel art no esta soportado.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-easter-egg-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio del autor (GitHub): https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
