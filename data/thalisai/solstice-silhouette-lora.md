# ThalisAI/solstice-silhouette-lora

## Resumen
Solstice Silhouette LoRA es un adaptador de bajo rango (LoRA) de tipo herramienta para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es concreta: al anteponer la palabra clave `silhouette` a cualquier caption, el sujeto se dibuja como una unica forma solida casi negra que conserva el contorno, los huecos entre partes y las piezas separadas, pero elimina el color y el detalle interno.

El adaptador esta pensado para casos de juego como sombras, revelaciones misteriosas, previsualizaciones de enemigos, tarjetas de "quien es" e items bloqueados en menus. Es un LoRA de rango 4 con 0,63M de parametros en fp32, entrenado sobre la version 1.0 (d62-1224) del modelo base Solstice 62M y compatible tambien con las variantes Turbo.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo de adaptacion de estilo muy especifico sobre un modelo pequeno (62M) con licencia Apache 2.0, distribuido en safetensors y disponible para ComfyUI mediante nodos propios. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 4) sobre Solstice 62M (modelo de difusion text-to-image) |
| Parametros totales | 0,63M (adaptador); modelo base de 62M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no procesa texto largo) |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (archivo `silhouette.bf16.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 4 (0,63M de parametros) acoplado a Solstice 62M, un modelo text-to-image de pixel art. El archivo principal se distribuye en fp32 y existe una version bf16 del mismo LoRA. La version d62-1224 (1.0) esta entrenada para los pesos 1.0 del modelo base y funciona tambien sobre las variantes Turbo, con efecto potencialmente mas fuerte (se recomienda bajar la fuerza si el resultado se excede).

Los datos de entrenamiento son los propios sprites del modelo base: la version 1.0 parte del conjunto de datos publico `ThalisAI/solstice-prior-d62-1224-dataset`, generado por d62-1224, y cada sprite se pasa por una edicion exacta de imagen. Un script corto fija cada pixel opaco a negro puro y deja cada pixel transparente como transparente, de modo que el contorno, los huecos y las partes separadas se conservan. No se indica uso de RLHF, DPO ni datos adicionales fuera de ese conjunto.

## Capacidades
- Transformacion de estilo: convierte cualquier sujeto pixel art en una silueta solida negra al usar la palabra clave `silhouette` al inicio del caption.
- Conservacion de estructura: mantiene contorno, huecos y piezas separadas (por ejemplo, huecos entre las patas de un cangrejo o una silla, y el arco de un arquero).
- Aplicacion selectiva: sin la palabra clave, los sprites se mantienen cercanos al modelo base, con cambios menores en algunos casos.
- Compatibilidad con captions coloreados: funciona sobre captions con detalle de color y forma (por ejemplo, "silhouette, orange cat with a white chest, sitting, side view, facing left").
- Generacion text-to-image dentro del ecosistema Solstice (scripts `generate.py`, `model.py`, `config.json` y `pytorch/d62-1224/teacher.safetensors`).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso
- Sombras de personajes en juegos 2D: se genera la silueta de un personaje con la misma pose y contorno que el sprite base (por ejemplo, un caballero o un arquero) para usarla como sombra proyectada o marcador de posicion.
- Previsualizaciones de enemigos: usar captions de enemigos desconocidos con la palabra clave `silhouette` para mostrar su forma sin revelar color ni detalle, adecuado para pantallas de "descubrir enemigo".
- Tarjetas de "quien es esto": generar siluetas de animales u objetos (gato, pato, calavera) para minijuegos de adivinanza, aprovechando que sin la palabra clave el modelo base mantiene los sprites coloreados.
- Items bloqueados en menus: generar siluetas de objetos del inventario (espada, tetera, pez) como iconos de item no desbloqueado, manteniendo la silueta reconocible.
- Efectos de revelacion misteriosa: encadenar una fase de silueta y una fase de sprite completo del mismo seed para animar una revelacion por pasos.
- Prototipado rapido en pipelines de arte: ejecutar `generate.py` con la palabra clave `--lora` y `--lora-strength 1.0` para lote de siluetas de un mismo seed a partir de captions existentes.
- Integracion en ComfyUI para produccion de sprites: cargar `silhouette.safetensors` con el nodo LoRA de Pixel Art Nodes dentro de un grafo de generacion de pixel art.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card describe resultados cualitativos sobre hojas de seeds fijos (seeds 42 y 43, y hojas de seeds 0 y 1 para la version 1.0): a fuerza 1.0 todos los sujetos evaluados pasan a ser siluetas solidas negras; a fuerza 0.75 casi todos son negros con algunas partes palidas; a fuerza 0.5 aproximadamente la mitad de los sprites se oscurecen y los brillantes (bota, tetera, calavera, pato) conservan color.

## Requisitos de hardware
- VRAM estimada: no disponible de forma directa para el adaptador; segun la model card, el flujo de generacion con el modelo base y el text encoder `prism-60m` puede ejecutarse en 1,0 a 1,4 GB de memoria GPU.
- GPU recomendadas: no se especifican. Dado el consumo indicado (1,0-1,4 GB con `prism-60m`), el modelo cabe en GPU consumer de gama media y baja con VRAM suficiente.
- Cabe en GPU consumer: si, siempre que se disponga de al menos aproximadamente 1,4 GB de VRAM con el text encoder `prism-60m`. El text encoder por defecto esta restringido (gated).
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, integracion en ComfyUI mediante `comfyui-pixel-art-nodes`, y ejecucion local con los archivos `model.py`, `config.json`, `configs/` y `pytorch/d62-1224/teacher.safetensors`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Silhouette LoRA (este) | 0,63M (LoRA rank 4) sobre 62M | No aplica | Cualitativo: silueta solida a fuerza 1.0 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Solstice 62M (modelo base) | 62M | No aplica | Genera sprites pixel art coloreados | No disponible en la informacion | Hugging Face, versiones d62-1224 y Turbo |
| LoRAs publicados para Solstice 62M | No disponible | No aplica | No disponible | No disponible | Listado en Hugging Face con filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con adaptadores de estilo equivalentes de otros autores.

## Limitaciones y advertencias
- Las figuras se fusionan con lo que sostienen: el escudo del caballero y el arco del arquero se unen al cuerpo en una sola forma, por lo que las figuras se leen peor que los objetos.
- Las partes finas pueden fundirse con el cuerpo: una espada con tela enrollada o un caballero con escudo puede convertirse en una mancha en algunos seeds, y maquinas recargadas (como una bomba extractora) salen con huecos punteados.
- Puede sobrevivir algun pixel de color en seeds raras (por ejemplo, la lengua rosa de un perro).
- A fuerza 0.5 el efecto es parcial y los sujetos brillantes conservan color; se recomienda fuerza 1.0. En los modelos Turbo el efecto puede ser mas fuerte y conviene reducir la fuerza.
- Los archivos d62-1224 solo encajan con los pesos 1.0 (d62-1224); los archivos de `d62-1211/` son para la version beta.
- El text encoder por defecto es gated; para evitar la descarga restringida hay que usar `--text-encoder prism-60m`.
- Los resultados documentados provienen de hojas de seeds fijos (0, 1, 42 y 43) y de un conjunto de 16 sujetos mas 16 captions adicionales, no de una evaluacion a gran escala.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del adaptador.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y el archivo LICENSE.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-silhouette-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Conjunto de datos del prior: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- Atlás de LoRAs de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=silhouette
- Atlás de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Resto de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
