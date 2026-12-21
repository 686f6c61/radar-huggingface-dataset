# Sohana08/sr-repro-at-resnet18-cifar10

## Resumen

`Sohana08/sr-repro-at-resnet18-cifar10` es un checkpoint de ResNet-18 entrenado con entrenamiento adversario (AT) sobre CIFAR-10, publicado como reproduccion independiente de la Tabla 1 del articulo "Test-Time Defense Against Adversarial Attacks via Stochastic Resonance of Latent Ensembles" (arXiv:2510.03224). No es un modelo de lenguaje ni un modelo fundacional: es una red convolucional de vision para clasificacion de imagenes de 32x32 píxeles en 10 clases, utilizada como banco de pruebas para validar una defensa adversarial en tiempo de inferencia denominada Stochastic Resonance (SR).

La defensa SR consiste en aplicar traslaciones enteras de píxeles a la entrada, realinear los mapas de caracteristicas del cuello de botella sobre la retícula de la imagen y promediarlos antes de la capa lineal final. El autor del repositorio reimplemento el metodo a partir del Apendice G del articulo porque no encontro codigo publico del articulo original, y entreno su propio ResNet-18 con la receta CAS/FSR (ataque PGD-10 en entrenamiento, eps 8/255, alpha 2/255, 100 epocas, learning rate 0.1 con decaimiento a 0.01 en la epoca 75 y a 0.001 en la 90).

La relevancia es metodologica: el repositorio documenta una verificacion de reproducibilidad con criterio de falsacion fijado de antemano y un veredicto explicito ("VERIFIED"), incluyendo desviaciones respecto al articulo y resultados tanto frente a ataques PGD-20 no adaptativos como totalmente adaptativos. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB (probablemente por redondeo del checkpoint).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red neuronal convolucional) |
| Parametros totales | no disponible (no se indica en la model card; ResNet-18 estandar para CIFAR-10 ronda los 11 millones, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagenes CIFAR-10 de 32x32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoint PyTorch, archivo `at_resnet18_cifar10.pth`) |

## Arquitectura y entrenamiento

La arquitectura es un ResNet-18 convolucional estandar adaptado a CIFAR-10 (imagenes de 32x32 píxeles, 10 clases). El entrenamiento es de tipo adversario (AT, adversarial training) con la receta denominada CAS/FSR: ataque PGD-10 durante el entrenamiento con epsilon 8/255 y paso alpha 2/255, 100 epocas, learning rate inicial 0.1 con decaimiento a 0.01 en la epoca 75 y a 0.001 en la epoca 90. El autor indica que entreno su propio checkpoint porque no encontro ningun checkpoint publico que coincidiera con la linea base del articulo.

La innovacion evaluada no esta en el entrenamiento sino en la defensa en tiempo de inferencia (Stochastic Resonance): se generan traslaciones enteras de la imagen de entrada, se pasan por la red, se realinean los mapas de caracteristicas del cuello de botella sobre la retícula de la entrada y se promedian antes de la capa lineal final. El autor reimplemento esta defensa desde el Apendice G del articulo, ya que no localizo codigo del articulo original (el GitHub del autor tiene 20 repos publicos sin repositorio para este trabajo; `donglao/srt` corresponde a su codigo de ICML-2024 "Stochastic Resonance Transformers" y `donglao/sr` es una pagina HTML de proyecto). Se mencionan como desviaciones: checkpoint entrenado por el reproductor en lugar de los autores, uso de matmul/conv en TF32, evaluacion TTE solo con traslaciones, y barrido de d=1..3 porque el articulo no especifica que valor de d usa la Tabla 1.

## Capacidades

