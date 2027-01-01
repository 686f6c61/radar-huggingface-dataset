# ThalisAI/solstice-black-widow-lora

## Resumen
Solstice Black Widow LoRA es un adaptador LoRA de bajo rango entrenado por ThalisAI sobre el modelo base ThalisAI/solstice-62m-pixel-art (Solstice 62M), un modelo de difusion de texto a imagen de 62 millones de parametros especializado en pixel art. El adaptador fija un personaje concreto (Black Widow, con pelo corto rizado rojo y traje negro con cinturon dorado) para generar sprites de 32x32 pixels y retratos/bustos en varios atuendos.

El modelo resuelve el problema de consistencia de personaje en generacion de pixel art: sin el adaptador, el modelo base no mantiene una identidad visual estable entre prompts. La LoRA esta entrenada con rango 16 y alpha 16 sobre capas de atencion y MLP, con un 50% de preservacion de prior para minimizar el arrastre sobre prompts no relacionados.

Es relevante porque demuestra un flujo completo y reproducible de personalizacion de modelos pequenos: adaptador de ~0.0 GB de repo (safetensors en fp32 y bf16), compatible con las variantes Regular y Turbo del modelo base y con tres codificadores de texto (Prism 60M, Prism 140M y T5Gemma 2B). No hay informacion sobre numero de tokens de entrenamiento ni sobre idiomas soportados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion texto-a-imagen Solstice 62M (rango 16, alpha 16, bloques `all` de atencion y MLP) |
| Parametros totales | No disponible el detalle del adaptador; el modelo base declara 62 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (texto-a-imagen); no disponible |
| Tipos de cuantizacion | Pesos publicados en fp32 y bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`black-widow.safetensors` en fp32 y `black-widow.bf16.safetensors` en bf16) |

Datos adicionales: pipeline `text-to-image`, tamano del repositorio 0.0 GB, creado el 2026-12-29 y actualizado el 2026-12-30, 11 likes y 0 descargas registradas.

## Arquitectura y entrenamiento
El adaptador se aplica sobre Solstice 62M, un modelo de difusion de texto a imagen orientado a pixel art con salida de 32x32 pixeles. La LoRA se entrena en rango 16 con alpha 16 sobre todas las capas (`all`) de atencion y MLP, y se publica con su rango completo de entrenamiento. Los datos de entrenamiento son sprites sinteticos de Krea 2 (cuerpo completo, waist-up, busto y retrato), con aproximadamente uno de cada diez ejemplos reservado para validacion.

El entrenamiento usa AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup y despues constante), batch de 16 y mirroring activado. Cada caption de entrenamiento fue codificada por uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para la otra cuarta parte. Se aplica un 50% de preservacion de prior, es decir, la mitad de cada lote contiene dibujos del propio modelo base con los captions de entrenamiento pero sin el nombre del personaje.

El archivo publicado corresponde al paso 2.500 de una ejecucion de 5.000. La perdida de validacion paso de 0,1467 a 0,1091, con minimo de 0,1061 en el paso 4.750. Sobre 256 sprites ordinarios retenidos generados por el modelo base a fuerza 1.0 sin el nombre del personaje, la perdida cambio un +3,2% respecto al base (umbral aceptable: menos de 5%), lo que mide deriva y no parecido.

## Capacidades
- Generacion de sprites de personaje en pixel art a 32x32 pixeles, en vistas frontal y trasera de juego y de pelicula, mas bustos.
- Consistencia de identidad: el pelo corto rizado rojo se mantiene en todos los atuendos, y las vistas traseras muestran el pelo sobre una espalda real.
- Control de proporciones: `game proportions` (cabeza mayor y cuerpo mas corto), `film proportions` (figura mas estilizada) y ninguna de las dos para bustos o retratos.
- Control de encuadre mediante palabras clave: `portrait`, `bust`, `waist-up` y `full body`.
- Seguimiento de atuendos por prompt: traje negro con cinturon dorado, traje blanco con cinturon rojo, vestido negro con abertura lateral, chaqueta rojo-marron con vaqueros, mono blanco y bano negro; admite atuendos no vistos como un impermeable amarillo.
- Compatibilidad cruzada con las variantes Regular (normal) y Turbo del modelo base, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un modelo de texto a imagen.

