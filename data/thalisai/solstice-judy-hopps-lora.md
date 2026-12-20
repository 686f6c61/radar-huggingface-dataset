# ThalisAI/solstice-judy-hopps-lora

## Resumen

Solstice Judy Hopps LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art, desarrollado por ThalisAI. Se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art (62 millones de parametros) y anade la capacidad de generar sprites y retratos de 32x32 del personaje Judy Hopps, de la pelicula Zootopia de Disney, en varios atuendos y vistas.

El adaptador resuelve un problema muy concreto: fijar la identidad visual de un personaje concreto (orejas largas, hocico blanco, paleta de colores) dentro de un modelo de pixel art pequeno, de modo que el personaje se mantenga reconocible entre prompts, semillas y atuendos. Al ser un LoRA sobre un modelo de 62M, el coste de almacenamiento e inferencia es minimo en comparacion con modelos de difusion de miles de millones de parametros.

Es relevante porque demuestra un flujo de trabajo de adaptacion de personajes sobre modelos pequenos especializados en pixel art, con pesos en safetensors, entrenamiento documentado (rango 16, 50% de preservacion previa) y licencia Apache 2.0 sobre los pesos del adaptador. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image de pixel art |
| Parametros totales | No disponible (adaptador LoRA; modelo base de 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | fp32 y bf16 (ficheros `judy-hopps.safetensors` y `judy-hopps.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M. Se entreno sobre sprites sinteticos de Krea 2 (cuerpo completo y retratos), con un conjunto reservado para validacion. La configuracion incluye un 50% de preservacion previa (prior preservation) para reducir el olvido de las capacidades originales del modelo base.

El entrenamiento se detuvo en el paso 1.750 de 2.000. La perdida de validacion evoluciono de 0.1784 a 0.0879. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3.77% respecto al modelo base; segun el autor, esta metrica mide deriva (drift) y no parecido. El adaptador funciona tanto con el modo Regular (normal) como con Turbo, y la fuerza recomendada de partida es 1.0, colocando "Judy Hopps" al inicio del prompt.

## Capacidades

- Generacion de imagenes text-to-image de pixel art a 32x32 (sprites y retratos).
- Representacion consistente del personaje Judy Hopps: orejas largas y hocico blanco se mantienen entre atuendos.
- Seis atuendos definidos por prompt: uniforme azul de policia con chaleco marino, mono naranja, camisa de cuadros rosa y vaqueros, impermeable amarillo, chaqueta de chandal verde y pantalon negro, y uniforme marino con botones dorados.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza mas grande, cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Control de vista: `front view`, `side view facing left`, `full body`, `standing`, `head-and-shoulders portrait`.
- Compatibilidad con seeds para reproducibilidad (los ejemplos usan seed 0 y seed 1).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vision; es exclusivamente un generador de imagenes.

## Casos de uso

- Prototipado rapido de sprites para videojuegos: generar variantes de un personaje en 32x32 con distintos atuendos y vistas para evaluar direccion de arte antes de encargar pixel art manual.
- Creacion de hojas de personaje (character sheets): combinar los seis atuendos y varias vistas con seeds fijas para producir una hoja coherente de referencia.
- Assets para juegos indie de bajo presupuesto: el modelo base de 62M y el LoRA permiten generar sprites en hardware modesto, sin depender de servicios en la nube.
- Generacion de retratos para dialogos o interfaces: usando la variante `head-and-shoulders portrait` del atuendo correspondiente.
- Experimentacion con preservacion previa en LoRA: el repositorio documenta configuracion, pasos y deriva, lo que lo hace util como caso de estudio para quien entrena adaptadores de personajes sobre modelos pequenos.
- Integracion en flujos ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, encadenando el modelo base con el adaptador para generar lotes de sprites de forma automatizada.
- Exploracion de embeddings y prompts: los atlas de LoRA y de embeddings enlazados por el autor permiten inspeccionar como responde el modelo a variaciones de prompt y peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de validacion de 0.1784 a 0.0879 entre el paso inicial y el 1.750, y un incremento de perdida del +3.77% sobre 256 sprites sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 62M con adaptador LoRA, la huella deberia ser muy reducida (del orden de cientos de MB a pocos GB segun resolucion y lote), pero no hay cifras publicadas.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la model card; por el tamano del modelo base es plausible, pero no se aportan datos.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base (PyTorch) y nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Judy Hopps LoRA | LoRA sobre text-to-image pixel art | Adaptador sobre base de 62M | No aplica | Apache 2.0 (adaptador) | Hugging Face |
| Solstice 62M pixel-art (base) | Text-to-image pixel art | 62M | No aplica | No disponible en esta ficha | Hugging Face |
| Krea 2 + pixel-art LoRA | Text-to-image (generacion de entrenamiento) | No disponible | No aplica | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada. La comparativa se limita a tipo de modelo, tamano y licencia.

## Limitaciones y advertencias

- El personaje Judy Hopps pertenece a Disney (Zootopia). El repositorio no esta afiliado ni respaldado por Disney, y la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, el nombre ni la imagen. Revisar las normas aplicables antes de cualquier uso, especialmente comercial.
- El autor advierte de que el rotulador de zanahoria (carrot pen) a menudo aparece como una zanahoria de tamano completo, y que un gesto de saludo puede convertirse en una pose estatica.
- Deriva del modelo base: +3.77% de cambio de perdida en 256 sprites sin el nombre del personaje; el autor indica que esta metrica mide deriva, no parecido.
- Entrenamiento sobre imagenes sinteticas generadas con Krea 2 y adaptadores de personaje de la comunidad; los pesos de esos adaptadores no se incluyen ni se fusionan en este LoRA, pero sus avisos de licencia aplican por separado.
- No hay datos publicados de sesgos, tasa de alucinacion visual ni evaluaciones cualitativas independientes.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB en el momento de la consulta; no hay evidencia de uso en produccion.
- El adaptador solo funciona con el modelo base Solstice 62M; no es portable a otros modelos de difusion sin reentrenamiento.
- Los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-judy-hopps-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=judy-hopps
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
