# ThalisAI/solstice-kerrigan-lora

## Resumen

Solstice Kerrigan LoRA v2 es un adaptador LoRA para generacion de pixel art de 32x32 desarrollado por ThalisAI, que anade a la base Solstice 62M un unico "slot" de personaje: Sarah Kerrigan (Universo StarCraft). El adaptador permite generar tanto sprites y retratos con proporciones de videojuego como figuras de cuerpo completo con proporciones cinematograficas, en cinco atuendos distintos que van de la armadura de Ghost a la carcasa zerg de la Reina de Espadas.

El modelo base es un difusor de texto a imagen de 62 millones de parametros (Solstice 62M, version 1.0, d62-1224), sobre el que este LoRA se aplica como una capa de atencion y MLP de rango 16. El adaptador se integra tanto con el modo Regular como con el modo Turbo (20 pasos), y es compatible con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B. Su relevancia actual radica en que demuestra un pipeline completo de pixel art condicionado por personaje en un modelo muy pequeno (0,1 GB de pesos), ejecutable en hardware muy modesto.

No se trata de un modelo de lenguaje: es un adaptador de difusion con pesos en safetensors y licencia Apache 2.0, pensado para integrarse en flujos de generacion de arte de videojuegos (ComfyUI mediante Pixel Art Nodes o el script `generate.py` del repositorio base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un difusor de texto a imagen; rango y alpha 16 en capas de atencion y MLP |
| Parametros totales | No disponible para el adaptador; base Solstice 62M con 62 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | Pesos publicados en fp32 y bf16 (safetensors) |
| Idiomas soportados | No disponible (prompts en texto; en la model card todos los ejemplos estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`sarah-kerrigan.safetensors` en fp32 y `sarah-kerrigan.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado sobre las capas de atencion y MLP de Solstice 62M (version 1.0, d62-1224). Se entrena con un 50 % de "prior preservation" (sprites ordinarios generados por el modelo base sin la palabra clave del personaje), con el objetivo de preservar el comportamiento del modelo base en prompts no relacionados. El optimizador es AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup y despues constante), batch 16 y "mirroring" activado; los pesos se publican a su rango completo de entrenamiento. Cada caption de entrenamiento se codifico con uno de tres codificadores de texto (el texto de la model card se corta aqui).

Los datos de entrenamiento son sprites sinteticos generados con Krea 2, con aproximadamente un octavo reservado para validacion. La activacion del personaje se hace poniendo `Sarah Kerrigan` al inicio del prompt; los controles de proporciones (`game proportions`, `film proportions`) y los descriptores de atuendo permiten seleccionar variante visual. El archivo `d62-1211/` contiene las variantes beta para la version anterior del modelo base.

## Capacidades

- Texto a imagen de pixel art a 32x32: generacion de sprites y retratos con vistas frontal, trasera y de tres cuartos.
- Personaje especifico: Sarah Kerrigan con cinco atuendos definidos (carcasa zerg de Reina de Espadas, traje Ghost gris-azul con coleta roja, chaqueta de fatiga militar Terran, mono de cuero negro, y conjunto de bikini purpura con hombreras de carcasa zerg).
- Dos conjuntos de proporciones controlables: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura mas alta); sin modificador genera retratos.
- Integracion con el modo Regular y el modo Turbo (20 pasos) del modelo base.
- Compatibilidad con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Prompt en ingles; no hay datos de soporte multilingue.
- Uso de semillas fijas para reproducibilidad (los ejemplos de la model card usan seed 0 y seed 1).
- Exploracion de pesos y embeddings mediante los atlases web de Solstice (LoRA Atlas y Embedding Atlas).
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Produccion de sprites para videojuegos retro: generar hojas de personaje (frontal y trasera) en 32x32 con proporciones de juego, listas para exportar a un tileset o atlas de sprites gracia a la consistencia de semilla y atuendo.
- Prototipado rapido de personajes: validar siluetas y paletas de un personaje femenino con cinco variantes de vestuario antes de encargar arte final, con un modelo de 62M en hardware modesto.
- Retratos para dialogos e interfaces: generar retratos de busto en vista tres cuartos con el mismo personaje y atuendo coherente entre escenas de un juego de rol o novela visual.
- Pipelines de assets en ComfyUI: integrar el LoRA en un nodo Pixel Art Nodes para generar lotes automatizados de imagenes con prompts y semillas predefinidas, dentro de un flujo de produccion de arte.
- Modding y fan art: recrear imagenes de un personaje conocido en estilos de juego o cine (proporciones game vs film) con control de pose y vista por prompt.
- Investigacion sobre LoRA a baja escala: usar este adaptador como referencia para estudiar extraccion de personaje, prior preservation y compatibilidad cruzada entre codificadores de texto en modelos de difusion pequenos.
- Generacion de variaciones controladas: con la semilla fija, comparar los cinco atuendos del mismo personaje en la misma vista para evaluar la fidelidad del condicionamiento por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 0,1 GB, lo que confirma que el adaptador es muy ligero: el safetensors en bf16 ocupa aproximadamente la mitad que el fp32.
- El modelo base Solstice 62M (62 millones de parametros) es lo que determina la VRAM de inferencia; no hay datos publicados de VRAM exacta, pero por tamano es apto para GPU de consumo.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo cabria en tarjetas de consumo como RTX 30xx/40xx, aunque no hay confirmacion del autor.
- Opciones de despliegue: script `generate.py` del repositorio base (con `--text-encoder prism-60m` o `t5gemma` y `--lora`), y nodo LoRA en `comfyui-pixel-art-nodes` para ComfyUI.
- Modos de inferencia: Turbo 20 pasos con Prism 60M (configuracion por defecto, mas rapida) y Regular con T5Gemma 2B (mayor calidad, mas lenta y con codificador de texto con acceso restringido).
- Latencia y throughput: no disponibles.
- El codificador T5Gemma 2B es una descarga con acceso restringido ("gated download"), lo que anade requisitos de gestion de credenciales y quizas mas VRAM que Prism 60M.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada solo se mencionan variantes del mismo proyecto (Solstice 62M base, Prism 60M, Prism 140M, T5Gemma 2B y los archivos beta d62-1211), sin datos de rendimiento ni de modelos externos comparables.

## Limitaciones y advertencias

- Es un adaptador para un unico personaje y un unico estilo (pixel art 32x32); no es un modelo general de generacion de texto o de imagenes de alta resolucion.
- No hay datos de benchmarks ni de evaluacion cualitativa cuantitativa; la calidad se ilustra solo con imagenes de ejemplo en la model card.
- El adaptador depende de los pesos exactos de Solstice 62M version 1.0 (d62-1224); con la version anterior (d62-1211) hay que usar los archivos beta de `d62-1211/`.
- Si no se pone `Sarah Kerrigan` al inicio del prompt, el personaje no se activa y las imagenes cambian solo en pequenos detalles respecto al modelo base.
- No hay informacion sobre sesgos, alucinacion ni seguridad de contenido en la model card; para uso en produccion conviene revisar el contenido generado.
- El idioma de los prompts de ejemplo es el ingles; no hay evidencia de buen funcionamiento en castellano.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el codificador T5Gemma 2B tiene acceso restringido y sus propios terminos, que deben cumplirse por separado.
- El LoRA se publica a rango completo de entrenamiento (16), con mas coste de inferencia que un rango reducido; no se ofrecen versiones podadas.
- El archivo de la version v2 usa el nombre completo `sarah-kerrigan`; los flujos existentes deben volver a seleccionar el adaptador en el nodo LoRA.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ThalisAI/solstice-kerrigan-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
