# ThalisAI/solstice-yae-miko-lora

## Resumen

Solstice Yae Miko LoRA es un adaptador LoRA de rango 16 para generacion de imagenes de pixel art, desarrollado por ThalisAI (thalismind) sobre el modelo base Solstice 62M, un modelo de difusion de 62 millones de parametros especializado en sprites de 32x32 pixeles. El adaptador introduce el personaje Yae Miko de Genshin Impact en el espacio latente del modelo base, de modo que basta con incluir la cadena `Yae Miko` en el prompt para obtener un sprite coherente del personaje con pelo rosa largo y orejas de zorro.

El LoRA se entreno sobre 182 sprites sinteticos y anade control fino sobre proporciones mediante dos palabras clave: `game proportions` (cabeza grande y cuerpo corto, estilo sprite clasico) y `film proportions` (figura esbelta con cabeza pequena). Es relevante porque demuestra que adaptadores de bajo rango permiten especializar modelos de difusion muy pequenos (62M) en personajes concretos sin reentrenar el modelo completo, manteniendo la inferencia en torno a 1,0-1,4 GB de VRAM.

La version publicada es d62-1211 (16 de diciembre de 2026) y los pesos se distribuyen en safetensors con licencia Apache 2.0 (con reservas respecto a los derechos del personaje original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre modelo de difusion Solstice 62M |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | fp32 (pesos LoRA), bf16 (version alternativa) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos); derechos del personaje sujetos a "Sources and rights" |
| Formato de pesos | safetensors (`yae-miko.safetensors`, `yae-miko.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que se acopla a los pesos del modelo base Solstice 62M (release d62-1211, variante Regular). El modelo base es un modelo de difusion text-to-image de 62 millones de parametros orientado a generar sprites de pixel art de 32x32 pixeles. El LoRA se entreno sobre un conjunto de 182 sprites sinteticos del personaje Yae Miko, cubriendo cuatro atuendos (robe de shrine maiden blanca y carmesi, vestido de noche burdeos, kimono floral lila y blazer negro con pantalon), multiples vistas (frontal, tres cuartos, lateral y trasera) y dos encuadres (cuerpo completo y retrato de cabeza y hombros).

El entrenamiento incorpora dos tokens de control de proporciones (`game proportions` y `film proportions`) que se aplican solo en sprites de cuerpo completo; los retratos se entrenaron sin esas palabras clave. El adaptador funciona tambien sobre las variantes Turbo del modelo base, aunque el efecto puede ser mas intenso y se recomienda reducir la fuerza del LoRA en ese caso. La fuerza recomendada es 1.0; a 0.5 el pelo tiende hacia el rojo. No se dispone de datos sobre el numero de pasos de entrenamiento, la tasa de aprendizaje ni la composicion exacta del dataset sintetico.

## Capacidades

- Generacion text-to-image de sprites de pixel art de 32x32 pixeles del personaje Yae Miko.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura esbelta, cabeza pequena).
- Generacion de cuerpo completo en vistas frontal, tres cuartos, lateral y trasera.
- Generacion de retratos de cabeza y hombros (sin palabra clave de proporciones).
- Soporte de cuatro atuendos definidos en el entrenamiento, ademas de atuendos no vistos que el modelo puede aproximar.
- Prompt en ingles; el script `generate.py` anade automaticamente el prefijo `pixel art, 32px, `.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (es un modelo de difusion text-to-image).

## Casos de uso

- Generacion de sprites para videojuegos indie: el LoRA produce sprites de 32x32 de Yae Miko en distintas vistas y poses, listos para integrarse en hojas de sprites de un juego 2D, con control de proporciones para ajustarse al estilo artistico del proyecto.
- Prototipado rapido de personajes: permite iterar sobre atuendos y encuadres con prompts en ingles y semillas fijas, sin necesidad de entrenar un modelo desde cero ni de disponer de GPU de gran capacidad.
- Creacion de arte promocional o fan art en pixel art: los retratos de cabeza y hombros se generan con encuadre completo y legibilidad alta, utiles para avatares o iconos.
- Pruebas de investigacion sobre LoRA en modelos de difusion pequenos: el adaptador sirve como caso de estudio reproducible (182 sprites, rango 16) para evaluar como se comporta la especializacion de personajes en modelos de 62M.
- Integracion en flujos ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generacion con otros nodos de postprocesado o composicion.
- Generacion de variantes de vestuario: las palabras clave de atuendo permiten cambiar entre los cuatro conjuntos entrenados manteniendo la identidad del personaje, util para mods o contenido descargable.
- Exploracion de embeddings y pesos: los atlas de LoRA y de embeddings publicados por el autor permiten inspeccionar visualmente el efecto del adaptador antes de integrarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye imagenes comparativas cualitativas (con y sin LoRA, con y sin la cadena de activacion `Yae Miko`) pero no metricas numericas como FID, CLIP score o precision de identidad.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU si se usa el text encoder alternativo `prism-60m` (Solstice Prism 60M); el text encoder por defecto es gated y no se indica su huella de memoria.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM deberia ser suficiente; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion.
- Cabe en GPU consumer: si, dado el bajo requisito de memoria indicado por el autor.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; integracion en ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Yae Miko LoRA (este) | LoRA rango 16 sobre base de 62M | LoRA text-to-image | Sprites 32x32 | Apache 2.0 (pesos) | Hugging Face |
| Solstice 62M (modelo base) | 62M | Difusion text-to-image | Sprites 32x32 | No disponible en la informacion | Hugging Face |
| Otros LoRA para Solstice 62M | LoRA sobre base de 62M | LoRA text-to-image | Sprites 32x32 | No disponible | Listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

No se dispone de datos suficientes para comparar con modelos de difusion de mayor escala (por ejemplo, Stable Diffusion o Flux) porque la informacion proporcionada no incluye sus especificaciones ni resultados comparativos.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; no funciona con otras versiones.
- A fuerza 0.5 el pelo del personaje tiende hacia el rojo; se recomienda usar fuerza 1.0.
- En las variantes Turbo del modelo base el efecto del LoRA puede ser mas intenso y sobrepasar el estilo; conviene reducir la fuerza.
- Los prompts sin la cadena `Yae Miko` pueden activar parcialmente el personaje (por ejemplo, el atuendo descrito sin el nombre adquiere una capa palida), lo que indica fuga de identidad en prompts no deseados.
- La direccion y la pose varian segun la semilla; no hay control deterministico de pose.
- El modelo base es de 62M de parametros y resolucion 32x32, por lo que la fidelidad de detalles es limitada en comparacion con modelos de difusion de mayor escala.
- Los derechos sobre el personaje Yae Miko (Genshin Impact) no estan cubiertos por la licencia Apache 2.0 de los pesos; la model card remite a la seccion "Sources and rights" para el uso del personaje.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion (no aplica en el sentido habitual de modelos de lenguaje, pero si la fidelidad de la generacion).
- El repositorio tiene un tamano de 0.0 GB y 0 descargas en el momento de la consulta, lo que sugiere que los pesos pueden no estar subidos o que el repo es muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-yae-miko-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=yae-miko
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
