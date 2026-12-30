# ThalisAI/solstice-lucy-lora

## Resumen

Solstice Lucy LoRA es un adaptador LoRA de bajo rango para generacion de imagenes de arte pixelado (text-to-image), desarrollado por ThalisAI y publicado el 14 de diciembre de 2026. Se entrena sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusion de 62 millones de parametros especializado en sprites pixel art de 32x32 pixeles, y anade la capacidad de generar representaciones consistentes del personaje Lucy de Cyberpunk: Edgerunners.

El adaptador permite controlar el aspecto del personaje mediante palabras clave en el prompt: `game proportions` produce una cabeza grande y cuerpo corto al estilo de sprites clasicos, mientras que `film proportions` genera una figura esbelta de aproximadamente siete cabezas de altura. El LoRA aprendio la cara y el pelo del personaje (pelo corto pastel con puntas rosa, azul y verde) y toma la ropa del prompt, funcionando con atuendos vistos en entrenamiento y con atuendos nuevos.

Es relevante porque demuestra un caso de personalizacion ligera sobre un modelo de difusion muy pequeno (62M de parametros), ejecutable en 1,0-1,4 GB de memoria GPU, lo que permite generar sprites de personajes concretos en hardware de consumo. El repositorio ocupa 0,1 GB y contiene los pesos en formato safetensors con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 6) sobre modelo base de difusion ThalisAI/solstice-62m-pixel-art |
| Parametros totales | No disponible (adaptador LoRA de rank 6; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image) |
| Tipos de cuantizacion | fp32 (lucy.safetensors) y bf16 (lucy.bf16.safetensors) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos); derechos del personaje: ver seccion Sources and rights de la model card |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 6 entrenado sobre el modelo de difusion Solstice 62M en su version d62-1224 (1.0), modelo Regular. El LoRA se ajusta a los pesos del modelo base y modifica su comportamiento de generacion sin reentrenar el modelo completo. Existe tambien una version beta previa (d62-1211) con archivos compatibles en el directorio `d62-1211/`.

El adaptador fue entrenado con sprites sinteticos del personaje Lucy, cubriendo siete atuendos distintos (chaqueta blanca corta sobre body negro, traje de netrunner negro con hombreras teal, traje espacial blanco sin casco, sudadera gris con vaqueros, body negro sin mangas, top negro corto con pantalon corto gris y abrigo largo rojo oscuro con bufanda blanca), asi como multiples vistas (frontal, tres cuartos, trasera), encuadres (cuerpo entero y retrato de cabeza y hombros) y dos proporciones corporales (`game proportions` y `film proportions`). El entrenamiento ensena la cara y el pelo del personaje, dejando la ropa a cargo del prompt, de modo que tambien funciona con atuendos no vistos durante el entrenamiento. No se detallan en la informacion disponible el numero de pasos de entrenamiento ni la composicion exacta del dataset sintetico.

## Capacidades

