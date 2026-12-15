# ThalisAI/solstice-film-lora

## Resumen

Solstice Film LoRA es un adaptador de estilo (LoRA) de rango 16 desarrollado por ThalisAI (thalismind) para el modelo generativo de pixel art Solstice 62M. Su funcion consiste en aplicar un desplazamiento de paleta que imita el aspecto de una pelicula de dos colores: los rojos viran a salmon, los azules a gris-verde, los amarillos a melocoton palido y los verdes a oliva, manteniendo intactas las formas, poses y contornos del modelo base. El adaptador pesa 2,5 millones de parametros en fp32 y se distribuye en un unico fichero `film.safetensors`.

El modelo resuelve un problema muy concreto: conseguir un look cromatico retro coherente en sprites pixel art sin redibujar la imagen. Se activa anteponiendo la frase `orange and teal film` al prompt; sin esa frase, el LoRA apenas altera las generaciones, por lo que puede permanecer cargado mientras se producen otros sprites. Es relevante para flujos de generacion de assets 2D en lote, donde la consistencia de paleta entre cientos de sprites es tan importante como la forma.

El adaptador esta entrenado exclusivamente para los pesos d62-1211 del modelo base Solstice 62M (version Regular), y funciona tambien sobre las variantes Turbo con un efecto potencialmente mas intenso. La licencia es Apache 2.0 y el repo ocupa 0,0 GB segun los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 millones (adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`film.safetensors`, fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo subyacente, Solstice 62M, es un modelo text-to-image de 62 millones de parametros orientado a pixel art de 32 px; el LoRA no modifica su arquitectura, sino que introduce matrices de bajo rango que desplazan la salida cromatica.

El entrenamiento utilizo 239 pares de imagenes generadas por el propio modelo base: cada sprite original se copio con sus colores remapeados a dos tintas (un rojo-naranja y un verde-azulado), imitando el proceso de pelicula de dos colores. El LoRA se entreno sobre el sprite recoloreado bajo el caption original precedido del trigger `orange and teal film`, de modo que el trigger aprende a sobrescribir las palabras de color del caption. Como conjunto previo (prior set) se usaron los 239 sprites originales sin trigger, y la mitad de cada batch correspondio a ese conjunto para preservar el comportamiento del modelo base. Se reservaron 24 pares para validacion y ninguno de los 16 sujetos de las imagenes de muestra pertenece al conjunto de entrenamiento.

La receta emplea AdamW con learning rate 2e-4, batch de 16, 1.500 pasos y mirroring activado. Se guardo un checkpoint cada 250 pasos; la perdida de validacion bajo de 0,1231 (modelo base) a 0,1117 en el paso 750 y a 0,1079 en el paso 1.500. La version publicada es la de 1.500 pasos. Las muestras se generaron con 30 pasos de Heun, guidance 4.0 y semillas 42 y 43.

## Capacidades

- Aplicacion de un desplazamiento de paleta coherente de dos colores (rojo-naranja y verde-azulado) sobre sprites pixel art.
- Control de intensidad del efecto mediante el parametro de fuerza del LoRA (0,25 a 1,0 en las muestras publicadas).
- Activacion selectiva mediante el trigger `orange and teal film`; los prompts sin trigger quedan practicamente inalterados.
- Preservacion de contornos, poses y sombreado del modelo base: es un cambio de paleta, no un redibujado.
- Comportamiento gradual: a fuerza 0,5 se obtiene un efecto semitransparente y a 1,0 la paleta completa de dos colores.
- Los sujetos neutros (espadas de acero, calaveras, teteras blancas) apenas cambian incluso a fuerza 1,0.
- Compatibilidad con el modelo base Solstice 62M Regular y con las variantes Turbo.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de capacidades de texto, codigo, razonamiento, tool calling, agentes, vision ni audio: es un adaptador de generacion de imagen.

## Casos de uso

- Generacion de sprites con estetica de cine retro: anteponiendo `orange and teal film` al caption se obtienen assets 2D con una paleta de dos tintas consistente, adecuada para juegos con direccion artistica de epoca.
- Produccion de assets en lote con paleta unificada: al mantenerse cargado el LoRA y activarse solo con el trigger, se pueden generar cientos de sprites de un mismo juego alternando entre estilo film y estilo base sin recargar el adaptador.
- Prototipado rapido de variantes cromaticas: con fuerza 0,5 se obtiene una version semitransparente del efecto, util para comparar direcciones artisticas antes de fijar la paleta definitiva.
- Integracion en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros LoRA de material o estilo del mismo modelo base dentro de un grafo de generacion.
- Generacion de sprites para juegos con limitacion de paleta: el desplazamiento a dos tintas reduce la variedad cromatica, lo que encaja con consolas o motores que imponen restricciones de color.
- Creacion de hojas de personajes y objetos coherentes: al conservar formas y sombreado del modelo base, el adaptador permite recolorear conjuntos de sprites manteniendo la consistencia de contorno y pose entre ellos.
- Experimentacion con estilos de pelicula: el trigger puede combinarse con captions descriptivos para explorar variantes de look sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta la evolucion de la perdida de validacion durante el entrenamiento:

| Checkpoint | Perdida de validacion |
|---|---|
| Modelo base | 0,1231 |
| Paso 750 | 0,1117 |
| Paso 1.500 | 0,1079 |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU si se usa el text encoder `prism-60m` (Solstice Prism 60M) en lugar del encoder por defecto, que es gated.
- El adaptador LoRA en si ocupa 2,5 millones de parametros en fp32, un tamano despreciable frente al modelo base.
- GPU recomendadas: no disponible; por el rango de memoria indicado (1,0 a 1,4 GB) cabe en cualquier GPU consumer moderna, aunque el autor no especifica modelos concretos.
- Cabe en GPU consumer: si, segun el rango de memoria indicado por el autor.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M y nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponible. Las muestras se generaron con 30 pasos de Heun y guidance 4.0.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de estilo para modelos text-to-image de pixel art). Como referencia interna del propio ecosistema, el autor menciona otros LoRA de material para Solstice 62M, pero sin datos de rendimiento ni especificaciones que permitan una comparativa.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 de Solstice 62M; no funciona con otras versiones del modelo base.
- Sobre las variantes Turbo el efecto puede ser mas fuerte de lo esperado y requerir reducir la fuerza del adaptador.
- Es un cambio de paleta, no un redibujado: no altera formas, poses ni composicion, por lo que no sirve para modificar la estructura de la imagen.
- Los sujetos neutros apenas se ven afectados, lo que puede decepcionar si se espera un cambio visible en objetos sin color.
- El modelo base lee el trigger de forma literal cuando se usa sin el LoRA, anadiendo pintura naranja y verde-azulada a algunos sujetos; esto puede confundir en pruebas comparativas.
- El adaptador se distribuye en fp32; no se documentan versiones cuantizadas.
- El text encoder por defecto es gated, lo que anade un paso de autorizacion en el flujo de descarga; la alternativa `prism-60m` evita esa dependencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Solstice 62M, que no se detallan en la informacion disponible.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni comportamiento multilingue, ya que el adaptador no procesa lenguaje de forma autonoma.
- El repositorio figura con 0 descargas y 0 likes en Hugging Face, por lo que no existe validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-film-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio GitHub del autor: https://github.com/thalismind
- Nodos ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
