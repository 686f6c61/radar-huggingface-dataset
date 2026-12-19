# whimsicalmuffin/inspectra-models

## Resumen

Inspectra es una coleccion de ocho checkpoints de PyTorch desarrollados por el usuario de Hugging Face `whimsicalmuffin` para segmentacion de defectos superficiales en inspeccion industrial. No es un modelo de lenguaje: es un sistema de vision por computador que detecta y localiza a nivel de pixel cuatro categorias de defecto (A-D) definidas en la competicion SurfaceGuard AI, dentro del proyecto academico BSDA2001P Introduction to DL and GenAI.

La coleccion combina cuatro arquitecturas de segmentacion: una U-Net pequena entrenada desde cero (488.468 parametros), una ResNet34 U-Net preentrenada en ImageNet (24,4 M), una ConvNeXt-V2-Tiny con FPN (28,8 M) y un ensamblado de inferencia que fusiona probabilidades de cinco checkpoints de la familia ConvNeXt. Las imagenes de entrada son escala de grises con resolucion nativa de 800 x 128 pixeles (anchura x altura), y las etiquetas se codifican en RLE.

Su relevancia es limitada fuera del ambito academico: el repositorio tiene 0 descargas y 0 likes, la licencia no esta declarada y los resultados publicados son de un holdout ajustado, no de un conjunto de test independiente. Es util como referencia de pipeline de segmentacion de defectos con clases desbalanceadas y fusion de ensamblado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net pequena, ResNet34 U-Net, ConvNeXt-V2-Tiny + FPN y ensamblado ConvNeXt (inferencia) |
| Parametros totales | 488.468 (Small U-Net); 24.431.029 (ResNet34 U-Net); 28.803.669 (ConvNeXt-V2 + FPN); ensamblado: multiple models |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de 800 x 128 px en escala de grises) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La coleccion cubre cuatro modos de inferencia. La Small U-Net se entrena desde cero con inicializacion aleatoria y objetivo BCE + Dice, con cabeza sigmoide de 4 canales. La ResNet34 U-Net parte de pesos ImageNet y usa entropia cruzada ponderada mas Dice suave a nivel de batch, con cabeza softmax de 5 canales (fondo mas cuatro defectos). La ConvNeXt-V2-Tiny + FPN tambien parte de ImageNet y emplea entropia cruzada ponderada por clase mas Dice a nivel de caso, con cabeza softmax de 5 canales. El ensamblado no es una red entrenada aparte: fusiona en inferencia las probabilidades de cuatro checkpoints ConvNeXt-V2-Tiny y uno ConvNeXt-Tiny, produciendo cuatro mapas de probabilidad de primer plano.

El dataset de la competicion contiene 11.393 imagenes etiquetadas (48,4 % sin defectos) y 3.000 imagenes de test, con imagenes en escala de grises de 800 x 128 px. Se uso un holdout estratificado comun de 1.079 imagenes para comparar modelos y ajustar la inferencia. La clase B esta especialmente subrepresentada. Los experimentos exploraron desbalance de clases, aumento de datos, altura de entrada, funciones de perdida, semillas aleatorias y fine-tuning sobre imagenes de entrenamiento mas parecidas al test; dos checkpoints afinados forman parte del ensamblado final. El repositorio ocupa aproximadamente 790 MB repartidos en los ocho ficheros.

## Capacidades

- Segmentacion semantica de defectos superficiales a nivel de pixel en cuatro clases (A-D) mas fondo en los modelos softmax.
- Deteccion de imagenes limpias (sin defecto) mediante umbral de probabilidad y area minima por clase.
- Fusion por ensamblado de cinco checkpoints ConvNeXt para reducir falsos positivos y mejorar Dice de primer plano.
- Cuatro modos de inferencia seleccionables con hiperparametros propios (umbral y area minima).
- Procesamiento de imagenes en escala de grises de 800 x 128 px.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo exclusivamente de vision.

## Casos de uso

