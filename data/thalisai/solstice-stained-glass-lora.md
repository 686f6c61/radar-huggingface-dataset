# ThalisAI/solstice-stained-glass-lora

## Resumen

Solstice Stained Glass LoRA es un adaptador de estilo (LoRA de rango 4, 0,63 millones de parametros en fp32) desarrollado por ThalisAI para el modelo de generacion de imagenes Solstice 62M de pixel art. Su funcion es transformar cualquier sprite generado en una pieza de vidrio emplomado: el sujeto se divide en paneles planos de color saturado separados por lineas de plomo oscuras de 1 pixel.

El adaptador se activa anteponiendo la etiqueta "stained glass" al pie de imagen habitual y funciona sobre los pesos de Solstice 62M 1.0 (release d62-1224), tanto en la variante Regular como en las Turbo (donde el efecto puede ser mas intenso y conviene reducir la fuerza). Se distribuye en dos ficheros safetensors (fp32 y bf16) bajo licencia Apache 2.0.

Es relevante porque demuestra un flujo de personalizacion de estilos muy ligero (0,63 M de parametros, repo de 0,0 GB) sobre un modelo de difusion pequeno de 62 M, ejecutable en 1,0-1,4 GB de VRAM con el codificador de texto Prism 60M, lo que permite generar sprites con estetica de vitral en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 0,63 M (adaptador, rango 4); modelo base: 62 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no aplica ventana de contexto) |
| Tipos de cuantizacion | fp32 y bf16 (ficheros `stained-glass.safetensors` y `stained-glass.bf16.safetensors`) |
| Idiomas soportados | no disponibles (prompts descritos en ingles: "stained glass, ...") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con nodo LoRA de ComfyUI via Pixel Art Nodes) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 con 0,63 M de parametros, en el mismo formato que los LoRA propios del release de Solstice 62M. Se aplica sobre el modelo base de difusion Solstice 62M (1.0, d62-1224), disenado para generar sprites de pixel art de 32 px. El pipeline es text-to-image y el codificador de texto por defecto es Prism 60M (alternativa: `prism-60m` para evitar la descarga gated y ejecutar en 1,0-1,4 GB de VRAM).

Segun la model card, la version 1.0 se entreno con los propios sprites del modelo base 1.0 a los que se aplico una edicion de estilo vidrio ("prior-set data"), lo que explica que la estetica se alinee con la distribucion del modelo base. No se especifican el numero de tokens, el tamano del dataset, la composicion del mismo ni el uso de RLHF/DPO; tampoco se detalla la innovacion tecnica del entrenamiento del LoRA. Existe una version beta previa (`d62-1211/`) entrenada para los pesos beta d62-1211; los ficheros de la raiz solo encajan con d62-1224 (1.0).

## Capacidades

- Generacion text-to-image con estetica de vidrio emplomado: paneles planos de color saturado separados por lineas de plomo oscuras de 1 px.
- Aplicacion de estilo mediante la etiqueta activadora "stained glass" antepuesta al pie de imagen.
- Fuerza ajustable: 0,5 produce paneles parciales con algo de sombreado; 0,75 convierte el sujeto completo en vidrio; 1,0 anade algunos paneles mas.
- Color derivado del pie de imagen: cada panel es una version mas brillante y saturada del color del sujeto; blancos y grises pasan a vidrio claro.
- Fondo transparente: solo el sujeto se dibuja como vidrio y la linea de plomo actua como contorno.
- Compatibilidad con las variantes Regular y Turbo de Solstice 62M (en Turbo el efecto puede sobrepasar; se recomienda bajar la fuerza).
- Sin la etiqueta, los resultados se mantienen cercanos al modelo base (cambios menores en algunos sujetos).
- Compatible con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio (es un adaptador de estilo para difusion).

## Casos de uso

