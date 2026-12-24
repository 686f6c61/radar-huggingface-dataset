# ThalisAI/solstice-square-frame-lora

## Resumen

Solstice Square Frame LoRA es un adaptador de estilo de bajo rango (rank 16) para el modelo de generacion de imagenes Solstice 62M en su variante de pixel art. Lo desarrolla ThalisAI (thalismind) y se publica bajo licencia Apache 2.0. Su funcion es convertir cualquier sprite generado en un icono de objeto sobre una baldosa cuadrada oscura con un marco claro de dos pixeles, como una ranura de inventario, sin modificar los colores del sujeto.

El adaptador se activa anteponiendo el texto disparador `square frame` a la descripcion del sujeto. Segun la model card, el efecto funciona como un interruptor: apenas se aprecia a fuerza 0.5, a 0.75 se enmarcan 12 de 16 sujetos y a 1.0 los 16 en dos semillas distintas. Esta pensado para generar sets de iconos coherentes en pipelines de videojuego.

El modelo base, Solstice 62M, es un modelo de difusion de 62 millones de parametros orientado a pixel art de 32 px. La LoRA anade solo 2,5 millones de parametros entrenados y no necesita un texto codificador grande: con Solstice Prism 60M la inferencia completa cabe en 1,0 a 1,4 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre modelo de difusion de pixel art Solstice 62M; se aplica a todas las capas lineales de atencion y MLP y a las capas de pixeles |
| Parametros totales | 2,5 M (solo el adaptador LoRA) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen); resolucion nativa de 32 px |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`square-frame.safetensors` en fp32 y `square-frame.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 16 aplicada a todas las proyecciones lineales de atencion y MLP del modelo base, ademas de a sus capas de pixeles. Se entrena con AdamW a tasa 2e-4, tamano de lote 16, 750 pasos, espejado horizontal activado y una receta que mezcla el conjunto objetivo con un conjunto previo. El resultado se publica como la instantanea de 750 pasos de una ejecucion de 1.500 pasos y solo es compatible con los pesos d62-1211 del modelo base.

Los datos de entrenamiento se generaron a partir de sprites del propio modelo base: 253 sujetos dibujados desde descripciones simples, de los cuales 95 cabian en 26x26 pixeles. A esos 95 se les anadio la baldosa con marco mediante una edicion exacta de imagen, sin reescalar, y se entrenaron con el texto disparador delante de la descripcion. La mitad de cada lote es el conjunto previo (los mismos sprites sin marco y sin disparador) para preservar el comportamiento del modelo base. Se reservaron 10 pares para validacion y ninguno de los 16 sujetos de las imagenes de muestra esta en el conjunto. La perdida de validacion bajaba de 0,2020 en el modelo base a 0,0598 en el paso 750 y 0,0554 en el 1.500; se eligio el de 750 pasos porque altera menos las indicaciones sin disparador.

## Capacidades

- Generacion de sprites e iconos de pixel art de 32 px sobre baldosa cuadrada con marco, activada por `square frame`.
- Estilo de icono de inventario: solo existe un diseno de marco y un color de fondo (baldosa oscura, marco claro).
- Reencuadre automatico de sujetos grandes: el arbol, el caballero y el mago se redibujan unos pixeles mas pequenos para caber en la baldosa, aunque el entrenamiento solo tenia sprites pequenos.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza).
- Carga y descarga dinamica: las indicaciones sin `square frame` apenas se modifican, por lo que el adaptador puede dejarse cargado mientras se generan otros sprites.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No incluye texto disparador generico de calidad: `generate.py` ya antepone `pixel art, 32px, `.

## Casos de uso

- Sets de iconos de inventario para videojuegos: anteponiendo `square frame` a cada descripcion se obtienen iconos coherentes en fondo y marco, listos para una hoja de sprites de interfaz.
- Prototipado rapido de arte para RPG o roguelike: genera decenas de objetos (botas, setas, sillas) con el mismo marco sin trabajo manual de postprocesado.
- Generacion de catalogos de objetos para tiendas dentro del juego: la baldosa opaca evita transparencias y permite recortar por posicion fija.
- Creacion de conjuntos de datos sinteticos etiquetados para entrenar clasificadores de objetos pixel art, aprovechando la consistencia de encuadre.
- Tests de regresion visual en pipelines de arte procedural: la Escala de fuerza 1.0 actua como interruptor determinista.
- Flujos de trabajo en ComfyUI para artistas: el adaptador se conecta en un grafo y se desactiva quitando el texto disparador, compatible con el modelo Turbo para iteraciones rapidas.
- Generacion de assets para mods de juegos con PC de consumo: el pipeline completo, con el codificador Prism 60M, cabe en 1,0-1,4 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son de validacion: la perdida de validacion cae de 0,2020 (modelo base) a 0,0598 a 750 pasos y 0,0554 a 1.500 pasos sobre los 10 pares reservados; a fuerza 0.75 se enmarcan 12 de 16 sujetos y a 1.0 los 16, en las semillas 42 y 43.

## Requisitos de hardware

- VRAM para inferencia: entre 1,0 y 1,4 GB de GPU con el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`); el codificador por defecto es de acceso restringido (gated) y no se especifica su requisito de memoria.
- Cabe holgadamente en cualquier GPU de consumo actual (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB y superiores) y en GPUs de entorno grafico integrado con suficiente memoria compartida; no hay datos de modelos concretos probados.
- Opciones de despliegue: script oficial `generate.py` con PyTorch y safetensors; nodo LoRA de Pixel Art Nodes en ComfyUI. No constan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Muestreo recomendado en la model card: 30 pasos de Heun, guia 4.0, semillas 42 y 43.
- Latencia y rendimiento: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Solstice Square Frame LoRA | 2,5 M de adaptador (base 62 M) | LoRA de icono cuadrado | Apache 2.0 | Hugging Face, ComfyUI | Un unico diseno de marco, fondo opaco |
| Solstice 62M (base) | 62 M | Difusion pixel art 32 px | Apache 2.0 (segun la ficha del adaptador) | Hugging Face | Responde a `square frame` sin efecto |
| Otras LoRA de Solstice 62M | Variable | LoRAs de estilo | Apache 2.0 | Listadas en el LoRA Atlas | Mismo formato rank 16 y pesos d62-1211 |

No se disponen de datos comparativos de otros modelos de pixel art ajenos a la familia Solstice.

## Limitaciones y advertencias

- Solo es compatible con los pesos d62-1211 del modelo base; la model card indica que la LoRA encaja unicamente con esos pesos.
- La baldosa es opaca: el sprite pierde el fondo transparente, lo que complica integrarlo sobre otras superficies.
- Existe un unico diseno de marco y un unico color de fondo; no se puede personalizar.
- El efecto actua como interruptor: a 0.5 no hace nada y a 0.75 enmarca solo parte de los sujetos. En el modelo Turbo el efecto puede sobreactuar.
- Sujetos que no caben en 26x26 px no estaban en entrenamiento; se redibujan mas pequenos, con cambios de detalle no controlados.
- El codificador de texto por defecto esta restringido (gated); hay que usar Solstice Prism 60M como alternativa.
- El adaptador se publico con 0 descargas y 0 me gusta en el momento de la consulta; no hay adopcion verificada.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificacion con las obligaciones habituales de atribucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-square-frame-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=square-frame
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Fichero de configuracion de entrenamiento: `train-config.json` dentro del repositorio
