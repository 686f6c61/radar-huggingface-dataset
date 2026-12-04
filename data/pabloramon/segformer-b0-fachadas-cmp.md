# PabloRamon/segformer-b0-fachadas-cmp

## Resumen

SegFormer-B0 ajustado para segmentación semántica de fachadas sobre la CMP Facade Database. Lo desarrolla PabloRamon como parte de un proyecto de reconstrucción de edificios a partir de fotografías (caso del Hotel Salut, Kiev), y resuelve un problema concreto: convertir una imagen de fachada en una máscara de píxeles con clases arquitectónicas (ventana, puerta, balcón, cornisa, moldura, etc.) que después se traducen a medidas de proporción como número de plantas o paso entre forjados.

El modelo parte de `nvidia/segformer-b0-finetuned-ade-512-512` y sustituye la cabeza de clasificación para predecir 12 clases más fondo. Con solo 3.717.740 parámetros totales, es un modelo muy pequeño pensado para inferencia ligera y para entrenamiento en CPU: el autor lo entrenó íntegramente en CPU durante 30 épocas a 384×384 con lote 8, aproximadamente 130 segundos por época.

Su relevancia es acotada pero clara: demuestra que un SegFormer-B0 ajustado con un conjunto de datos pequeño (606 imágenes) y recursos de cómputo mínimos puede pasar de un mIoU de 0,063 (modelo sin ajustar) a 0,462 en el conjunto de prueba, suficiente para tareas de investigación en parsing de fachadas, no para producción de ingeniería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer (transformer jerárquico con decoder ligero MLP) |
| Parametros totales | 3.717.740 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384×384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | es (etiqueta declarada por el autor; el modelo no procesa texto) |
| Licencia | other (`investigacion-cmp-y-nvidia-segformer`, hereda condiciones de CMP Facade y NVIDIA SegFormer) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SegFormer es un transformer de segmentación semántica con encoder jerárquico (cuatro etapas con attention sin positional encoding, sustituido por un MLP de mezcla) y un decoder ligero que fusiona las features multi-escala. La variante B0 es la más pequeña de la familia, con 3,7 M de parámetros. En este ajuste se reemplaza la cabeza de clasificación original de ADE20K por una nueva cabeza para 13 clases (12 clases de fachada más fondo): fondo, fachada, ventana, puerta, cornisa, antepecho, balcón, persiana, deco, moldura, pilar y local.

El entrenamiento se realizó exclusivamente en CPU, 30 épocas, entradas de 384×384, lote 8, optimizador AdamW con scheduler OneCycle. El reparto del dataset es fijo con semilla 0: 506 imágenes de entrenamiento, 40 de validación y 60 de prueba, sobre las 606 imágenes de la CMP Facade Database (base + extended). Se conserva el checkpoint de la época 15, seleccionado por validación, sin usar el conjunto de prueba para la elección. No se documenta uso de RLHF, DPO ni aumentos de datos específicos más allá de la normalización con media y desviación de ImageNet.

## Capacidades

- Segmentación semántica de imágenes de fachadas en 13 clases (12 arquitectónicas más fondo).
- Detección de elementos como ventanas, puertas, balcones, cornisas, molduras, pilares, persianas y locales comerciales.
- Generación de máscaras de píxeles aptas para postproceso geométrico (perfil vertical de píxeles de ventana para estimar paso entre plantas).
- Inferencia ligera: 3,7 M de parámetros permiten ejecución en CPU sin GPU dedicada.
- Integración con la librería `transformers` mediante `SegformerForSemanticSegmentation`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es un modelo puramente visual.

## Casos de uso

- Reconstrucción de proporciones de edificios: a partir de una foto frontal o rectificada, el modelo genera la máscara de ventanas y el postproceso de perfil vertical permite estimar el número de plantas y el paso entre forjados, como se validó en el Hotel Salut (error dentro de ±1 % en dos fotos y −5,8 % en una tercera).
- Catalogación de patrimonio arquitectónico: segmentar automáticamente fachadas de un inventario fotográfico para extraer estadísticas de elementos (densidad de ventanas, presencia de balcones, tipos de cornisa) sin anotación manual.
- Preproceso para pipelines de modelado 3D: las máscaras de clases arquitectónicas sirven como entrada a herramientas de reconstrucción geométrica que necesitan separar huecos de muro.
- Investigación en parsing de fachadas: modelo de referencia ligero para comparar técnicas de segmentación con un conjunto de datos pequeño y reproducible en CPU.
- Docencia y prototipado: al entrenar en CPU en unas pocas horas, sirve como ejemplo completo de fine-tuning de SegFormer con recursos mínimos.
- Análisis de eficiencia energética a escala de barrio: la proporción de ventana frente a muro por fachada es un dato de entrada habitual en estimaciones de demanda térmica, y el modelo la obtiene de forma automática.
- Detección de locales comerciales en planta baja: la clase "local" permite inventariar usos comerciales a pie de calle en imágenes de fachada.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de prueba (60 imágenes, semilla 0):