- Inspeccion de superficies en linea de produccion: el ensamblado segmenta defectos A-D en imagenes de 800 x 128 px y permite descartar piezas con area de defecto superior al umbral configurado (100 px en los modos ResNet34, ConvNeXt y ensamblado).
- Control de calidad con imagen limpia: los modelos softmax incluyen canal de fondo y la metrica local penaliza falsos positivos, lo que permite clasificar imagenes sin defecto antes de aplicar la mascara.
- Prototipado academico de segmentacion con clases desbalanceadas: la coleccion documenta cuatro recetas de perdida (BCE+Dice, CE ponderada, Dice a nivel de caso) utiles como referencia para datasets con clases minoritarias como la clase B.
- Comparacion de arquitecturas encoder-decoder: los checkpoints permiten medir el salto de una U-Net desde cero (score local 0,5790) a encoders preentrenados ResNet34 (0,6799) y ConvNeXt-V2 (0,7621) sobre el mismo holdout.
- Despliegue ligero en CPU o GPU de gama baja: la Small U-Net con 488.468 parametros y 4 pasadas por imagen es adecuada para entornos con recursos muy limitados.
- Integracion en pipelines de analisis de defectos con umbral ajustable: cada modo expone umbral de probabilidad (0,2 / 0,3 / 0,4) y area minima (300 px o 100 px) para calibrar sensibilidad frente a falsas alarmas.
- Evaluacion de robustez ante cambio de dominio: el error documentado en imagenes mas cercanas a la distribucion de test sirve para disenar protocolos de validacion antes de aplicar los modelos a nuevas condiciones de adquisicion.

## Benchmarks y rendimiento

Resultados historicos de holdout ajustado publicados en la model card (metrica local proxy: 0,7 x Dice de primer plano + 0,2 x score de falsos positivos + 0,1 x precision de prediccion vacia):

| Modo de inferencia | Score local | Dice primer plano | F1 por pixel | F1 macro a nivel de imagen |
|---|---:|---:|---:|---:|
| Small U-Net | 0,5790 | 0,4546 | 0,5647 | 0,5348 |
| ResNet34 U-Net | 0,6799 | 0,5613 | 0,7419 | 0,6989 |
| ConvNeXt-V2 + FPN | 0,7621 | 0,6879 | 0,7929 | 0,7354 |
| Inspectra Ensemble | 0,7755 | 0,6951 | 0,7996 | 0,8288 |

El ensamblado mejora el score local en 0,0134 sobre el mejor de los tres modelos comparados individualmente. La comparacion no es un experimento controlado solo de arquitectura, porque las recetas y subconjuntos de entrenamiento difieren. Estos datos proceden de un holdout ajustado, no de un conjunto de test independiente ni del leaderboard oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de parametros, la Small U-Net (0,49 M) cabe en cualquier GPU consumer, la ResNet34 U-Net (24,4 M) y la ConvNeXt-V2 + FPN (28,8 M) requieren del orden de cientos de MB en FP32, y el ensamblado carga cinco modelos ConvNeXt en memoria simultaneamente.
- GPU recomendadas: no disponible; cualquier GPU con soporte PyTorch es suficiente por el tamano reducido de los modelos.
- Cabe en GPU consumer: si, incluida la Small U-Net en CPU.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI (son modelos de vision, no de lenguaje); el despliegue de referencia es una aplicacion en Hugging Face Spaces con checkpoints PyTorch fijados a la revision `140f1813cffb42b72ed8a270a75cbf27b190bbd2`.
- Latencia y throughput: no disponibles. Se conoce el numero de pasadas por imagen: 4 en los modos individuales y 40 en el ensamblado.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. La unica comparacion interna es entre los cuatro modos de la propia coleccion (ver tabla de benchmarks). No disponible para alternativas como U-Net, DeepLab o Mask R-CNN.

## Limitaciones y advertencias

- Licencia no declarada: no hay permisos explicitos de uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Los resultados son de un holdout ajustado que informo decisiones de desarrollo; se necesita un conjunto de evaluacion intacto para estimar generalizacion.
- El score local es un proxy implementado en el notebook, no se afirma que reproduzca exactamente la metrica oficial del leaderboard.
- El defecto A presenta la mayor tasa de omision y el defecto C la mayor tasa de falsas alarmas en el analisis del ensamblado.
- El rendimiento decae en imagenes del holdout mas parecidas a la distribucion de test, lo que desaconseja aplicar los modelos a nuevas condiciones de adquisicion sin revalidar.
- La clase B esta especialmente subrepresentada en el dataset, lo que puede degradar su deteccion.
- El ensamblado multiplica el coste de inferencia (40 pasadas por imagen frente a 4 en los modos individuales).
- No hay informacion sobre sesgos, cuantizacion ni soporte multilingue porque el modelo no procesa texto.
- Los checkpoints locales se confian sin rehash automatico en cada arranque; solo se verifico su SHA-256 frente a los metadatos del Hub en la revision fijada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/whimsicalmuffin/inspectra-models
- Aplicacion en vivo (Space): https://huggingface.co/spaces/whimsicalmuffin/inspectra
- Codigo fuente y notebooks: https://github.com/23f3002696/dl-genai-project-26-t3 (el acceso puede requerir permisos)
- Revision verificada de checkpoints: https://huggingface.co/whimsicalmuffin/inspectra-models/tree/140f1813cffb42b72ed8a270a75cbf27b190bbd2
