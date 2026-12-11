# Onol/nero-dexhand-dino-act-20261110

## Resumen

Nero-dexhand-dino-act-20261110 es un paquete de politicas de robotica basadas en ACT (Action Chunking with Transformers) para dos tareas de manipulacion bimanual diestra ejecutadas con dos brazos NERO y dos manos Wuji Hand 2. Lo publica el usuario Onol en Hugging Face y no es un modelo de lenguaje, sino una coleccion de checkpoints de control motor entrenados con la libreria LeRobot. Cada politica combina un estado/accion articular de 54 dimensiones, un chunk de accion de 50 pasos y un backbone visual DINOv3 ViT-B/16 para la camara externa D435, mientras que las camaras de muneca D405 se procesan con un ResNet18 entrenable.

El interes del paquete es metodologico: compara sistematicamente el efecto de congelar el encoder DINOv3 frente a entrenar solo sus ultimos cuatro bloques y la normalizacion final, con tres tasas de aprendizaje distintas (1e-6, 5e-6 y 1e-5). Ademas, una version posterior sustituye el esquema de dos backbones por un unico DINOv3 ViT-S+/16 compartido entre las tres camaras, mas cercano al setup de CoRP. Todas las variantes usan la misma receta de entrenamiento (80.000 pasos, batch 16, lr 1e-5 para ACT y munecas) y los resultados se miden por perdida final de entrenamiento y por el cambio porcentual de pesos en los bloques 9 a 12 del encoder.

La relevancia actual es doble: por un lado, aporta evidencia reproducible sobre ajuste fino parcial de encoders visuales en robotica con pocos datos (10 y 11 episodios, 13.576 y 11.641 fotogramas); por otro, ninguno de los modelos ha sido evaluado aun en el robot real, por lo que debe tratarse como material de investigacion y no como politica lista para produccion. El repositorio ocupa 33,8 GB e incluye pesos, procesadores de normalizacion, codigo de politica, assets de DINOv3 y un manifiesto sha256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con encoder visual DINOv3 ViT-B/16 (camara externa) y ResNet18 (camaras de muneca); variante posterior con DINOv3 ViT-S+/16 compartido |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; chunk de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizacion publicada) |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje) |
| Licencia | other, con licencia denominada dinov3 (Meta DINOv3 License incluida en cada paquete) |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

Cada politica sigue la receta ACT: un transformer que predice chunks de 50 acciones a partir de observaciones visuales y de un vector de estado articular de 54 dimensiones que cubre los dos brazos NERO y las dos manos Wuji Hand 2. En la configuracion principal, la camara externa D435 se procesa con DINOv3 ViT-B/16 (preentrenado en facebook/dinov3-vitb16-pretrain-lvd1689m) y las dos camaras de muneca D405 con un ResNet18 entrenable. El entrenamiento es de 80.000 pasos con batch 16 y tasa de aprendizaje 1e-5 para ACT y las munecas; solo varia la tasa del encoder DINOv3 y el numero de bloques que se descongelan.

Las variantes cubren dos tareas: Open_The_Box (10 episodios, 13.576 fotogramas) y Clean_The_Cup (11 episodios, 11.641 fotogramas), grabadas el 9 de noviembre de 2026. En el esquema DINO-B/16, la variante frozen mantiene el encoder intacto; las variantes dino_last4 entrenan los ultimos cuatro bloques y la normalizacion final con tasas de 1e-6, 5e-6 o 1e-5. El cambio de pesos resultante en los bloques 9 a 12 va del 0,21-0,43 % (lr 1e-6) al 1,2-2,8 % (lr 1e-5), con perdidas finales de 0,036-0,037 en Open_The_Box y 0,027 en Clean_The_Cup. La correccion del 10 de noviembre aclara que los primeros modelos etiquetados como dino_last4 se entrenaron realmente a 1e-6, por lo que son casi equivalentes a los congelados. La variante posterior con DINOv3 ViT-S+/16 compartido codifica la camara externa (30x40 tokens) y ambas de muneca (15x20 tokens cada una) sin ResNet, con cambio de pesos del 1,5-3,7 % en los bloques 9 a 12 cuando se entrena a 1e-5. Cada carpeta es un paquete autocontenido validado mediante recarga offline cuyas predicciones coinciden exactamente con el checkpoint de entrenamiento; los pesos intermedios de 20k, 40k y 60k estan en checkpoints/.

## Capacidades

