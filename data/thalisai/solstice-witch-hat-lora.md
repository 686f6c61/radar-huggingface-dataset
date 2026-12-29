# ThalisAI/solstice-witch-hat-lora

## Resumen

Solstice Witch Hat LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo generativo de pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es anadir de forma controlada un gorro de bruja negro, puntiagudo, con banda morada y hebilla dorada a practicamente cualquier sujeto descrito en un prompt de texto a imagen, sin alterar la forma ni los colores del sujeto original. El activador es literal: basta anteponer `witch hat, ` a la descripcion y el sujeto aparece con el gorro.

Es relevante porque demuestra una via de personalizacion ligera y reproducible sobre modelos de difusion pequenos (62 millones de parametros): el adaptador ocupa 0,63 millones de parametros en rango 4 y se distribuye en formato safetensors fp32 y bf16, con licencia Apache 2.0, lo que permite experimentar con estilos concretos en GPU de consumo (1,0 a 1,4 GB de memoria con el codigo de texto no restringido con licencia).

La version publicada es d62-1224 (27-12-2026) y esta vinculada a Solstice 62M 1.0, release d62-1224; existe tambien una version beta para d62-1211 en la carpeta `d62-1211/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion Solstice 62M; rango 4 |
| Parametros totales | 0,63M (adaptador LoRA); modelo base 62M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo texto a imagen; condicionado por prompt de texto) |
| Tipos de cuantizacion | Pesos en fp32 (`witch-hat.safetensors`) y bf16 (`witch-hat.bf16.safetensors`); no se documentan cuantizaciones GGUF o int8 |
| Idiomas soportados | No disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |
| Modelo base | ThalisAI/solstice-62m-pixel-art (d62-1224, 1.0) |
| Version | d62-1224 (27-12-2026); version beta para d62-1211 en `d62-1211/` |
| Resolucion de salida | 32x32 px (pixel art; el script `generate.py` anade el prefijo `pixel art, 32px, `) |
| Trigger | `witch hat, ` antepuesto al caption |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 con 0,63 millones de parametros que se aplica al modelo base Solstice 62M de generacion de sprites pixel art en 32x32. El archivo principal se publica en fp32, con el mismo formato que los LoRA propios del release base, y se ofrece una variante bf16 de la mitad de tamano. La inferencia se realiza con el codigo del repositorio base (`generate.py`, `model.py`, `config.json`, `configs/`), cargando `pytorch/d62-1224/teacher.safetensors` junto al LoRA.

Los datos de entrenamiento proceden de los propios sprites del modelo base: se tomaron todos los sprites del conjunto publico de referencia [ThalisAI/solstice-prior-d62-1224-dataset](https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset), se ampliaron y redibujaron con Krea 2 empleando el LoRA de pixel art del autor ([ThalisAI/Krea-2-Pixel-Art-LoRAs](https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs)) en modo imagen a imagen con fuerza 0,9, con un prompt que describia el gorro negro puntiagudo con banda morada y hebilla dorada, y se releyeron de nuevo a 32x32. Se descartaron manualmente los redibujados que perdian o alteraban el sujeto. El LoRA se entreno con el sprite redibujado de cada par bajo el caption original, incluidos los terminos de color. No se documenta el numero de pasos total; el archivo corresponde al checkpoint de 3.000 pasos sobre el conjunto de entrenamiento previo.

## Capacidades

- Generacion de imagenes pixel art a 32x32 con un sujeto concreto y el gorro de bruja anadido.
- Control del estilo mediante fuerza del LoRA: a 0,5 todos los sujetos ya llevan gorro, a veces con el color del sujeto; a 0,75 y 1,0 el gorro aparece de forma consistente en negro con banda morada y hebilla dorada.
- Aplicacion a cualquier sujeto, no solo personas o animales: manzanas, teteras, botas, espadas, calabazas o crustaceos.
- Preservacion de la pose, la forma y los accesorios del sujeto en figuras antropomorfas y animales.
- Triggers explicitos: `witch hat, ` activa el estilo; sin el, la salida permanece cercana al modelo base.
- Compatibilidad con los modelos Turbo del base, donde el efecto puede ser mas intenso y probablemente requiera reducir la fuerza; no se detalla el rango recomendado exacto.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes, al ser un adaptador de imagen.
- No se documenta un "thinking mode" ni etiquetas think.

## Casos de uso

- Generacion de sprites para un juego con tematica de Halloween: anteponer `witch hat, ` a los captions de objetos y personajes produce un sprite de 32x32 con el gorro, util como asset rapido en desarrollo de prototipos.
- Creacion de variantes tematicas de un mismo catalogo: dada una lista de captions (tetera, bota, manzana, calavera), generar la version normal con el base y la version con gorro con el LoRA a fuerza 1,0, manteniendo una direccion de arte coherente.
- Reestilizado de un personaje existente para eventos: el LoRA conserva la pose y los accesorios del sujeto, de modo que un catalogo de personajes puede pasar a un modo festivo con una sola anadidura al prompt.
- Prototipado visual en entornos con poca memoria: con el codificador de texto no restringido (prism-60m) la inferencia cabe en 1,0 a 1,4 GB de GPU, lo que permite generar en portatiles con GPU de gama media o incluso en estaciones modestas.
- Flujos de trabajo en ComfyUI con control de fuerza: con el nodo LoRA de Pixel Art Nodes se puede interpolar la intensidad del gorro (0,5, 0,75, 1,0) y explorar variaciones de forma y tamano del gorro sin reentrenar.
- Generacion de conjuntos de datos aumentados: crear sprites con gorro a partir de captions limpias para entrenar clasificadores o evaluar modelos de vision en tareas con objetos tematicos.
- Investigacion sobre LoRAs de estilo: el adaptador se apoya en un modelo base de 62M y un entrenamiento reproducible con redibujado sintetico, por lo que sirve como caso de estudio para experimentos de personalizacion de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de GPU si se usa el codificador de texto no restringido con licencia `prism-60m` (Solstice Prism 60M). Con el codificador de texto por defecto (restringido con licencia) el requisito no esta documentado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; por ejemplo RTX 3050 6GB, RTX 4060 o superiores, ademas de A100, H100 o L4 para lotes grandes. No se dan cifras de latencia por modelo de GPU.
- Cabe en GPU de consumo: si, con la configuracion del codificador `prism-60m` (1,0 a 1,4 GB). No se documentan medidas para GPU integradas.
- Opciones de despliegue: script `generate.py` del repositorio base, nodo LoRA de ComfyUI (Pixel Art Nodes), y el ecosistema del modelo base (ComfyUI). No se menciona vLLM, llama.cpp ni TGI, que no aplican a un adaptador de difusion.
- Latencia y throughput estimados: no disponibles.
- Tamanos: LoRA fp32 de 0,63M parametros (aprox. 2,5 MB en fp32, 1,27 MB en bf16). El repositorio indicado ocupa 0,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros (adaptador) | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Witch Hat LoRA (este) | 0,63M (rango 4) | 32x32 px, sujeto generado desde caption | Cualitativo: gorro negro con banda morada a fuerza 0,75-1,0; sin benchmarks | Apache 2.0 | Hugging Face, ComfyUI |
| Otros LoRA de Solstice 62M de ThalisAI | No disponibles en esta informacion | No disponible | No disponible | Apache 2.0 (segun listado de LoRAs del mismo autor) | Hugging Face |
| Krea-2-Pixel-Art-LoRAs de ThalisAI | No disponibles en esta informacion | No disponible | No disponible | No disponible en esta informacion | Hugging Face |

No se dispone de datos cuantitativos ni de contextos de referencia sobre otros LoRA comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros publicados y licencia.

## Limitaciones y advertencias

- Riesgo de fusion de formas: los sujetos de parte superior redonda pueden fundirse con el gorro (por ejemplo, la seta cuyo sombrero puede convertirse en el ala del gorro); a fuerza 1,0 la seta pierde la forma del sombrero y deja algunos restos rojos.
- Los sujetos que ya llevan gorro (un mago) conservan su forma pero el color muta a morado oscuro; no se garantiza la preservacion de su color original.
- Sin el trigger `witch hat, ` la salida permanece cercana al base, pero puede aparecer un patron azul tenue en algunos objetos (por ejemplo, la tetera) a fuerza 1,0.
- El efecto es mas fuerte en los modelos Turbo; puede sobrepasar el objetivo y requerir reducir la fuerza. No se documenta el rango exacto de ajuste.
- Solo se documentan ejemplos de captions en ingles; no se informa de cobertura multilingue ni de miembros etnicos o demograficos.
- Sesgos: no se documentan sesgos especificos en la model card; los datos de entrenamiento derivan de sprites sinteticos del propio modelo base y de redibujados de Krea 2.
- Licencia Apache 2.0, uso comercial permitido; el modelo base y el codificador de texto por defecto son de acceso restringido con licencia, y su uso esta condicionado a la aceptacion de dicha licencia.
- Compatibilidad de version: los archivos solo encajan con los pesos d62-1224 (1.0); los de `d62-1211/` solo con la beta. Cargar el LoRA con pesos de otra version dara resultados incorrectos.
- Repositorio sin descargas ni likes en la informacion proporcionada; no hay comunidad de uso documentada ni resultados de benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-witch-hat-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=witch-hat
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Conjunto de datos previo (d62-1224): https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRAs de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Nodos ComfyUI de pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Autor en GitHub: https://github.com/thalismind
- Otros LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
