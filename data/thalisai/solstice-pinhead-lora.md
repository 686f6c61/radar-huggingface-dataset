# ThalisAI/solstice-pinhead-lora

## Resumen

Solstice Pinhead LoRA es un adaptador LoRA de bajo rango para el modelo de difusion de generacion de imagen texto-a-imagen Solstice 62M Pixel Art, desarrollado por ThalisAI. Su proposito concreto es introducir el personaje Pinhead (procedente de la franquicia Hellraiser) en hojas de sprites pixel art de 32×32 pixeles, tanto en vistas de cuerpo completo como en retratos, con tres conjuntos de vestimenta definidos por prompt.

El adaptador se apoya en el modelo base ThalisAI/solstice-62m-pixel-art, de 62 millones de parametros, y se distribuye como un unico archivo safetensors en FP32 o BF16. Se activa mediante la palabra clave `Pinhead` al inicio del prompt y esta pensado para flujos de trabajo de pixel art (ComfyUI con Pixel Art Nodes o el script `generate.py` del modelo base).

Es relevante en el ambito del arte de sprites y la generacion de activos para videojuegos porque demuestra un caso de personalizacion ligera de un modelo de difusion pequeno (62M) con preservacion del comportamiento previo del modelo base y con advertencias explicitas sobre los derechos del personaje, lo que lo convierte en un ejemplo interesante de publicacion responsable de LoRAs de personajes con licencia Apache 2.0 sobre los pesos pero sin cesion de derechos sobre la propiedad intelectual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Solstice 62M Pixel Art; atencion y capas MLP |
| Parametros totales | No disponible (adaptador reducido a rango 6 tras entrenar a rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | FP32 y BF16 (pesos del adaptador en safetensors) |
| Idiomas soportados | No disponible (los prompts son en ingles en los ejemplos) |
| Licencia | Apache 2.0 (solo pesos del adaptador; no concede derechos sobre el personaje) |
| Formato de pesos | safetensors (`pinhead.safetensors` en FP32, `pinhead.bf16.safetensors` en BF16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo aplicado sobre las capas de atencion y MLP del modelo base de difusion Solstice 62M Pixel Art. Se entreno inicialmente con rango y alpha 16 y posteriormente se redujo a rango 6 mediante el comando `reduce` del entrenador de la release, verificando con hojas de sprites de semilla fija que los resultados coincidian visualmente con el archivo de rango 16.

El entrenamiento de la version 1.0 (objetivo `d62-1224`) uso sprites sinteticos generados con Krea 2, de cuerpo completo y retratos, con aproximadamente un octavo reservado para validacion. Se aplico un 50 % de preservacion previa (sprites ordinarios generados por el modelo base sin el nombre del personaje), optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y despues constante), tamano de lote 16 y volteo especular activado. Se llego al paso 5.000 de 5.000, seleccionado a ojo sobre hojas de semilla fija. La perdida de validacion paso de 0,1357 a 0,1050 (minimo de 0,0819 en el paso 1.250). Sobre 156 sprites ordinarios reservados generados por el modelo base, la perdida cambio un +1,0 % respecto al base, lo que mide deriva y no parecido. Existe tambien una version beta (objetivo `d62-1211`) en el paso 1.250 de 2.000, incluida en la carpeta `d62-1211/` del repositorio.

## Capacidades

- Generacion de sprites pixel art de 32×32 pixeles con el personaje Pinhead en cuerpo completo y en retrato.
- Control de proporciones mediante prompt: `game proportions` para un sprite mas rechoncho, `film proportions` para una figura mas alta, o ninguna para retratos.
- Tres conjuntos de vestimenta: `black high-collared leather coat`, `charcoal tailored suit` y `crimson military coat with a standing collar`.
- Generacion de vistas traseras mediante prompt (aunque el autor advierte que en vistas traseras la cabeza aparece lisa, sin clavos).
- Compatibilidad con el cargador LoRA de Solstice, que soporta las variantes Regular y Turbo de esta familia de modelos base.
- Integracion con el nodo LoRA de Pixel Art Nodes (ComfyUI) y con el script `generate.py` del modelo base (que anade automaticamente el prefijo de pixel art).

## Casos de uso

- Creacion de hojas de sprites para videojuegos: generar de forma controlada variantes del personaje en tres vestimentas y dos proporciones (juego y pelicula) para poblar un catalogo de activos pixel art de 32×32.
- Prototipado rapido de personajes: obtener retratos y vistas de cuerpo completo con coherencia de diseno antes de encargar el arte definitivo o de retocarlo en un editor de sprites.
- Retratos para dialogos y fichas de personaje: el adaptador esta disenado para producir retratos donde los clavos se leen como una rejilla moteada sobre una cara palida a fuerza 1.0.
- Pruebas de personalizacion de modelos de difusion pequenos: el repositorio incluye configuraciones de entrenamiento y metricas de deriva (cambio de perdida de +1,0 %), utiles como referencia para entrenar tus propios LoRAs sobre la misma base.
- Integracion en pipelines de generacion de activos en ComfyUI: usar el nodo LoRA de Pixel Art Nodes para encadenar generacion, seleccion por semilla y exportacion a hoja de sprites.
- Experimentacion con variantes de modelo base: el adaptador apunta a `d62-1224` y cuenta con una version beta para `d62-1211`, lo que permite comparar el efecto del cambio de base en el mismo personaje.
- Aplicaciones de investigacion sobre preservacion previa en LoRA: el uso de 50 % de material previo y la medicion de deriva sobre 156 sprites reservados sirven como caso de estudio para evitar el olvido catastrofico en modelos de difusion pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El autor reporta unicamente metricas de entrenamiento y de deriva:

| Metrica | Valor |
|---|---|
| Perdida de validacion (inicio → final) | 0,1357 → 0,1050 |
| Perdida de validacion minima | 0,0819 (paso 1.250) |
| Cambio de perdida sobre 156 sprites reservados respecto al base | +1,0 % |
| Pasos de entrenamiento (v1.0) | 5.000 de 5.000 |
| Rango/alpha inicial | 16 / 16 |
| Rango final tras `reduce` | 6 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 62 millones de parametros y el adaptador se ofrece en FP32 y BF16 (BF16 ocupa la mitad), lo que en principio es manejable en GPU de consumo, pero no se aportan cifras de VRAM medidas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible como dato explicitado; el autor indica que se puede ejecutar con `generate.py` y con el nodo LoRA de ComfyUI, sin detallar requisitos de hardware.
- Opciones de despliegue: script `generate.py` del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Pinhead LoRA | LoRA sobre difusion de pixel art | Adaptador de rango 6 sobre base de 62M | No aplica | Solo metricas de deriva (+1,0 %) | Apache 2.0 (pesos) | Hugging Face, sin descargas registradas, 1 like |
| Solstice 62M Pixel Art (base) | Difusion texto-a-imagen pixel art | 62M | No aplica | Genera sprites sin el personaje | No disponible en la informacion | Hugging Face (referenciado como base) |
| LoRAs de personajes de modelos de difusion grandes (p. ej. SDXL) | LoRA sobre difusion | Base de miles de millones | No aplica | No comparable con 62M | Variable segun autor | Amplia disponibilidad |

No se dispone de datos de benchmarks para establecer una comparativa cuantitativa con alternativas de la misma tarea; la comparativa anterior es estructural.

## Limitaciones y advertencias

- En proporciones de pelicula (`film proportions`) los clavos se difuminan en una cabeza palida ruidosa; en vistas traseras se muestra una cabeza palida lisa sin clavos.
- Los perfiles estrictos no son consistentes segun el autor.
- El adaptador apunta a la version `d62-1224` del modelo base; existe una version beta para `d62-1211` en la carpeta `d62-1211/`.
- La licencia Apache 2.0 cubre los pesos del adaptador, pero no concede derechos sobre Pinhead, su nombre ni su imagen: Pinhead es un personaje de Hellraiser y el proyecto no esta afiliado ni respaldado por los titulares de los derechos. Uso comercial del personaje requiere autorizacion de los titulares.
- Los resultados mostrados se generaron con la variante Regular y fuerza 1.0; el autor recomienda empezar en fuerza 1.0 y colocar `Pinhead` primero en el prompt.
- La metrica de +1,0 % de cambio de perdida mide deriva respecto al modelo base, no fidelidad al personaje.
- No se informa de sesgos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de contexto.
- El repositorio figura con 0,0 GB de tamano y 0 descargas, lo que sugiere una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-pinhead-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuracion de entrenamiento: `train-config.json` (en el repositorio del modelo)
- Configuracion de la version beta: `d62-1211/train-config.json`
- Prompts de referencia: `prompts.txt`
- Licencia: `LICENSE` (Apache 2.0)
