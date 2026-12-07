# nward-lab-99/mobilevit-small-leaf-cls

## Resumen

mobilevit-small-leaf-cls es un modelo de clasificacion de imagenes obtenido mediante fine-tuning de apple/mobilevit-small, un transformer hibrido disenado especificamente para vision por computador en dispositivos con recursos limitados. Lo desarrolla el autor independiente nward-lab-99 y se publica bajo licencia MIT en Hugging Face, con la libreria transformers y el pipeline image-classification.

El modelo resuelve una tarea acotada: clasificar hojas de plantas de jardin en 12 categorias de salud (estado sano frente a distintas afecciones). Su relevancia practica radica en el punto de partida: MobileViT combina convoluciones locales con atencion global para lograr una relacion precision/coste muy favorable en movil y edge, de modo que un fine-tuning sobre esa base puede desplegarse en movil, Raspberry Pi o navegador sin GPU dedicada.

La informacion publicada es muy escasa: la model card solo indica el modelo base, el numero de categorias (12), la perdida de evaluacion (0,48) y la licencia. No se documentan el dataset de entrenamiento, el numero de imagenes, los hiperparametros ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileViT (transformer hibrido conv+atencion, familia apple/mobilevit-small) |
| Parametros totales | no disponible (el modelo base apple/mobilevit-small ronda los 2,3 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada no especificada) |
| Tipos de cuantizacion | no disponible (al ser un modelo pequeno, admite cuantizacion int8 y fp16 en el framework de despliegue, sin datos publicados) |
| Idiomas soportados | no disponible (la tarea es de vision; las etiquetas de clase estan en ingles segun la model card) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos de transformers; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MobileViT de apple/mobilevit-small: una red hibrida que intercala bloques convolucionales (MobileNetV2-style) con bloques MobileViT que aplican atencion tipo transformer sobre parches de la imagen, combinando la eficiencia de las convoluciones con el campo receptivo global de la atencion. El modelo base fue preentrenado en ImageNet-1k y aqui se ha ajustado de forma supervisada para una clasificacion de 12 clases.

No se dispone de informacion sobre el dataset de fine-tuning (numero de imagenes, origen, balance de clases, aumentos de datos), la duracion del entrenamiento, la tasa de aprendizaje ni si se aplicaron tecnicas de regularizacion o destilacion. El unico dato de rendimiento publicado es una perdida de evaluacion de 0,48, que no permite inferir precision ni F1 sin conocer la distribucion de clases.

## Capacidades

- Clasificacion de imagenes en 12 categorias de salud de hojas de plantas de jardin.
- Inferencia ligera apta para entornos con poca memoria y sin GPU.
- Integracion directa con el pipeline image-classification de transformers.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingues ni de vision general: solo la tarea concreta de clasificacion entrenada.
- Sin modo thinking, audio ni otras modalidades.

## Casos de uso

- Diagnostico de salud foliar en aplicaciones moviles de jardineria: el modelo puede ejecutarse en el propio telefono (gracias al diseno de MobileViT para edge) para clasificar una foto de hoja y mostrar al usuario la categoria detectada sin enviar imagenes a la nube.
- Estaciones de monitorizacion en invernadero: desplegado en una Raspberry Pi o dispositivo similar, clasifica imagenes capturadas periodicamente y dispara alertas cuando la categoria cambia de sana a enferma.
- Etiquetado asistido de imagenes de hojas para construir datasets: el modelo preetiqueta lotes de fotos y un humano solo revisa los casos de baja confianza, acelerando la anotacion.
- Control de calidad en viveros y centros de jardineria: clasificacion rapida de lotes de plantas antes de su venta para descartar ejemplares con afecciones visibles.
- Filtrado previo en pipelines de vision mas grandes: actuar como primera etapa barata que descarta imagenes claramente sanas antes de pasar a un modelo mas costoso.
- Educacion y demostraciones: ejemplo didactico de fine-tuning de un transformer de vision sobre un dataset propio, con licencia MIT que permite reutilizar y modificar el codigo y los pesos.
- Prototipado rapido en navegador: al ser un modelo pequeno, puede exportarse a ONNX o formatos web y ejecutarse en el cliente para demos interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato es una perdida de evaluacion de 0,48, sin contexto sobre el conjunto de validacion ni comparacion con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo de la familia MobileViT-small cabe holgadamente en menos de 1 GB en fp32 y en unos cientos de MB en int8.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en GPU consumer y en dispositivos edge (movil, Raspberry Pi, navegador via ONNX/WebGPU).
- Opciones de despliegue: transformers (PyTorch), exportacion a ONNX Runtime, TFLite o Core ML; tambien puede servirse con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilevit-small-leaf-cls | no disponible (base ~2,3 M) | Clasificacion de hojas (12 clases) | no disponible | MIT | Hugging Face |
| apple/mobilevit-small | ~2,3 M | Clasificacion ImageNet-1k (1000 clases) | 256x256 (tipico) | Apple license (revisar) | Hugging Face |
| google/vit-base-patch16-224 | ~86 M | Clasificacion ImageNet-1k | 224x224 | Apache 2.0 | Hugging Face |
| microsoft/resnet-50 | ~25 M | Clasificacion ImageNet-1k | 224x224 | MIT | Hugging Face |

La comparacion es aproximada: los tres alternativos son modelos genericos de clasificacion, no especializados en hojas, y no hay datos de rendimiento del modelo evaluado para confrontar metricas.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce el numero de imagenes, el balance de clases y la diversidad de condiciones de captura, lo que impide estimar la robustez real.
- Solo 12 clases de hojas de plantas de jardin: fuera de ese dominio (otras especies, otras afecciones, otras condiciones de luz) el modelo probablemente fallara sin aviso.
- Riesgo de sobreajuste y de sesgo hacia las condiciones de las imagenes de entrenamiento (fondo, iluminacion, camara).
- Perdida de evaluacion de 0,48 sin contexto: no es posible derivar precision, recall ni F1; no debe usarse como metrica de produccion.
- Sin informacion sobre calibracion de probabilidades: las confianzas de salida no estan validadas.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base apple/mobilevit-small, que puede imponer condiciones adicionales.
- Modelo con 0 descargas y creado en 2026: sin validacion por la comunidad ni informes de uso en produccion.
- No apto para diagnostico agronomico profesional sin validacion adicional en el dominio de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/nward-lab-99/mobilevit-small-leaf-cls
- Modelo base: https://huggingface.co/apple/mobilevit-small
- Paper MobileViT: https://arxiv.org/abs/2110.02178
- Repositorio oficial MobileViT: https://github.com/apple/ml-cvnets
