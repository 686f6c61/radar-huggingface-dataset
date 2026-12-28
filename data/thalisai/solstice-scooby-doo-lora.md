# ThalisAI/solstice-scooby-doo-lora

## Resumen

Solstice Scooby-Doo LoRA es un adaptador de bajo rango (LoRA) para el modelo generativo de pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es incorporar seis identidades concretas de la franquicia Scooby-Doo —Shaggy Rogers, Velma Dinkley, Daphne Blake, Fred Jones, Scooby-Doo y la Mystery Machine— a la generacion de sprites de 32x32 pixeles, manteniendo rostro, pelo y constitucion del personaje mientras el prompt controla la ropa, el encuadre y la vista.

El adaptador resuelve un problema muy especifico: el modelo base no conoce a estos personajes y produce resultados genericos ante sus nombres. Con el LoRA activado a fuerza 1.0, cada uno de los seis nombres funciona como disparador y genera el personaje correspondiente. Es relevante para flujos de trabajo de pixel art y videojuegos retro, donde se necesita consistencia de personaje entre distintas poses y vistas sin reentrenar el modelo completo.

El modelo pesa 0,90 millones de parametros (rank 6), se distribuye en safetensors y esta publicado bajo licencia Apache 2.0 para los pesos. El repositorio ocupa 0,1 GB y la version actual es d62-1224 (2026-12-27), compatible con Solstice 62M 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 6) sobre el modelo de difusion Solstice 62M |
| Parametros totales | 0,90M parametros (solo el adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 (ambos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); derechos de personajes sujetos a la seccion Sources and rights |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 6 con 0,90 millones de parametros, disenado para acoplarse a las capas del modelo base Solstice 62M en su release d62-1224 (1.0), de tipo Regular. El adaptador se entrega en dos variantes: `scooby-doo.safetensors` en fp32 (el mismo formato que los LoRA propios del release) y `scooby-doo.bf16.safetensors` en bf16, con la mitad de tamano.

El entrenamiento se realizo sobre sprites sinteticos. Cada uno de los cuatro personajes humanos cuenta con su atuendo clasico y tres adicionales (por ejemplo, la camiseta roja, el impermeable amarillo y el delantal de chef de Shaggy; el abrigo de trinchera, la bata de laboratorio y el pijama de Velma). Los personajes cubren vistas frontal, tres cuartos, lateral y trasera, tanto en cuerpo completo como en retrato de cabeza y hombros; Scooby-Doo incluye posiciones de pie, corriendo, sentado y primeros planos; la furgoneta Mystery Machine aparece aparcada y en movimiento desde ocho direcciones. La mitad de cada lote de entrenamiento consiste en sprites ordinarios generados por el propio modelo base 1.0, lo que reduce la deriva del adaptador sobre prompts no relacionados.

## Capacidades

- Generacion text-to-image de sprites de pixel art en formato 32x32 pixeles.
- Seis disparadores de identidad por nombre: `Shaggy Rogers`, `Velma Dinkley`, `Daphne Blake`, `Fred Jones`, `Scooby-Doo` y `the Mystery Machine`.
- Control de atuendo mediante prompt: funciona con ropa no vista en entrenamiento (esmoquin negro para Shaggy, impermeable verde para Velma, vestido de noche rojo para Daphne, traje gris para Fred), salvo en Scooby-Doo, que ignora atuendos como una capa roja y mantiene su collar habitual.
- Control de encuadre y vista: cuerpo completo, retrato de cabeza y hombros, vistas frontal, tres cuartos, lateral y trasera.
- Acciones limitadas en los personajes humanos (entrenados solo de pie y en retrato); Scooby-Doo responde a "running" y "sitting".
- Ajuste de fuerza del adaptador: 1.0 es el valor de referencia; 0.5 ya resulta reconocible pero menos limpio. En los modelos Turbo el efecto puede ser mas intenso y conviene bajar la fuerza.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Sin capacidades de tool calling, agentes, vision ni audio: es un adaptador de generacion de imagen.

## Casos de uso

- Creacion de sprites para videojuegos retro o fan games: el LoRA genera sprites 32x32 consistentes de los seis personajes en distintas vistas y encuadres, reduciendo el trabajo manual de pixelado.
- Generacion de conjuntos de sprites con ropa personalizada: se puede pedir a un personaje con atuendos arbitrarios (esmoquin, impermeable, vestido de noche) manteniendo su identidad facial y su pelo, lo que permite variantes tematicas sin reentrenar.
- Prototipado rapido de assets para juegos de misterio o aventuras conversacionales: la Mystery Machine en ocho direcciones y dos estados (aparcada y en movimiento) cubre los requisitos tipicos de sprites direccionales de vehiculos.
- Produccion de retratos para interfaces o dialogos: los retratos de cabeza y hombros de los cuatro personajes humanos son utiles como avatares o cuadros de dialogo en juegos narrativos.
- Flujos de trabajo en ComfyUI para artistas de pixel art: el adaptador se carga con el nodo LoRA de Pixel Art Nodes y se combina con el modelo base para iterar sobre prompts y semillas.
- Explotacion pedagogica y de investigacion sobre LoRA multi-identidad: un unico adaptador de 0,90M de parametros que mantiene seis identidades distintas en pruebas con semilla fija sirve como caso de estudio de capacidad de adaptadores de bajo rango.
- Generacion de material derivado para proyectos no comerciales o bajo el paraguas de Apache 2.0, siempre que se respeten los derechos de los personajes de la franquicia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA anade un consumo minimo (0,90M de parametros). El repo ocupa 0,1 GB. Con el text encoder por defecto (gated) el consumo no esta detallado; usando `--text-encoder prism-60m` (Solstice Prism 60M) la ejecucion completa cabe en 1,0 a 1,4 GB de GPU.
- GPU recomendadas: no disponible de forma especifica. Por el perfil de memoria (1,0-1,4 GB), cualquier GPU consumer con al menos 2 GB de VRAM deberia ser suficiente, aunque el autor no publica una lista de modelos concretos.
- Cabe en GPU consumer: si, con margen amplio segun la estimacion de 1,0-1,4 GB con el text encoder Prism 60M.
- Opciones de despliegue: script `generate.py` del repo de Solstice 62M; integracion con ComfyUI via Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican al tratarse de un modelo de generacion de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros del adaptador | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThalisAI/solstice-scooby-doo-lora | 0,90M (LoRA rank 6) | No disponible | Sin benchmarks publicados | Apache 2.0 (pesos) | Hugging Face, 0 descargas, 0 likes |
| ThalisAI/solstice-62m-pixel-art (modelo base) | Modelo completo de 62M | No disponible | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |
| Otros LoRA para Solstice 62M | No disponible | No disponible | Sin benchmarks publicados | No disponible | Listados en Hugging Face bajo el filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

No se conocen modelos comparables de otros autores en la informacion proporcionada; se trata de un adaptador muy especifico ligado a un modelo base concreto.

## Limitaciones y advertencias

- Deriva sobre prompts no relacionados: cuando ninguno de los seis nombres aparece, los prompts ordinarios cambian ligeramente (pixeles sueltos y cierto parecido con la pandilla en prompts cercanos a ellos). Para obtener el sprite exacto del modelo base conviene descargar el LoRA.
- Las acciones son debiles en los personajes humanos: fueron entrenados solo de pie y en retrato; peticiones como "eating a tall sandwich" producen un buen Shaggy pero sin sandwich.
- Scooby-Doo ignora atuendos no entrenados: pedirle una capa roja devuelve su collar habitual con una fina franja roja detras.
- Resultados dependientes de la semilla: la direccion y el encuadre varian de una semilla a otra, como en cualquier prompt.
- Compatibilidad restringida: los archivos de la raiz solo funcionan con los pesos d62-1224 (1.0); los de `d62-1211/` corresponden a la beta.
- En los modelos Turbo el efecto puede ser mas fuerte de lo deseado y hay que reducir la fuerza del adaptador.
- Restricciones legales sobre los personajes: la licencia Apache 2.0 cubre los pesos, pero los derechos de Scooby-Doo y sus personajes se rigen por la seccion Sources and rights de la model card; el uso comercial de las imagenes generadas puede estar limitado por derechos de propiedad intelectual ajenos al autor del LoRA.
- Riesgo de alucinacion de rasgos: el adaptador puede mezclar elementos de distintos personajes en prompts ambiguos o con fuerza baja (0.5), donde el resultado es reconocible pero menos limpio.
- El text encoder por defecto es gated; sin acceso hay que recurrir a `--text-encoder prism-60m`.
- Sin datos publicados de benchmarks, idiomas ni latencia; la evaluacion de calidad se limita a los ejemplos visuales de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-scooby-doo-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=scooby-doo
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
