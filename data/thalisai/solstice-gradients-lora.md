# ThalisAI/solstice-gradients-lora

## Resumen

Solstice Gradients LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su proposito es ensenar al modelo base a dibujar gradientes de pixel art por bandas planas: un numero reducido de franjas de color de una paleta limitada, con opcion de tramado ordenado o en tablero de ajedrez entre bandas y un contorno limpio de 1 px. El adaptador se activa mediante la frase disparadora "banded gradient" al inicio del prompt.

El modelo resuelve un problema concreto en generacion pixel art: los gradientes suaves y continuos no encajan con la estetica de baja resolucion (32x32), donde los artistas usan bandas discretas y dithering. La LoRA permite controlar el tipo de gradiente (lineal, radial, conico, diamante, espiral, atardecer, etc.), la forma, la secuencia de colores, la direccion o centro, el numero de bandas, el tramado y el contorno.

Es relevante ahora porque se publica como version experimental (d62-1211) con pesos en safetensors de rango 16 (2,4 millones de parametros en fp32), compatible con ComfyUI mediante nodos especificos, y bajo licencia Apache 2.0. El propio autor advierte que los centros descentrados y los gradientes en forma de diamante aun son debiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusion Solstice 62M |
| Parametros totales | 2,4 millones (rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no LLM) |
| Tipos de cuantizacion | fp32 y bf16 (pesos del adaptador) |
| Idiomas soportados | no disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`gradients.safetensors`, `gradients.bf16.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 entrenado sobre el modelo base Solstice 62M (release d62-1211, variante Regular). El adaptador se aplica al modelo de difusion, no al codificador de texto. Los pesos se distribuyen en dos precisiones: fp32 (el formato nativo de las LoRAs del release) y bf16 (la mitad de tamano).

El entrenamiento se realizo sobre descripciones de gradientes con una estructura de captions fija y ordenada: tipo de gradiente, forma, colores en orden, direccion o centro, numero de bandas, tramado y contorno. La model card detalla el vocabulario aprendido para cada parte (tipos como linear, radial, conic, diamond, square, star, starburst, spiral, mirrored linear, sunset y two-colour dithered; formas como tile, orb, rounded square, star, heart, diamond, hexagon, shield badge, droplet, crescent, ring; entre tres y ocho bandas; tramado ordenado fino o suave y en tablero de ajedrez; contorno negro, morado oscuro o sin contorno). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO. El modelo funciona tambien sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza si se sobrepasa.

## Capacidades

- Generacion de gradientes de pixel art por bandas planas sobre una rejilla de 32x32.
- Control del tipo de gradiente: lineal, radial, conico, diamante, cuadrado, estrella (de cuatro a ocho puntas), starburst (con 8-12 rayos), espiral, lineal espejado, atardecer y de dos colores con tramado.
- Control de la forma: tile, orbe, cuadrado redondeado, estrella, corazon, diamante, hexagono, insignia en forma de escudo, gota, media luna (abierta a izquierda o derecha) y anillo, con modificador "small".
- Control de la direccion (de arriba abajo, diagonal, con inclinacion suave, barrido horario para conicos, vueltas para espirales) y del centro (en el medio, arriba a la izquierda, cerca de abajo, en la esquina superior derecha).
- Control del numero de bandas (de tres a ocho, o bandas que se estrechan hacia el borde) y del tramado (ordenado fino, ordenado suave o tablero de ajedrez).
- Control del contorno: negro, morado oscuro o sin contorno.
- Aplicacion de gradientes por bandas a sujetos ordinarios: hoja de espada con gradiente de rojo a amarillo, poción de morado a rosa, seta con gradiente de rosa a cian, etc.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente; es un modelo puramente text-to-image.

## Casos de uso

- Generacion de fondos y tiles para videojuegos pixel art: el adaptador produce tiles de gradiente lineal o radial con un numero exacto de bandas y contorno limpio, listos para usarse como fondos de escena o elementos de interfaz en un juego de 32x32.
- Creacion de iconos y orbes magicos: los prompts de tipo "radial gradient orb" con centro y paleta controlados permiten generar iconos de objetos (pociones, gemas, orbes) coherentes con una paleta de proyecto.
- Diseno de insignias y escudos: las formas shield badge, hexagon, diamond y star con contorno definido sirven para generar emblemas y logros con gradientes por bandas.
- Ilustracion de atardeceres y cielos estilizados: el tipo "sunset gradient" con horizonte y bandas de cielo permite generar escenas de fondo atmosfericas en pixel art.
- Prototipado rapido de paletas y direcciones de arte: al fijar la secuencia de colores y el tipo de gradiente, el equipo de arte puede explorar variaciones de paleta antes de dibujar a mano.
- Integracion en pipelines de ComfyUI: mediante los nodos de Pixel Art Nodes, el adaptador se inserta en flujos de generacion por lotes para producir conjuntos de assets con semillas y prompts sistematicos.
- Aplicacion de gradientes a objetos existentes: con la fuerza en 0,6 se conserva el dibujo del modelo base y se anade un gradiente por bandas a una parte concreta (hoja de espada, seta, poción), util para variantes de color de un mismo asset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la muestra de la galeria se selecciono entre cuatro semillas de 12 prompts (modelo Regular d62-1211, codificador T5Gemma, 30 pasos Heun, guidance 4, fuerza de LoRA 1,0), sin metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU si se usa el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`) en lugar del codificador por defecto, que es gated.
- El adaptador en si ocupa 2,4 millones de parametros (fp32) o la mitad en bf16, por lo que su huella en memoria es minima frente al modelo base de 62M.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM deberia ser suficiente con el codificador Prism 60M; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, segun el rango de 1,0 a 1,4 GB indicado por el autor al usar el codificador Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador es especifico del modelo base Solstice 62M y no se han encontrado alternativas equivalentes de LoRA para gradientes pixel art en la documentacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Gradients LoRA | 2,4 M (LoRA r16) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Version experimental: el propio autor indica que los centros descentrados y los gradientes en forma de diamante aun son debiles.
- Requiere la frase disparadora "banded gradient" al inicio del prompt; sin ella, el modelo base apenas cambia en sujetos ordinarios.
- Los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- La fuerza recomendada es de 0,6 a 1,0; en las variantes Turbo el efecto puede ser mas intenso y sobrepasar el resultado esperado si no se reduce la fuerza.
- El codificador de texto por defecto es gated; para evitar la descarga restringida hay que usar `--text-encoder prism-60m`.
- Licencia Apache 2.0: permite uso comercial, pero al ser un adaptador sobre un modelo base conviene verificar tambien la licencia y condiciones del modelo base Solstice 62M.
- Riesgo de alucinacion y sesgos: no se documentan sesgos conocidos ni evaluaciones de fidelidad; al ser un modelo de 62M, la calidad de detalles finos y la adherencia exacta al prompt pueden ser limitadas.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-gradients-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=gradients
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todas las LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
