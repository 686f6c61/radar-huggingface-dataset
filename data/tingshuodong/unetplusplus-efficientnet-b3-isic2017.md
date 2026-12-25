# TingshuoDong/unetplusplus-efficientnet-b3-isic2017

## Resumen

U-Net++ con encoder EfficientNet-B3 es un modelo de segmentación binaria de lesiones cutáneas entrenado sobre el conjunto de datos ISIC 2017 y publicado por TingshuoDong. Está pensado exclusivamente para inferencia: recibe una imagen dermatoscópica y devuelve una máscara binaria píxel a píxel que delimita la lesión. El artefacto por defecto corresponde a la versión v1.0.0 del repositorio Medical Image Segmentation, y checkpoints experimentales posteriores no lo sustituyen.

El modelo sigue la arquitectura U-Net++ con encoder EfficientNet-B3 inicializado con pesos de ImageNet. Cuenta con 13.715.001 parámetros y un tamaño de repositorio de 0,1 GB en formato safetensors, lo que lo hace ligero y apto para prototipado rápido en investigación. No es un modelo de lenguaje ni un modelo multimodal: no tiene ventana de contexto, no procesa texto y no soporta tool calling.

Su relevancia actual es acotada: sirve como referencia reproducible de un pipeline de segmentación médica con métricas documentadas sobre una partición de validación de 150 imágenes (Dice 0,872, IoU 0,792), pero no ha pasado validación clínica ni pruebas independientes, y las condiciones de redistribución de los pesos del encoder están sin confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net++ con encoder EfficientNet-B3 |
| Parametros totales | 13.715.001 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | No disponible (exportacion en safetensors de precision completa) |
| Idiomas soportados | No aplica (el modelo no procesa lenguaje) |
| Licencia | other (codigo MIT; pesos del encoder y datos sujetos a sus propios terminos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red es una U-Net++ (coleccion de subredes densamente conectadas sobre el decodificador) con encoder EfficientNet-B3 inicializado desde ImageNet. La entrada documentada es de 384 píxeles y la salida es una máscara binaria de segmentación píxel a píxel. El export publicado contiene únicamente tensores de inferencia, sin estado del optimizador, por lo que no es reanudable para entrenamiento.

El autor no detalla en la información disponible el número de tokens o iteraciones de entrenamiento, la composición exacta del dataset, ni si se aplicó alguna técnica de ajuste (RLHF, DPO o equivalente no aplican aquí; tampoco se documenta el uso de aprendizaje con modelos virtuales). La única información cuantitativa de rendimiento procede de una partición de validación de 150 imágenes del conjunto ISIC 2017: Dice 0,872120, IoU 0,792033, precisión 0,905242, recall 0,881161, pérdida de validación 0,153719 y umbral recomendado de 0,35. El propio autor advierte que estas métricas no constituyen validación clínica ni resultados de test independiente.

## Capacidades

- Segmentación binaria de lesiones cutáneas a nivel de píxel sobre imágenes dermatoscópicas.
- Inferencia con el umbral recomendado de 0,35 y resolución de entrada de 384 píxeles.
- Exportación en safetensors compatible con PyTorch y con la librería segmentation-models-pytorch.
- Capacidad de producir máscaras para visualización y análisis de investigación.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa texto.
- No incluye modo de razonamiento, visión generalista, audio ni vídeo.

## Casos de uso

- Prototipado de investigación en dermatología computacional: permite obtener de inmediato una máscara de lesión sobre imágenes dermatoscópicas para comparar pipelines, gracias a la exportación safetensors y a la arquitectura U-Net++ con encoder EfficientNet-B3.
- Generación de máscaras anotadas asistidas en conjuntos de investigación: el modelo puede preetiquetar lesiones en un corpus de estudio para reducir el tiempo de anotación manual, siempre con revisión humana y sin uso clínico.
- Análisis cuantitativo del área de la lesión en estudios retrospectivos: la máscara binaria permite medir superficies, perímetros y cambios entre seguimientos con un umbral fijo de 0,35 que garantiza reproducibilidad.
- Verificación de reproducibilidad de resultados publicados: las métricas del autor (Dice 0,872, IoU 0,792) sobre una partición de 150 imágenes sirven como referencia para replicar trabajos del repositorio Medical Image Segmentation.
- Evaluación comparativa de arquitecturas de segmentación: al ser un U-Net++ con EfficientNet-B3 de 13,7 millones de parámetros, puede usarse como línea base frente a otros backbones manteniendo entrada 384 y umbral 0,35.
- Demostración docente en pipelines de imagen médica: el tamaño de repositorio de 0,1 GB y la ausencia de dependencias de lenguaje permiten integrarlo en tutoriales de segmentación sin infraestructura pesada.

## Benchmarks y rendimiento

| Metrica | Valor (particion de validacion de 150 imagenes) |
|---|---|
| Dice | 0,872120 |
| IoU | 0,792033 |
| Precision | 0,905242 |
| Recall | 0,881161 |
| Perdida de validacion | 0,153719 |
| Umbral recomendado | 0,35 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de las métricas anteriores. No hay comparativas con MMLU, HumanEval, GSM8K ni con modelos de segmentación de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia con 13,7 millones de parámetros y entrada de 384 píxeles: por debajo de 2 GB en precision completa (fp32) y del orden de 0,5-1 GB en fp16, según el lote y el backend; cifra orientativa, no publicada por el autor.
- GPU recomendadas para producción de investigación: cualquier GPU con más de 4 GB, incluidas NVIDIA A100, H100, L4 o T4 para lotes grandes de imágenes dermatoscópicas.
- Compatibilidad con GPU de consumo: sí; cabe en cualquier RTX con 4 GB o más, y en CPU con tiempos por imagen mayores.
- Opciones de despliegue: la librería declarada es segmentation-models-pytorch sobre PyTorch con pesos safetensors; es exportable a ONNX y ejecutable con torchscript o en servidores de inferencia genéricos. No hay despliegues documentados con vLLM, TGI, llama.cpp ni Ollama, que no son aplicables a un modelo de segmentación de imagen.
- Latencia y throughput estimados: no disponibles en la documentación del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Metrica de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| U-Net++ EfficientNet-B3 ISIC 2017 (este modelo) | 13.715.001 | 384 px | Dice 0,872 en 150 imagenes de validacion | other | Hugging Face y GitHub del autor |
| Otros backbones del mismo repositorio (no publicados como artefactos en la informacion disponible) | No disponible | No disponible | No disponible | MIT (codigo) | GitHub del autor |
| Modelos de segmentacion de piel de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Prohibido el uso clínico: el autor indica explícitamente que es solo para investigación e ingeniería y visualización de máscaras; no debe emplearse para diagnóstico, recomendaciones de tratamiento ni decisiones médicas.
- Métricas no extrapolables: Dice 0,872 e IoU 0,792 proceden de una única partición de validación de 150 imágenes y no de un test independiente ni de validación clínica.
- Sesgos conocidos no documentados: no se informa de la distribución demográfica, tipo de lesión ni dispositivo de captura del conjunto ISIC 2017 empleado, por lo que el rendimiento fuera de esa distribución es incierto.
- Riesgo de máscaras incorrectas en imágenes atípicas: como todo modelo de segmentación, puede fallar en lesiones pequeñas, de bajo contraste, con artefactos de pelo o iluminación irregular; el umbral recomendado de 0,35 depende de la escala de salida del modelo.
- Licencia ambigua para producción: el código fuente es MIT, los datos ISIC 2017 son CC0, pero los términos de redistribución de los pesos ImageNet del encoder no están confirmados, y los metadatos no afirman que los pesos del modelo tengan licencia MIT general.
- Sin funcionalidades de lenguaje: no es un modelo de texto, no admite cuantización documentada, ni tool calling, y no debe evaluarse como modelo de IA generativa.
- No reanudable para entrenamiento: el export contiene solo tensores de inferencia, sin estado del optimizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TingshuoDong/unetplusplus-efficientnet-b3-isic2017
- Repositorio origen: https://github.com/dongtingshuo/medical-image-segmentation
- Release v1.0.0: https://github.com/dongtingshuo/medical-image-segmentation/releases/tag/v1.0.0
- Model card del repositorio origen: https://github.com/dongtingshuo/medical-image-segmentation/blob/main/MODEL_CARD.md
- Flujo de integracion continua (estado): https://github.com/dongtingshuo/medical-image-segmentation/actions/workflows/ci.yml
- Validacion de documentacion (estado): https://github.com/dongtingshuo/medical-image-segmentation/actions/workflows/docs.yml