## Casos de uso
- Produccion de sprites para videojuegos 2D: generar hojas de personaje en vistas frontal y trasera a 32x32 con `game proportions`, manteniendo la identidad del personaje entre fotogramas y variantes de atuendo.
- Prototipado rapido de personajes: usar la LoRA a fuerza 1.0 con el modelo Turbo de 20 pasos para iterar atuendos y encuadres en segundos antes de pasar al modelo Regular con T5Gemma 2B para calidad final.
- Generacion de retratos y bustos para dialogos o fichas de personaje: con las palabras `bust` o `portrait` se obtienen cabezas y hombros consistentes con el mismo pelo y paleta.
- Creacion de variantes de vestuario en un mismo set: el prompt controla el atuendo (traje negro, vestido, mono, bano), lo que permite generar un catalogo de apariencias del mismo personaje sin reentrenar.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes: flujos de trabajo por nodos para artistas que necesitan encadenar el adaptador con el modelo base y el codificador de texto.
- Evaluacion de deriva de adaptadores: el propio metodo de validacion (256 sprites retenidos, cambio de perdida del +3,2%) sirve como plantilla para medir cuanto degrada una LoRA los prompts ajenos al personaje.
- Generacion de assets para prototipos de bajo coste: al ser un modelo de 62M con adaptador en bf16, se puede ejecutar en equipos modestos sin depender de servicios en la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de generacion de imagen. Los unicos datos cuantitativos publicados son las metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Paso publicado | 2.500 de una ejecucion de 5.000 |
| Rango y alpha de la LoRA | 16 y 16 (rango completo entrenado) |
| Codificadores de texto en entrenamiento | T5Gemma 2B (mitad de filas), Prism 60M (cuarto), Prism 140M (cuarto) |
| Tasa de aprendizaje y batch | 2e-4, batch 16 |
| Imagenes de prior por lote | 0,5 del lote |
| Perdida de validacion | 0,1467 a 0,1091 (minimo 0,1061 en el paso 4.750) |
| Deriva sobre 256 sprites retenidos | +3,2% frente al base |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El modelo base declara 62 millones de parametros y el adaptador se publica en fp32 y bf16 (bf16 con la mitad de tamano), por lo que la huella de pesos es pequena; el consumo real dependera del codificador de texto elegido (Prism 60M, Prism 140M o T5Gemma 2B).
- GPU recomendadas: no disponible. No se documentan GPU objetivo en la model card.
- Cabe en GPU de consumo: no disponible como dato explicito; el tamano del modelo base (62M) y la existencia de una variante bf16 del adaptador son compatibles con GPU de consumo, pero no hay cifras publicadas.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje, no aplicables aqui).
- Latencia y throughput: no disponibles. La model card indica que la variante Regular con T5Gemma 2B es mas lenta que Turbo 20 pasos con Prism 60M, sin dar cifras.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Black Widow LoRA (este) | 62M en el base; adaptador rango 16 | No aplica | Perdida de validacion 0,1091; deriva +3,2% | Apache 2.0 | Hugging Face, 0 descargas, 11 likes |
| Solstice 62M pixel art (modelo base) | 62M | No aplica | Sin datos de benchmark | No disponible en la informacion | Hugging Face |
| Solstice Prism 60M (codificador de texto) | 60M | No disponible | No disponible | No disponible | Hugging Face |
| Solstice Prism 140M (codificador de texto) | 140M | No disponible | No disponible | No disponible | No disponible |

La model card menciona un "Solstice LoRA Atlas" con otros adaptadores (por ejemplo, la URL apunta a `lora=black-widow`), pero no se proporcionan datos de esos adaptadores comparables.

## Limitaciones y advertencias
- El archivo publicado es el paso 2.500 de 5.000: el autor indica que comparo este archivo con el anterior y que la perdida minima se alcanzo en el paso 4.750, por lo que existe una version mas entrenada no publicada.
- La metrica de +3,2% de deriva mide arrastre sobre prompts ajenos, no parecido con el personaje; no hay metrica objetiva de fidelidad al personaje.
- Con prompts sin el nombre del personaje se observan cambios en el modelo base: un caballero pierde el penacho rojo, una manzana gana manchas palidas y otra pierde las hojas.
- La LoRA esta pensada para funcionar a fuerza 1.0 y con `Black Widow` al principio del prompt; no se documenta el comportamiento a otras fuerzas.
- No se especifican idiomas soportados ni datos de sesgo; el entrenamiento usa sprites sinteticos de Krea 2, lo que puede introducir sesgos del generador de datos.
- La licencia es Apache 2.0 para el adaptador, con uso comercial permitido; el modelo base y el codificador T5Gemma 2B son descargas separadas (T5Gemma 2B es una descarga con acceso restringido) y sus condiciones deben verificarse aparte.
- El codificador T5Gemma 2B esta sujeto a acceso restringido, lo que afecta a la reproduccion del modo de maxima calidad.
- Tamano de repo de 0.0 GB y 0 descargas registradas: la informacion de uso real en produccion es practicamente nula.
- No hay datos de VRAM, latencia ni throughput, por lo que las estimaciones de despliegue deben medirse localmente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-black-widow-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=black-widow
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
