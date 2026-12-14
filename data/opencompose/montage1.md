# opencompose/Montage1

## Resumen

Montage1 es un modelo de difusion para generacion de video texto-a-video desarrollado por opencompose y entrenado completamente desde cero, sin partir de un modelo de difusion, un VAE o un codificador de texto preentrenado. Con solo 28 millones de parametros, genera clips de 16 fotogramas a 64x64 pixeles y 8 fps (unos 2 segundos) a partir de un prompt corto de accion, como "surfing" o "horse race", o de forma incondicional. El modelo se entreno en aproximadamente 80 minutos sobre una unica GPU Tesla T4 gratuita de Colab, usando 3.239 clips reales del dataset UCF101 correspondientes a 24 clases de acciones.

Arquitectonicamente emplea una U-Net espacio-temporal factorizada que opera directamente en espacio de pixeles: convoluciones espaciales de 1x3x3, convoluciones temporales de 3x1x1 y atencion self-attention espacial y temporal en varias resoluciones. El proceso de difusion sigue un schedule coseno de tiempo continuo con prediccion de v (v-prediction) y muestreo DDIM. El condicionamiento se realiza mediante un embedding aprendido por clase de accion, con classifier-free guidance y un 10% de dropout de prompt durante el entrenamiento.

Su relevancia es fundamentalmente educativa y de investigacion: demuestra que es posible entrenar un generador de video funcional desde cero con recursos minimos (una GPU consumer de gama baja, menos de hora y media de computo), lo que lo convierte en una referencia accesible para estudiar pipelines de difusion de video, aunque sus capacidades practicas son muy limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net espacio-temporal factorizada en espacio de pixeles (1x3x3 convs espaciales, 3x1x1 convs temporales, self-attention espacial en 16² y 8², self-attention temporal en 32², 16² y 8²) |
| Parametros totales | 28,0M (27.995.075) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; condicionamiento por clase de accion, no por texto libre) |
| Tipos de cuantizacion | no disponible (pesos en fp16; no se documentan cuantizaciones GGUF u otras) |
| Idiomas soportados | no disponible (el condicionamiento es por coincidencia de palabras con 24 clases en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

Montage1 es una U-Net de difusion espacio-temporal factorizada que trabaja en espacio de pixeles, sin VAE intermedio. La red usa 64 canales base con multiplicadores [1, 2, 3, 4] y 2 bloques residuales por nivel. La separacion de convoluciones espaciales (1x3x3) y temporales (3x1x1) reduce el coste computacional frente a convoluciones 3D completas, y la atencion se aplica de forma separada en los ejes espacial y temporal. El proceso de difusion emplea un schedule coseno de tiempo continuo con prediccion de v y muestreo DDIM (50 pasos, guidance 3.0 en los ejemplos).

El entrenamiento se realizo desde inicializacion aleatoria, sin modelo de difusion, VAE ni codificador de texto preentrenados. Se usaron 3.239 clips reales de UCF101 (24 clases de acciones), decodificados a 8 fps, con ventanas aleatorias de 16 fotogramas, recortes y volteos aleatorios. El computo total fue de 4.978 pasos con batch 4 (19.912 clips vistos) sobre una Tesla T4 en precision mixta fp16, con optimizador AdamW (lr 0.0002, warmup de 300 pasos, decaimiento coseno por tiempo de reloj, grad clip 1.0 y EMA 0.999). El entrenamiento completo duro 80,3 minutos y la perdida final fue de 0,0774. El condicionamiento usa un embedding aprendido por clase mas un embedding nulo, con classifier-free guidance y 10% de dropout de prompt; un prompt de texto libre se mapea a la clase de entrenamiento mas cercana por solapamiento de palabras, y los prompts desconocidos caen en modo incondicional.

## Capacidades

- Generacion de video corto condicionada por accion: produce clips de 16 fotogramas a 64x64 y 8 fps (2 segundos) a partir de prompts como "surfing", "playing piano" o "horse race".
- Generacion incondicional de video: puede muestrear clips sin prompt.
- Condicionamiento por clase de accion: reconoce 24 clases concretas de UCF101 mediante coincidencia de palabras, no comprension semantica real.
- Muestreo configurable: pasos DDIM, escala de guidance y semilla ajustables en la API de generacion.
- Pesos EMA disponibles para inferencia de mayor calidad.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: el mapeo de prompts es por solapamiento de palabras en ingles con las 24 etiquetas de clase.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia y divulgacion sobre difusion de video: sirve para explicar de principio a fin como se entrena un generador de video desde cero, ya que todo el pipeline (datos, U-Net, schedule, muestreo) es reproducible en una T4 en menos de hora y media.
- Prototipado rapido de pipelines de difusion: permite validar infraestructura de generacion (carga de pesos, DDIM, guidance, semillas) sin el coste de modelos de miles de millones de parametros.
- Experimentos academicos de bajo presupuesto: util como baseline controlado para estudiar el efecto de cambios en arquitectura, schedule o datos sobre la calidad de video, al ser entrenable en hardware consumer.
- Generacion de GIFs de acciones deportivas para demos o material ilustrativo: con prompts como "biking" o "cliff diving" produce clips cortos y ligeros (repo de 0,2 GB) adecuados para ejemplos visuales de baja resolucion.
- Pruebas de integracion en aplicaciones de texto-a-video: permite desarrollar y testear la capa de aplicacion (interfaz, gestion de prompts, almacenamiento de salidas) antes de migrar a modelos mayores.
- Investigacion sobre condicionamiento por clase y classifier-free guidance: el modelo es un banco de pruebas pequeno para medir como afectan el dropout de prompt y la escala de guidance a la diversidad y fidelidad del muestreo.
- Reproduccion de resultados y auditoria de entrenamiento: al publicarse pasos, perdida, hiperparametros y tiempo de reloj, facilita la replicacion y el estudio de la dinamica de entrenamiento de difusion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 28M de parametros en fp16 los pesos ocupan aproximadamente 56 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM (el autor entreno en una Tesla T4 de 16 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; el modelo se entreno en una Tesla T4.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con soporte CUDA y al menos unos pocos GB de VRAM.
- Opciones de despliegue: el autor proporciona un script `modeling_montage1.py` con una clase `Montage1.from_pretrained` para PyTorch, ademas de `generate.py` para generar GIFs desde linea de comandos; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles de forma explicita; el muestreo por defecto usa 50 pasos DDIM, lo que en una T4 o GPU consumer equivale a tiempos de generacion del orden de segundos por clip de 16 fotogramas a 64x64.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / duracion | Contexto de condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Montage1 | 28M | 64x64, 16 fotogramas, 8 fps | 24 clases de accion (UCF101) | MIT | Hugging Face |
| Modelos texto-a-video de gran escala (p. ej. familia open-source tipo ModelScope, CogVideoX) | miles de millones | 480p o superior, varios segundos | texto libre con codificador de texto | varian (a menudo Apache 2.0 o similar) | Hugging Face |
| Modelos de difusion de imagen pequenos entrenados desde cero (p. ej. DDPM CIFAR-10) | decenas de millones | 32x32 imagenes | incondicional o clase | varian | Hugging Face / repos academicos |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa fiable con alternativas; la comparacion anterior es cualitativa y basada en categorias generales. Cualquier cifra concreta de modelos de gran escala debe consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- Modelo diminuto y entrenado muy brevemente por diseno: los clips son de baja resolucion (64x64) y a menudo borrosos; el movimiento es como mucho plausible, no realista.
- Solo conoce las 24 acciones de entrenamiento de UCF101; no comprende lenguaje general. Los prompts fuera de esas clases caen en generacion incondicional.
- El mapeo de prompt a clase es por solapamiento de palabras, no por comprension semantica, lo que provoca asignaciones erroneas con formulaciones no estandar.
- Sesgos derivados de los datos: UCF101 es mayoritariamente metraje amateur de YouTube de 2012, con diversidad limitada de personas y escenarios; el modelo refleja esos sesgos.
- Riesgo de resultados pobres o degenerados fuera de las condiciones de entrenamiento (prompts desconocidos, semillas desfavorables).
- Licencia MIT: permite uso comercial, pero el dataset UCF101 tiene sus propios terminos de uso que deben respetarse; el autor remite a ellos.
- No apto para produccion que requiera calidad visual, resolucion o control fino del contenido; su valor es educativo y de investigacion.
- No se documentan limitaciones de contexto en el sentido de LLM, ya que no procesa texto libre como secuencia; el condicionamiento es por embedding de clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencompose/Montage1
- Dataset UCF101 en Hugging Face (espejo usado): https://huggingface.co/datasets/quchenyuan/UCF101-ZIP
- Paper original de UCF101: Soomro, Zamir and Shah, 2012, "UCF101: A Dataset of 101 Human Actions Classes From Videos in The Wild", CRCV-TR-12-01
- Repositorio y scripts: incluidos en el propio repositorio de Hugging Face (`modeling_montage1.py`, `generate.py`)
