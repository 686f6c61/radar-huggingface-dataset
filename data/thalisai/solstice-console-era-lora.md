# ThalisAI/solstice-console-era-lora

## Resumen

Solstice Console Era LoRA es un conjunto de adaptadores LoRA de estilo para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). El repositorio contiene cuatro LoRA independientes, cada uno entrenado para reproducir la estetica de una plataforma retro concreta: 8 bit, 16 bit, consola portatil y PC de 16 colores. Cada adaptador se activa anteponiendo una palabra clave concreta al prompt ("8-bit era", "16-bit era", "handheld era", "16-colour PC era").

El modelo resuelve un problema acotado pero muy especifico en pipelines de generacion de sprites: controlar de forma determinista la paleta, el tipo de sombreado y el contorno sin cambiar la forma ni la pose del sujeto, que siguen dependiendo del modelo base. Cada LoRA tiene rango 16 y 2,52 millones de parametros, se distribuye en safetensors (fp32 y bf16) y es compatible con los tres text encoders soportados por Solstice (Prism 60M, Prism 140M y T5Gemma 2B).

Es relevante ahora porque demuestra un patron de bajo coste para especializacion estilistica: adaptadores de ~2,5 M de parametros sobre un modelo base de 62 M, con version bf16 de la mitad de tamano y soporte directo en ComfyUI mediante nodos propios, lo que permite intercambiar estilos retro en produccion sin recargar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image |
| Parametros totales | 2,52 millones por LoRA (rango 16); cuatro LoRA en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (no se documentan otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada archivo es un adaptador LoRA de rango 16 con 2,52 millones de parametros, en fp32 (mismo formato que los LoRA propios de la release del modelo base) y con variante bf16 de la mitad de tamano. Los adaptadores se aplican sobre Solstice 62M, modelo text-to-image de 62 millones de parametros; la version actual (d62-1224, 1.0) es la compatible con estos ficheros, aunque tambien funcionan sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene bajar la fuerza.

El entrenamiento cubre los tres text encoders del ecosistema Solstice: Prism 60M, Prism 140M y T5Gemma 2B. Cada LoRA aprendio unicamente su propia era; no se probo la carga simultanea de dos ficheros. En la version beta (d62-1211) existio un fichero unificado (`console-era-unified.safetensors`) con las cuatro esteticas y cuatro disparadores propios, pero no se reentreno para la version 1.0. No se documentan en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset ni si hubo etapas de refinamiento tipo RLHF o DPO.

## Capacidades

- Generacion de imagenes pixel art condicionada por texto, con control de estilo retro mediante LoRA.
- Cuatro esteticas diferenciadas: relleno plano con contorno negro (8 bit), sombreado de tres tonos con contornos coloreados (16 bit), escala de verdes (handheld) y paleta fija de 16 colores con tramado en damero (PC de 16 colores).
- Preservacion de forma, pose y sujeto definidos en el caption: el LoRA solo altera color, sombreado y contorno.
- Compatibilidad con tres text encoders: Prism 60M, Prism 140M y T5Gemma 2B.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Soporte de generacion en 20 pasos con el modelo Turbo y de mayor calidad con el modelo Regular y T5Gemma 2B.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Produccion de sprites de videojuego con estetica fija: cargar el LoRA de la era objetivo a fuerza 1,0 y anteponer el disparador al caption permite generar assets coherentes con la paleta de la plataforma emulada sin post-procesado manual de color.
- Prototipado rapido de estilos en pitch de juego: alternar los cuatro LoRA sobre el mismo caption y semilla produce variantes de la misma escena (por ejemplo, un dragon alado) en cuatro estetica distintas para comparar direccion artistica.
- Creacion de mockups de consola portatil: el LoRA handheld convierte cualquier sujeto a valores de verde, util para capturas de pantalla, material promocional o demos de juegos homebrew.
- Ilustracion retro para articulos y documentacion tecnica: el LoRA 16-colour PC era con paleta fija y tramado en damero genera graficos coherentes con la estetica de ordenadores personales clasicos.
- Pipeline de generacion por lotes en CI: al ser ficheros pequenos (el repo completo ocupa 0,2 GB) y cargarse sobre un modelo base de 62 M, es viable regenerar catalogo de assets en un runner sin GPU de gran VRAM.
- Integracion en flujos de ComfyUI de artistas: usar Pixel Art Nodes para encadenar el modelo base, el text encoder Prism 60M y el LoRA de era seleccionada, con control de fuerza entre 0,75 y 1,0 segun la intensidad deseada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62 M de parametros y cada LoRA 2,52 M (fp32 o bf16), por lo que el peso de los adaptadores es despreciable frente al base y al text encoder.
- GPU recomendadas: no se especifican; por el tamano del modelo base y de los encoders (Prism 60M, Prism 140M, T5Gemma 2B), cualquier GPU consumer moderna deberia poder ejecutarlo, aunque no hay cifras publicadas.
- Cabe en GPU consumer: si, segun el tamano de los componentes descritos, aunque no se detallan modelos concretos.
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponible; la model card menciona 20 pasos en modo Turbo como configuracion por defecto y el modo Regular con T5Gemma 2B como opcion de mayor calidad y mas lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Console Era LoRA (este) | 2,52 M por LoRA sobre base de 62 M | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 24 likes |
| Solstice 62M Pixel Art (modelo base) | 62 M | no disponible | sin benchmarks publicados | no disponible en esta ficha | Hugging Face (ThalisAI) |
| LoRA unificado console-era (beta d62-1211) | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Incluido en la carpeta `d62-1211/` del mismo repo |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los adaptadores estan entrenados para la release d62-1224 (1.0); los ficheros de `d62-1211/` solo sirven para la beta y no son intercambiables.
- Solo se probo un fichero y una era por prompt; la carga simultanea de dos LoRA no fue testeada.
- Deriva de color documentada: en 8-bit era los marrones viran a mostaza oscuro y algunos verdes y azules cambian (una capa verde o la copa de un arbol pasan a marron, una tunica azul a verde azulado); en 16-bit era los marrones se vuelven naranjas; en handheld era algunos elementos conservan su color original de forma intermitente y las partes finas (cuerdas de arco) pueden fundirse con el cuerpo; en 16-colour PC era los marrones y verdes apagados pasan a gris y los sujetos con mucho detalle pueden presentar moteado.
- Sobre el modelo Turbo el efecto del LoRA puede ser mas fuerte y conviene reducir la fuerza por debajo de 1,0.
- No se documentan sesgos, idiomas soportados ni evaluaciones de alucinacion; como modelo de difusion de 62 M, la fidelidad al caption es limitada y el sujeto y la pose dependen por completo del modelo base.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base y el text encoder T5Gemma 2B tienen sus propias condiciones; T5Gemma 2B es una descarga con acceso restringido (gated).
- El repositorio registra 0 descargas y 24 likes en el momento de la consulta; es un proyecto muy reciente (creado el 15 de diciembre de 2026) sin validacion externa publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-console-era-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=console-era/16-bit-era
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
