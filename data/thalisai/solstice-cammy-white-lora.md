# ThalisAI/solstice-cammy-white-lora

## Resumen

Solstice Cammy White LoRA es un adaptador LoRA de bajo rango para generacion de imagenes de pixel art, desarrollado por ThalisAI sobre su modelo base Solstice 62M Pixel Art. El adaptador permite generar sprites y bustos de 32×32 pixeles del personaje Cammy White en multiples atuendos, proporciones y encuadres, manteniendo coherencia visual entre vistas frontales, traseras y de busto.

El modelo resuelve un problema concreto: la generacion fiable de un personaje especifico con atributos consistentes (trenzas rubias, leotardo verde, boina roja) dentro de un pipeline de difusion de pixel art de bajo coste computacional. Al estar construido sobre un modelo base de 62 millones de parametros, el adaptador es extremadamente ligero y puede ejecutarse en hardware modesto.

Su relevancia actual radica en que demuestra un flujo de trabajo completo de ajuste fino con LoRA sobre modelos de difusion pequenos: entrenamiento con preservacion previa, evaluacion de deriva sobre prompts no relacionados y compatibilidad con multiples codificadores de texto (Prism 60M, Prism 140M y T5Gemma 2B). La licencia Apache 2.0 facilita su uso comercial y su estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | No disponible (el adaptador usa rango 16 y alpha 16 sobre capas de atencion y MLP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (los prompts se proporcionan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atencion y MLP (bloques `all`) del modelo base Solstice 62M Pixel Art, un modelo de difusion text-to-image de 62 millones de parametros orientado a pixel art. Se publica con el rango completo entrenado. El adaptador es compatible tanto con la variante Regular como con Turbo del modelo base, y funciona con tres codificadores de texto distintos: Prism 60M, Prism 140M y T5Gemma 2B.

El entrenamiento se realizo sobre sprites sinteticos generados con Krea 2 (cuerpo completo, cintura arriba, busto y retrato), reservando aproximadamente una de cada diez muestras para validacion. Se aplico un 50% de preservacion previa usando dibujos del propio modelo base para las mismas leyendas sin el nombre del personaje, con el fin de reducir la deriva sobre prompts no relacionados. La optimizacion uso AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), tamano de lote 16 y aumento de datos por espejo horizontal. Cada leyenda de entrenamiento fue codificada por uno de los tres codificadores de texto de forma aleatoria: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para el otro cuarto.

La version publicada corresponde al paso 4.000 de una ejecucion de 5.000 pasos. La perdida de validacion descendio de 0,1576 a 0,1125 (minimo de 0,1097 en el paso 5.000). Sobre 256 sprites ordinarios retenidos generados por el modelo base 1.0 sin el nombre del personaje, la perdida cambio un +4,3% respecto al base, dentro del umbral aceptable del 5% para medir deriva.

## Capacidades

- Generacion de sprites de pixel art de 32×32 pixeles del personaje Cammy White en cuerpo completo, cintura arriba, busto y retrato.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza mas grande y cuerpo mas corto) y `film proportions` (figura mas estilizada).
- Control de encuadre mediante terminos como `portrait`, `bust`, `waist-up` y `full body`.
- Generacion de multiples atuendos: leotardo verde con o sin boina y guantes rojos, top azul, chaqueta azul, mono verde, mono azul, chaqueta azul y roja, y atuendos no vistos en entrenamiento como un impermeable amarillo.
- Vistas frontales y traseras con coherencia del personaje (las trenzas rubias aparecen en todas las vistas traseras).
- Compatibilidad con los modos Regular y Turbo del modelo base.
- Compatibilidad con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo text-to-image.

## Casos de uso

