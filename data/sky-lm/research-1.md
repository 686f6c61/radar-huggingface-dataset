# Sky-LM/Research-1

## Resumen

Sky-LM/Research-1 es un modelo de difusion en espacio de pixeles, incondicional y de tamano compacto (7.257.708 parametros), desarrollado por Sky-LM como experimento de investigacion independiente. Genera imagenes RGB de 144 x 144 pixeles con estetica de juego tipo Minecraft, es decir, sin ningun tipo de condicionamiento textual: no acepta prompts, no predice acciones y no genera video coherente.

El modelo se entrena desde cero sobre 750.000 imagenes extraidas del dataset NeuralCraft World Data (derivado de minecraft-vla-stage1 y de las demostraciones de OpenAI VPT). Su relevancia practica es acotada: se trata de una pieza de investigacion reproducible para estudiar difusion de bajo coste, no de un modelo de proposito general. Con algo mas de 7 millones de parametros y pesos FP16 de 14,53 MB, es ejecutable en CPU y en GPU consumer muy modestas.

La ficha se publico el 26 de diciembre de 2026 con 0 descargas y 0 likes, y la licencia es "skylm-research-license" (licencia de investigacion propia, no estandar). La arquitectura es una U-Net convolucional con atencion en el cuello, entrenada con un objetivo de prediccion de velocidad y un calendario coseno de 1000 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion en espacio de pixeles, con bloques residuales (GroupNorm + SiLU) y dos bloques de self-attention en el cuello |
| Parametros totales | 7.257.708 (7.257.756 segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; no es un modelo de lenguaje. Entrada/salida fija de 144 x 144 RGB |
| Tipos de cuantizacion | no disponible; pesos publicados en FP16 (EMA). El ejemplo de inferencia admite BF16 autocast en GPU y FP32 en CPU |
| Idiomas soportados | no disponible (sin capacidades linguisticas) |
| Licencia | skylm-research-license (licencia de investigacion propia, con restricciones sobre material de terceros) |
| Formato de pesos | safetensors (14,53 MB en FP16, pesos EMA) |

Datos adicionales de arquitectura: anchuras U-Net de 80, 144 y 224 canales, factor de pixel unshuffle/shuffle de 2, embedding de timestep de 192 dimensiones y 4 cabezas de atencion.

## Arquitectura y entrenamiento

El modelo es una U-Net de difusion en espacio de pixeles con cono de ruido de 1000 pasos y calendario coseno con desplazamiento de 0,008. El objetivo de entrenamiento es MSE sobre prediccion de velocidad (velocity prediction), una formulacion habitual en difusion mejorada frente a la prediccion directa de ruido o de pixeles. La red usa un factor de pixel unshuffle/shuffle de 2, bloques residuales con GroupNorm y SiLU, y dos bloques de self-attention en el cuello con 4 cabezas y embeddings de timestep de 192 dimensiones.

El entrenamiento se realizo sobre 750.000 imagenes de entrenamiento y 1.440 imagenes de validacion reservadas por separado, con recortes centrados de 144 x 144 sin interpolacion de pixeles, almacenamiento en WebP sin perdida, deduplicacion exacta de pixeles y filtrado de casi duplicados y de luminancia. Se ejecutaron 82.500 pasos de optimizador con batch de 32 (acumulacion de gradiente con microbatches de 8), AdamW con betas (0,9, 0,99), learning rate pico de 1,4e-4 con decaimiento coseno y seguimiento por EMA. No se menciona RLHF ni DPO, logicamente, porque no es un modelo de lenguaje. No se publican estados de optimizador ni de RNG, de modo que el script de reentrenamiento incluido no es una reanudacion exacta del entrenamiento original.

## Capacidades

- Generacion incondicional de imagenes RGB de 144 x 144 pixeles con estetica de gameplay de Minecraft.
- Muestreo con DDPM y con muestreo determinista tipo DDIM; el muestreo repetido con la misma semilla es exactamente determinista en el entorno probado.
- Ajuste fino sobre imagenes locales RGB mediante el script `finetune.py`, que parte de los pesos EMA publicados y guarda un checkpoint safetensors nuevo.
- No acepta prompts de texto (modelo incondicional).
- No realiza prediccion de acciones, no soporta tool calling ni function calling y no tiene modo agente ni razonamiento multi-paso.
- No dispone de capacidades multilingues, vision de entrada, audio ni modo thinking.

## Casos de uso

- Investigacion academica sobre difusion de bajo coste: reproducir el entrenamiento y medir el error de eliminacion de ruido (velocity MSE) con conjuntos de validacion fijos y comparar variantes de calendario o arquitectura sin requerir grandes presupuestos.
- Prototipado rapido de muestreadores: validar implementaciones de DDIM, destilacion progresiva u otros esquemas de muestreo en un modelo que corre en CPU en 3,571 s por imagen (44 pasos, Ryzen 7 5800H), lo que permite iterar sin GPU.
- Generacion de fondos y sprites de estetica retro para prototipos de videojuego: dado que la salida es 144 x 144 con estetica de bloques, el modelo puede producir texturas o banquetas de fondo para mockups internos, siempre que se respeten los derechos sobre material de Minecraft.
- Aumento de datos sinteticos para tareas de vision en dominio jugable: generar imagenes adicionales con la misma distribucion visual que el dataset de entrenamiento para modelos clasificadores o detectores de bajo nivel.
- Teaching y divulgacion de modelos generativos: el codigo y los pesos caben en 14,53 MB y la inferencia en GPU alcanza los 0,084 s por imagen con 8 pasos, lo que permite demostraciones en portatil con una RTX 3060 Laptop.
- Experimentos de ajuste fino de dominios estrechos: el script de fine-tuning permite adaptar el generador a un conjunto propio de imagenes RGB (por ejemplo, capturas de otro juego o entorno visual) con 100 pasos y batch 2 en pocos minutos.
- Evaluacion de metricas de diversidad y perceptuales: servir de banco de pruebas para implementar FID/Elo sin la complejidad de cargar modelos de miles de millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es de error de eliminacion de ruido:

| Metrica | Valor |
|---|---|
| Velocity MSE (log de entrenamiento, 256 ejemplos fijos de validacion) | 0,04619457 |
| Velocity MSE (repeticion BF16 con ruido fijo, mismos ejemplos) | 0,04620442 |

Tiempos de muestreo determinista tipo DDIM, batch 1, resolucion nativa, RTX 3060 Laptop GPU con BF16 autocast, mediana de cuatro semillas:

| Pasos | Segundos por imagen |
|---:|---:|
| 8 | 0,084 |
| 16 | 0,168 |
| 32 | 0,333 |
| 64 | 0,695 |

CPU FP32, mediana de 44 pasos sobre dos semillas: 3,571 s en Ryzen 7 5800H. Memoria PyTorch pico asignada en GPU: aproximadamente 194 MiB durante la medicion (no es memoria total del dispositivo ni requisito universal). El autor advierte explicitamente de que estas cifras no son comparaciones con otros modelos y de que la MSE mide error de denoising, no calidad perceptual.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 194 MiB de memoria PyTorch asignada en pico en la medicion del autor; el modelo y sus activaciones caben sin problema en cualquier GPU con 1 GB o mas.
- GPU recomendadas: RTX 3060 Laptop (medida de referencia), cualquier GPU consumer moderna (RTX 2060 en adelante, GTX 16xx, integradas con CUDA) y, por supuesto, A100, H100 o L40S si se quiere ejecutar en lote; no es necesario acelerador de datacenter.
- Cabe en consumer GPU: si, con amplio margen. Tambien funciona en CPU: 3,571 s por imagen a 44 pasos en un Ryzen 7 5800H.
- Opciones de despliegue: PyTorch nativo con el script `sample.py` incluido; no es un checkpoint de Diffusers, por lo que no hay soporte directo en pipelines de Diffusers, Ollama ni TGI sin adaptacion de codigo.
- Latencia y throughput estimados: 0,084 s/imagen con 8 pasos, 0,333 s/imagen con 32 pasos y 0,695 s/imagen con 64 pasos en RTX 3060 Laptop a batch 1; en CPU, 3,571 s por imagen con 44 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sky-LM/Research-1 | 7.257.708 | Difusion incondicional, 144x144, Minecraft | Sin condicionamiento; 144x144 RGB | skylm-research-license | Hugging Face, 0 descargas |
| DDPM de referencia (Ho et al., 2020) | ~35,7M (U-Net 128x128) | Difusion incondicional, CIFAR-10 | 32x32 RGB | Codigo y pesos de investigacion | Referencia academica, pesos de demostracion |
| Diffusers (pipeline DDPM base) | Variable segun checkpoint | Difusion condicional/incondicional generica | Mayoritariamente 64x64 o 128x128 con prompts | Apache-2.0 (libreria) | Disponible en Hugging Face |
| Modelos generativos de Minecraft (p. ej. VPT, video-pretraining de OpenAI) | no disponible | Prediccion de acciones y modelos de mundo | Condicionado a observaciones | Codigo abierto con terminos de OpenAI | GitHub; no es un modelo de generacion de imagenes estaticas |

La comparativa es imperfecta: Sky-LM/Research-1 es un modelo incondicional de imagenes de baja resolucion con un dominio muy especifico, mientras que los modelos de difusion de Diffusers cubren generacion condicional de mayor resolucion y los modelos tipo VPT son de modelado de mundo con prediccion de acciones. No se dispone de datos publicados de calidad perceptual (FID u otras metricas) para situar el modelo frente a alternativas.

## Limitaciones y advertencias

- El modelo es incondicional y de dominio estrecho: solo genera imagenes con estetica de gameplay de Minecraft a 144 x 144. No acepta prompts, no puede dirigirse a un contenido concreto y no escala a otras resoluciones.
- El autor reconoce geometrias, texturas e interfaz (HUD) borrosas o inconsistentes. Las muestras no demuestran persistencia espacial ni sirven como banco de pruebas fiable de modelos de mundo.
- No hay evaluacion de preferencia humana, ni FID, ni benchmarks de generalizacion. La MSE reportada mide error de eliminacion de ruido, no calidad visual.
- Riesgo de alucinacion en sentido generativo: puede producir elementos graficos que no corresponden a ningun fotograma real de Minecraft ni a una escena plausible.
- Licencia "skylm-research-license": permite investigacion y entrenamiento adicional, pero sujeta a los derechos sobre material de terceros. No es una licencia comercial abierta; hay que revisar `LICENSE.md` antes de cualquier uso en produccion.
- Los datos de entrenamiento derivan de material de Minecraft y de demostraciones de VPT con terminos propios; el autor advierte de que la propiedad intelectual del juego no esta licenciada por SkyLM y de que hay que consultar los terminos de las fuentes y el EULA de Minecraft antes de usar o redistribuir material del juego.
- No se distribuyen datos de entrenamiento, metadatos personales, credenciales, estado de optimizador ni ficheros del entorno local.
- El fine-tuning incluido no es una reanudacion exacta del entrenamiento original: no se publican checkpoint de optimizador ni de RNG.
- Uso comercial: no recomendado sin revision legal; la licencia habla de investigacion y formacion adicional, con restricciones sobre material subyacente.
- Sesgos: no hay evaluacion de sesgos; el dominio es visual (Minecraft) y muy homogeneo, con una distribucion de colores, texturas e interfaz propensos a repetirse y a generar artefactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sky-LM/Research-1
- Dataset NeuralCraft World Data: https://huggingface.co/datasets/codelion/neuralcraft-world-data
- Dataset TESS-Computer/minecraft-vla-stage1: https://huggingface.co/datasets/TESS-Computer/minecraft-vla-stage1
- OpenAI Video-Pre-Training (VPT): https://github.com/openai/Video-Pre-Training
- EULA de Minecraft: https://www.minecraft.net/en-us/eula
- Ho et al. (2020), Denoising Diffusion Probabilistic Models: https://arxiv.org/abs/2006.11239
- Song et al. (2020), Denoising Diffusion Implicit Models: https://arxiv.org/abs/2010.02502
- Nichol y Dhariwal (2021), Improved Denoising Diffusion Probabilistic Models: https://arxiv.org/abs/2102.09672
- Salimans y Ho (2022), Progressive Distillation for Fast Sampling of Diffusion Models: https://arxiv.org/abs/2202.00512
- Licencia del modelo: LICENSE.md dentro del repositorio de Hugging Face
