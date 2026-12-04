# Neural-Labs/cats-dogs-video

## Resumen

Cats & Dogs Video es un adaptador LoRA de tipo text-to-video publicado por Neural-Labs que se monta sobre la combinacion de dos modelos base: el fine-tune fotorrealista de Stable Diffusion 1.5 emilianJR/epiCRealism como modelo de imagen y el modulo de movimiento ByteDance/AnimateDiff-Lightning (variante de 4 pasos) como generador temporal. El repositorio contiene un unico fichero `lora.safetensors` de rango 8 y aproximadamente 4 millones de parametros, aplicado sobre todas las capas de atencion espacial y temporal, con un peso total de repositorio practicamente nulo (0.0 GB segun Hugging Face).

El objetivo declarado es generar clips cortos y realistas de gatos y perros realizando acciones simples (caminar, correr, saltar, caer, sentarse, tumbarse) con una resolucion de 384x256, 8 fotogramas por segundo y una duracion de 2 a 3 segundos (16 o 24 fotogramas). El adaptador se entreno con Diffusion-DPO, una variante de optimizacion por preferencias aplicada a modelos de difusion, usando un reward de video-texto basado en X-CLIP para ordenar pares de clips generados.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de aplicacion de DPO a difusion temporal con recursos minimos (entrenamiento solo en CPU); por otro, el propio autor reconoce en la model card que la ganancia medible del entrenamiento RL es practicamente nula dentro del error estandar, de modo que la calidad final procede casi integramente de los modelos base. Es, por tanto, un ejemplo util de evaluacion honesta y de los limites de un ciclo de preferencias con muy pocos pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre pipeline de difusion text-to-video (Stable Diffusion 1.5 + AnimateDiff-Lightning) |
| Parametros totales | Aproximadamente 4 M en el adaptador LoRA (rango 8); los modelos base no se incluyen en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion; ventana temporal de 16 o 24 fotogramas) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del pipeline base) |
| Idiomas soportados | No disponible (prompts en texto; la model card solo muestra ejemplos en ingles) |
| Licencia | CreativeML OpenRAIL-M (heredada de los modelos base, con sus restricciones de uso) |
| Formato de pesos | safetensors (`lora.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 insertado en todas las capas de atencion espacial y temporal del pipeline AnimateDiff que opera sobre epiCRealism. El modulo de movimiento es AnimateDiff-Lightning en su variante de 4 pasos, lo que reduce el coste de inferencia respecto al AnimateDiff original. La resolucion nativa de generacion es 384x256 a 8 fps, con clips de 16 o 24 fotogramas (2-3 segundos).

El entrenamiento siguio un esquema de Diffusion-DPO: se generaron 72 clips correspondientes a 24 combinaciones de animal (gato/perro) y accion, se puntuaron con un reward X-CLIP video-texto (microsoft/xclip-base-patch32) y se construyeron 22 pares preferidos, entrenando durante 3 epocas exclusivamente en CPU. No se reporta el numero de tokens ni un dataset de imagenes o video adicional: el senal de entrenamiento procede de las muestras autogeneradas y del ranking automatico. La innovacion metodologica es la aplicacion de DPO a un adaptador temporal de difusion con un presupuesto de computo minimo, aunque el propio autor admite que el volumen es insuficiente para producir un cambio medible.

## Capacidades

- Generacion de video corto text-to-video de gatos y perros en escenarios fotorrealistas, con acciones simples: caminar, correr, saltar, caer, sentarse y tumbarse.
- Control de movimiento mediante prompts descriptivos del desplazamiento ("camina de izquierda a derecha, las patas dando pasos"), que segun el autor producen mas movimiento que prompts de estilo fotografico.
- Composicion sobre dos modelos base: hereda las capacidades de epiCRealism (fotorrealismo de SD 1.5) y de AnimateDiff-Lightning (movimiento temporal con 4 pasos de muestreo).
- Inferencia rapida en GPU (unos segundos por clip) y viable en CPU (aproximadamente 2 minutos para 16 fotogramas y 3 minutos para 24 en un procesador de 4 nucleos).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de video, no un modelo de lenguaje.
- Capacidades multilingues: no documentadas; los ejemplos de la model card estan en ingles.
- No dispone de modo thinking, vision de entrada, audio ni otras modalidades adicionales.

## Casos de uso

- Prototipado rapido de clips de mascotas para redes sociales: el modelo genera en segundos (GPU) clips de 2-3 segundos a 384x256 utiles como borradores o storyboards animados antes de una produccion mayor.
- Generacion de material de prueba para pipelines de video: al ser un LoRA ligero sobre un pipeline diffusers estandar, se puede integrar en tests automatizados de renderizado, codificacion y post-proceso sin coste elevado.
- Demostraciones educativas de Diffusion-DPO: el repositorio documenta el flujo completo (generacion de pares, reward X-CLIP, entrenamiento en CPU) y sirve como caso de estudio reproducible en cursos de IA generativa.
- Creacion de assets para videojuegos o apps moviles: clips cortos en bucle de animales caminando o sentados pueden usarse como sprites animados o placeholders en prototipos de bajo presupuesto.
- Investigacion sobre evaluacion de modelos generativos: la model card incluye una comparacion base frente a LoRA con semillas fijas y error estandar, util como plantilla de evaluacion honesta en experimentos de RL para difusion.
- Generacion de contenido para campanas de refugios o protectoras de animales: clips ilustrativos de perros y gatos en acciones cotidianas para publicaciones sin necesidad de rodaje.
- Pruebas de concepto de video generativo en hardware modesto: al requerir solo CPU para el entrenamiento del adaptador y pocos segundos de GPU para inferencia, es adecuado para laboratorios con recursos limitados.

## Benchmarks y rendimiento

La model card reporta una evaluacion sobre sujetos no vistos en el entrenamiento (gato gris, perro marron), con 24 clips y las mismas semillas con y sin LoRA:

| Metrica | Base | + LoRA | Delta (mas/menos error estandar) |
|---|---|---|---|
| Reward X-CLIP (objetivo del RL) | 0.211 | 0.221 | +0.010 mas/menos 0.016 |
| X-CLIP top-1 accion/animal | 37.5% | 41.7% | +4 puntos mas/menos 11 |
| CLIP (juez independiente) top-1 | 66.7% | 66.7% | 0 |

El propio autor concluye que la ejecucion de RL fue demasiado pequena para cambiar el modelo de forma medible y que las salidas con y sin LoRA son practicamente identicas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de difusion de video.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ejecutarse sobre Stable Diffusion 1.5 y AnimateDiff-Lightning, el pipeline completo cabe en GPU de consumo, aunque el repositorio solo aporta el LoRA de 4 M de parametros.
- GPU recomendadas: no especificadas por el autor; por la familia de modelos base, una RTX 3060 o superior es suficiente en la practica, y una RTX 4090 o A100 reducen la latencia a pocos segundos por clip.
- CPU: el autor reporta aproximadamente 2 minutos para 16 fotogramas y 3 minutos para 24 fotogramas en un procesador de 4 nucleos, lo que permite inferencia sin GPU.
- Despliegue: libreria diffusers con torch, transformers, accelerate, peft, safetensors, imageio e imageio-ffmpeg; el repositorio incluye un `inference.py` de ejemplo. Compatible con el ecosistema diffusers; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: unos segundos por clip en GPU y minutos en CPU, segun el autor; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cats & Dogs Video (este) | Aproximadamente 4 M (LoRA) sobre SD 1.5 + AnimateDiff-Lightning | 16-24 fotogramas, 8 fps, 384x256 | Reward X-CLIP 0.221; CLIP top-1 66.7% | CreativeML OpenRAIL-M | Hugging Face, diffusers |
| AnimateDiff-Lightning (ByteDance) | Modulo de movimiento sobre SD 1.5 | Igual pipeline temporal, 4 pasos | No disponible en esta informacion | CreativeML OpenRAIL-M | Hugging Face, diffusers |
| epiCRealism (emilianJR) | Modelo de imagen SD 1.5 | No aplica (solo imagen) | No disponible en esta informacion | CreativeML OpenRAIL-M | Hugging Face, diffusers |
| Otros LoRA de video sobre AnimateDiff | Variable | Variable | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El entrenamiento RL no produjo una mejora medible: el delta en reward X-CLIP (+0.010) esta dentro del error estandar (mas/menos 0.016) y el juez CLIP independiente no muestra cambio alguno.
- Las acciones rapidas (saltar, correr) suelen renderizarse como estar de pie o dar pasos en el sitio; "caerse" tiende a parecer agacharse o tumbarse.
- Los prompts que describen el movimiento de forma explicita funcionan mucho mejor que los prompts de estilo fotografico, lo que limita la previsibilidad en produccion.
- Resolucion baja (384x256) y duracion muy corta (2-3 segundos), insuficientes para la mayoria de aplicaciones comerciales de video.
- Sesgos conocidos: no documentados; el modelo esta entrenado sobre gatos y perros y no se evalua su comportamiento con otras especies, estilos o contextos.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion de la generacion SD 1.5; no se reportan metricas de fidelidad anatomica.
- Restricciones de licencia: CreativeML OpenRAIL-M incluye restricciones de uso basadas en el uso (use-based restrictions) que deben revisarse antes de cualquier despliegue comercial; se heredan de los modelos base.
- Idiomas no documentados: la model card solo muestra prompts en ingles, por lo que el comportamiento con castellano u otros idiomas no esta verificado.
- El repositorio no incluye los pesos base; es necesario descargar epiCRealism y AnimateDiff-Lightning por separado y respetar sus licencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neural-Labs/cats-dogs-video
- Space de Neural Labs con muestras y codigo: https://huggingface.co/spaces/Neural-Labs/Neural-Labs
- Modelo base de imagen epiCRealism: https://huggingface.co/emilianJR/epiCRealism
- Modulo de movimiento AnimateDiff-Lightning: https://huggingface.co/ByteDance/AnimateDiff-Lightning
- Reward model X-CLIP: https://huggingface.co/microsoft/xclip-base-patch32
