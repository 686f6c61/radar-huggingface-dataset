# ThalisAI/solstice-eve-lora

## Resumen

Solstice Eve LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes en pixel art que se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo text-to-image de 62 millones de parametros desarrollado por ThalisAI. El adaptador incorpora el personaje Eve (procedente de Stellar Blade) y permite generar sprites de 32x32 y retratos del personaje en siete conjuntos de ropa distintos, tanto con proporciones de videojuego como de pelicula.

El problema que resuelve es la inconsistencia de personaje en modelos generativos pequenos: en lugar de describir el aspecto de Eve en cada prompt, el LoRA fija su identidad (pelo recogido en coleta, rasgos faciales, silueta) y la ropa mediante una palabra clave (`Eve`) al inicio del prompt. El adaptador es compatible tanto con la variante Regular como con la Turbo del modelo base y no requiere nodos especiales si se usa el flujo de generacion incluido en el repositorio base.

Es relevante porque demuestra un flujo de trabajo completo de fine-tuning de personajes sobre un modelo de 62M con datos exclusivamente sinteticos (352 sprites generados con Krea 2), lo que reduce el coste computacional y evita el uso de material con derechos de autor en el entrenamiento. El repositorio pesa 0,0 GB segun Hugging Face y se distribuye bajo licencia Apache 2.0 en los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo text-to-image (modelo base: ThalisAI/solstice-62m-pixel-art); rango y alpha 16 aplicados a capas de atencion y MLP |
| Parametros totales | No disponible (el repo reporta 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se ofrecen en fp32 (`eve.safetensors`) y bf16 (`eve.bf16.safetensors`) |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 (solo para los pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M. Se entrena con un 50 % de preservacion previa (prior preservation) para reducir el olvido catastrofico sobre las capacidades generales del modelo base. El entrenamiento se detuvo en el paso 1750 de 2000, con una perdida de validacion que descendio de 0,1724 a 0,0960. Sobre 256 sprites "ordinarios" generados sin la palabra clave del personaje, la perdida cambio un +4,01 % respecto al modelo base, metrica que el autor describe como medida de deriva y no de parecido.

El conjunto de datos son 352 sprites sinteticos generados con Krea 2 (pixel art): 308 sprites de entrenamiento, que incluyen 98 retratos, y 44 reservados para validacion. No se emplea material de videojuegos ni capturas con derechos de autor; todas las imagenes de entrenamiento son sinteticas. El adaptador no usa ningun otro adaptador de personajes de terceros, aunque la licencia del LoRA de pixel art de Krea 2 y las condiciones de Krea 2 aplican por separado a las herramientas utilizadas. La configuracion de entrenamiento esta publicada en `train-config.json`.

## Capacidades

- Generacion de sprites de 32x32 y retratos del personaje Eve con identidad consistente mediante la palabra clave `Eve` al inicio del prompt.
- Siete conjuntos de ropa predefinidos: body verde y blanco, armadura de combate plateada, chaqueta bomber negra, vestido halter escarlata, top negro y dorado con falda blanca, body de latex negro con escote y chaqueta blanca con pantalon corto blanco.
- Control de proporciones mediante las etiquetas `game proportions` (cabeza mas grande y cuerpo mas corto) y `film proportions` (figura mas alta); sin ninguna de las dos se generan retratos.
- Control de vista: cuerpo completo, retrato de cabeza y hombros, vista frontal, tres cuartos y vista trasera.
- Compatible con las variantes Regular y Turbo del modelo base; no requiere cambios de prompt para Turbo.
- No soporta tool calling ni function calling: es un adaptador de generacion de imagen, no un modelo de lenguaje.
- No dispone de capacidades multilingues documentadas ni de modo thinking.

## Casos de uso

- Generacion de hojas de sprites para videojuegos 2D: el adaptador mantiene la identidad de Eve en cuerpo completo y en vista trasera, lo que permite construir un conjunto coherente de animaciones con un solo conjunto de prompts.
- Retratos para dialogos y UI: con las etiquetas de retrato se obtienen cabezas y hombros en vista tres cuartos, utiles para pantallas de conversacion o fichas de personaje.
- Prototipado rapido de assets indie: al ser un LoRA sobre un modelo de 62M, la generacion es ligera y puede ejecutarse en maquinas modestas para iterar sobre siluetas y paletas antes de encargar arte final.
- Validacion de pipelines de fine-tuning sobre modelos pequenos: el repositorio publica configuracion de entrenamiento, perdidas de validacion y comparativas frente al modelo base, lo que sirve como referencia para experimentos propios de LoRA con preservacion previa.
- Generacion de catalogos de vestuario por personaje: los siete outfits documentados con prompts exactos permiten producir variaciones de un mismo personaje de forma reproducible usando las mismas semillas.
- Evaluacion de deriva en adaptadores de imagen: la metrica de cambio de perdida sobre sprites sin la palabra clave (+4,01 %) ofrece un metodo reproducible para medir cuanto afecta un LoRA a prompts ajenos al personaje.
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar el adaptador dentro de flujos de trabajo existentes de pixel art.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento: perdida de validacion de 0,1724 a 0,0960 entre el paso de validacion inicial y el paso 1750, y un incremento del +4,01 % en la perdida sobre 256 sprites sin la palabra clave respecto al modelo base.

## Requisitos de hardware

- El repositorio reporta un tamano de 0,0 GB, por lo que no hay cifras de VRAM publicadas para el adaptador. La VRAM total dependera del modelo base Solstice 62M (62 millones de parametros) mas el adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Con un modelo base de 62M de parametros y pesos en fp32 o bf16, es previsible que quepa en GPU de consumo, pero el autor no publica requisitos minimos ni GPU validadas.
- Opciones de despliegue documentadas: el script `generate.py` del modelo base con el parametro `--lora` y el nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Eve LoRA | LoRA (text-to-image) | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 (adaptador) | Hugging Face |
| ThalisAI/solstice-62m-pixel-art | Text-to-image base | 62M | No disponible | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |
| ThalisAI/Krea-2-Pixel-Art-LoRAs | LoRA (pixel art) | No disponible | No disponible | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |

No se dispone de datos suficientes para comparar numericamente con otros adaptadores de personaje de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: el autor advierte de que el color de la coleta puede variar de azul negro a marron, especialmente con la armadura plateada, y de que algunas vistas frontales giran ligeramente hacia un lado.
- Riesgo de alucinacion: al ser un modelo generativo de imagen, cualquier prompt puede producir resultados impredecibles; los controles de deriva (+4,01 % en perdida sobre sprites sin la palabra clave) muestran que el adaptador tambien afecta a prompts ajenos al personaje.
- Limitacion de dominio: el adaptador esta especializado en un unico personaje y en resoluciones de 32x32; no esta documentado su comportamiento fuera de ese formato.
- Licencia y propiedad intelectual: aunque los pesos del adaptador se publican bajo Apache 2.0, Eve es un personaje de Stellar Blade propiedad de Shift Up. El repositorio no esta afiliado ni respaldado por Shift Up y la licencia Apache no otorga derechos sobre el personaje, el nombre ni la imagen. El uso comercial debe verificarse con las normas aplicables.
- Uso de terceros: las licencias de Krea 2 y del LoRA de pixel art de Krea 2 aplican por separado a las herramientas empleadas en el entrenamiento.
- Idiomas: no hay soporte multilingue documentado; los prompts de ejemplo estan en ingles.
- Estado del entrenamiento: se detuvo en el paso 1750 de 2000, no en el paso final planificado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y tamano reportado de 0,0 GB, lo que puede indicar que los pesos no estan subidos o que el dato no esta actualizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-eve-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=eve
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI de pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