- Generacion de sprites para videojuegos 2D: el adaptador produce sprites de 32×32 con vistas frontales y traseras coherentes, adecuados para personajes jugables en juegos de accion o lucha con estetica retro.
- Creacion de hojas de personaje para prototipado: permite generar el mismo personaje en varios atuendos y encuadres con prompts controlados, acelerando la exploracion de diseno antes de la produccion final.
- Ilustracion de avatares y retratos pixel art: con los encuadres `portrait` y `bust` se obtienen retratos de 32×32 para foros, perfiles o interfaces de usuario con estetica retro.
- Produccion de assets para mods y juegos indie: al ser un LoRA ligero sobre un modelo de 62M, puede integrarse en pipelines de generacion masiva de assets en hardware consumer, reduciendo costes frente a modelos de difusion de miles de millones de parametros.
- Demostracion de flujos de ajuste fino con LoRA: el repositorio incluye configuracion de entrenamiento, metricas de deriva y comparativas con el modelo base, lo que lo convierte en un caso de estudio reproducible para investigadores que trabajan con modelos de difusion pequenos.
- Generacion de variantes de vestuario para narrativa visual: el modelo responde a atuendos no vistos durante el entrenamiento (como un impermeable amarillo), lo que permite ilustrar escenas con cambios de ropa sin reentrenar.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes: permite a artistas tecnicos encadenar el adaptador con el modelo base y los codificadores de texto dentro de un grafo visual de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos cuantitativos proporcionados son las metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Paso publicado | 4.000 de 5.000 |
| Rango y alpha del LoRA | 16 y 16 (rango completo entrenado) |
| Codificadores de texto en entrenamiento | T5Gemma 2B (50%), Prism 60M (25%), Prism 140M (25%) |
| Tasa de aprendizaje y lote | 2e-4, lote 16 |
| Imagenes previas | 0,5 de cada lote |
| Perdida de validacion | 0,1576 → 0,1125 (minimo 0,1097 en el paso 5.000) |
| Deriva sobre 256 sprites retenidos | +4,3% frente al base (umbral aceptable: <5%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un LoRA sobre un modelo de difusion de 62M de parametros, la huella es muy reducida y cabe en GPUs consumer de gama baja y media.
- GPU recomendadas: no se especifican modelos concretos; por el tamano del modelo base, cualquier GPU consumer con al menos 4-6 GB de VRAM deberia ser suficiente, aunque no se confirma en la documentacion.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de gama media y baja, dado el tamano del modelo base (62M) y el formato bf16 del adaptador.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Latencia y throughput estimados: no disponibles. La model card menciona que el modo Turbo usa 20 pasos de muestreo y que el modo Regular con T5Gemma 2B es mas lento, pero no proporciona cifras de latencia ni throughput.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (LoRA de personaje sobre modelo de difusion de pixel art de ~62M). Como referencia interna, el propio autor publica el modelo base sin adaptador:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Cammy White LoRA | LoRA rango 16 sobre base de 62M | No aplica (text-to-image) | Sin benchmarks publicados; deriva +4,3% frente al base | Apache 2.0 | Hugging Face (0 descargas, 19 likes) |
| Solstice 62M Pixel Art (base) | 62M | No aplica (text-to-image) | Modelo base de referencia | No disponible en la informacion | Hugging Face |
| Prism 60M / Prism 140M | 60M / 140M | No aplica | Codificadores de texto compatibles, no comparables como generadores | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse sobre sprites sinteticos de Krea 2, la estetica y la representacion del personaje estan condicionadas por la distribucion de ese generador.
- Riesgo de alucinacion: como modelo de difusion, puede generar detalles inconsistentes en vistas traseras o atuendos no vistos; la model card indica que la mayoria de vistas traseras muestran las trenzas sobre una espalda real, pero no todas.
- Limitaciones de contexto o idioma: los prompts estan documentados en ingles y no se declaran idiomas soportados; no hay garantia de que prompts en castellano funcionen igual.
- Deriva sobre prompts no relacionados: aunque la preservacion previa limita el efecto, la model card documenta cambios en prompts sin el nombre del personaje (el caballero pierde la pluma roja y una manzana pierde los destellos), lo que indica cierta interferencia del adaptador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el personaje Cammy White es propiedad intelectual de Capcom; la licencia del adaptador no cubre los derechos sobre el personaje, lo que supone un riesgo legal para uso comercial.
- Caveats para produccion: el adaptador se publica en el paso 4.000 de 5.000, no en el minimo de perdida de validacion (paso 5.000); el modo Regular con T5Gemma 2B es mas lento y el codificador T5Gemma 2B es una descarga con acceso restringido (gated).
- El repositorio figura con 0,0 GB de tamano y 0 descargas, lo que sugiere que los pesos pueden no estar disponibles o el repositorio es muy reciente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-cammy-white-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=cammy-white
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