| Modelo | mIoU | Exactitud de píxel |
|---|---|---|
| Sin entrenar (ADE20K traducido por tabla) | 0,063 | 0,430 |
| Cabeza aleatoria sobre mit-b0 | 0,039 | 0,144 |
| Este modelo (época 15) | 0,462 | 0,726 |

IoU por clase en prueba: fondo 0,69 · fachada 0,61 · ventana 0,60 · moldura 0,56 · balcón 0,54 · cornisa 0,51 · local 0,48 · puerta 0,46 · antepecho 0,43 · persiana 0,29 · deco 0,24 · pilar 0,14.

No se han publicado comparaciones con otros modelos de segmentación de fachadas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 3,7 M de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100); el modelo no aprovecha GPUs de gama alta por su tamaño.
- Cabe en CPU: sí, el autor lo entrenó y evaluó en CPU; la inferencia es viable en portátiles sin GPU.
- Opciones de despliegue: `transformers` con `SegformerForSemanticSegmentation`, exportación a ONNX, `optimum`, o integración en pipelines de imagen con PyTorch. No se documenta soporte específico de vLLM, TGI o llama.cpp (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma numérica; el entrenamiento a 384×384 con lote 8 tardaba aproximadamente 130 s por época en CPU, lo que da una referencia del orden de magnitud del coste por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Clases de fachada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PabloRamon/segformer-b0-fachadas-cmp | 3,7 M | 384×384 | 12 + fondo | other (investigación CMP + NVIDIA) | Hugging Face |
| nvidia/segformer-b0-finetuned-ade-512-512 | 3,7 M | 512×512 | 150 (ADE20K, no específicas de fachada) | NVIDIA SegFormer | Hugging Face |
| Segmentación genérica (SAM, Mask2Former) | cientos de M a miles de M | variable | sin clases arquitectónicas específicas | variable | Hugging Face |

La comparación directa con otros modelos de parsing de fachadas no está disponible en la información proporcionada. Frente al SegFormer-B0 de NVIDIA, este ajuste gana en especificidad de clases arquitectónicas pero pierde generalidad y resolución de entrada.

## Limitaciones y advertencias

- Entrada fija a 384 px con deformación a cuadrado: pensado para fachadas rectificadas o casi frontales; vistas oblicuas o aéreas no son fiables.
- Las bandas de ventanas continuas se fusionan en una sola máscara, por lo que no sirve para contar huecos por fila.
- Clases débiles: pilar (IoU 0,14), deco (0,24) y persiana (0,29) tienen rendimiento bajo y no deberían usarse para decisiones automáticas.
- Fallo documentado: no detecta las ventanas del ala larga en la foto F73 del Hotel Salut.
- Riesgo de alucinación de máscaras en imágenes fuera de dominio (interiores, paisajes, fachadas muy dañadas).
- Licencia restrictiva: hereda las condiciones de uso de investigación de la CMP Facade Database y de NVIDIA SegFormer; no está certificado para uso comercial ni para decisiones de ingeniería.
- Modelo de investigación con 21 descargas y sin validación externa; el conjunto de prueba es de solo 60 imágenes, lo que limita la significación estadística de las métricas.
- Sesgos de dataset: la CMP Facade Database está centrada en fachadas europeas, lo que puede reducir el rendimiento en arquitecturas de otras regiones.

## Enlaces

- Hugging Face: https://huggingface.co/PabloRamon/segformer-b0-fachadas-cmp
- Modelo base: https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512
- CMP Facade Database (Tylecek & Šára, GCPR 2013): https://cmp.felk.cvut.cz/~tylecr1/facade/
- Licencia del modelo: https://cmp.felk.cvut.cz/~tylecr1/facade/
