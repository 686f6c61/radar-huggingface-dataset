# timm/emo_2m.in1k

## Resumen

emo_2m.in1k es un modelo de clasificación de imágenes de la familia EMO (Efficient Mobile), desarrollado por los autores del paper "Rethinking Mobile Block for Efficient Attention-based Models" (Zhang et al., ICCV 2023) y convertido al formato de pesos de la librería `timm` por Ross Wightman. Se trata de un modelo de visión puramente convolucional-atencional, diseñado para ser extremadamente ligero: 2,39 millones de parámetros y 0,4 GMACs, lo que lo sitúa en la gama de modelos móviles de muy bajo coste computacional.

El modelo se construye a partir de bloques iRMB (Inverted Residual Mobile Blocks), que combinan convolución depthwise con atención de ventana dentro de un mismo bloque de residuo invertido. Está entrenado sobre ImageNet-1k para clasificación de 1000 clases, pero también puede emplearse como extractor de características multi-escala o como generador de embeddings de imagen.

Su relevancia actual radica en su relación precisión/coste: con apenas 2,4 M de parámetros alcanza un 75,122 % de Top-1 en ImageNet-1k (validación en `timm`, interpolación bicúbica, crop_pct=0,875), lo que lo hace atractivo para despliegue en dispositivos con recursos muy limitados. La licencia no está definida, un punto crítico a tener en cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMO (Efficient Mobile), basada en bloques iRMB (Inverted Residual Mobile Block) con convolucion depthwise y atencion de ventana |
| Parametros totales | 2.390.064 (2,39 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224 x 224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion INT8/FP16 posible via tooling externo, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | unknown (el repositorio original no proporciona licencia) |
| Formato de pesos | safetensors |
| GMACs | 0,4 |
| Activaciones | 7,8 M |
| Tamano de imagen | 224 x 224 |
| Dataset de entrenamiento | ImageNet-1k |
| Numero de clases | 1000 |

## Arquitectura y entrenamiento

EMO es una arquitectura de visión que reformula el bloque de residuo invertido móvil combinando dos operaciones en un mismo bloque iRMB: una convolución depthwise (captura de contexto local eficiente) y un mecanismo de atención de ventana (captura de dependencias de mayor alcance). Esta hibridación busca obtener la eficiencia de las CNN móviles con parte de la capacidad expresiva de los transformers, sin el coste cuadrático de la atención global. El modelo opera sobre entradas de 224 x 224 píxeles y produce mapas de características en varias escalas (por ejemplo, 32x56x56, 48x28x28, 120x14x14 y 200x7x7 en la configuración de extracción de features).

El entrenamiento se realizó sobre ImageNet-1k por los autores del paper original. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF/DPO (no aplicables en clasificación de imágenes). El checkpoint oficial fue convertido al layout de state-dict de `timm` por Ross Wightman. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá del propio diseño iRMB.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de embeddings de imagen (eliminando la cabeza clasificadora con `num_classes=0`).
- Extracción de mapas de características multi-escala mediante `features_only=True`.
- Inferencia eficiente en dispositivos de bajos recursos gracias a su reducido número de parámetros y GMACs.
- Integración nativa con la librería `timm` (carga de pesos preentrenados, transformaciones automáticas de datos).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, de visión generativa, audio ni modo thinking.

## Casos de uso

- Clasificación de imágenes en el borde (edge computing): el modelo cabe holgadamente en microcontroladores de gama alta y SoCs móviles; con 0,4 GMACs y 2,4 M de parámetros puede ejecutarse en tiempo real en cámaras inteligentes o drones sin GPU dedicada.
- Filtrado y etiquetado automático de grandes volúmenes de imágenes: su bajo coste permite procesar lotes masivos en CPU para preetiquetar datasets antes de una revisión humana.
- Extracción de embeddings para búsqueda visual o deduplicación: usando `num_classes=0` se obtienen vectores de características que alimentan índices vectoriales para recuperación por similitud.
- Backbone en pipelines de detección o segmentación: los mapas de características multi-escala (`features_only=True`) sirven como extractor ligero en arquitecturas tipo detector o segmentador de bajo consumo.
- Moderación de contenido visual en entornos con recursos limitados: clasificación rápida de imágenes para descartar categorías no permitidas antes de un análisis más profundo con modelos mayores.
- Prototipado e investigación en eficiencia de modelos: como referencia de la familia EMO para comparar curvas precisión/coste frente a otras arquitecturas móviles en experimentos académicos.
- Clasificación en aplicaciones de agricultura, industria o retail donde se requiere un modelo pequeño embebido en dispositivos con poca memoria.

## Benchmarks y rendimiento

Resultados de validación en ImageNet-1k evaluados en `timm` (interpolación bicúbica, crop_pct=0,875):

| Modelo | Parametros (M) | Tamano imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| emo_1m.in1k | 1,36 | 224 | 71,490 | 90,366 |
| emo_2m.in1k | 2,38 | 224 | 75,122 | 92,196 |
| emo_5m.in1k | 5,11 | 224 | 78,422 | 93,970 |
| emo_6m.in1k | 6,17 | 224 | 78,984 | 94,156 |
| emo2_1m.in1k | 1,46 | 224 | 72,322 | 90,788 |
| emo2_1m.dist_in1k | 1,46 | 224 | 73,484 | 91,188 |
| emo2_2m.in1k | 2,38 | 224 | 75,774 | 92,714 |
| emo2_2m.dist_in1k | 2,38 | 224 | 76,678 | 92,988 |
| emo2_5m.in1k | 5,13 | 224 | 79,442 | 94,458 |
| emo2_5m.dist_in1k | 5,13 | 224 | 80,852 | 95,010 |
| emo2_5m_512.dist_in1k | 5,13 | 512 | 82,920 | 96,106 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote pequeño; el modelo completo ocupa unos 9,6 MB en FP32 (2,39 M de parámetros x 4 bytes) y menos de 5 MB en FP16.
- GPU recomendadas: cualquier GPU moderna sirve; para máximo throughput, A100/H100 o RTX 4090, aunque el modelo está claramente infrautilizado en ellas. Su hábitat natural son GPUs de gama baja (T4, GTX 1650) o incluso CPU.
- Cabe en cualquier GPU de consumo, incluidas las integradas, y en muchos SoCs móviles y microcontroladores de gama alta.
- Opciones de despliegue: `timm` con PyTorch (referencia), exportación a ONNX Runtime, TensorRT, OpenVINO o TFLite para despliegue en el borde. No es un modelo de lenguaje, por lo que vLLM, llama.cpp, Ollama o TGI no aplican.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por su cómputo (0,4 GMACs) se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU para una imagen de 224x224, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto/Entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| emo_2m.in1k | 2,38 | 224x224 | 75,122 | unknown | Hugging Face (timm) |
| emo2_2m.in1k | 2,38 | 224x224 | 75,774 | unknown | Hugging Face (timm) |
| emo2_2m.dist_in1k | 2,38 | 224x224 | 76,678 | unknown | Hugging Face (timm) |
| emo_1m.in1k | 1,36 | 224x224 | 71,490 | unknown | Hugging Face (timm) |
| emo_5m.in1k | 5,11 | 224x224 | 78,422 | unknown | Hugging Face (timm) |

Dentro de la propia familia EMO, la variante emo2_2m.dist_in1k ofrece una mejora de aproximadamente 1,5 puntos de Top-1 con el mismo número de parámetros, gracias al entrenamiento con destilación. Para comparaciones con arquitecturas de otros autores (MobileNetV3, EfficientNet-Lite, etc.) no se dispone de datos en la información proporcionada.

## Limitaciones y advertencias

- Licencia desconocida: el repositorio original no declara licencia, lo que impide determinar si el uso comercial está permitido. Es un bloqueo potencial para producción.
- Sesgos: al entrenarse exclusivamente con ImageNet-1k, hereda los sesgos de etiquetado y representación de dicho dataset (clases desequilibradas, sesgos geográficos y culturales).
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución o de clases poco representadas.
- Limitación de dominio: solo reconoce las 1000 clases de ImageNet-1k; no es un modelo de propósito general ni de vocabulario abierto.
- Limitación de resolución: entrenado a 224x224; su uso a resoluciones muy distintas puede degradar la precisión sin un ajuste adecuado.
- Sin soporte de texto, voz ni tareas generativas: cualquier caso de uso que requiera esas capacidades queda fuera de su alcance.
- Sin datos publicados de latencia, throughput ni robustez ante perturbaciones; conviene validar en el dominio objetivo antes de desplegar.
- La model card no documenta el proceso de entrenamiento en detalle (épocas, aumentos de datos, receta), lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/timm/emo_2m.in1k
- Repositorio original EMO: https://github.com/zhangzjn/EMO
- Paper "Rethinking Mobile Block for Efficient Attention-based Models": https://arxiv.org/abs/2301.01146
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Variantes relacionadas: https://huggingface.co/timm/emo_1m.in1k, https://huggingface.co/timm/emo_5m.in1k, https://huggingface.co/timm/emo_6m.in1k, https://huggingface.co/timm/emo2_2m.in1k, https://huggingface.co/timm/emo2_2m.dist_in1k
