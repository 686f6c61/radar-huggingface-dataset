# ThalisAI/solstice-chun-li-lora

## Resumen

Solstice Chun-Li LoRA es un adaptador LoRA de bajo rango (rank 16) desarrollado por ThalisAI para el modelo de generacion de imagenes Solstice 62M en su variante pixel-art. Su proposito es incorporar al modelo base la capacidad de generar sprites de 32x32 pixeles del personaje Chun-Li (Street Fighter) en distintas poses, vistas y vestimentas, mediante una palabra clave en el prompt.

El adaptador se entrena sobre 182 sprites sinteticos y anade dos palabras clave de control de proporciones (`game proportions` y `film proportions`) que permiten alternar entre una silueta de sprite clasico de videojuego y una figura estilizada de tipo cinematografico. Es relevante porque demuestra un flujo de personalizacion de modelos generativos pequenos (62M de parametros) para activos de pixel art, un nicho con demanda en desarrollo de videojuegos indie y prototipado rapido.

El modelo se publica bajo licencia Apache 2.0 para los pesos, con advertencias explicitas del autor sobre los derechos del personaje representado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusion Solstice 62M pixel-art; rank 16 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (archivo alternativo) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; derechos del personaje sujetos a la seccion "Sources and rights" |
| Formato de pesos | safetensors (`chun-li.safetensors` en fp32 y `chun-li.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 que se acopla exclusivamente a los pesos de la release d62-1211 del modelo base Solstice 62M (variante Regular). Segun la model card, tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza del adaptador si sobrepasa el resultado deseado. El LoRA se carga mediante el nodo LoRA de la extension Pixel Art Nodes para ComfyUI.

El entrenamiento se realizo con 206 sprites RGBA de 32x32 generados localmente con Krea 2 Turbo text-to-image y el LoRA de pixel art del propio autor; el adaptador final se entreno sobre 182 de esos sprites. No se especifican en la informacion disponible el numero de pasos, la tasa de aprendizaje ni la composicion exacta del dataset mas alla de esa cifra. Las captions de entrenamiento usan vocabulario especifico para cuatro vestimentas (qipao azul, cheongsam negro, tunica larga y chandal) y dos palabras clave de proporciones, lo que permite controlar la silueta del sprite mediante el prompt.

## Capacidades

- Generacion de sprites pixel art de 32x32 pixeles del personaje Chun-Li a partir de texto.
- Control de proporciones mediante dos palabras clave: `game proportions` (cabeza grande, cuerpo corto, estilo sprite clasico) y `film proportions` (figura estilizada, cabeza pequena).
- Soporte de cuatro vestimentas entrenadas: qipao azul con ribetes dorados, cheongsam negro, tunica larga blanca y azul, y chandal rojo y azul marino.
- Vistas y encuadres: frontal, tres cuartos, lateral y trasera; cuerpo completo y retrato de cabeza y hombros.
- El prefijo `pixel art, 32px, ` lo anade automaticamente el script `generate.py` del modelo base.
- Fuerza recomendada del adaptador: 1.0.
- Integracion con ComfyUI mediante Pixel Art Nodes.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.

## Casos de uso

- Prototipado de personajes para videojuegos indie: generar variantes de un personaje en 32x32 con distintas poses y vistas para evaluar direccion de arte antes de producir sprites definitivos.
- Creacion de hojas de sprites para juegos 2D retro: producir sprites de cuerpo completo en vista frontal, lateral y trasera con proporciones de juego clasico (`game proportions`) para integrarlos en un atlas de animacion.
- Generacion de retratos para dialogos o pantallas de seleccion: usar encuadres de cabeza y hombros con las cuatro vestimentas entrenadas para poblar menus de personaje.
- Iteracion rapida de vestuario: describir variantes de ropa no incluidas en la tabla de entrenamiento y comprobar como el LoRA mantiene la identidad del personaje.
- Assets para mods o fan projects: generar sprites coherentes con el personaje en un estilo pixel art uniforme, sujeto a las consideraciones de derechos del personaje.
- Demostracion tecnica de personalizacion de modelos pequenos: servir como ejemplo reproducible de entrenamiento de LoRA sobre un modelo de 62M para un concepto visual concreto.
- Integracion en pipelines de ComfyUI: cargar el LoRA con Pixel Art Nodes dentro de un grafo de generacion para producir lotes de sprites con semillas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una metrica cualitativa de deriva: sobre 256 sprites ordinarios no vistos, el LoRA incrementa la loss del modelo base en un 3,37 % cuando el prompt no contiene el nombre del personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de memoria GPU si se usa el text encoder Solstice Prism 60M (`--text-encoder prism-60m`) en lugar del encoder por defecto, que es gated.
- El LoRA en fp32 ocupa el espacio de un adaptador de rank 16; la version bf16 reduce el tamano a la mitad.
- Cabe en GPUs de consumo: la model card indica el rango de 1,0 a 1,4 GB, compatible con cualquier GPU consumer moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: script `generate.py` del repositorio base Solstice 62M, o ComfyUI mediante Pixel Art Nodes. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Chun-Li LoRA | LoRA sobre modelo text-to-image pixel art | Adaptador rank 16 sobre base de 62M | No aplica | Apache 2.0 (pesos) | Hugging Face, repo de 0,0 GB |
| Solstice 62M pixel-art (base) | Modelo text-to-image pixel art | 62M | No aplica | No disponible en la informacion | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Krea 2 Turbo (herramienta usada para generar datos) | Modelo text-to-image general | No disponible | No aplica | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros LoRA comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Deriva sobre prompts no relacionados: en 256 sprites ordinarios no vistos, el LoRA incrementa la loss del modelo base un 3,37 % sin el nombre del personaje; algunos prompts ajenos pueden adquirir rasgos del personaje (por ejemplo, un caballero gana ribetes dorados y capa).
- Las vistas traseras pueden salir mirando al espectador, y los detalles pequenos pueden variar entre semillas.
- A fuerza 0,5 se pierden a veces los moños del peinado; se recomienda usar fuerza 1.0.
- El adaptador solo encaja con los pesos de la release d62-1211; no es compatible con otras versiones del modelo base.
- En las variantes Turbo el efecto puede ser mas fuerte y requerir reducir la fuerza del LoRA.
- El personaje Chun-Li es propiedad de terceros; la licencia Apache 2.0 cubre los pesos, pero el uso del personaje queda sujeto a la seccion "Sources and rights" de la model card.
- El encoder de texto por defecto es gated; es necesario usar `--text-encoder prism-60m` para evitar la descarga restringida.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de calidad formales.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-chun-li-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor en GitHub: https://github.com/thalismind
- Extension ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