- Clasificacion de imagenes CIFAR-10 (10 clases, entrada 32x32) mediante ResNet-18.
- Evaluacion de robustez adversarial frente a ataques PGD-20 con epsilon 8/255, paso 0.1*eps y perdida de entropia cruzada.
- Defensa test-time mediante Stochastic Resonance (SR): traslaciones enteras de la entrada con realineado y promedio de mapas de caracteristicas del cuello de botella.
- Evaluacion de la variante TTE (translations-only) con d=2.
- Evaluacion frente a ataques totalmente adaptativos (el atacante retropropaga a traves de cada pasada trasladada y de la agregacion de caracteristicas en cada paso de PGD).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, soporte de agentes ni capacidades multilingues: es un clasificador de imagenes de dominio especifico.

## Casos de uso

- Verificacion de reproducibilidad de resultados cientificos: el repositorio sirve para comprobar de forma independiente la Tabla 1 del articulo arXiv:2510.03224, con un criterio de falsacion fijado antes de la ejecucion (base + aproximadamente 2 puntos; barra concreta de 52.74% frente a la base medida de 50.74%, y 50.22% frente a la base del articulo de 48.22%).
- Investigacion en defensas adversariales test-time: permite comparar SR frente a la linea base sin defensa y frente a TTE bajo el mismo checkpoint y el mismo protocolo de ataque PGD-20.
- Estudio de ataques adaptativos: el script y el checkpoint permiten reproducir ataques totalmente adaptativos que retropropagan a traves de las pasadas trasladadas, un escenario necesario para evaluar defensas que no deben ser "ofuscacion por gradiente".
- Docencia y formacion en seguridad de modelos: el repositorio incluye un explicador interactivo (Space) y un registro de ejecucion con fallos, util para ensenar metodologia de evaluacion adversarial y reproducibilidad.
- Punto de partida para experimentos con otras arquitecturas o datasets: el script `sr_repro.py` con etapas de smoke/train/eval y las dependencias fijadas (`requirements.txt`, `pyproject.toml` + `uv.lock` con hashes para `uv sync --frozen`) facilitan adaptar la receta CAS/FSR y la defensa SR a otros modelos.
- Auditoria de defensas en pipelines de vision: como referencia de como se debe medir una defensa test-time (clean accuracy, ataque no adaptativo y ataque totalmente adaptativo) antes de desplegar cualquier mecanismo similar en produccion.

## Benchmarks y rendimiento

Resultados de la model card (PGD-20, eps=8/255, paso 0.1*eps, sin inicio aleatorio, perdida CE, conjunto de test completo de 10k imagenes):

| Setting | Paper | This run |
|---|---|---|
| Clean, base | 85.02 | 84.85 |
| Clean, SR (mejor d) | 84.93 | 84.91 |
| PGD-20 no adaptativo, base | 48.22 | 50.74 |
| PGD-20 no adaptativo, SR d=1/2/3 | 56.08 (mejor) | 54.37 / 55.59 / 56.56 |
| PGD-20 no adaptativo, TTE (solo traslaciones, d=2) | 53.00 | 55.62 |
| PGD-20 totalmente adaptativo, SR d=1/2/3 | 53.58 | 52.96 / 53.53 / 53.83 |
| PGD-20 totalmente adaptativo, TTE d=2 | no disponible | 53.35 |

Notas del autor: el veredicto es "VERIFIED"; el ataque totalmente adaptativo se mantiene por encima del umbral de falsacion fijado de antemano (52.74% con la base medida de 50.74%, y 50.22% frente a la base del articulo de 48.22%; se supera en ambos casos). La precision limpia apenas cambia (base 84.85; SR d=1 84.91, d=2 84.84, d=3 84.86). La base del reproductor es aproximadamente 2.5 puntos mas robusta que la del articulo (50.74 frente a 48.22), lo que reduce el delta SR-vs-base (+3.1 puntos adaptativo aqui frente a +5.4 puntos en el articulo).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de un ResNet-18 para CIFAR-10 (checkpoint en un repo de 0.0 GB redondeado) es esperable que quepa en cualquier GPU consumer, pero no se proporciona una cifra concreta.
- GPU recomendadas: no disponible. El autor menciona uso de matmul/conv en TF32, lo que sugiere ejecucion en GPU NVIDIA, pero no especifica modelo.
- GPU consumer: previsiblemente cabe en cualquier GPU consumer moderna (el modelo es una CNN pequena), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). El despliegue se realiza ejecutando `sr_repro.py` con las dependencias fijadas en `requirements.txt` o reconstruyendo el entorno con `uv sync --frozen`.
- Latencia y throughput: no disponibles. La defensa SR multiplica el coste de inferencia por el numero de traslaciones evaluadas (d=1..3 en los experimentos), pero no se publican medidas de latencia.

