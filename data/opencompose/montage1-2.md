# opencompose/montage1

## Resumen

Montage1 es un modelo de difusion texto-a-video de pequeno tamano (28,0 millones de parametros) desarrollado por opencompose. Su principal singularidad es que ha sido entrenado completamente desde cero (inicializacion aleatoria, sin VAE, sin text encoder y sin modelo de difusion preentrenado) sobre video real del dataset UCF101. Genera clips de 16 fotogramas a 64x64 pixeles y 8 fps (2 segundos) a partir de un prompt corto de accion o de forma incondicional.

El modelo resuelve el problema de demostrar que es posible entrenar un generador de video funcional con recursos minimos: aproximadamente 80 minutos en una unica GPU Tesla T4 gratuita de Google Colab, con 4.978 pasos y un batch de 4. No compite con los grandes modelos de video comerciales, sino que sirve como referencia educativa y como base reproducible para experimentacion en generacion de video.

Es relevante ahora porque ejemplifica el movimiento de modelos "from-scratch" de bajo coste, utiles para investigadores que quieren entender y modificar el pipeline completo de difusion sin depender de pesos preentrenados ni de infraestructura costosa. Su diseno factorizado espacio-temporal en espacio de pixeles y su condicionamiento por clases lo convierten en una pieza didactica mas que en una herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net factorizada espacio-temporal en espacio de pixeles: convoluciones espaciales (1x3x3), convoluciones temporales (3x1x1), self-attention espacial a 16² y 8², self-attention temporal a 32², 16² y 8² |
| Parametros totales | 28.0M (27.995.075) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por prompt corto, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en fp16 para inferencia; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible (el condicionamiento es por coincidencia de palabras con 24 clases en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

Montage1 es una U-Net de difusion que opera directamente en espacio de pixeles, sin VAE intermedio. La arquitectura factoriza las operaciones espaciales y temporales: convoluciones espaciales (1x3x3) y temporales (3x1x1) separadas, con 64 canales base y multiplicadores [1, 2, 3, 4] por nivel, dos bloques residuales por nivel. Incorpora self-attention espacial a resoluciones de 16² y 8², y self-attention temporal a 32², 16² y 8². El proceso de difusion usa un schedule coseno de tiempo continuo con prediccion de v (v-prediction) y muestreo DDIM.

El condicionamiento se realiza mediante un embedding aprendido por clase de accion mas un embedding nulo, con classifier-free guidance y un 10% de dropout de prompt durante el entrenamiento. Los prompts de texto libre se asignan a la clase de entrenamiento mas cercana por solapamiento de palabras; los prompts desconocidos caen en generacion incondicional.

El entrenamiento uso 3.239 clips reales de UCF101 correspondientes a 24 clases de accion, decodificados a 8 fps con ventanas aleatorias de 16 fotogramas, recortes y volteos aleatorios. Se ejecuto en una Tesla T4 con precision mixta fp16, 4.978 pasos con batch 4 (19.912 clips vistos), optimizador AdamW con lr 0.0002, warmup de 300 pasos, decaimiento coseno por tiempo de reloj, grad clip 1.0 y EMA 0.999. La perdida final fue 0.0774 y el tiempo total de entrenamiento 80,3 minutos.

## Capacidades

- Generacion de video corto condicionada por prompt de accion: produce clips de 16 fotogramas a 64x64 y 8 fps (2 segundos).
- Generacion incondicional de video sin prompt.
- Condicionamiento por 24 clases de accion concretas (band marching, biking, billiards, bowling, breast stroke, cliff diving, diving, drumming, fencing, front crawl, golf swing, horse race, horse riding, ice dancing, kayaking, military parade, playing guitar, playing piano, rafting, rowing, skiing, sky diving, sumo wrestling, surfing).
- Muestreo configurable con DDIM (pasos) y escala de guidance.
- Reproducibilidad por semilla (parametro seed).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues reales: el prompt se resuelve por coincidencia de palabras con clases en ingles.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Docencia y divulgacion sobre difusion: el modelo permite mostrar el pipeline completo de un generador de video (schedule, v-prediction, DDIM, classifier-free guidance) con un coste de entrenamiento de 80 minutos en una T4, ideal para talleres y cursos.
- Experimentacion academica reproducible: investigadores pueden reentrenar desde cero y modificar la arquitectura (atencion temporal, canales, resolucion) sin depender de pesos preentrenados ni de un VAE externo.
- Pruebas de concepto de generacion de video en entornos con recursos limitados: al ocupar 0,2 GB de repo y 28M de parametros, cabe en cualquier GPU consumer y permite iterar rapidamente.
- Generacion de clips de animacion para prototipos de interfaz o demos: con prompts de accion de las 24 clases se pueden producir GIFs de 2 segundos para maquetas y pruebas de UX.
- Benchmark de infraestructura de inferencia: sirve para medir latencia y throughput de pipelines de difusion (DDIM con distintos pasos y guidance) en GPUs modestas antes de escalar a modelos mayores.
- Investigacion sobre condicionamiento por clases: util para estudiar como afecta el solapamiento de palabras y el dropout de prompt a la fidelidad de la generacion condicionada frente a la incondicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la perdida final de entrenamiento (0.0774) y el tiempo de entrenamiento (80,3 minutos en una Tesla T4), sin metricas comparativas tipo FVD, IS, MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 28M de parametros en fp16 los pesos ocupan aproximadamente 56 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.); el autor entreno en una Tesla T4.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el modelo se carga con PyTorch mediante el script `modeling_montage1.py` y el metodo `from_pretrained`; tambien se puede ejecutar `python generate.py` desde el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El muestreo por defecto usa 50 pasos DDIM con guidance 3.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Montage1 | 28.0M | 16 fotogramas, 64x64, 8 fps | Desde cero, 80 min en T4, UCF101 | MIT | Hugging Face |
| Modelos de video preentrenados de gran escala (p. ej. familias tipo SVD, ModelScope) | miles de millones | resoluciones y duraciones mayores | Preentrenados sobre datasets masivos | varian (a menudo restrictivas) | Hugging Face / APIs |
| Modelos de difusion de imagen pequenos tipo DDPM CIFAR | decenas de millones | imagenes estaticas de baja resolucion | Desde cero sobre CIFAR-10 | varian | Repos academicos |

