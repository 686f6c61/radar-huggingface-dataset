# ZhengPeng7/BiRefNet-V2-DIS5K

## Resumen

BiRefNet-V2-DIS5K es un modelo de segmentación de imágenes de alta resolución especializado en segmentación dicotómica de imágenes (DIS, por sus siglas en inglés), desarrollado por ZhengPeng7. Forma parte de la familia BiRefNet-V2, presentada en el artículo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272), y se distribuye como checkpoint entrenado sobre el conjunto de datos DIS5K-TR.

El modelo emplea un backbone DINOv3-L (ViT-Large con parches de 16x16, preentrenado por Meta) y una arquitectura de referencia bilateral para producir máscaras de segmentación de alta calidad, orientadas a tareas de eliminación de fondo, generación de máscaras y detección de objetos camuflados o salientes. Con 312 millones de parámetros, es un modelo de tamaño medio que prioriza la precisión de los contornos sobre la velocidad de inferencia.

Su relevancia actual radica en que ofrece resultados competitivos en los conjuntos de prueba DIS-TE1 a DIS-TE4 y DIS-VD, con métricas como max F de hasta 0,951 en DIS-TE3, y se distribuye con licencia MIT, lo que facilita su integración en pipelines de producción y en el ecosistema transformers.js para inferencia en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 con backbone DINOv3-L (ViT-Large patch16) |
| Parametros totales | 312.370.807 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (soporta ONNX y safetensors; cuantizaciones no especificadas) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

BiRefNet-V2-DIS5K se basa en la arquitectura BiRefNet-V2, una evolución del modelo BiRefNet original que emplea un mecanismo de referencia bilateral para refinar los mapas de segmentación en alta resolución. El backbone es DINOv3-L (ViT-Large con parches de 16x16, variante lvd1689m de timm), un modelo de visión autosupervisado de Meta. La cabeza de segmentación produce máscaras binarias de alta calidad orientadas a la separación figura-fondo.

El checkpoint está entrenado sobre DIS5K-TR, el conjunto de entrenamiento del benchmark DIS5K (Dichotomous Image Segmentation 5K), publicado en ECCV 2022. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de segmentación). La innovación técnica principal es el mecanismo de referencia bilateral que permite refinar los bordes de las máscaras a alta resolución, junto con el uso del backbone DINOv3-L para mejorar la representación semántica.

## Capacidades

- Segmentación dicotómica de imágenes (DIS): separación figura-fondo de alta precisión en imágenes de alta resolución.
- Eliminación de fondo (background removal): generación de máscaras alfa para recorte de sujetos.
- Generación de máscaras (mask generation): producción de máscaras binarias de objetos.
- Detección de objetos camuflados (COD): identificación de objetos ocultos en escenas complejas.
- Detección de objetos salientes (SOD): localización de elementos visualmente prominentes.
- Soporte de inferencia en navegador mediante transformers.js y exportación ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Eliminación de fondo en fotografía de producto: el modelo genera máscaras alfa de alta calidad para recortar productos sobre fondos complejos, adecuado por su precisión en contornos (max F de 0,914 a 0,951 en DIS-TE).
- Edición de imagen y composición: integración en herramientas de diseño para separar sujetos de fondos y recomponer escenas, aprovechando la resolución de las máscaras.
- Segmentación médica o científica de sujetos: extracción de regiones de interés en imágenes donde el contorno es crítico, gracias a la arquitectura de referencia bilateral.
- Detección de objetos camuflados en vídeo vigilancia o análisis de fauna: el modelo está entrenado para COD, lo que permite localizar animales u objetos ocultos en entornos naturales.
- Automatización de pipelines de recorte en e-commerce: procesamiento por lotes de imágenes de catálogo con inferencia ONNX o transformers.js para reducir costes de servidor.
- Análisis de imágenes satelitales o aéreas: segmentación de edificios, vehículos o masas de agua donde se requiere separación figura-fondo de alta resolución.
- Integración en aplicaciones web sin backend: mediante transformers.js y ONNX, el modelo puede ejecutarse en el navegador del cliente para tareas de recorte en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (fila `fish_d_2--epoch_32`). Mayor es mejor excepto en MAE y HCE.

| Test set | max F | weighted F | MAE | S-measure | mean E | HCE |
|---|---|---|---|---|---|---|
| DIS-TE1 | 0,914 | 0,890 | 0,022 | 0,927 | 0,949 | 94 |
| DIS-TE2 | 0,939 | 0,915 | 0,020 | 0,940 | 0,960 | 225 |
| DIS-TE3 | 0,951 | 0,926 | 0,019 | 0,942 | 0,968 | 473 |
| DIS-TE4 | 0,939 | 0,908 | 0,027 | 0,933 | 0,959 | 2150 |
| DIS-VD | 0,932 | 0,907 | 0,024 | 0,935 | 0,956 | 731 |

Los conjuntos de prueba DIS-TE1 a DIS-TE4 contienen 500 imágenes cada uno, ordenados de menor a mayor complejidad de forma. DIS-VD es el conjunto de validación. Los datos de estos conjuntos tienen términos de uso no comerciales y no permiten redistribución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 312 millones de parámetros en precisión completa (fp32) se estiman aproximadamente 1,25 GB solo para pesos, más memoria para activaciones; en fp16 serían unos 625 MB.
- GPU recomendadas: no disponible. Por el tamaño del modelo, es plausible su ejecución en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, aunque no se especifican requisitos oficiales.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 312M de parámetros, pero no se confirma en la información disponible.
- Opciones de despliegue: transformers (librería principal), ONNX Runtime, transformers.js para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros modelos de segmentación (como el BiRefNet original, SAM, U2-Net o IS-Net). No se han publicado tablas comparativas en la model card más allá de los resultados propios en DIS-TE1 a DIS-TE4 y DIS-VD.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-V2-DIS5K | 312M | no disponible | max F 0,914-0,951 en DIS-TE | MIT | Hugging Face |
| BiRefNet original | no disponible | no disponible | no disponible | no disponible | no disponible |
| SAM | no disponible | no disponible | no disponible | no disponible | no disponible |
| U2-Net | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada. Al estar entrenado sobre DIS5K, puede tener sesgos hacia los tipos de objetos y escenas presentes en ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero puede producir máscaras incorrectas en escenas fuera de la distribución de entrenamiento o con objetos poco definidos.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen). La resolución de entrada y el tamaño de las imágenes procesadas pueden afectar al rendimiento; no se especifican límites en la información disponible.
- Restricciones de licencia: el modelo tiene licencia MIT, pero los datos de evaluación DIS5K tienen términos de uso no comerciales y no permiten redistribución. El uso comercial del modelo entrenado sobre DIS5K-TR debe evaluarse con cautela, ya que los datos de entrenamiento pueden estar sujetos a restricciones similares.
- Caveats para producción: no se especifican requisitos de hardware ni latencias; el modelo está orientado a segmentación de alta resolución, por lo que el coste computacional puede ser elevado en imágenes grandes. La dependencia de DINOv3-L implica que el backbone debe estar disponible y compatible con la versión de transformers utilizada.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet-V2
- Artículo BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Artículo DIS (ECCV 2022): https://arxiv.org/abs/2203.03041
- Página del dataset DIS5K: https://xuebinqin.github.io/dis/index.html
- Términos de uso de DIS5K: https://github.com/xuebinqin/DIS/blob/main/DIS5K-Dataset-Terms-of-Use.pdf
- DINOv3: https://github.com/facebookresearch/dinov3
