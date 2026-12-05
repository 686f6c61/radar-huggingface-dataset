# Ouinche/RMBG-3.0-MLX-4bit

## Resumen

RMBG-3.0-MLX-4bit es una conversión cuantizada a 4 bits del modelo de segmentación y eliminación de fondos RMBG-3.0 de Bria AI, adaptada específicamente para ejecutarse sobre Apple Silicon mediante el framework MLX. El autor de la conversión es Ouinche, y el modelo se distribuye como un pipeline completo y autónomo de `diffusers` bajo la clase `BriaFibo2Pipeline`, pensado para su uso en la aplicación DiffusionBear. Su relevancia radica en que permite ejecutar localmente en un Mac con memoria unificada un modelo de matting alfa de alta calidad que, de otro modo, requeriría infraestructura GPU dedicada.

Técnicamente no es un modelo de lenguaje, sino un sistema de segmentación de imágenes compuesto por tres piezas: un transformer de difusión (`BriaFibo2Transformer2DModel`) cuantizado a 4 bits, un codificador de texto y visión Qwen3-VL-4B-Instruct también cuantizado a 4 bits, y el VAE de FLUX.2. El pipeline genera máscaras alfa (matting) de alta precisión, incluyendo detalles finos como pelo, bigotes o tejidos calados, y admite un prompt opcional de "sujeto objetivo" para dirigir la segmentación.

La conversión está optimizada para equipos con 16 GB o más de memoria unificada y ofrece tres presets de resolución de inferencia (512 px, 768 px y nativa) con tiempos medidos en un M1 de 16 GB que van de los 163 segundos a los 603 segundos por imagen. La licencia es no comercial (CC BY-NC 4.0), lo que condiciona fuertemente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion (`BriaFibo2Pipeline`): transformer `BriaFibo2Transformer2DModel` + encoder texto/vision Qwen3-VL-4B-Instruct + VAE FLUX.2 |
| Parametros totales | no disponible (pesos cuantizados a 4 bits; transformer ~4,26 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el prompt de sujeto es texto corto; sin ventana de contexto publicada) |
| Tipos de cuantizacion | 4 bits (q4, `group_size=64`) sobre MLX |
| Idiomas soportados | en (ingles) |
| Licencia | bria-fibo / CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors (MLX), libreria `diffusers` |
| Tamano del repo | 8,0 GB |
| Hardware objetivo | Apple Silicon, 16 GB+ de memoria unificada |

## Arquitectura y entrenamiento

El modelo es una adaptacion de inferencia, no un entrenamiento nuevo. Reutiliza los pesos de `briaai/RMBG-3.0` y los reorganiza en un pipeline `diffusers` completo compuesto por un transformer de difusion cuantizado a 4 bits (`group_size=64`, ~4,26 GB), un encoder multimodal Qwen3-VL-4B-Instruct en 4 bits que procesa tanto la imagen como el prompt textual de sujeto, y el VAE de FLUX.2 para codificar y decodificar la imagen. El proceso de matting se realiza mediante difusion con un numero reducido de pasos de denoising (4 pasos en los presets de DiffusionBear), lo que reduce el coste computacional frente a un muestreo completo.

La innovacion principal es la cuantizacion a 4 bits sobre MLX para hacer viable el modelo en memoria unificada de Apple Silicon, junto con la exposicion de presets de resolucion de inferencia de la mascara alfa (512 px, 768 px, nativa) que desacoplan la resolucion de la mascara de la resolucion de salida, que siempre conserva la del original. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo etapas de RLHF o DPO; estos datos corresponden al modelo base de Bria y no estan incluidos en la informacion proporcionada.

## Capacidades

- Eliminacion de fondos (background removal) con generacion de mascara alfa de alta calidad.
- Matting alfa fino: preserva pelo, bigotes, hilos y estructuras caladas (se citan explicitamente tejidos de ganchillo y tallos botanicos).
- Segmentacion dirigida por prompt: permite especificar un sujeto objetivo (por ejemplo, "the woman on the left" o "the dog") o dejar el campo vacio para extraccion automatica del primer plano.
- Salida RGBA a la resolucion original de la imagen de entrada.
- Tres presets de inferencia (Fast 512 px, HQ 768 px, Native 1:1) que equilibran velocidad y detalle del borde.
- Procesamiento multimodal de imagen y texto a traves del encoder Qwen3-VL-4B-Instruct.
- Ejecucion local en Apple Silicon sin dependencia de servicios en la nube.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto; su ambito es exclusivamente la segmentacion de imagenes.

## Casos de uso