- Generacion text-to-image de sprites pixel art de 32x32 pixeles del personaje Lucy.
- Control de proporciones corporales mediante las palabras clave `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura esbelta, aproximadamente siete cabezas de altura).
- Control de atuendo mediante descripcion textual en el prompt, incluyendo prendas no vistas en entrenamiento.
- Control de pose y encuadre: cuerpo entero, retrato de cabeza y hombros, vistas frontal, tres cuartos y trasera, direccion de la mirada.
- Consistencia del rostro y el pelo del personaje entre generaciones.
- Compatible con las variantes Turbo del modelo base (con efecto potencialmente mas fuerte).
- Integracion con ComfyUI mediante Pixel Art Nodes.
- No dispone de tool calling, capacidades de agente, vision de entrada, audio ni razonamiento multi-paso: es un adaptador puramente generativo de imagenes.

## Casos de uso

- Generacion de sprites para videojuegos 2D: el LoRA produce sprites de 32x32 de Lucy en cuerpo entero con vista frontal o trasera, listos para usar como assets de personaje jugable o NPC en motores como Godot o Unity.
- Creacion de retratos para dialogos: la generacion de retratos de cabeza y hombros con vistas de tres cuartos permite crear avatares consistentes para cajas de dialogo o interfaces de personaje.
- Prototipado rapido de personajes para game jams: al ejecutarse en 1,0-1,4 GB de GPU y requerir solo un prompt, permite iterar variantes de atuendo y pose en minutos durante la fase de diseno.
- Edicion visual de vestuario: manteniendo la cara y el pelo del personaje, se pueden probar atuendos nuevos (por ejemplo, un impermeable amarillo con botas marrones) sin reentrenar, util para explorar disenos alternativos.
- Creacion de hojas de sprites para animacion: combinando las vistas frontal, trasera y tres cuartos con poses como caminar, se pueden componer hojas de referencia para animadores pixel art.
- Contenido de fans y publicaciones: generacion de ilustraciones pixel art del personaje para blogs, redes o wikis, siempre respetando los derechos del personaje descritos en la model card.
- Integracion en pipelines ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el adaptador puede encadenarse en flujos de trabajo automatizados de generacion de assets por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0-1,4 GB de memoria GPU usando el text encoder Solstice Prism 60M (`--text-encoder prism-60m`); el text encoder por defecto esta restringido (gated) y no se especifica su consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no se detallan modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, dado el requisito de 1,0-1,4 GB de VRAM, es compatible con GPU de consumo modernas e incluso con GPU integradas con suficiente memoria.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y ComfyUI mediante Pixel Art Nodes (nodo LoRA).
- Latencia y throughput estimados: no disponibles.
- Tamanio del repositorio del adaptador: 0,1 GB (ambos archivos de pesos incluidos).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Lucy LoRA (este) | LoRA sobre difusion 62M para pixel art | Adaptador rank 6 (base de 62M) | No aplica (text-to-image) | Apache 2.0 (pesos) | Hugging Face: ThalisAI/solstice-lucy-lora |
| Solstice 62M pixel art | Modelo base de difusion text-to-image | 62M | No aplica | No disponible en la informacion | Hugging Face: ThalisAI/solstice-62m-pixel-art |
| Otros LoRA para Solstice 62M | Adaptadores de personaje/estilo | No disponible | No aplica | No disponible | Listados en Hugging Face con base_model:adapter:ThalisAI/solstice-62m-pixel-art |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables fuera del ecosistema Solstice en la informacion proporcionada.

## Limitaciones y advertencias

- Resolucion fija de 32x32 pixeles: el modelo esta disenado para sprites de pixel art; no es adecuado para imagenes de alta resolucion.
- Sesgos: no se documentan sesgos conocidos, pero el modelo se entrena con datos sinteticos de un unico personaje, por lo que su generalizacion fuera de ese personaje es limitada.
- Riesgo de alucinacion visual: al tomar la ropa del prompt, las prendas descritas pueden generarse de forma imprecisa o inconsistente; el autor indica que funciona mejor nombrando el atuendo con descripciones de las prendas de entrenamiento.
- Compatibilidad de pesos: los archivos actuales solo encajan con los pesos d62-1224 (1.0); la carpeta `d62-1211/` es exclusiva de la version beta.
- Efecto amplificado en variantes Turbo: el autor advierte que en los modelos Turbo el efecto puede ser mas fuerte y recomienda bajar la fuerza del LoRA si se sobrepasa.
- Encuadre: las palabras clave de proporciones no deben usarse en retratos, ya que estos se entrenaron sin palabra clave.
- Restricciones de licencia: los pesos son Apache 2.0, pero los derechos sobre el personaje Lucy (Cyberpunk: Edgerunners) se remiten a la seccion Sources and rights de la model card; el uso comercial del personaje puede estar sujeto a derechos de terceros.
- Dependencia de un text encoder restringido (gated) en la configuracion por defecto; para evitar la descarga restringida hay que usar Solstice Prism 60M.
- Prompts: los ejemplos y la documentacion estan en ingles; no se documenta soporte multilingue.
- Repositorio con 0 descargas en el momento de la consulta: ecosistema muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-lucy-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lucy
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
