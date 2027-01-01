# ThalisAI/solstice-film-lora

## Resumen

Solstice Film LoRA es un adaptador de estilo (LoRA) de rango 4 para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es aplicar un cambio de paleta concreto: al anteponer la frase activadora `orange and teal film` a cualquier caption, el sprite resultante se recolorea como una impresion cinematografica de dos colores, con rojos que viran a salmon, azules a gris-teal, amarillos a melocoton palido y verdes a oliva, manteniendo intactas las formas y el sombreado del modelo base.

El adaptador tiene 0,63 millones de parametros en fp32 con rango 4 y se distribuye en formato safetensors, con una variante en bf16 de la mitad de tamano. Es un ejemplo de personalizacion ligera y barata: no requiere reentrenar el modelo base de 62 millones de parametros, sino cargar un fichero de menos de 1 MB sobre la inferencia de Solstice 62M.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de estilizado por paleta mediante edicion exacta de imagen en lugar de generacion sintetica, y en que el efecto es condicional al activador: los prompts sin la frase `orange and teal film` apenas se modifican, por lo que el LoRA puede permanecer cargado sin degradar el resto de generaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Solstice 62M, modelo text-to-image de pixel art |
| Parametros totales | 0,63 M (adaptador); modelo base de 62 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos en fp32 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`film.safetensors` en fp32, `film.bf16.safetensors` en bf16) |

Otros datos tecnicos del adaptador: rango 4; version d62-1224 (2026-12-27) para Solstice 62M 1.0; existe una version beta d62-1211 en el subdirectorio `d62-1211/`; compatibilidad con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 (0,63 M de parametros) disenado para inyectarse en el modelo base Solstice 62M, un generador text-to-image de sprites pixel art. El archivo sigue el mismo formato que los LoRA propios de la release d62-1224 (1.0). Se ofrece tambien en bf16 con la mitad de tamano.

Los datos de entrenamiento provienen del conjunto de priors publico `ThalisAI/solstice-prior-d62-1224-dataset`, generado por el propio modelo base d62-1224. Cada sprite se proceso con una edicion exacta de imagen: se copio la imagen y se remapearon sus colores a dos tintes (un rojo-naranja y un teal), imitando el aspecto de una pelicula en color de dos tiras. El LoRA se entreno sobre la copia recoloreada usando el caption original del sprite precedido del activador `orange and teal film`, de modo que el activador aprende a sobrescribir los colores del caption y no las formas. No se indica uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de imagenes pixel art con recoloreado de paleta condicionado por el activador `orange and teal film`.
- Cambio de paleta sin redibujar: conserva contornos, poses y sombreado del modelo base para la misma semilla.
- Efecto controlable por fuerza del LoRA: a 0.25 predomina la lectura literal del caption; el efecto de paleta se consolida a partir de 0.5 y es completo a 1.0.
- Condicionalidad al activador: los prompts sin `orange and teal film` se mantienen practicamente iguales, lo que permite dejar el LoRA cargado para otras generaciones.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Compatibilidad con las variantes Turbo de Solstice 62M, donde el efecto puede ser mas fuerte y conviene reducir la fuerza.
- No dispone de soporte de tool calling, agentes, vision de entrada ni modos de razonamiento; es un adaptador de estilizado estatico.
- Capacidades multilingues: no disponibles como dato; los captions de ejemplo estan en ingles.

## Casos de uso

