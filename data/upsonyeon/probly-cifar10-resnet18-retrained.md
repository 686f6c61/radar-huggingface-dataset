# upsonyeon/probly-cifar10-resnet18-retrained

## Resumen

El repositorio `upsonyeon/probly-cifar10-resnet18-retrained` no contiene un modelo de lenguaje, sino una coleccion de checkpoints de vision por computador entrenados sobre CIFAR-10. Concretamente, agrupa 14 metodos de estimacion de incertidumbre (epistemica y aleatorica) implementados sobre una arquitectura ResNet-18, con tres semillas independientes por metodo (semillas 1 a 3). El autor los publica como reentrenamiento del pool de checkpoints usado en el articulo "Evaluating Epistemic Uncertainty: Beyond OOD Detection and Active Learning" (arXiv 2607.14817v2), cuyo pool original en Weights & Biases devuelve HTTP 403 y, por tanto, no es accesible.

El objetivo es reproducir de forma abierta los resultados de la Tabla 10 de dicho articulo, de modo que investigadores en incertidumbre profunda puedan reconstruir los modelos sin depender de un artefacto privado. Cada checkpoint sigue el formato propio del benchmark `probly` (diccionario con `model_state_dict`, `config`, `metrics` y `train_wall_s`) y se puede recargar con la utilidad `probly_benchmark.utils._build_uncalibrated_model_from_checkpoint`.

La relevancia es acotada pero clara: no es un modelo para produccion ni para inferencia generica, sino un artefacto de investigacion reproducible para comparar metodos bayesianos y de incertidumbre (MC-Dropout, Deep Ensembles, SNGP, Laplace, SWAG, etc.) bajo una receta de entrenamiento identica. El tamano del repositorio (5,7 GB) se explica por la acumulacion de 14 metodos x 3 semillas, incluyendo ensembles de 5 y 10 miembros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales) sobre CIFAR-10; variantes con cabezas de incertidumbre (MC-Dropout, DropConnect, MFVI-BNN, SNGP, DDU, Evidential, PostNet, NatPN, Deep Ensemble, BatchEnsemble, SubEnsemble, Laplace, SWAG) |
| Parametros totales | No disponible de forma explicita; ResNet-18 estandar ronda 11,2 M de parametros, pero el autor no lo declara |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada 32x32x3) |
| Tipos de cuantizacion | No disponible (checkpoints en punto flotante, formato `.pt`) |
| Idiomas soportados | No aplica (clasificacion de imagenes CIFAR-10, 10 clases) |
| Licencia | No declarada en el repositorio; el codigo de `probly` es MIT segun la model card |
| Formato de pesos | `.pt` (PyTorch `state_dict` dentro de un diccionario con `model_state_dict`, `config`, `metrics`, `train_wall_s`) |

## Arquitectura y entrenamiento

La base es una ResNet-18 adaptada a CIFAR-10 (entradas de 32x32), entrenada con SGD (lr 0,1, momentum 0,9, weight decay 5e-4), schedule coseno, 200 epocas, batch de 128, precision mixta (AMP) y grad-clip 1,0, seleccionando los pesos con mejor perdida de validacion. El split es 45.000 imagenes de entrenamiento y 5.000 de validacion, generado con `get_data_train("cifar10", seed, val_split=0.1)` del benchmark `probly`. El aumento de datos se aplica en GPU con las mismas transformaciones del benchmark original (probly en el commit `fb5e06ec`, receta `resnet18_cifar10`).

Sobre esa base se instancian 14 metodos de incertidumbre: desde el ResNet-18 plano (que sirve tambien como red para MC-Dropout con p=0,1 en test) hasta variantes como MC-Dropout p=0,5, DropConnect p=0,5, MFVI-BNN, SNGP, DDU con cabeza GMM ajustada, Evidential (alfa = clip(exp(z)) + 1), PostNet, NatPN, Deep Ensemble de 5 miembros, BatchEnsemble de 10 miembros, SubEnsemble con 10 cabezas `mlp_small`, Laplace de ultima capa con aproximacion KRON y SWAG con posterior de rango 20 (40 epocas a lr 0,05 continuadas desde la base). No hay RLHF ni ajuste por preferencias: es entrenamiento supervisado con etiquetas duras, una por imagen. La innovacion no esta en la arquitectura sino en la reproducibilidad: el autor documenta hardware y fechas de cada semilla (semilla 1 en A100-80GB el 8 de diciembre de 2026; semillas 2 y 3 en A100-40GB el 9 de diciembre de 2026) y publica los scripts `reproduce.py`, `train_one.py` y `gpu_data.py`.

## Capacidades

