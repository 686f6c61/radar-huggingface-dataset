# ThalisAI/solstice-spectral-lora

## Resumen

Solstice Spectral LoRA es un adaptador de estilo (LoRA) para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es transformar cualquier sprite pixel-art generado por el modelo base en una forma espectral: lavanda palida, translucida, con brillo suave y hebras que se desprenden del contorno. Se activa anteponiendo el disparador `spectral style` al pie de foto.

El adaptador tiene rango 16, 2,5 millones de parametros y se distribuye en safetensors (fp32 y bf16). Es el sucesor del Ghost LoRA que venia incluido en el repositorio del modelo base. Su relevancia practica es que permite controlar el estilo mediante un unico token de activacion sin reentrenar el modelo base, y funciona tanto sobre la variante Regular como sobre las Turbo de Solstice 62M.

El modelo base, Solstice 62M, es un modelo texto-a-imagen de 62 millones de parametros orientado a pixel art de 32x32, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion texto-a-imagen Solstice 62M |
| Parametros totales | 2,5 millones (adaptador LoRA, rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto) |
| Tipos de cuantizacion | fp32 y bf16 en los ficheros publicados; cuantizacion adicional no disponible |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`spectral.safetensors` en fp32, `spectral.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base Solstice 62M es un modelo de difusion texto-a-imagen de 62 millones de parametros especializado en sprites de pixel art a 32x32, con un codificador de texto por defecto restringido (gated) y una alternativa abierta, Solstice Prism 60M.

El entrenamiento uso 239 sprites planos generados por el propio modelo base a partir de pies de foto sin color. Cada sprite se amplio y se redibujo con Krea 2 y un LoRA de pixel art propio, mediante image-to-image a fuerza 0,9, con un prompt que describia la version espectral del pie de foto y sin las palabras de color. Despues se releyo a 32x32. El LoRA se entreno sobre el sprite redibujado de cada par usando el pie de foto original (con palabras de color) y el disparador delante, de modo que el disparador aprende a sobrescribir los colores del texto. Los sprites planos con los mismos pies de foto sin disparador formaron el conjunto previo (prior set). Se reservaron 24 pares para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo pertenece al conjunto de entrenamiento.

La receta fue: rango 16, AdamW con tasa 2e-4, batch 16, 1.500 pasos y espejado (mirroring) activado. La mitad de cada lote provenia del conjunto previo sin disparador. La perdida de validacion en los pares reservados bajo de 0,2195 (modelo base) a 0,1678 a los 250 pasos y se mantuvo entre 0,164 y 0,166 desde los 500 hasta los 1.500 pasos. Se publico el guardado de 1.500 pasos, elegido a ojo. Para las imagenes de muestra se usaron 30 pasos Heun, guia 4,0 y semillas 42 y 43.

## Capacidades

- Generacion de sprites pixel-art de 32x32 con estilo espectral controlado por el disparador `spectral style`.
- Transformacion de estilo: convierte cualquier sujeto (frutas, espadas, gatos, caballeros, sillas, dragones) en una forma lavanda palida y translucida, conservando forma y pose.
- Efecto de hebras (wisps) que se desprenden del contorno, haciendo el sprite algo mas grande que el del modelo base.
- Eliminacion del contorno oscuro: los bordes se dibujan en violeta mas profundo.
- Control de intensidad mediante la fuerza del LoRA: 1,0 es el efecto completo, 0,5 ya es fuerte, y 0,25-0,5 sirve para un sujeto que apenas empieza a desvanecerse.
- Sobrescritura de colores del pie de foto: el disparador anula las palabras de color del prompt (una manzana roja sale lavanda).
- Compatibilidad con las variantes Regular y Turbo del modelo base; en Turbo el efecto puede ser mas intenso y conviene bajar la fuerza.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de soporte de tool calling, agentes, vision ni audio, al no ser un modelo de lenguaje.

## Casos de uso

- Generacion de sprites para videojuegos con tematica de fantasmas o espiritus: anteponiendo `spectral style` a cualquier pie de foto se obtienen enemigos o PNJ espectrales coherentes entre si, sin necesidad de disenar cada sprite a mano.
- Creacion de variantes alternativas de un catalogo de sprites existente: el LoRA conserva forma y pose del sujeto, por lo que un mismo personaje puede publicarse en version normal y en version espectral para estados de juego (por ejemplo, al morir o al entrar en fase).
- Produccion de hojas de sprites (sprite sheets) para animaciones: dado que el efecto mantiene la silueta y solo cambia color y contorno, las animaciones generadas con el modelo base pueden reconvertirse al estilo espectral sin redibujar.
- Prototipado rapido de estetica en proyectos indie: con 1,0 a 1,4 GB de memoria GPU usando el codificador abierto Solstice Prism 60M, se puede iterar en equipos modestos antes de encargar arte final.
- Generacion de iconos y elementos decorativos para interfaces retro: objetos cotidianos (manzanas, sillas, escudos) convertidos en formas lavanda translucidas sirven como iconos de estado o de inventario.
- Pruebas de concepto de LoRAs de estilo sobre modelos pequenos: el flujo completo (239 pares, 1.500 pasos, rango 16) sirve como referencia reproducible para entrenar otros estilos sobre Solstice 62M.
- Integracion en flujos de ComfyUI: mediante Pixel Art Nodes se puede encadenar la generacion base con el LoRA y otros nodos de postprocesado dentro de un pipeline de arte procedural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. El unico dato cuantitativo de rendimiento es la perdida de validacion sobre los 24 pares reservados:

| Metrica | Modelo base | LoRA a 250 pasos | LoRA a 500-1.500 pasos |
|---|---|---|---|
| Perdida de validacion (pares reservados) | 0,2195 | 0,1678 | 0,164 - 0,166 |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de memoria GPU usando el codificador de texto abierto Solstice Prism 60M (`--text-encoder prism-60m`). Con el codificador por defecto (gated) no se especifica el consumo, pero sera mayor.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM deberia ser suficiente con el codificador abierto; no se publican recomendaciones especificas (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: si, con el codificador abierto y el rango de memoria indicado.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput: no disponibles. Se conocen los ajustes de muestreo usados para las imagenes de ejemplo (30 pasos Heun, guia 4,0), pero no tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Spectral LoRA | 2,5 M (adaptador, rango 16) | no aplica | perdida de validacion 0,164-0,166 | Apache 2.0 | Hugging Face, ComfyUI |
| Ghost LoRA (incluido en Solstice 62M) | no disponible | no aplica | no disponible | Apache 2.0 | dentro del repo del modelo base |
| Krea 2 + Pixel Art LoRAs (usado para generar datos) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas alternativas. La diferencia documentada respecto al Ghost LoRA es que Spectral no requiere eliminar las palabras de color del prompt, mientras que Ghost si lo necesitaba.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 de Solstice 62M; no funciona con otras versiones del modelo base.
- En las variantes Turbo el efecto puede ser mas fuerte de lo esperado y conviene reducir la fuerza del LoRA.
- A fuerza 1,0 algunos accesorios pequenos pueden conservar trazas de color (por ejemplo, el pico naranja de un pato o la madera marron de un arco).
- Los prompts sin el disparador `spectral style` siguen cerca del modelo base, pero pueden sufrir pequenos cambios en el dibujo en algunos casos.
- El conjunto de entrenamiento es pequeno (239 pares) y proviene de sprites generados por el propio modelo base y redibujados por Krea 2, lo que puede limitar la diversidad de sujetos y estilos.
- No hay informacion sobre sesgos, riesgo de alucinacion (no aplica en el sentido habitual de modelos de lenguaje) ni evaluacion con usuarios reales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codificador de texto por defecto tienen sus propias condiciones (el codificador por defecto esta restringido/gated).
- El repositorio indica un tamano de 0,0 GB y 0 descargas en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- No se dispone de informacion sobre idiomas soportados en los prompts; los ejemplos estan en ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-spectral-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=spectral
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