- Generacion de sprites retro para videojuegos: al mantener levantado el LoRA y usar el activador, se obtienen sprites con paleta de pelicula de dos tintas coherente en toda una hoja de personajes, sin tocar el resto de sprites que no lleven la frase.
- Produccion de assets coherentes en estilo cinematografico antiguo: el adaptador reduce rojos a salmon, verdes a oliva y azules a teal de forma uniforme, lo que facilita que un lote de sprites de un mismo nivel o capitulo comparta esquema cromatico sin postprocesado manual.
- Generacion condicional dentro de un pipeline mixto: como los prompts sin activador apenas cambian, un mismo despliegue con el LoRA cargado puede atender tanto peticiones de sprites a color normal como peticiones estilizadas, reduciendo la gestion de pesos.
- Exploracion de variantes de paleta para ilustracion editorial: cambiar la fuerza entre 0.25 y 1.0 permite pasar de una lectura literal (objetos realmente naranjas o teal) a una paleta degradada, util para pruebas de direccion de arte.
- Integracion en ComfyUI para artistas tecnicos: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar el adaptador con el modelo base 1.0 y automatizar lotes con semillas fijas, comparando con y sin activador.
- Reproduccion y evaluacion de estilos de bajo coste: el adaptador pesa menos de 1 MB, por lo que es viable versionar multiples LoRA de estilo y alternarlos en un mismo entorno de inferencia sin multiplicar el almacenamiento del modelo base de 62 M.
- Docencia y prototipado de tecnicas LoRA: el caso ilustra un metodo de entrenamiento por edicion exacta de la imagen (remapeo de paleta) en lugar de generacion sintetica, reproducible con conjuntos de datos publicos de pocos cientos de sprites.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.0 y 1.4 GB de GPU si se usa el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`) en lugar del codificador por defecto, que es gated. El LoRA en si ocupa menos de 1 MB (fp32) o la mitad en bf16.
- GPU recomendadas: no hay recomendaciones explicitas en la model card; el modelo base de 62 M y el adaptador de 0,63 M caben en cualquier GPU consumer con al menos 1.4 GB de VRAM libre.
- Caben en GPU consumer: si, incluidas integradas o tarjetas de gama baja con suficiente memoria para el codificador de texto elegido.
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M con los parametros `--lora`, `--lora-strength` y `--prompt`; ComfyUI mediante Pixel Art Nodes; no se documentan vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables a este pipeline text-to-image).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros del adaptador | Contexto / formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Film LoRA (`ThalisAI/solstice-film-lora`) | 0,63 M, rango 4 | safetensors fp32 y bf16 | Efecto de paleta documentado en hojas con semillas 42 y 43; sin benchmarks | Apache 2.0 | Hugging Face y LoRA Atlas |
| LoRA beta d62-1211 de Solstice Film | no disponible | safetensors en `d62-1211/` | Disenado para la beta d62-1211 | Apache 2.0 | Repositorio del mismo modelo |
| Otros LoRA de Solstice 62M (catalogo) | no disponible | safetensors, formato propio de la release | no disponible | Apache 2.0 (segun release) | Listado en Hugging Face mediante la etiqueta `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |
| Alternativas externas de LoRA de estilo | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles |

No se dispone en la informacion proporcionada de modelos comparables fuera del ecosistema Solstice con datos verificables.

## Limitaciones y advertencias

- Es un cambio de paleta, no un redibujado: no anade nuevos elementos ni corrige errores de composicion del modelo base, que sigue determinando formas y poses.
- El efecto es dependiente de la fuerza: por encima de 1.0, o en modelos Turbo, puede saturar; a 0.25 apenas se aplica.
- El modelo base lee el activador de forma literal si el LoRA no esta cargado, introduciendo pintura naranja y teal en los sujetos.
- Sujetos neutros apenas cambian (acero, craneos, blanco), por lo que no se debe esperar una conversion completa de toda la imagen.
- Puede perder detalles menores en prompts sin activador, como el envoltorio de tela de una espada.
- Los ficheros solo son compatibles con los pesos d62-1224 (1.0); instalar los pesos beta con este LoRA provoca incompatibilidades.
- Los datos de idioma cubiertos no estan documentados; los ejemplos de prompt estan en ingles.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion y aviso de cambios, pero la licencia del modelo base y del codificador de texto (gated) deben comprobarse por separado.
- Sin benchmarks publicados: cualquier afirmacion de calidad superior a otros adaptadores de estilo no esta respaldada por la documentacion disponible.
- El repositorio presenta 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validacion de la comunidad documentada.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-film-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto opcional: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=film
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Catalogo de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
