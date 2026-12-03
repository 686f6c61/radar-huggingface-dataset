# timm/tinynext_m.in1k

## Resumen

TinyNeXt es una familia de transformers de vision hibridos disenados especificamente para TinyML y despliegue en el borde (edge). Este checkpoint concreto, `tinynext_m.in1k`, es la variante mediana de la familia y ha sido entrenado sobre ImageNet-1k por los autores del paper, con los pesos convertidos al formato de `timm` (PyTorch Image Models) por el equipo de timm. El modelo resuelve el problema de clasificacion de imagenes en entornos con recursos muy limitados, donde un transformer de vision convencional no cabria en memoria.

La innovacion principal es el uso de Lean Single-Head Self-Attention, una atencion de una sola cabeza disenada para reducir las operaciones limitadas por memoria (memory-bound), que son el cuello de botella tipico en dispositivos de borde. El diseno macro combina bloques convolucionales de residual invertido en las dos primeras etapas, bloques de atencion en la tercera y bloques convolucionales con squeeze-and-excitation en la etapa final.

Con solo 2,34 millones de parametros, 0,5 GMACs y un tamano de entrada de 224x224, el modelo alcanza un 75,294 % de Top-1 en ImageNet-1k, lo que lo situa como una opcion competitiva para clasificacion en microcontroladores, moviles y dispositivos embebidos. La licencia MIT facilita su uso comercial sin restricciones practicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid vision transformer (TinyNeXt) con Lean Single-Head Self-Attention |
| Parametros totales | 2.344.472 (2,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada 224x224 px) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, apto para cuantizacion INT8/INT4 via herramientas externas) |
| Idiomas soportados | No aplica (clasificacion de imagenes; etiquetas en ingles por ImageNet-1k) |
| Licencia | MIT |
| Formato de pesos | safetensors (layout de state-dict de timm) |

Datos adicionales de la model card: GMACs 0,5; activaciones 5,9 M; tamano de imagen 224x224; dataset de entrenamiento ImageNet-1k.

## Arquitectura y entrenamiento

TinyNeXt es un transformer de vision hibrido cuyo diseno macro se adapta a las caracteristicas de cada profundidad. Las dos primeras etapas emplean bloques convolucionales de residual invertido (similares a los de MobileNetV2), la tercera etapa usa bloques de atencion con Lean Single-Head Self-Attention (una unica cabeza de auto-atencion optimizada para reducir operaciones limitadas por memoria) y la etapa final usa convoluciones con squeeze-and-excitation. Esta combinacion busca maximizar la eficiencia en dispositivos con poca memoria y ancho de banda limitado, que es el escenario tipico de TinyML.

El modelo fue entrenado por los autores del paper sobre ImageNet-1k (1.000 clases) y posteriormente convertido al layout de `timm`. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset mas alla de ImageNet-1k, ni si se aplicaron tecnicas de RLHF/DPO (no aplicables en clasificacion de imagenes). Tampoco se especifican tecnicas de destilacion o aumentacion de datos mas alla de las transformaciones estandar de evaluacion (interpolacion bicubica, `crop_pct=0.875`). La innovacion tecnica destacable es la atencion de una sola cabeza disenada para minimizar el coste memory-bound, junto con el diseno hibrido por etapas.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Extraccion de mapas de caracteristicas multi-escala mediante `features_only=True` (salidas de 32x56x56, 64x28x28, 128x14x14 y 256x7x7 para entrada 224x224).
- Generacion de embeddings de imagen eliminando la cabeza clasificadora (`num_classes=0`) o usando `forward_features` + `forward_head(pre_logits=True)`.
- Uso como encoder de caracteristicas para tareas posteriores (deteccion, segmentacion, retrieval) gracias a los mapas multi-escala.
- Inferencia en dispositivos de borde y microcontroladores por su bajo coste computacional (0,5 GMACs, 2,3 M de parametros).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision-language, audio ni generacion de texto.

## Casos de uso

