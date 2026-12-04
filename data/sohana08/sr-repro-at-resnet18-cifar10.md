# Sohana08/sr-repro-at-resnet18-cifar10

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un artefacto de investigación reproducible: un checkpoint de ResNet-18 entrenado con entrenamiento adversario (AT) sobre CIFAR-10, junto con el código para reproducir la Tabla 1 del artículo "Test-Time Defense Against Adversarial Attacks via Stochastic Resonance of Latent Ensembles" (arXiv:2510.03224). El autor, Sohana08, lo publica como reproducción independiente de una defensa de tipo test-time basada en resonancia estocástica (SR): traslaciones enteras de píxel de la entrada, realineación de los mapas de características del cuello de botella sobre la retícula de entrada y promediado antes de la capa lineal final.

El problema que aborda es la robustez adversarial en visión por computador: cómo mantener la precisión bajo ataques PGD sin degradar la precisión limpia. La relevancia actual radica en que valida (o refuta) una defensa publicada mediante un criterio de falsación pre-registrado, algo poco habitual en la literatura de robustez adversarial. El checkpoint se entrenó con la receta CAS/FSR (ataque PGD-10, eps 8/255, alpha 2/255, 100 épocas) porque no existía un checkpoint público que coincidiera con la línea base del artículo.

El modelo es una ResNet-18 estándar (arquitectura convolucional, aproximadamente 11,2 millones de parámetros) para clasificación de 10 clases en imágenes de 32x32 píxeles. No es un modelo generativo ni tiene capacidades de lenguaje, tool calling o agentes. Su interés es exclusivamente metodológico y de evaluación de defensas adversariales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 convolucional (clasificador de imágenes) |
| Parametros totales | ~11,2 millones (ResNet-18 estándar; no confirmado explícitamente en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen 32x32x3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch checkpoint: `at_resnet18_cifar10.pth`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 convencional adaptada a CIFAR-10 (entrada de 32x32 píxeles, 10 clases de salida). El entrenamiento sigue la receta CAS/FSR descrita en el artículo: ataque PGD-10 durante el entrenamiento con eps 8/255 y alpha 2/255, 100 épocas, con decaimiento de learning rate de 0,1 a 0,01 en la época 75 y a 0,001 en la época 90. Se entrenó desde cero porque no existía un checkpoint público que replicara la línea base del paper.

La innovación evaluada no está en el entrenamiento sino en la defensa test-time: la resonancia estocástica (SR) aplica traslaciones enteras de píxel a la entrada, realinea los mapas de características del cuello de botella sobre la retícula de entrada y los promedia antes de la capa lineal final, según el Apéndice G del artículo. El autor barrió desplazamientos d=1, 2 y 3, ya que el paper no especifica qué valor de d usa la Tabla 1. También evaluó una variante TTE (translations-only) y un ataque totalmente adaptativo en el que el atacante retropropaga a través de cada pasada trasladada y de la agregación de características en cada paso de PGD.

## Capacidades

- Clasificación de imágenes de CIFAR-10 en 10 clases (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Robustez adversarial frente a ataques PGD-20 con eps 8/255, tanto no adaptativos como totalmente adaptativos.
- Defensa test-time mediante resonancia estocástica de traslaciones enteras con agregación de características del cuello de botella.
- Evaluación reproducible: script único (`sr_repro.py`) con etapas de smoke test, entrenamiento y evaluación, más `requirements.txt` con versiones exactas.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión general, audio ni modo de razonamiento. Es un clasificador de imágenes de dominio restringido.

## Casos de uso

- Reproducción y verificación de resultados publicados: permite a un investigador reentrenar y reevaluar la Tabla 1 del artículo arXiv:2510.03224 con un criterio de falsación pre-registrado, comparando las cifras propias con las del paper.
- Evaluación de defensas test-time: sirve como banco de pruebas para medir cómo afecta la resonancia estocástica a la precisión limpia y a la robustez bajo PGD-20 no adaptativo y totalmente adaptativo.
- Estudio de ataques adaptativos: el código incluye la variante en la que el atacante retropropaga a través de las pasadas trasladadas y de la agregación, lo que permite analizar el coste y la eficacia de ataques conscientes de la defensa.
- Docencia en robustez adversarial: un checkpoint pequeño (ResNet-18 sobre CIFAR-10) es adecuado para prácticas y cursos donde se quiera ilustrar entrenamiento adversario y defensas test-time sin grandes recursos de cómputo.
- Punto de partida para investigación en agregación de características: el mecanismo de realineación y promediado del cuello de botella puede adaptarse a otras arquitecturas o datasets para estudiar su transferibilidad.
- Auditoría de afirmaciones en papers: el registro de ejecución (incluidas las fallas) publicado en el dataset asociado permite auditar el proceso completo, no solo el resultado final.

## Benchmarks y rendimiento

Resultados de la reproducción (PGD-20, eps=8/255, step 0,1*eps, sin inicio aleatorio, pérdida CE, conjunto de test completo de 10k), comparados con las cifras del paper:

| Configuracion | Paper | Esta ejecucion |
|---|---|---|
| Clean, base | 85,02 | 84,85 |
| Clean, SR (mejor d) | 84,93 | 84,91 |
| PGD-20 no adaptativo, base | 48,22 | 50,74 |
| PGD-20 no adaptativo, SR d=1/2/3 | 56,08 (mejor) | 54,37 / 55,59 / 56,56 |
| PGD-20 no adaptativo, TTE (solo traslaciones, d=2) | 53,00 | 55,62 |
| PGD-20 totalmente adaptativo, SR d=1/2/3 | 53,58 | 52,96 / 53,53 / 53,83 |
| PGD-20 totalmente adaptativo, TTE d=2 | no disponible | 53,35 |

Veredicto del autor: la afirmación del paper sobrevive a la falsación según el criterio pre-registrado (SR adaptativo 53,83 % > base + 2 pt = 52,74 %; caída en limpio de 0,01 pt < 1 pt). El modelo base de esta reproducción es aproximadamente 2,5 pt más robusto que el del paper (50,74 frente a 48,22), lo que reduce el delta SR-vs-base (+3,1 pt adaptativo aquí frente a +5,4 pt en el paper).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una ResNet-18 sobre CIFAR-10 cabe holgadamente en cualquier GPU consumer (menos de 1 GB para pesos e inferencia en FP32).
- GPU recomendadas: cualquier GPU con al menos 4 GB; para entrenamiento adversario completo (100 épocas con PGD-10) se recomienda una GPU de gama media-alta (RTX 3090/4090, A100) por el coste del bucle interno de ataque.
- Cabe en GPU consumer: sí, en cualquier modelo con 4 GB o más.
- Opciones de despliegue: PyTorch nativo (el script `sr_repro.py` carga el checkpoint `.pth`); no se mencionan exportaciones a ONNX, TensorRT ni TorchScript.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La defensa SR multiplica el coste de inferencia por el número de traslaciones evaluadas (d=1, 2 o 3 pasadas adicionales).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Robustez PGD-20 (eps 8/255) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (AT ResNet-18 + SR) | ~11,2 M | 32x32x3, 10 clases | 56,56 % (SR d=3, no adaptativo); 53,83 % (adaptativo) | MIT | Hugging Face |
| ResNet-18 estándar sin AT | ~11,2 M | 32x32x3, 10 clases | no disponible en la información | depende del checkpoint | Ampliamente disponible |
| Baseline del paper (AT ResNet-18) | ~11,2 M | 32x32x3, 10 clases | 48,22 % (base); 56,08 % (SR) | no disponible | No hay checkpoint público según el autor |

No se dispone de datos comparativos adicionales con otras defensas test-time en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo: no puede usarse para texto, código, razonamiento, tool calling ni agentes.
- Dominio muy restringido: solo clasificación de CIFAR-10 (10 clases, imágenes de 32x32 píxeles). No generaliza a otras resoluciones o datasets sin reentrenamiento.
- El checkpoint no es el de los autores del paper: fue entrenado por el autor de la reproducción, por lo que las cifras no son directamente comparables en sentido estricto.
- Desviaciones declaradas: no existe código de los autores (el repositorio `donglao/srt` enlazado corresponde a otro paper); la implementación se hizo desde el Apéndice G; se usó TF32 en matmul y convolución; la variante TTE se evaluó solo con traslaciones; el paper no especifica el valor de d de la Tabla 1, por lo que se barrió d=1..3.
- El delta de robustez SR-vs-base es menor que en el paper (+3,1 pt frente a +5,4 pt adaptativo) porque el modelo base de esta reproducción ya es más robusto; esto condiciona la interpretación del resultado.
- Riesgo de sobreajuste al ataque evaluado: la robustez se mide frente a PGD-20 con una configuración concreta; no se han publicado resultados frente a otros ataques (C&W, AutoAttack) en la información disponible.
- Sin datos sobre sesgos, alucinación o multilingüismo por no ser aplicables a este tipo de modelo.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías sobre el rendimiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sohana08/sr-repro-at-resnet18-cifar10
- Artículo: https://arxiv.org/abs/2510.03224v2
- Registro de ejecución (dataset): https://huggingface.co/datasets/Sohana08/sr-repro-arxiv-2510-03224
- Repositorio `donglao/srt` (corresponde a otro paper, según el autor): no disponible como enlace directo en la información
- Badge ML Intern: https://hf.co/chat?mode=ml-intern
