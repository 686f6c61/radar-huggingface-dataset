# williamoverton/doggie-diffusion

## Resumen

Doggie Diffusion es un modelo de difusion de generacion incondicional de imagenes desarrollado por William Overton como experimento personal. El objetivo declarado por el autor era comprobar hasta donde podia llegar un generador de imagenes entrenado desde cero en una unica GPU de consumo antigua, concretamente una NVIDIA RTX 2080. El modelo tiene una unica funcion: transformar ruido inicializado por semilla en una imagen RGB de 64x64 pixeles de un perro, sin prompts de texto ni condicionamiento alguno.

Tecnicamente es un DDPM (Denoising Diffusion Probabilistic Model) con una U-Net de skips densos que incorpora atencion self-attention espacial a resoluciones de 16x16 y 8x8. Cuenta con 31.837.795 parametros totales y se distribuye en formato safetensors con los pesos EMA (media movil exponencial) del paso 50.014, que es tambien el checkpoint exportado a ONNX para la demo de navegador.

Su relevancia es acotada pero honesta: es un ejemplo reproducible de entrenamiento de difusion desde cero en hardware modesto, util como referencia educativa y como baseline de generacion de imagenes de baja resolucion. No compite con modelos texto-a-imagen modernos ni pretende hacerlo; el propio autor no publica benchmarks de calidad ni mediciones de cobertura de razas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion (DDPM) con skips densos y self-attention espacial a 16x16 y 8x8 |
| Parametros totales | 31.837.795 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (generacion incondicional de imagenes) |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; exportacion ONNX para demo) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC0 1.0 Universal (pesos) |
| Formato de pesos | safetensors (inferencia); ONNX (demo de navegador) |

## Arquitectura y entrenamiento

El modelo es un DDPM incondicional. La red es una U-Net que recibe como entrada la imagen ruidosa y el timestep actual, y utiliza conexiones skip a nivel de bloque. Aplica self-attention espacial en las resoluciones de 16x16 y 8x8, lo que permite modelar dependencias globales a bajo coste computacional dado el tamano reducido de la imagen (64x64). La inferencia se realiza con un sampler DDPM coseno de 1.000 pasos de denoising, segun el ejemplo de generacion de la model card.

El entrenamiento se realizo desde cero sobre las 126.841 imagenes del dataset SDIP Dogs (rmokady/SDIP_dog), todas redimensionadas a 64x64 RGB. El checkpoint publicado corresponde a la EMA de los pesos en el paso 50.014. No se documenta en la informacion disponible el numero de tokens o pasos totales de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de difusion incondicional). Tampoco se detalla la funcion de perdida mas alla de lo implicito en un DDPM estandar.

## Capacidades

- Generacion incondicional de imagenes RGB de 64x64 pixeles de perros a partir de una semilla de ruido.
- Control de la salida exclusivamente mediante semilla (el autor documenta las semillas 0-99 y el ejemplo con la semilla 19).
- Denoising iterativo con sampler DDPM coseno de 1.000 pasos.
- Exportacion a ONNX para ejecucion en navegador (demo publica).
- No soporta prompts de texto, tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues, de codigo, matematicas, vision de entrada ni audio.
- No dispone de modo thinking ni de ninguna capacidad agentica.

## Casos de uso

