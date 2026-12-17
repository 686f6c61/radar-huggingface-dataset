# ThalisAI/solstice-celestial-body-lora

## Resumen

Solstice Celestial Body LoRA es un adaptador LoRA de bajo rango para generacion de imagenes texto-a-imagen, desarrollado por ThalisAI (thalismind) sobre el modelo base Solstice 62M Pixel Art. Su proposito es especializar al modelo base en la generacion de sprites pixel art de 32x32 pixeles con fondo transparente que representan cuerpos celestes: planetas de distintos tipos, lunas con fases, estrellas por color y tamano, cometas, meteoros, asteroides y agujeros negros.

El adaptador se activa anteponiendo la frase "celestial body" al prompt y permite controlar atributos fisicos mediante vocabulario plano: tamano, superficie, atmosfera, anillos, fase de iluminacion y direccion de la luz. El modelo base tiene 62 millones de parametros, lo que lo situa en la categoria de modelos ligeros para generacion de pixel art, ejecutables en GPU de consumo e incluso en entornos con 1,0-1,4 GB de VRAM si se usa el codificador de texto alternativo Solstice Prism 60M.

La relevancia de este lanzamiento radica en su enfoque de nicho: sprites transparentes listos para usar en videojuegos, con un formato de pesos estandar (safetensors) y una licencia permisiva (Apache 2.0) que facilita su integracion en pipelines de produccion de assets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 16) sobre el modelo base Solstice 62M Pixel Art |
| Parametros totales | No disponible (el LoRA es un adaptador; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`celestial-body.safetensors` en fp32, `celestial-body.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 en formato fp32, compatible exclusivamente con los pesos del release d62-1211 del modelo base Solstice 62M. La model card indica que tambien funciona sobre las variantes Turbo del modelo base, aunque el efecto puede ser mas intenso y conviene reducir la fuerza del adaptador. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es la especializacion en un dominio muy concreto (cuerpos celestes en pixel art de 32x32 con transparencia) mediante un vocabulario de captions estructurado por categorias: clase de objeto, tamano, atmosfera, anillos y lunas, fase y direccion de la luz. El adaptador se aplica con una fuerza recomendada de 0.75 y produce bordes mas limpios que el modelo base, con contornos solidos y sin pixeles de brillo dispersos. Ademas, hace aparecer anillos, manchas solares y discos de acrecion cuando se solicitan, elementos que el modelo base suele omitir.

## Capacidades

- Generacion de imagenes texto-a-imagen en estilo pixel art de 32x32 pixeles con fondo transparente.
- Generacion de planetas por tipo: barren, desert, ocean, ice, lava, green, city, destroyed, toxic, gas giant, ice giant, hot gas giant.
- Generacion de lunas con fases nombradas: new moon, waxing crescent, first quarter, waxing gibbous, full moon, waning gibbous, last quarter, waning crescent.
- Generacion de estrellas por color y tamano: red dwarf, orange star, yellow star, white star, blue giant, red giant, blue supergiant, white dwarf, binary star, pulsar, neutron star.
- Generacion de etapas evolutivas estelares: protostar, main sequence star, planetary nebula, supernova, supernova remnant, black hole.
- Generacion de objetos menores: cometas, meteoros, shooting stars, asteroides, cúmulos de asteroides, asteroides metalicos.
- Control de atributos fisicos: tamano (tiny a huge), atmosfera (desde sin atmosfera hasta niebla toxica), anillos (con inclinacion y sombras), fases de iluminacion y direccion de la luz (izquierda, derecha, superior izquierda, superior derecha).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Generacion de assets para videojuegos 2D: el modelo produce sprites transparentes de 32x32 directamente utilizables en motores como Unity, Godot o GameMaker, lo que elimina el trabajo manual de recorte y transparencia en pipelines de arte pixel art.
- Creacion de fondos espaciales procedurales: combinando el LoRA con otros adaptadores de escena del mismo ecosistema (scene LoRAs), se pueden componer escenas completas con planetas, estrellas y cometas sobre fondos coherentes.
- Prototipado rapido de conceptos visuales: para estudios pequenos o proyectos de game jams, permite iterar sobre variaciones de planetas y cuerpos celestes en segundos con prompts descriptivos, sin necesidad de un artista dedicado.
- Educacion y divulgacion astronomica: la capacidad de generar fases lunares, etapas estelares y tipos de planetas con atributos fisicos controlados permite crear material ilustrativo para explicar conceptos astronomicos basicos.
- Generacion de iconos y elementos de interfaz: los sprites transparentes de 32x32 encajan en HUDs, minimapas o menus de juegos con tematica espacial, donde se necesita consistencia de estilo y tamano.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes: permite encadenar el adaptador con otros nodos de postprocesado, upscaling o composicion para flujos de trabajo de produccion de assets.
- Experimentacion con modelos ligeros en GPU de consumo: con 1,0-1,4 GB de VRAM usando el codificador Solstice Prism 60M, es viable ejecutar generacion en tarjetas de gama media o en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0-1,4 GB de GPU si se usa el codificador de texto alternativo Solstice Prism 60M (`--text-encoder prism-60m`); el codificador por defecto es gated y no se especifica su huella de memoria.
- GPU recomendadas: no se especifican modelos concretos; por el tamano del modelo base (62M) y la VRAM indicada, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en consumer GPU: si, segun la model card, en el rango de 1,0-1,4 GB de VRAM con el codificador alternativo.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base; nodo LoRA en ComfyUI mediante Pixel Art Nodes; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a los datos estructurales disponibles:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Celestial Body LoRA (este) | Adaptador LoRA rank 16 sobre base de 62M | No disponible | Apache 2.0 | Hugging Face, repo de 0.0 GB |
| Solstice 62M Pixel Art (modelo base) | 62M | No disponible | No disponible en la informacion | Hugging Face |
| Otros LoRA de Solstice 62M | Adaptadores LoRA | No disponible | No disponible | Listados en Hugging Face bajo el mismo base_model |

## Limitaciones y advertencias

- Las fases lunares nombradas son aproximadas: un waxing crescent puede salir mas ancho de lo solicitado y los cuartos pueden leerse como aproximadamente medio iluminados; se recomienda describir tambien el lado iluminado para mayor precision.
- El LoRA solo encaja con los pesos del release d62-1211 del modelo base; no es compatible con otras versiones.
- En las variantes Turbo del modelo base el efecto puede ser mas fuerte y conviene reducir la fuerza del adaptador si se sobrepasa.
- Los prompts de la model card estan en ingles; no se documenta soporte multilingue.
- El repositorio tiene un tamano de 0.0 GB y 0 descargas y 0 likes en el momento de la consulta, lo que indica un lanzamiento muy reciente (creado el 2026-12-17) sin validacion comunitaria.
- El codificador de texto por defecto es gated, lo que anade una dependencia de acceso restringido si no se usa el alternativo Solstice Prism 60M.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos para este adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-celestial-body-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=celestial-body
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
