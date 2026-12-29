# ThalisAI/solstice-cloud-strife-lora

## Resumen

Solstice Cloud Strife LoRA es un adaptador de bajo rango (LoRA) para generacion de imagen texto-a-imagen que ensena al modelo base Solstice 62M Pixel Art a dibujar al personaje Cloud Strife de Final Fantasy VII en estilo pixel art de 32 px. Lo publica el usuario ThalisAI (thalismind) el 16 de diciembre de 2026, con una revision d62-1224 fechada el 27 de diciembre de 2026 compatible con la version 1.0 del modelo base.

El adaptador tiene rango 6 y se distribuye en dos ficheros safetensors: uno en fp32 (mismo formato que los LoRA propios del release del modelo base) y otro en bf16 con la mitad de tamano. No es un modelo autonomo: requiere descargar Solstice 62M (pesos del teacher, `generate.py`, `model.py` y configuraciones) y, opcionalmente, el codificador de texto Prism 60M para evitar el encoder con acceso restringido.

Su relevancia es acotada pero clara para quien experimenta con modelos de difusion pequenos: demuestra que un modelo de 62 millones de parametros puede memorizar y reproducir un personaje concreto con un LoRA de rango 6, ejecutandose en 1,0-1,4 GB de VRAM, y se acompana de utilidades de inspeccion (LoRA Atlas y Embedding Atlas) y de un nodo para ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 6) sobre el modelo de difusion texto-a-imagen Solstice 62M Pixel Art |
| Parametros totales | No disponible (el LoRA es de rango 6; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; el prompt de texto es la entrada) |
| Tipos de cuantizacion | No disponible; pesos distribuidos en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 para los pesos; derechos del personaje sujetos a la seccion "Sources and rights" de la model card |
| Formato de pesos | safetensors (`cloud.safetensors` en fp32 y `cloud.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 6 aplicado sobre Solstice 62M, un modelo de difusion texto-a-imagen de 62 millones de parametros especializado en pixel art de 32 px. La model card no detalla la arquitectura interna del modelo base (tipo de backbone de difusion, scheduler, numero de pasos) ni el numero de tokens de entrenamiento, la composicion del dataset o el uso de tecnicas de alineacion como RLHF o DPO.

La innovacion practica del adaptador reside en su control condicional mediante palabras clave: los prompts deben empezar por `Cloud Strife`; para figuras de cuerpo completo se anade `game proportions` (cabeza grande sobre cuerpo corto) o `film proportions` (figura esbelta con cabeza pequena); en retratos de busto se omite la palabra clave de proporciones porque los retratos se entrenaron sin ella. Las captions de entrenamiento emplearon nombres especificos de prendas (turtleneck azul oscuro sin mangas, pauldron metalico en un hombro, cinturon marron, pantalones azul oscuro holgados y botas marrones, espada ancha gigante; top negro con cremallera sin mangas, falda-delantal larga negra, sudadera gris con capucha, abrigo marron oscuro con bufanda roja), lo que permite describir variantes de vestuario de forma controlada. La version d62-1224 es valida tanto para la variante Regular (normal) como para Turbo, con la advertencia de reducir la fuerza si Turbo exagera el efecto.

## Capacidades

- Generacion de imagen texto-a-imagen en pixel art de 32 px del personaje Cloud Strife.
- Control de proporciones corporales mediante `game proportions` y `film proportions`, y de retrato busto sin palabra clave de proporciones.
- Cambio de vestuario mediante descripciones de prendas heredadas de las captions de entrenamiento.
- Control de pose, encuadre y direccion (vistas frontal, trasera, tres cuartos, de perfil, cuerpo completo, plano medio).
- Reproducibilidad por semilla (seed fijo) para comparar variantes de vestuario o rotaciones del personaje.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Compatibilidad con las variantes Regular y Turbo del modelo base.
- No es un modelo multimodal ni de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni otras tareas de texto.

## Casos de uso

- Generacion de sprites para prototipos de videojuego: con `game proportions` y vista lateral o trasera se obtienen hojas de personaje coherentes para validar direccion de arte sin contratar pixel art manual.
- Creacion de retratos de personaje para roles narrativos o fan projects: los retratos de busto entrenados sin palabra clave de proporciones permiten representar variantes de vestuario con un prompt corto.
- Exploracion de variantes de vestuario en produccion: enumerando las prendas de las captions se genera un mismo personaje con cuatro conjuntos distintos y encuadres comparables para elegir estilo.
- Validacion de pipelines de difusion pequenos: sirve como banco de pruebas de 62M parametros en 1,0-1,4 GB de VRAM para medir coste, latencia y calidad frente a modelos grandes.
- Integracion en flujos ComfyUI: via Pixel Art Nodes se puede encadenar el LoRA en grafos de generacion para iterar prompts y semillas sin salir del entorno.
- Investigacion sobre memorizacion en LoRA: al ser rango 6 sobre un modelo de 62M, permite estudiar cuanto conocimiento de un personaje concreto se almacena en un adaptador minimo.
- Analisis de embeddings y prompts: los atlas de LoRA y de embeddings publicados por el autor permiten inspeccionar como se alinean los prompts con el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU con `--text-encoder prism-60m` (Prism 60M); el codificador por defecto esta sujeto a acceso restringido y no se especifica su requisito.
- GPU recomendadas: no disponibles; el requisito de memoria tan bajo permite ejecucion en GPUs de consumo, aunque la model card no enumera modelos concretos.
- Cabe en GPU de consumo: si, segun el rango de 1,0-1,4 GB indicado por el autor; no se detalla que tarjetas se han probado.
- Opciones de despliegue: script `generate.py` del modelo base Solstice 62M; nodo LoRA en ComfyUI via Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles.
- Formatos de ejecucion: LoRA en fp32 o bf16; la version beta (d62-1211) esta en la carpeta `d62-1211/` y solo es compatible con los pesos beta.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Cloud Strife LoRA (este) | LoRA de rango 6 para difusion texto-a-imagen | No disponible (base de 62M) | No aplica | Sin benchmarks publicados | Apache 2.0 (pesos) | Hugging Face, 12 likes, 0 descargas |
| Solstice 62M Pixel Art (modelo base) | Difusion texto-a-imagen | 62M | No aplica | Sin benchmarks en la informacion disponible | No disponible en la informacion proporcionada | Hugging Face; incluye LoRA propios |
| Otros LoRA del ecosistema Solstice | LoRA para difusion texto-a-imagen | No disponible | No aplica | Sin benchmarks publicados | No disponible | Listados en Hugging Face con la etiqueta `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |
| Modelos de difusion generalistas (p. ej. de cientos de millones a varios miles de millones de parametros) | Difusion texto-a-imagen | Muy superiores | No aplica | No disponible | Variables segun modelo | Amplia |

No se dispone de datos comparativos de rendimiento porque no hay benchmarks publicados para este adaptador ni para el modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo funciona con los pesos d62-1224 (1.0) del modelo base; los ficheros de `d62-1211/` corresponden a la beta y no son intercambiables.
- El codificador de texto por defecto del modelo base esta sujeto a acceso restringido; para evitarlo hay que usar `--text-encoder prism-60m` (Prism 60M), que puede alterar la calidad respecto al flujo por defecto.
- Sesgos conocidos: no disponibles; la model card no documenta sesgos.
- Riesgo de alucinacion: el modelo es de generacion de imagen, no de texto; el riesgo se traduce en detalles anatomicos o de vestuario incoherentes, no cuantificados por el autor.
- Limitaciones de idioma: el modelo no procesa lenguaje general; los prompts funcionan con las palabras clave y prendas concretas de las captions de entrenamiento, y otras descripciones pueden no tener efecto.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, pero la model card remite a la seccion "Sources and rights" para los derechos del personaje Cloud Strife, de Square Enix; el uso comercial del parecido del personaje requiere revision legal independiente.
- En la variante Turbo puede ser necesario bajar la fuerza del LoRA porque el efecto se exagera; las hojas de muestra se generaron con Regular a fuerza 1.0.
- Repositorio de 0,0 GB y 0 descargas registradas en el momento de la consulta: poca validacion comunitaria y escasa documentacion de fallos.
- Advertencia de contexto: la model card se corta en la seccion de prompts, por lo que la lista completa de prendas de entrenamiento no esta disponible.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-cloud-strife-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador alternativo Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Peso fp32: https://huggingface.co/ThalisAI/solstice-cloud-strife-lora/resolve/main/cloud.safetensors
- Peso bf16: https://huggingface.co/ThalisAI/solstice-cloud-strife-lora/resolve/main/cloud.bf16.safetensors
- Autores: https://github.com/thalismind
- Nodo ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=cloud
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Todos los LoRA del modelo base: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia: https://huggingface.co/ThalisAI/solstice-cloud-strife-lora/blob/main/LICENSE