- Generacion de sprites de vitral para videojuegos retro: con la etiqueta "stained glass" y fuerza 0,75-1,0 se obtienen sprites de 32 px con paneles de color y contorno de plomo, utiles como assets decorativos en escenarios de iglesias o catedrales.
- Creacion de iconos y elementos de interfaz tematicos: la salida con fondo transparente y contorno oscuro permite superponer los sprites sobre fondos claros sin retoque.
- Exploracion rapida de estilos en prototipado artistico: con 0,63 M de parametros y 1,0-1,4 GB de VRAM, se pueden generar hojas de variantes (varios seeds, como las hojas seed 42 y 43 del repo) en GPU de consumo.
- Integracion en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador sobre Solstice 62M para produccion de assets en lote.
- Estudio comparativo de tecnicas de adaptacion ligera: el repo publica una comparativa entre base, LoRA sin etiqueta y etiqueta sin LoRA, util como referencia metodologica.
- Prototipado de estetica vitral para merchandising o ilustracion: sujetos grandes y simples (manzana, cangrejo, pez, pato, tetera) salen como piezas de vidrio claras en sus propios colores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,0-1,4 GB de GPU con el codificador de texto Prism 60M (`--text-encoder prism-60m`); el codificador por defecto es gated y no se detalla su requisito.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 1,4 GB de VRAM libre deberia bastar segun la model card.
- GPU de consumo: si cabe en GPU de consumo por el bajo consumo de VRAM indicado; no se detallan modelos concretos.
- Despliegue: `generate.py` del repo Solstice 62M; nodo LoRA de ComfyUI via Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles.
- Ficheros: `stained-glass.safetensors` (fp32) y `stained-glass.bf16.safetensors` (bf16, la mitad de tamano).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Stained Glass LoRA (este) | 0,63 M (LoRA, rango 4) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Solstice 62M (modelo base) | 62 M | no disponible | sin benchmarks publicados | no disponible en la informacion | Hugging Face, repo ThalisAI |
| LoRA beta d62-1211 | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | subcarpeta `d62-1211/` del mismo repo |
| Otros LoRA de Solstice 62M | no disponibles | no disponible | sin benchmarks publicados | no disponible | listado por tag `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

No se dispone de datos de rendimiento ni de modelos comparables de otras familias en la informacion proporcionada; la comparativa se limita al ecosistema Solstice.

## Limitaciones y advertencias

- Sesgos y artefactos del estilo: los sujetos marrones y blancos cambian de color (gato, bota y silla salen naranjas; la tetera blanca, el craneo y el tallo de la seta pasan a vidrio azul claro; la armadura de acero del caballero pasa a azul grisaceo).
- Perdida de detalle: caras y manos se rompen en unos pocos paneles; el arquero y el mago conservan silueta y colores pero pierden rostro y manos; el caballero pierde el acero.
- Legibilidad sobre fondo oscuro: las lineas de plomo son oscuras y finas, por lo que los paneles se leen mejor sobre fondo claro.
- Dependencia de version: los ficheros de la raiz solo funcionan con Solstice 62M 1.0 (d62-1224); para el modelo beta d62-1211 hay que usar los ficheros de `d62-1211/`.
- Comportamiento en Turbo: el efecto puede ser mas intenso que en Regular y sobrepasar; se recomienda reducir la fuerza.
- Codificador de texto por defecto gated: hay que usar Prism 60M (`--text-encoder prism-60m`) o completar la descarga con acceso.
- Sin la etiqueta activadora, el efecto es minimo; la etiqueta sin el LoRA no produce vidrio emplomado en el modelo base.
- Prompts: la model card solo documenta pies de imagen en ingles; el soporte multilingue no esta disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos; la licencia del modelo base se debe verificar por separado.
- Impacto y popularidad: 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria ni benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-stained-glass-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=stained-glass
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Ficheros beta (d62-1211): https://huggingface.co/ThalisAI/solstice-stained-glass-lora/tree/main/d62-1211
