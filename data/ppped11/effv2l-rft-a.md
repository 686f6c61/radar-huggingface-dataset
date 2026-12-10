# ppped11/effv2l-rft-a

## Resumen

effv2l-rft-a es un modelo de clasificacion de imagenes publicado por el usuario ppped11 en Hugging Face. Se trata de un EfficientNetV2-L de torchvision (la variante `efficientnet_v2_l`, con 1000 clases de ImageNet) afinado mediante entrenamiento adversarial para la subred Perturb (netuid 26) de Bittensor. No es un modelo de lenguaje: es un clasificador de imagenes convolucional, y su interes reside en el contexto de competicion on-chain en el que se publica.

El modelo parte de los pesos de EfficientNetV2-L y se ajusta con ejemplos perturbados adversarialmente, de modo que la red aprenda a mantener la precision frente a pequenas alteraciones de los pixeles. Este tipo de robustez es precisamente lo que evalua la subred Perturb, que recompensa a los mineros cuya clasificacion resiste mejor los ataques adversariales.

Con 119.027.848 parametros y un repositorio de 1,4 GB, es un modelo de tamano medio-grande para vision, pensado para inferencia sobre imagenes de 480x480 con el preprocesado estandar de torchvision. Su relevancia actual es acotada: sirve como referencia de un participante en una competicion descentralizada de robustez adversarial, no como modelo generalista de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-L (CNN, torchvision `efficientnet_v2_l`) |
| Parametros totales | 119.027.848 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (clasificacion de imagenes; etiquetas en ingles por ImageNet) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |
| Entrada | imagen RGB, resize bicubico a 480, center crop 480, normalizacion mean=std=0.5 |
| Salida | 1000 logits (clases ImageNet-1K) |
| Libreria | torchvision |
| Descargas / likes | 27 / 0 |
| Fecha de creacion | 2026-09-22 |

## Arquitectura y entrenamiento

La base es EfficientNetV2-L, una red convolucional que combina bloques MBConv y Fused-MBConv con escalado compuesto de profundidad, anchura y resolucion. La variante L de torchvision opera con resolucion de entrada de 480x480 y produce 1000 clases. El modelo cargado aqui conserva esa cabeza de clasificacion y se inicializa desde los pesos `IMAGENET1K_V1` de torchvision.

El ajuste se realizo con entrenamiento adversarial para la subred Perturb de Bittensor (netuid 26). La model card no detalla el numero de pasos, el presupuesto de perturbacion (epsilon, norma Lp), el dataset de ajuste ni si se empleo un ataque concreto (FGSM, PGD u otro). Tampoco se documenta el uso de tecnicas como RLHF o DPO, que no aplican a un clasificador. El unico dato de trazabilidad es el hash on-chain `sha256(model.safetensors || hotkey)`, que permite verificar que los pesos publicados coinciden con los registrados por el minero en la cadena.

## Capacidades

- Clasificacion de imagenes en 1000 categorias de ImageNet-1K.
- Robustez adversarial entrenada frente a perturbaciones de pixel, orientada a la evaluacion de la subred Perturb.
- Inferencia determinista con el preprocesado estandar de torchvision (resize bicubico y crop central a 480).
- Compatible con el ecosistema PyTorch/torchvision: carga directa con `load_state_dict` desde safetensors.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No incluye vision-lenguaje, deteccion, segmentacion ni audio.

## Casos de uso