La comparativa directa con generadores de video de gran escala no es homogenea: Montage1 no busca calidad visual ni generalidad, sino reproducibilidad y bajo coste. Frente a modelos academicos de difusion de imagen, anade la dimension temporal con atencion factorizada. No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo muy pequeno y con entrenamiento corto por diseno: los clips son de baja resolucion (64x64) y a menudo borrosos; el movimiento es como mucho plausible.
- Solo conoce las 24 acciones de entrenamiento y no comprende lenguaje general; los prompts fuera de esas clases se resuelven como generacion incondicional.
- UCF101 es en su mayoria metraje amateur de YouTube de 2012 con diversidad limitada de personas y escenarios; el modelo refleja esos sesgos.
- Riesgo de alucinacion visual y de artefactos temporales por el bajo numero de pasos y la arquitectura compacta.
- Sin capacidades multilingues reales: el emparejamiento de prompts depende de palabras en ingles.
- Licencia MIT, permisiva para uso comercial, pero el dataset UCF101 tiene sus propios terminos de uso que deben respetarse.
- No apto para produccion de video de calidad: su valor es educativo y de investigacion.
- No se documentan cuantizaciones (GGUF, etc.) ni integracion con servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/opencompose/montage1
- Dataset UCF101 (mirror en Hugging Face): https://huggingface.co/datasets/quchenyuan/UCF101-ZIP
- Paper original de UCF101: Soomro, Zamir y Shah, 2012, "UCF101: A Dataset of 101 Human Actions Classes From Videos in The Wild", CRCV-TR-12-01
- Repositorio del modelo (incluye `modeling_montage1.py` y `generate.py`): accesible desde la pagina de Hugging Face del modelo
