# tankucc1no/CARE-OPD-Dense-SD3.5-Medium

## Resumen

CARE-OPD Dense para SD3.5 Medium es un adaptador LoRA en formato PEFT que se acopla al transformer de Stable Diffusion 3.5 Medium (Stability AI) para aplicar destilacion on-policy (on-policy distillation, OPD) en modelos de difusion texto-a-imagen. Lo publica el usuario tankucc1no como checkpoint de reproduccion (paso 751, EMA del estudiante) de la receta CARE-OPD descrita en el articulo arXiv:2612.16783, y es relevante porque permite evaluar y reproducir tecnicas de alineamiento por recompensas compuestas sobre un modelo de difusion abierto sin entrenar desde cero.

El adaptador ocupa aproximadamente 0,1 GB y se distribuye como `adapter_model.safetensors` mas `adapter_config.json`, requiriendo descargar por separado el modelo base bajo sus terminos de acceso. El entrenamiento se rehizo desde cero en cuatro GPU AMD Instinct MI355X (ROCm 7.1) con la misma semilla (42), batch global de 36 rollouts y 751 actualizaciones de optimizador que el run original en cuatro NVIDIA GH200, lo que permite comparar la fidelidad de la reproduccion frente a los resultados del articulo.

No es un modelo de lenguaje: no genera texto ni codigo, sino imagenes a partir de prompts textuales, y su interes principal es metodologico (alineamiento de difusion, composicion de recompensas y reproducibilidad en hardware AMD).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el transformer de Stable Diffusion 3.5 Medium (difusion texto-a-imagen) |
| Parametros totales | no disponible (adaptador LoRA de rango 32 sobre el transformer base; el repo pesa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible (inferencia documentada en FP16; VAE en FP32) |
| Idiomas soportados | no disponibles (prompts en texto; el modelo base no declara lista de idiomas) |
| Licencia | other / stabilityai-ai-community (heredada del modelo base) |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

Otros datos tecnicos del adaptador: LoRA de rango 32, alpha 64, optimizador AdamW con learning rate 0,0003; entrenamiento en FP16 con PyTorch 2.10.0; 10 pasos Euler por rollout a 512 x 512 con supervision en los primeros nueve pasos; CFG del estudiante 4,5 y CFG de profesor/referencia 4,5, 4,5 y 1,0; presupuestos de extrapolacion 1,25 (preferencia), 2 (OCR) y 2 (GenEval).

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT al transformer de Stable Diffusion 3.5 Medium, un modelo de difusion texto-a-imagen. La tecnica CARE-OPD (on-policy distillation) entrena un estudiante LoRA a partir de rollouts generados por el propio estudiante, supervisados con senales de tres adaptadores profesor procedentes de DiffusionOPD (arXiv:2605.15055) y una referencia con CFG 1,0. El objetivo es componer multiples recompensas (preferencia, OCR, composicion de atributos) en una unica politica de estudiante sin perder fidelidad al modelo base.

El run publicado se reentreno desde cero en 4 x AMD Instinct MI355X (ROCm 7.1, PyTorch 2.10.0) con semilla 42, batch global de 36 rollouts (4 GPU x 3 prompts x 3 lotes de profesor) y 751 pasos de optimizador, en aproximadamente 2,00 horas segun marcas de tiempo (el run original en 4 x NVIDIA GH200 con CUDA 12.6 tardo 4,1 h). La receta es `mopd_carex_pt2` con Python 3.10.20 y FP16. El entrenador denso omite las consultas finales no usadas de profesor y referencia, tal como se documenta en la guia de experimentos del repositorio.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512 x 512 con 40 pasos de inferencia y CFG 4,5.
- Composicion de atributos y relaciones espaciales (evaluada con GenEval, 97,13 % en este checkpoint).
- Renderizado de texto legible dentro de la imagen (evaluado con OCR, 95,11 %).
- Alineamiento con preferencias humanas y esteticas (PickScore, HPSv2.1, ImageReward, Aesthetic).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingues: no disponibles; el soporte depende del codificador de texto del modelo base.
- No dispone de modo de pensamiento ni de etiquetas think; no procesa audio ni video.

## Casos de uso

- Investigacion en alineamiento de modelos de difusion: el adaptador sirve como checkpoint de referencia para reproducir CARE-OPD y comparar destilacion on-policy frente a fine-tuning con recompensas clasico sobre SD3.5 Medium.
- Evaluacion de composicion de recompensas: permite medir como interactuan senales de preferencia, OCR y atributos (GenEval) al combinarse en un unico estudiante, usando el evaluador CARE-OPD a 512 x 512, 40 pasos y CFG 4,5.
- Generacion de imagenes con texto integrado: el 95,11 % en OCR lo hace adecuado para prototipos de carteles, rotulos o mockups donde el prompt exige texto legible, siempre validando el resultado.
- Reproducibilidad en hardware AMD: al haberse entrenado en MI355X con ROCm 7.1, sirve de referencia para equipos que quieran replicar pipelines de destilacion de difusion fuera del ecosistema CUDA.
- Benchmarking de adaptadores LoRA: su formato PEFT estandar permite cargarlo con `PeftModel.from_pretrained` sobre el transformer base y compararlo con otros adaptadores en el mismo pipeline de Diffusers.
- Estudio de fidelidad de reproduccion: la comparacion entre el run GH200 del articulo y este run MI355X (diferencias de 0,01 a 0,04 en las metricas) permite analizar la sensibilidad del entrenamiento al hardware y al entorno de software.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los conjuntos de test completos (evaluador CARE-OPD a 512 x 512, 40 pasos, CFG 4,5, FP16, ruido inicial aleatorio; suite de preferencia con 2.048 prompts, GenEval con 2.212 ejemplos):

| Metrica | Articulo (GH200) | Este checkpoint (MI355X) |
|---|---:|---:|
| PickScore | 23,70 | 23,69 |
| CLIPScore | 30,50 | 30,47 |
| HPSv2.1 | 37,16 | 37,12 |
| Aesthetic | 6,72 | 6,71 |
| ImageReward | 1,61 | 1,60 |
| OCR (%) | 95,09 | 95,11 |
| GenEval (%) | 97,00 | 97,13 |

Notas del autor: las puntuaciones provienen de un unico run de entrenamiento y una evaluacion completa por suite; la mayoria de diferencias caen dentro de dos veces la desviacion estandar de evaluacion del articulo. En OCR, el sampler legacy de cuatro rangos rellena 1.018 prompts a 1.020 filas; quedandose con el primer resultado por ID se obtiene 95,10 %. GenEval informa de la recompensa composicional continua multiplicada por 100, con credito parcial por restricciones satisfechas, y se reejecuto tras un timeout de sincronizacion. No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base SD3.5 Medium en FP16 (el adaptador anade solo unos 0,1 GB). El ejemplo oficial ejecuta el pipeline completo en una GPU con `torch.float16` y el VAE en `float32`.
- GPU recomendadas: el entrenamiento se realizo en 4 x AMD Instinct MI355X y el run original en 4 x NVIDIA GH200; para inferencia se asume una GPU con soporte FP16, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; no se indica si SD3.5 Medium con este adaptador cabe en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: Diffusers 0.32.2 + Transformers 4.49.0 + PEFT 0.14.0 + Accelerate 1.13.0 con `StableDiffusion3Pipeline` y `PeftModel.from_pretrained` sobre `pipe.transformer`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles. Solo se indica que el entrenamiento de 751 pasos en 4 x MI355X tardo aproximadamente 2,00 horas, dato que el autor advierte que no debe usarse como benchmark de GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CARE-OPD Dense SD3.5 Medium (este) | LoRA sobre SD3.5 Medium | no disponible (adaptador de 0,1 GB) | no aplica | PickScore 23,69; GenEval 97,13 %; OCR 95,11 % | stabilityai-ai-community | Hugging Face (tankucc1no) |
| Stable Diffusion 3.5 Medium (base) | Difusion texto-a-imagen | no disponible en la informacion | no aplica | no disponible en la informacion | stabilityai-ai-community | Hugging Face (stabilityai) |
| DiffusionOPD (adaptadores profesor) | Adaptadores para destilacion OPD | no disponible | no aplica | no disponible en la informacion | CC BY 4.0 (segun la model card del profesor) | Hugging Face (quanhaol) |

No se dispone de datos de benchmarks del modelo base ni de los adaptadores profesor en la informacion proporcionada, por lo que no es posible cuantificar la mejora atribuible al adaptador CARE-OPD frente a SD3.5 Medium sin adaptador.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion en alineamiento de difusion, composicion de recompensas y reproducibilidad; no se declara soporte para produccion.
- El adaptador puede heredar los sesgos y limitaciones de seguridad del modelo base SD3.5 Medium.
- Las puntuaciones de recompensa no garantizan correccion ni seguridad de las imagenes generadas; puede haber alucinacion visual (objetos, texto o atributos incorrectos) pese a las metricas altas.
- Las metricas proceden de un unico run de entrenamiento y una unica evaluacion por suite; no hay intervalos de confianza propios ni validacion independiente en la informacion disponible.
- El checkpoint corresponde a un run en hardware distinto (MI355X) al del articulo (GH200), con pequenas diferencias de puntuacion; no debe asumirse equivalencia exacta con la Tabla 2 del paper.
- Licencia `other` con nombre `stabilityai-ai-community`: el uso comercial esta sujeto a los terminos de la licencia comunitaria de Stability AI del modelo base, que debe descargarse por separado aceptando sus condiciones.
- No se declaran idiomas soportados; el rendimiento con prompts en idiomas distintos del ingles no esta documentado.
- El paquete no incluye el modelo base ni los adaptadores profesor; sin el base no es funcional.
- Los campos heredados `sample.batch_size` y `num_epochs` de la configuracion no controlan el run; el entrenador denso usa `sample.train_batch_size=3` y `max_steps=751`.

## Enlaces

- Hugging Face: https://huggingface.co/tankucc1no/CARE-OPD-Dense-SD3.5-Medium
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Articulo CARE-OPD: https://arxiv.org/abs/2612.16783
- Articulo DiffusionOPD: https://arxiv.org/abs/2605.15055
- Repositorio de codigo de entrenamiento y evaluacion: https://github.com/tankuccino/CARE-OPD
- Evaluador CARE-OPD: https://github.com/tankuccino/CARE-OPD/blob/89191233b836596e90814ad1420a013170db503b/care_opd/evaluation.py
- Guia de experimentos: https://github.com/tankuccino/CARE-OPD/blob/89191233b836596e90814ad1420a013170db503b/docs/experiments.md
- Model card del profesor DiffusionOPD: https://huggingface.co/quanhaol/DiffusionOPD