## Comparativa con modelos similares

No se dispone de una comparativa formal con otros modelos en la informacion proporcionada. Como referencias dentro del mismo trabajo, la model card compara el checkpoint con la linea base del articulo (ResNet-18 con AT, base PGD-20 de 48.22 frente a 50.74 en esta reproduccion) y con la variante TTE (translations-only). No se proporcionan datos de otros checkpoints publicos de ResNet-18 AT sobre CIFAR-10.

| Modelo | Parametros | Contexto | Clean acc | PGD-20 no adapt. | PGD-20 adapt. | Licencia |
|---|---|---|---|---|---|---|
| ResNet-18 AT del articulo (linea base) | no disponible | no aplica | 85.02 | 48.22 | no disponible | no disponible |
| Este checkpoint (base sin SR) | no disponible | no aplica | 84.85 | 50.74 | no disponible | MIT |
| Este checkpoint + SR d=3 | no disponible | no aplica | 84.86 | 56.56 | 53.83 | MIT |
| Este checkpoint + TTE d=2 | no disponible | no aplica | no disponible | 55.62 | 53.35 | MIT |

## Limitaciones y advertencias

- Es un modelo de clasificacion de imagenes de dominio muy acotado (CIFAR-10, 32x32, 10 clases); no sirve para tareas generales de vision ni de lenguaje.
- El checkpoint no es el de los autores del articulo: fue entrenado por el reproductor con la receta CAS/FSR, lo que introduce diferencias respecto a la linea base original (base PGD-20 de 50.74 frente a 48.22).
- La defensa SR se reimplemento desde el Apendice G del articulo, no desde codigo oficial (no se encontro repositorio del articulo).
- El articulo no especifica que valor de d usa la Tabla 1; el reproductor barrio d=1..3, por lo que la comparacion exacta con la tabla original es aproximada.
- Se uso TF32 en matmul y convolucion, lo que puede introducir pequenas diferencias numericas frente a FP32.
- La evaluacion TTE se limito a traslaciones (d=2); no se evaluaron otras transformaciones.
- El delta de mejora de SR frente a la base es menor que en el articulo (+3.1 puntos adaptativo frente a +5.4 puntos) debido a que la base del reproductor es mas robusta.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el modelo no esta pensado para produccion y no se ofrecen garantias de robustez frente a ataques no evaluados.
- Riesgo de sobreestimacion de robustez si se evalua solo con ataques no adaptativos: la model card insiste en la necesidad de ataques totalmente adaptativos.
- No se proporcionan datos de sesgo, idioma ni contexto porque no aplican a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sohana08/sr-repro-at-resnet18-cifar10
- Articulo: https://arxiv.org/abs/2510.03224v2
- Dataset con registro de ejecucion (incluye fallos): https://huggingface.co/datasets/Sohana08/sr-repro-arxiv-2510-03224
- Explicador interactivo y resultados (Space): https://huggingface.co/spaces/Sohana08/sr-repro-2510-03224
- Codigo relacionado del autor del articulo (ICML-2024, no este trabajo): `donglao/srt`
- Pagina HTML de proyecto del autor del articulo: `donglao/sr`
- Badge y prompt de ML Intern: https://hf.co/chat?mode=ml-intern