- Clasificacion de imagenes en microcontroladores y dispositivos TinyML: con 2,3 M de parametros y 0,5 GMACs, el modelo cabe en MCUs con unos pocos cientos de kilobytes de RAM y permite clasificacion local sin conexion a la nube.
- Modulos de vision en wearables y dispositivos IoT: por ejemplo, deteccion de gestos o reconocimiento de objetos en camaras de bajo consumo, donde el presupuesto energetico y de memoria es critico.
- Preprocesado en pipelines de vision en el borde: usar los mapas de caracteristicas multi-escala como entrada a cabezas ligeras de deteccion o segmentacion en tiempo real.
- Extraccion de embeddings para busqueda visual y retrieval: generar vectores de imagen con `num_classes=0` para indexar y buscar imagenes similares en bases de datos pequenas o en el propio dispositivo.
- Filtrado y triaje en camaras de seguridad de bajo coste: clasificacion rapida de fotogramas para descartar escenas irrelevantes antes de enviar a un modelo mayor en la nube.
- Prototipado rapido con `timm`: al estar integrado en PyTorch Image Models, se puede usar como baseline ligero en experimentos de investigacion y comparaciones de eficiencia.
- Aplicaciones educativas y demos de TinyML: su tamano reducido permite desplegarlo en placas como Arduino Nicla Vision o similares para ensenar conceptos de vision embebida.

## Benchmarks y rendimiento

Resultados de validacion en ImageNet-1k evaluados en `timm` (interpolacion bicubica, `crop_pct=0.875`):

| Modelo | Parametros (M) | Tamano de imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| tinynext_t.in1k | 1,03 | 224 | 71,544 | 90,248 |
| tinynext_s.in1k | 1,31 | 224 | 72,706 | 90,928 |
| tinynext_m.in1k | 2,33 | 224 | 75,294 | 92,244 |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, latencia en dispositivos concretos o rendimiento en tareas de deteccion/segmentacion).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 para una sola imagen de 224x224 (2,3 M de parametros mas 5,9 M de activaciones); en FP16 o INT8 se reduce aun mas.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona en CPU sin problema. Para lotes grandes, una RTX 4090 o A100 no aportan ventaja practica por el bajo coste computacional.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (incluso integradas) y en la mayoria de CPUs.
- Opciones de despliegue: `timm` + PyTorch (referencia), exportacion a ONNX, TorchScript, TFLite o ejecucion en runtime de TinyML (por ejemplo, via conversion a formatos de microcontrolador). No se documentan integraciones especificas con vLLM, llama.cpp u Ollama (no aplicables a un modelo de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el bajo numero de GMACs (0,5) sugiere latencias de milisegundos en CPU moderna y de decenas de milisegundos en microcontroladores, pero no se aportan mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto/entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| tinynext_m.in1k | 2,33 | 224x224 | 75,294 | MIT | Hugging Face (timm) |
| tinynext_s.in1k | 1,31 | 224x224 | 72,706 | MIT | Hugging Face (timm) |
| tinynext_t.in1k | 1,03 | 224x224 | 71,544 | MIT | Hugging Face (timm) |

No se dispone en la informacion proporcionada de comparaciones con otras familias de modelos ligeros (por ejemplo, MobileNetV3, EfficientNet-Lite o MobileViT); esos datos no estan disponibles.

## Limitaciones y advertencias

- Entrenado exclusivamente en ImageNet-1k: las 1.000 clases limitan su aplicacion directa a dominios fuera de esa taxonomia; requeriria fine-tuning para otras tareas.
- Sesgos conocidos: hereda los sesgos de ImageNet-1k (desequilibrio de clases, sesgos geograficos y culturales en las imagenes), no documentados especificamente en la model card.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero puede producir clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; las etiquetas estan en ingles y no soporta otros idiomas de forma nativa.
- Restricciones de licencia: licencia MIT, permite uso comercial, modificacion y redistribucion con atribucion; sin restricciones practicas documentadas.
- Caveat para produccion: el modelo es muy ligero pero su precision (75,3 % Top-1) es limitada frente a modelos mayores; para tareas criticas se recomienda validar en el dominio objetivo y considerar fine-tuning o ensembles. No se documentan tecnicas de calibracion ni cuantizacion oficiales, por lo que la cuantizacion a INT8/INT4 debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/timm/tinynext_m.in1k
- Repositorio oficial TinyNeXt: https://github.com/yuffeenn/TinyNeXt
- Paper (ICCV 2025): https://doi.org/10.1109/ICCV51701.2025.01852
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia MIT: https://opensource.org/license/mit
- Checkpoints relacionados: https://huggingface.co/timm/tinynext_t.in1k y https://huggingface.co/timm/tinynext_s.in1k