- Clasificacion de imagenes CIFAR-10 en 10 clases (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Estimacion de incertidumbre epistemica mediante 14 metodos distintos, comparables entre si al compartir receta y split.
- Deteccion de out-of-distribution (OOD) y seleccion activa, que son los dos usos evaluados en el articulo de referencia.
- Calibracion de confianza mediante tecnicas como Laplace, SWAG, SNGP o Evidential.
- Cuantificacion de incertidumbre aleatorica frente a epistemica segun el metodo (DDU, NatPN, PostNet separan ambas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Reproduccion de la Tabla 10 del articulo arXiv 2607.14817v2: cargar cada checkpoint con `_build_uncalibrated_model_from_checkpoint` y recalcular metricas de incertidumbre sin depender del pool original en W&B.
- Benchmarking de metodos de incertidumbre: comparar MC-Dropout, Deep Ensembles, SNGP, Laplace y SWAG bajo una misma receta y tres semillas para medir varianza entre ejecuciones.
- Investigacion en deteccion OOD: usar los checkpoints como referencia para evaluar detectores OOD en CIFAR-10 frente a CIFAR-100 o SVHN.
- Aprendizaje activo simulado: emplear las estimaciones de incertidumbre para seleccionar muestras a etiquetar y validar estrategias de adquisicion.
- Docencia y formacion: ilustrar en un curso de aprendizaje profundo la diferencia entre incertidumbre aleatorica y epistemica con modelos ya entrenados y verificables.
- Desarrollo de metodos de calibracion: usar Laplace o SWAG como linea base para probar nuevas tecnicas de calibracion post-hoc sobre una ResNet-18.
- Validacion de pipelines de incertidumbre en produccion de investigacion: integrar los checkpoints en un framework interno de evaluacion de uncertainty quantification (UQ) sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la Tabla 10 del articulo arXiv 2607.14817v2, pero no incluye cifras concretas (accuracy, ECE, AUROC OOD, etc.) en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para un unico checkpoint ResNet-18 en FP32; los ensembles requieren cargar 5 o 10 miembros en paralelo (estimacion orientativa de 50-120 MB por miembro en FP32, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; para reentrenar, el autor uso A100-80GB (semilla 1) y A100-40GB (semillas 2 y 3).
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) puede cargar e inferir un checkpoint individual; los ensembles de 10 miembros siguen siendo manejables.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El unico camino documentado es PyTorch con la utilidad del benchmark `probly`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| upsonyeon/probly-cifar10-resnet18-retrained | ResNet-18 (~11,2 M, no declarado) | No aplica (32x32) | Clasificacion CIFAR-10 + UQ | No declarada (codigo probly MIT) | Hugging Face, 0 descargas |
| probly/cifar10-benchmark (pool original) | ResNet-18 | No aplica | Clasificacion CIFAR-10 + UQ | No disponible | W&B, HTTP 403 |
| ResNet-18 CIFAR-10 estandar (torchvision) | ~11,2 M | No aplica | Clasificacion CIFAR-10 | BSD-3 | Ampliamente disponible |
| Deep Ensembles CIFAR-10 (referencia Lakshminarayanan et al.) | 5 x ResNet-18 | No aplica | Clasificacion + UQ | No disponible | Repositorios de investigacion |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta agentes ni tool calling. Cualquier expectativa en ese sentido es erronea.
- Solo clasifica CIFAR-10 (10 clases, 32x32); no es un modelo de vision general ni sirve para imagenes de mayor resolucion sin reentrenar.
- Licencia no declarada en el repositorio: el codigo de `probly` es MIT segun la model card, pero la licencia de los pesos no se especifica. Verificar antes de cualquier uso comercial.
- Riesgo de sobreajuste al split de validacion: los pesos se seleccionan por mejor perdida de validacion, lo que puede inflar ligeramente las metricas reportadas.
- El Deep Ensemble tiene 5 miembros en lugar de los 10 del pool original, y el SubEnsemble requiere commits especificos de `probly` (9b35ae48, 1913590, fda32b5), lo que rompe la reproducibilidad exacta con versiones estables.
- El pool original en W&B devuelve HTTP 403: cualquier comparacion con resultados publicados debe hacerse contra la Tabla 10 del articulo, no contra el pool original.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero las estimaciones de incertidumbre pueden estar mal calibradas fuera de la distribucion CIFAR-10.
- Sesgos conocidos: no documentados por el autor; CIFAR-10 tiene sesgos de composicion conocidos en la literatura (clases desbalanceadas en escenarios reales, imagenes de baja resolucion).
- Sin garantias de soporte ni mantenimiento: 0 descargas y 0 likes en el momento de la consulta; el repositorio es un artefacto de investigacion, no un producto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/upsonyeon/probly-cifar10-resnet18-retrained
- Articulo de referencia: arXiv 2607.14817v2, "Evaluating Epistemic Uncertainty: Beyond OOD Detection and Active Learning"
- Codigo del benchmark `probly`: referenciado en la model card (commit `fb5e06ec`), sin URL explicita en la informacion disponible
- Pool original en W&B: `probly/cifar10-benchmark` (devuelve HTTP 403)
- Scripts de reproduccion: `reproduce.py`, `train_one.py`, `gpu_data.py` (en el directorio padre del repositorio, sin URL explicita)