- Control motor bimanual diestro: genera acciones articulares de 54 dimensiones para dos brazos NERO y dos manos Wuji Hand 2.
- Manipulacion de objetos: abrir una caja (Open_The_Box) y limpiar una taza (Clean_The_Cup) a partir de observaciones visuales.
- Percepcion multimodal de camaras: procesa una vista externa D435 y dos vistas de muneca D405 de forma simultanea.
- Prediccion por chunks: emite secuencias de 50 acciones por inferencia, lo que reduce la frecuencia de replanificacion.
- Ajuste fino parcial de encoders visuales: incluye variantes con DINOv3 congelado y con los ultimos cuatro bloques entrenados a tres tasas distintas.
- Backbone visual alternativo: versiones con un unico DINOv3 ViT-S+/16 compartido entre las tres camaras, sin ResNet.
- Reproducibilidad: paquetes autocontenidos con pesos, procesadores de normalizacion, codigo de politica, assets de DINOv3, evidencia de entrenamiento y manifiesto sha256.
- No soporta tool calling, agentes multi-paso, generacion de texto, codigo ni matematicas: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en ajuste fino parcial de encoders visuales: comparar directamente las seis variantes (frozen, last4 a 1e-6, 5e-6 y 1e-5) sobre las mismas tareas y datos para medir cuanto recupera el ajuste parcial del rendimiento del ajuste completo, siguiendo el protocolo del experimento LIBERO con CoRP.
- Replicacion de experimentos de robotica diestra: usar los paquetes autocontenidos y el manifiesto sha256 para reproducir exactamente el entrenamiento y verificar que las predicciones offline coinciden con el checkpoint original.
- Base para politicas de manipulacion bimanual con LeRobot: partir de estos checkpoints ACT y adaptarlos a nuevas tareas con brazos NERO y manos Wuji Hand 2, reutilizando el pipeline de estado/accion de 54 dimensiones.
- Estudio de arquitecturas de vision multi-camara: contrastar el esquema DINO-B/16 mas ResNet18 en munecas frente al DINOv3 ViT-S+/16 compartido entre las tres camaras, evaluando coste computacional y perdida de entrenamiento.
- Evaluacion de estrategias de congelacion en datasets pequenos: con solo 10 y 11 episodios, estos checkpoints permiten analizar el sobreajuste y la estabilidad del entrenamiento a distintas tasas de aprendizaje del encoder.
- Docencia y divulgacion en robotica: ilustrar el flujo completo de ACT, desde la captura de datos hasta el empaquetado de una politica con assets y evidencia de entrenamiento verificable.
- Punto de partida para despliegue en el robot: aunque no estan evaluados en hardware, los checkpoints intermedios y las variantes permiten seleccionar candidatos para una primera prueba en el robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdida final de entrenamiento y cambio porcentual de pesos en los bloques 9 a 12 del encoder DINOv3:

| Tarea | Variante | lr DINO | Cambio de pesos bloques 9/10/11/12 | Perdida final |
|---|---|---|---|---|
| Open_The_Box | dino_last4 | 1e-6 | 0,43 % / 0,31 % / 0,24 % / 0,21 % | 0,037 |
| Open_The_Box | dino_last4_lr5e6 | 5e-6 | 1,6 % / 1,1 % / 0,81 % / 0,62 % | 0,037 |
| Open_The_Box | dino_last4_lr1e5 | 1e-5 | 2,8 % / 1,9 % / 1,5 % / 1,2 % | 0,036 |
| Clean_The_Cup | dino_last4 | 1e-6 | 0,42 % / 0,31 % / 0,25 % / 0,22 % | 0,027 |
| Clean_The_Cup | dino_last4_lr5e6 | 5e-6 | 1,6 % / 1,1 % / 0,81 % / 0,59 % | 0,027 |
| Clean_The_Cup | dino_last4_lr1e5 | 1e-5 | 2,7 % / 1,9 % / 1,5 % / 1,2 % | 0,027 |
| Open_The_Box | splus_shared_frozen | no aplica | sin cambios | 0,038 |
| Open_The_Box | splus_shared_last4_lr1e5 | 1e-5 | 3,7 % / 3,0 % / 2,5 % / 1,5 % | 0,036 |
| Clean_The_Cup | splus_shared_frozen | no aplica | sin cambios | 0,029 |
| Clean_The_Cup | splus_shared_last4_lr1e5 | 1e-5 | 3,7 % / 3,0 % / 2,6 % / 1,6 % | 0,027 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 33,8 GB, pero cada carpeta de variante incluye pesos, procesadores, codigo y assets de DINOv3, por lo que el peso de un unico checkpoint es menor.
- GPU recomendadas: no especificadas por el autor; por el tamano de los backbones (ViT-B/16 y ViT-S+/16) y el chunk de 50 acciones, se espera que quepan en GPUs de consumo con suficiente memoria, aunque no hay mediciones publicadas.
- Cabe en GPU de consumo: no confirmado; no se han publicado requisitos de memoria ni latencias.
- Opciones de despliegue: libreria LeRobot; los paquetes incluyen codigo de politica y procesadores de normalizacion listos para recarga offline. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el autor no reporta tiempos de inferencia ni frecuencia de control en el robot.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en robot para comparar con otras politicas ACT o con alternativas como Diffusion Policy, pi0 o RT-2. La comparacion disponible en la model card es interna, entre las propias variantes:

| Variante | Encoder visual | Entrenamiento del encoder | Perdida final (Open_The_Box / Clean_The_Cup) |
|---|---|---|---|
| frozen | DINOv3 ViT-B/16 + ResNet18 | congelado | no reportada / no reportada |
| dino_last4 | DINOv3 ViT-B/16 + ResNet18 | ultimos 4 bloques, lr 1e-6 | 0,037 / 0,027 |
| dino_last4_lr5e6 | DINOv3 ViT-B/16 + ResNet18 | ultimos 4 bloques, lr 5e-6 | 0,037 / 0,027 |
| dino_last4_lr1e5 | DINOv3 ViT-B/16 + ResNet18 | ultimos 4 bloques, lr 1e-5 | 0,036 / 0,027 |
| splus_shared_frozen | DINOv3 ViT-S+/16 compartido | congelado | 0,038 / 0,029 |
| splus_shared_last4_lr1e5 | DINOv3 ViT-S+/16 compartido | ultimos 4 bloques, lr 1e-5 | 0,036 / 0,027 |

## Limitaciones y advertencias

- Ninguno de los modelos ha sido evaluado en el robot real; la propia model card lo indica de forma explicita. No hay tasas de exito ni evidencia de transferencia al hardware.
- Los datasets son muy pequenos (10 y 11 episodios), lo que limita la generalizacion y aumenta el riesgo de sobreajuste a las condiciones de captura.
- La correccion del 10 de noviembre revela que las primeras variantes dino_last4 se entrenaron a 1e-6 en lugar de 1e-5, por lo que son practicamente equivalentes a las congeladas; hay que revisar las etiquetas antes de reutilizarlas.
- La hipotesis de que entrenar los ultimos cuatro bloques recupera cerca del 90 % de la brecha de exito proviene de un experimento en LIBERO con DINOv2 ViT-S y 28 tareas; su traslado a estos datasets reales pequenos esta sin probar.
- La licencia es "other" con nombre dinov3 (Meta DINOv3 License); es necesario revisar los terminos de esa licencia antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- El dataset Onol1280/RSS27-dexhand es privado en la revision ec24557a3d89, lo que dificulta la reproduccion completa por terceros.
- No hay informacion sobre sesgos, alucinacion ni cobertura idiomatica porque no es un modelo de lenguaje; esos criterios no aplican.
- El modelo esta atado a un hardware concreto (brazos NERO y manos Wuji Hand 2) y a un espacio de acciones de 54 dimensiones; no es portable a otras plataformas sin reentrenamiento.
- El repositorio de 33,8 GB incluye varias variantes y checkpoints intermedios; conviene descargar solo la carpeta necesaria para evitar consumo innecesario de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Onol/nero-dexhand-dino-act-20261110
- Modelo base DINOv3: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Dataset de entrenamiento (privado): https://huggingface.co/datasets/Onol1280/RSS27-dexhand
- Licencia DINOv3 incluida en el paquete: https://huggingface.co/Onol/nero-dexhand-dino-act-20261110/blob/main/open_the_box/frozen/DINOv3-LICENSE.md
- Variante Open_The_Box dino_last4: https://huggingface.co/Onol/nero-dexhand-dino-act-20261110/tree/main/open_the_box/dino_last4
- Variante Open_The_Box dino_last4_lr1e5: https://huggingface.co/Onol/nero-dexhand-dino-act-20261110/tree/main/open_the_box/dino_last4_lr1e5
- Variante Open_The_Box dino_last4_lr5e6: https://huggingface.co/Onol/nero-dexhand-dino-act-20261110/tree/main/open_the_box/dino_last4_lr5e6
- Variante Clean_The_Cup dino_last4: https://huggingface.co/Onol/nero-dexhand-dino-act-20261110/tree/main/clean_the_cup/dino_last4
- Variante Clean_The_Cup dino_last4_lr1e5: https://huggingface.co/Onol/nero-dexhand-dino-act-20261110/tree/main/clean_the_cup/dino_last4_lr1e5
- Variante Clean_The_Cup dino_last4_lr5e6: https://huggingface.co/Onol/nero-dexhand-dino-act-20261110/tree/main/clean_the_cup/dino_last4_lr5e6
- Variante Open_The_Box splus_shared_frozen: https://huggingface.co/Onol/nero-dexhand-dino-act-20261110/tree/main/open_the_box/splus_shared_frozen
- Variante Open_The_Box splus_shared_last4_lr1e5: https://huggingface.co/Onol/nero-dexhand-dino-act-20261110/tree/main/open_the_box/splus_shared_last4_lr1e5
- Variante Clean_The_Cup splus_shared_frozen: https://huggingface.co/Onol/nero-dexhand-dino-act-20261110/tree/main/clean_the_cup/splus_shared_frozen
- Variante Clean_The_Cup splus_shared_last4_lr1e5: https://huggingface.co/Onol/nero-dexhand-dino-act-20261110/tree/main/clean_the_cup/splus_shared_last4_lr1e5