- Material educativo sobre difusion: sirve para ilustrar el funcionamiento interno de un DDPM (proceso de denoising, papel de la EMA, sampler coseno) con un modelo pequeno y reproducible en una sola GPU.
- Baseline de investigacion en generacion incondicional: util como referencia de baja resolucion para comparar tecnicas de muestreo o arquitecturas en experimentos academicos.
- Demo interactiva en navegador: gracias a la exportacion ONNX, puede integrarse en una pagina web para generar perros a partir de una semilla, sin backend GPU.
- Pruebas de pipelines de inferencia: su tamano reducido (0,1 GB de repo) lo hace adecuado para validar flujos de carga de safetensors, conversion a ONNX o integracion en herramientas de despliegue antes de pasar a modelos mayores.
- Generacion de placeholders e iconos: las imagenes de 64x64 pueden usarse como avatares, thumbnails o elementos decorativos en prototipos donde no se requiera calidad fotorrealista.
- Reproduccion de experimentos de entrenamiento: el codigo fuente fijado en un commit concreto permite replicar el entrenamiento en hardware de consumo y estudiar el efecto del numero de pasos y del EMA en la calidad final.
- Docencia sobre limitaciones de los modelos generativos: la propia model card muestra caras distorsionadas y resultados borrosos, lo que lo convierte en un ejemplo realista de las fronteras de un modelo pequeno entrenado con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no midio la calidad de imagen ni la cobertura de razas. La unica evaluacion cualitativa es la rejilla de 100 semillas (0-99) del checkpoint EMA en el paso 50.014, donde se observan algunos perros nitidos y otros borrosos, con caras distorsionadas en varios casos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 31,8 millones de parametros en precision original (aproximadamente 127 MB en float32), el modelo cabe holgadamente en cualquier GPU de consumo; la VRAM necesaria para el proceso de denoising a 64x64 es del orden de cientos de MB, aunque no se dispone de una cifra oficial.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el autor entreno en una RTX 2080. Para inferencia basta con GPUs mucho mas modestas.
- Cabe en GPU de consumo: si, en practicamente todas las NVIDIA modernas e incluso en GPUs integradas para la version ONNX.
- Opciones de despliegue: PyTorch (script `doggie-diffusion-generate` del repositorio fuente), ONNX Runtime (demo de navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. La generacion requiere 1.000 pasos de denoising con sampler coseno, lo que condiciona la latencia, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Doggie Diffusion | 31,8 M | 64x64 | Ninguno (incondicional) | CC0 1.0 | Hugging Face, ONNX |
| DDPM original (Ho et al., 2020) | ~36 M (CIFAR-10) | 32x32 | Ninguno | Codigo abierto (MIT) | Repositorio de investigacion |
| Modelos texto-a-imagen tipo Stable Diffusion | Cientos de millones a miles de millones | 512x512 o superior | Texto | Varía (CreativeML, etc.) | Hugging Face, ecosistema amplio |

La comparacion con Stable Diffusion u otros modelos texto-a-imagen no es directa: Doggie Diffusion no acepta prompts y su resolucion es muy inferior. Frente al DDPM original de CIFAR-10, el planteamiento es analogo (difusion incondicional de baja resolucion entrenada con recursos limitados), aunque sobre un dataset distinto y con atencion espacial a dos resoluciones. No se dispone de datos de benchmarks que permitan una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Generacion incondicional: no acepta prompts de texto ni ningun otro condicionamiento; solo se controla mediante semilla.
- Resolucion muy baja (64x64), insuficiente para la mayoria de aplicaciones de produccion.
- Calidad irregular: el propio autor documenta resultados borrosos y caras distorsionadas en la rejilla de 100 semillas.
- Sin evaluacion de sesgos ni de cobertura de razas: no se midio la representacion del dataset ni posibles sesgos en las imagenes generadas.
- Riesgo de alucinacion visual en el sentido de artefactos y estructuras anatomicas incorrectas, habitual en difusion de baja resolucion.
- Licencia CC0 1.0 solo cubre los derechos que el autor posee sobre los pesos; no cubre el codigo fuente, las imagenes de muestra ni los datos de entrenamiento, ni otorga derechos de terceros.
- El dataset de entrenamiento (SDIP Dogs) tiene sus propias condiciones de uso, que no se detallan en la informacion disponible.
- Sin mantenimiento ni soporte: descargas y likes nulos en el momento de la consulta, sin garantias de actualizacion.
- No apto para tareas de texto, codigo, razonamiento, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/williamoverton/doggie-diffusion
- Pagina del proyecto y demo: https://overton.engineering/projects/doggie-diffusion
- Codigo fuente fijado (PyTorch): https://github.com/williamoverton/models-from-scratch/tree/eaf9e240453356d3fd86fd9190f7bb023142ff83/src/doggie-diffusion
- Dataset SDIP Dogs: https://huggingface.co/datasets/rmokady/SDIP_dog
- Licencia CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/legalcode
- Galeria de semillas 0-99: https://overton.engineering/projects/doggie-diffusion/seeds-0-99.webp
- Ejemplo de denoising (semilla): https://overton.engineering/projects/doggie-diffusion/seed-example.webp
