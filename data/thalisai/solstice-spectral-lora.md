# ThalisAI/solstice-spectral-lora

## Resumen

Solstice Spectral LoRA es un adaptador de estilo (LoRA) para el modelo generativo de pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es transformar cualquier sprite generado por el modelo base en una forma espectral: lavanda palida, translucida y con un brillo suave, anadiendo hilillos que se desprenden del contorno. Actua como sucesor del Ghost LoRA incluido en el repositorio del modelo base.

El adaptador tiene rango 16 y 2,51 millones de parametros, y se distribuye en safetensors en fp32 (con variante bf16 de la mitad de tamano). Se activa anteponiendo el prefijo `spectral style, ` a cualquier caption y funciona con los tres codificadores de texto soportados por el modelo base: Prism 60M, Prism 140M y T5Gemma 2B.

Es relevante porque demuestra un flujo de personalizacion ligero sobre un modelo de difusion pequeno (62M) orientado a pixel art: el LoRA pesa ~0,1 GB, se carga en ComfyUI mediante nodos dedicados y permite controlar la intensidad del efecto entre 0,5 y 1,0 sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,51 M (rango 16) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (modelo text-to-image; depende del codificador de texto) |
| Tipos de cuantizacion | fp32 (fichero principal) y bf16 (fichero `spectral.bf16.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (2,51 M de parametros) acoplado a Solstice 62M, un modelo de difusion para generacion de sprites pixel art de 32 px. El LoRA se entreno sobre las tres variantes de codificador de texto del ecosistema Solstice (Prism 60M, Prism 140M y T5Gemma 2B), lo que permite usarlo indistintamente con cualquiera de ellas.

Los datos de entrenamiento se construyeron a partir de los propios sprites del modelo base: se generaron sprites planos a partir de captions planos, se ampliaron y se redibujaron como formas espirituales mediante un modelo de imagen (Krea 2) con el LoRA de pixel art de ThalisAI, y se emplearon como pares de entrenamiento. La version publicada corresponde a la iteracion d62-1224 (2026-12-30) para Solstice 62M 1.0, con un guardado a 2.500 pasos; existe una version beta previa para d62-1211 en el subdirectorio `d62-1211/`. No se dispone de datos sobre numero total de tokens, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Transferencia de estilo sobre generacion text-to-image: convierte sprites pixel art en formas espectrales lavanda, translucidas y con brillo suave.
- Activacion mediante trigger textual: anteponer `spectral style, ` al caption.
- Control de intensidad: fuerza 0,5 para un efecto parcial que conserva algo de color; 0,75 a 1,0 para el efecto completo.
- Compatibilidad con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B.
- Compatibilidad con variantes Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas intenso y requerir bajar la fuerza).
- Preserva la forma y la pose del sujeto mientras elimina el color y el contorno oscuro.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Capacidad de tool calling, agentes o razonamiento multi-paso: no aplica (modelo generativo de imagen).

## Casos de uso

- Generacion de sprites para videojuegos con tematica sobrenatural: anteponer `spectral style, ` a captions de enemigos o NPCs produce variantes fantasmales coherentes sin entrenar un modelo nuevo, util para packs de assets de terror o fantasia.
- Variaciones de assets existentes en pipelines de produccion: al mantener forma y pose, se pueden generar versiones alternativas (normal y espectral) de un mismo personaje usando la misma semilla y caption, facilitando la consistencia de un set de sprites.
- Prototipado rapido en ComfyUI: el LoRA se carga con el nodo de Pixel Art Nodes, lo que permite a artistas tecnicos iterar sobre estilos sin escribir codigo.
- Efectos de estado en tiempo de juego: el control de fuerza (0,5 frente a 1,0) permite representar estados intermedios, como un personaje parcialmente corrompido o con un aura incipiente.
- Ilustracion retro para contenido editorial o redes: generacion de sprites espectrales a 32 px para cabeceras, iconos o animaciones de blog con un coste de inferencia bajo (modelo de 62M).
- Experimentacion en investigacion de adaptadores: el LoRA sirve como caso de estudio reproducible de personalizacion de bajo rango sobre modelos de difusion pequenos, con pesos de 2,51 M y licencia permisiva.
- Creacion de datasets sinteticos: combinando el trigger y distintas fuerzas se pueden generar pares etiquetados (sprite normal / sprite espectral) para entrenar clasificadores o modelos de estilo posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el LoRA ocupa 2,51 M de parametros (fichero fp32 de ~0,1 GB de repositorio; bf16 a la mitad), por lo que el requisito dominante es el del modelo base Solstice 62M, no el adaptador. No se dispone de cifras oficiales de VRAM para el modelo base.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base (62M) se espera que quepa en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: no disponible de forma explicita; el peso del LoRA es despreciable.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M (ejemplo con Turbo 20-step y codificador Prism 60M, o Regular con T5Gemma 2B); integracion en ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput estimados: no disponibles. La model card indica que el modo Regular con T5Gemma 2B es mas lento que el modo Turbo de 20 pasos, y que el codificador T5Gemma 2B requiere descarga con acceso restringido (gated).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Spectral LoRA | LoRA de estilo sobre Solstice 62M | 2,51 M (rango 16) | No disponible (sprites 32 px) | Apache 2.0 | Hugging Face (ThalisAI) |
| Ghost LoRA (incluido en Solstice 62M) | LoRA de estilo predecesor | No disponible | No disponible (sprites 32 px) | Apache 2.0 (segun repo base) | Incluido en el repo de Solstice 62M |
| Krea-2-Pixel-Art-LoRAs | LoRAs de pixel art para Krea 2 | No disponible | No disponible | No disponible | Hugging Face (ThalisAI) |

No se dispone de datos de benchmarks ni de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El LoRA es especifico de la version: los ficheros publicados solo encajan con los pesos d62-1224 (1.0); para la beta d62-1211 hay que usar los ficheros de `d62-1211/`.
- En los modelos Turbo el efecto puede sobrepasar el estilo esperado; la model card recomienda reducir la fuerza.
- A fuerza 0,5 algunos sujetos (espada, caballero, arquero y, en la semilla 42, el mago) solo se decoloran parcialmente.
- Algunos accesorios pequenos pueden conservar trazas de color (pico naranja de un pato, bastano marron de un mago); los arboles mantienen el tronco oscuro a 0,5 y se vuelven lilas desde 0,75.
- El trigger sobrescribe los colores del caption: indicar colores en el prompt no cambia el resultado lavanda.
- Sin el trigger, el LoRA apenas altera la salida, pero puede introducir pequenos cambios en el dibujo.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos; al ser un modelo de imagen, el riesgo relevante es la fidelidad del estilo, no la factualidad.
- La licencia Apache 2.0 permite uso comercial, pero el codificador T5Gemma 2B es una descarga con acceso restringido y puede tener condiciones propias.
- El modelo base es un modelo de 62M orientado a sprites de 32 px; no es adecuado para imagenes fotorrealistas ni para resoluciones altas.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-spectral-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=spectral
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