- Evaluacion de robustez adversarial: servir como checkpoint de referencia para medir la precision bajo ataques FGSM o PGD en un banco de pruebas propio, comparando con el EfficientNetV2-L base.
- Participacion en la subred Perturb: replicar la inferencia del minero para verificar el hash on-chain y auditar la puntuacion obtenida en la competicion.
- Clasificacion de imagenes en entornos con ruido de sensor: en pipelines de vision industrial donde la camara introduce artefactos, el ajuste adversarial puede reducir la degradacion de la precision frente al modelo original.
- Filtrado y moderacion de contenido visual: clasificacion rapida de imagenes en 1000 clases como etapa previa a un modelo mas costoso, aprovechando su tamano contenido.
- Investigacion en defensas adversariales: punto de partida para estudiar transferibilidad de ataques y comparar tecnicas de robustez sobre una arquitectura CNN conocida.
- Etiquetado asistido en conjuntos propios: uso como preetiquetador en tareas que se mapeen a las clases de ImageNet, con revision humana posterior.
- Benchmark interno de infraestructura: modelo de carga rapida (1,4 GB) para validar despliegues de inferencia en GPU antes de mover modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye precision top-1/top-5 en ImageNet, ni metricas de robustez bajo ataque (por ejemplo, precision con epsilon fijo en norma L-infinito), ni comparaciones con el EfficientNetV2-L original. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB para los pesos (119 M parametros x 4 bytes), mas activaciones de la resolucion 480x480; un presupuesto de 2-4 GB es suficiente.
- En fp16/bf16 los pesos ocupan aproximadamente 0,24 GB; la VRAM total depende del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100. En consumer GPU cabe sin problema.
- Despliegue: PyTorch + torchvision como via nativa (carga con `safetensors.torch.load_file`); tambien es posible exportar a TorchScript u ONNX para servir con Triton o similar, aunque no se publican artefactos exportados.
- vLLM, llama.cpp, Ollama y TGI no aplican: son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles. En una RTX 4090 se espera un throughput alto por imagen dada la naturaleza CNN, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Robustez adversarial | Disponibilidad |
|---|---|---|---|---|---|---|
| ppped11/effv2l-rft-a | 119,0 M | 480x480 | Clasificacion ImageNet-1K | Apache 2.0 | Entrenada (subred Perturb) | Hugging Face, 27 descargas |
| torchvision efficientnet_v2_l (IMAGENET1K_V1) | 119,0 M | 480x480 | Clasificacion ImageNet-1K | BSD-3-Clause (torchvision) | No especifica | Amplia, via torchvision |
| ConvNeXt-L (ImageNet-1K) | ~198 M | 224x224 | Clasificacion ImageNet-1K | MIT (implementacion) | No especifica | Amplia |
| ViT-L/16 (ImageNet-1K) | ~304 M | 224x224 | Clasificacion ImageNet-1K | Apache 2.0 (segun checkpoint) | No especifica | Amplia |

La comparacion con alternativas se limita a arquitectura y tamano: no hay metricas de precision publicadas para este checkpoint que permitan contrastar su rendimiento real frente a los modelos de la tabla.

## Limitaciones y advertencias

- Solo clasifica en las 1000 clases de ImageNet-1K; cualquier uso fuera de ese vocabulario requiere reentrenamiento de la cabeza.
- No hay metricas publicadas de precision ni de robustez, por lo que no se puede verificar la mejora frente al EfficientNetV2-L base.
- El ajuste adversarial esta orientado a la evaluacion de la subred Perturb; puede no generalizar a otros tipos de ataque, dominios o resoluciones distintas de 480x480.
- Riesgo de sesgos heredados de ImageNet-1K: desequilibrios de clase, sesgos geograficos y culturales en las etiquetas.
- Riesgo de alucinacion no aplica en el sentido de los modelos generativos, pero si de falsos positivos confiados en clases fuera de distribucion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documentacion de entrenamiento suficiente para una validacion rigurosa en produccion.
- El preprocesado es obligatorio y especifico (bicubico a 480, crop central, mean=std=0,5); desviarse de el degrada la precision.
- El modelo esta vinculado a una hotkey de Bittensor y a un hash on-chain; su valor practico depende de la continuidad de esa subred.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ppped11/effv2l-rft-a
- Subred Perturb: https://perturbai.io
- Documentacion de torchvision EfficientNetV2: https://pytorch.org/vision/stable/models/efficientnetv2.html
- Paper de EfficientNetV2: https://arxiv.org/abs/2104.00298
- Documentacion de Bittensor: https://docs.bittensor.com