- Edicion fotografica y retoque: extraer sujetos con bordes finos (pelo, plumas) para composicion en herramientas de diseno, usando el preset Native cuando se requiere maxima precision por mechon.
- Generacion de sprites y assets para videojuegos: el preset Fast 512 px produce recortes rapidos (163,81 s en M1 16 GB) adecuados para flujos de 512-768 px.
- E-commerce y catalogos de producto: recortar productos sobre fondo blanco o transparente de forma automatizada, con el preset HQ como equilibrio entre velocidad y detalle.
- Segmentacion selectiva en escenas con varios sujetos: el prompt de sujeto objetivo permite aislar una persona o un objeto concreto en lugar de aplicar un recorte generico.
- Preprocesado para pipelines de vision: generar mascaras alfa que alimenten etapas posteriores de composicion, inpainting o analisis.
- Flujos creativos locales en Mac: integracion en la aplicacion DiffusionBear (prevista en v0.5.1) para usuarios que trabajan sin conexion y con requisitos de privacidad.
- Procesado de imagenes botanicas o textiles con estructuras complejas: se documentan resultados sobre tejido calado y ramos de flores, donde otros recortes suelen fallar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (como metricas IoU o SAD) en la informacion disponible. Los unicos datos medidos son tiempos de inferencia en un Apple M1 con 16 GB de memoria unificada:

| Preset | Resolucion de la mascara | Imagen de prueba | Tiempo medido |
|---|---|---|---|
| Fast | 512 px lado maximo | Puppy 1024x1024 | 163,81 s (~2 min 44 s) |
| HQ | 768 px lado maximo | Puppy 1024x1024 | 303,18 s (~5 min 03 s) |
| Native | Tamano nativo (1:1) | Puppy 1024x1024 | 603,49 s (~10 min 03 s) |
| HQ | 768 px lado maximo | Crochet 768x768 | 342,06 s |
| HQ | 768 px lado maximo | Bouquet 768x768 | 307,38 s |

El preset Native es aproximadamente 3,7 veces mas lento que el Fast sobre la misma imagen.

## Requisitos de hardware

- Memoria: 16 GB o mas de memoria unificada en Apple Silicon (requisito declarado por el autor); el transformer cuantizado ocupa ~4,26 GB y el repo completo 8,0 GB.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA ni AMD.
- Consumer GPU: no aplica en el sentido tradicional; el equivalente seria cualquier Mac con 16 GB+ de memoria unificada.
- Despliegue: framework MLX con `diffusers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este pipeline.
- Latencia: entre ~2 min 44 s (Fast 512 px) y ~10 min 03 s (Native) por imagen en un M1 de 16 GB; no se dispone de datos de throughput para otros chips.
- El rendimiento en chips mas recientes (M2/M3/M4) no esta documentado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RMBG-3.0-MLX-4bit (este) | Segmentacion/matting, MLX 4 bits | no disponible | Mascara hasta nativa | CC BY-NC 4.0 | Hugging Face (Ouinche) |
| briaai/RMBG-3.0 | Segmentacion/matting, pesos originales | no disponible | no disponible | bria-fibo / no comercial | Hugging Face (Bria AI) |
| Alternativas de matting (p. ej. rembg, BiRefNet) | Segmentacion | no disponible | no disponible | variable | no disponible en la informacion |

La comparacion cuantitativa con alternativas no esta disponible; la diferencia principal de esta version frente al modelo base es la cuantizacion a 4 bits y la adaptacion a MLX, que reducen el requisito de memoria a costa de posibles perdidas de precision en los bordes.

## Limitaciones y advertencias

- Licencia no comercial: CC BY-NC 4.0 impide el uso comercial sin licencia adicional de Bria AI; es un caveat critico para produccion.
- Solo ingles: el prompt de sujeto objetivo esta pensado para texto en ingles.
- Solo Apple Silicon: no es ejecutable en GPU NVIDIA ni en entornos CPU convencionales sin reescritura.
- Cuantizacion a 4 bits: puede degradar la precision del matting en bordes muy finos frente a los pesos originales en precision completa.
- Latencia elevada: varios minutos por imagen incluso en el preset mas rapido; no es apto para procesamiento en tiempo real ni por lotes de gran volumen en hardware modesto.
- Riesgo de segmentacion incorrecta en escenas ambiguas o con sujetos multiples sin prompt de objetivo; el autor recomienda usar el prompt de sujeto en esos casos.
- No se documentan sesgos especificos del modelo base ni tasas de error; no hay informacion sobre su comportamiento con rostros, piel o colectivos diversos.
- Dependencia de la aplicacion DiffusionBear para la exposicion de presets; el uso directo del pipeline requiere integrar la configuracion manualmente.
- El modelo base es de Bria AI; los pesos derivados mantienen la atribucion y las restricciones del original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ouinche/RMBG-3.0-MLX-4bit
- Modelo base: https://huggingface.co/briaai/RMBG-3.0
- Aplicacion DiffusionBear: https://www.diffusionbear.com/rmbg.html
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/deed.en
