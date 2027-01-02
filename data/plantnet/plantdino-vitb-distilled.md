# PlantNet/plantdino-vitb-distilled

## Resumen

Pl@ntDINO ViT-B/16 (distilled) es un backbone de extraccion de caracteristicas visuales desarrollado por Pl@ntNet, destilado a partir del modelo profesor Pl@ntDINO ViT-L/16 y inicializado desde facebook/dinov3-vitb16-pretrain-lvd1689m. Se entrena de forma auto-supervisada, sin etiquetas, sobre aproximadamente 20 millones de imagenes (19 millones de observaciones de plantas validadas por la comunidad de Pl@ntNet e ImageNet-1K). El modelo resuelve el problema de disponer de un extractor de caracteristicas especializado en flora y biodiversidad que sea lo bastante ligero (85,7 millones de parametros) para integrarse en pipelines de vision por computador aplicados a agricultura, identificacion de especies y monitorizacion ecologica.

Frente al DINOv3 ViT-B/16 original, Pl@ntDINO mejora de forma consistente en tareas de dominio botanico: 74,3 frente a 64,3 en reconocimiento de especies, 69,4 frente a 64,9 en variedad de cultivos y reduce el error de conteo (MAE) de 23,70 a 19,77. El modelo devuelve un embedding global de imagen y caracteristicas espaciales de parches, con soporte de resoluciones arbitrarias multiples de 16 gracias a la codificacion posicional RoPE. Su relevancia radica en que aproxima el rendimiento del profesor ViT-L/16 (290M) con un tercio de los parametros y permite clasificacion con linear probe o k-NN sin reentrenamiento completo.

Es importante remarcar que no es un clasificador de especies: carece de cabeza de clasificacion y de vocabulario de etiquetas, por lo que debe utilizarse como feature extractor sobre el que anadir una tarea posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 con 4 tokens de registro (RoPE) |
| Parametros totales | 85.660.416 (85,7M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es modelo de lenguaje). Resoluciones soportadas: cualquier alto/ancho multiplo de 16; el procesador redimensiona por defecto a 256x256 (16x16 parches) |
| Tipos de cuantizacion | No disponible (tan solo se publican pesos en safetensors en precision completa) |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | DINOv3 license (`other`; licencia custom de Meta: https://ai.meta.com/resources/models-and-libraries/dinov3-license/) |
| Formato de pesos | safetensors |
| Dimension del embedding | 768 |
| Tamano del repositorio | 0,3 GB |
| Pipeline | image-feature-extraction |
| Modelo base | facebook/dinov3-vitb16-pretrain-lvd1689m |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Vision Transformer ViT-B/16 con 4 tokens de registro adicionales, dimension de embedding 768 y codificacion posicional RoPE que permite procesar entradas de cualquier resolucion multiple de 16. La secuencia de salida tiene la estructura `[CLS] + 4 x [REG] + H/16 x W/16 parches`: para 256x256 produce 256 parches (rejilla 16x16), para 512x512 produce 1.024 parches (32x32) y para 768x768 produce 2.304 parches (48x48). El tamano del parche es 16x16.

El entrenamiento es de destilacion auto-supervisada sin etiquetas: el modelo parte de las inicializaciones de DINOv3 ViT-B/16 y aprende a reproducir las caracteristicas de un profesor congelado Pl@ntDINO ViT-L/16 (290M). El conjunto de datos de destilacion comprende unos 20 millones de imagenes, concretamente 19 millones de observaciones de plantas validadas por la comunidad en Pl@ntNet e ImageNet-1K (1,3 millones). El preprocesado usa estadisticas de la coleccion Pl@ntNet (media RGB: 0,442, 0,469, 0,326; desviacion estandar: 0,235, 0,221, 0,232) en lugar de las de ImageNet, lo que constituye un detalle relevante para replicar los resultados. No se dispone de informacion sobre el uso de RLHF o DPO (no aplica a un modelo de vision).

## Capacidades

- Extraccion de caracteristicas visuales: genera un embedding global de imagen (768 dimensiones via `pooler_output`) y caracteristicas espaciales densas por parche para segmentacion y deteccion.
- Reconocimiento de especies vegetales: destaca en tareas de identificacion de plantas mediante linear probe o k-NN sobre los embeddings.
- Clasificacion de enfermedades vegetales y variedades de cultivos: mejora sobre DINOv3 en tareas de dominio agricola.
- Segmentacion (media IoU en 4 datasets) y deteccion (mAP en PhenoBench) usando las feature maps densas.
- Conteo de plantas (tarea evaluada sobre TPC-268).
- Soporte de multiples resoluciones de entrada (multiplos de 16) gracias a RoPE.
- No dispone de tool calling, capacidad de agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un backbone visual.
- No soporta procesamiento de lenguaje ni modalidades de audio.

## Casos de uso

- Identificacion de especies en aplicaciones de flora: el modelo actua como extractor sobre el que se anade un linear probe o k-NN entrenado con la taxonomia del proyecto. Permite clasificacion rapida (74,3 en el benchmark de 12 tareas de especies) sin reentrenar el backbone, util en apps de citizen science sobre flora silvestre y herbarios.
- Monitorizacion de cultivos en agricultura de precision: las caracteristicas de enfermedades y variedades (62,6 y 69,4) permiten entrenar clasificadores para diagnostico fitosanitario y distincion de variedades de cultivo usando imagenes de campo o dron.
- Segmentacion y deteccion de plantas y hojas en parcelas: con feature maps densas a resolucion 512 o 768 se generan mapas de caracteristicas para segmentacion (IoU 63,0) y deteccion de plantas y hojas (mAP 35,5 sobre PhenoBench), utiles en fenotipado automatico.
- Conteo de plantas para estimacion de densidad o biomasa: el modelo se emplea con cabezas de regresion o tecnicas de matching que aprovechan sus embeddings; reduce el MAE a 19,77 sobre TPC-268 en comparacion al DINOv3 base.
- Busqueda y agrupamiento de imagenes en repositorios de biodiversidad: con los embeddings globales de 768 dimensiones se pueden indexar millones de imagenes (por ejemplo, observaciones de Pl@ntNet) para similitud, clusterizacion de morfologia o recuperacion de imagenes.
- Pipeline de analisis de herbario y colecciones historicas: la evaluacion incluye tareas especificas de herbario; el modelo sirve como extractor para clasificar ilustraciones o pliegos escaneados en flujos de digitalizacion.
- Base congelada para aprendizaje few-shot en nuevas zonas o especies: al estar inicializado en caracteristicas de flora, requiere menos datos etiquetados que un backbone generico; se recomienda congelar y entrenar solo una cabeza lineal.

## Benchmarks y rendimiento

Metricas promedio con caracteristicas congeladas por grupo de tarea sobre un benchmark de 17 datasets de plantas (modelo evaluado frente a DINOv3 y al profesor Pl@ntDINO ViT-L/16; en negrita, mejor de cada pareja):

| Arquitectura | Modelo | Especies ↑ | Enfermedad ↑ | Variedad ↑ | Segmentacion ↑ | Deteccion ↑ | Conteo MAE ↓ |
|---|---|---:|---:|---:|---:|---:|---:|
| ViT-B/16 | DINOv3 | 64,3 | 61,2 | 64,9 | **64,2** | **38,5** | 23,70 |
| ViT-B/16 | Pl@ntDINO (este modelo) | **74,3** | **62,6** | **69,4** | 63,0 | 35,5 | **19,77** |
| ViT-S/16 | DINOv3 | 55,9 | 58,8 | 63,5 | **61,7** | **35,7** | 20,02 |
| ViT-S/16 | Pl@ntDINO | **68,9** | **60,6** | **69,8** | 61,7 | 34,3 | **19,61** |
| ConvNeXt-T | DINOv3 | 54,6 | 54,9 | 57,2 | 53,7 | 36,6 | 24,60 |
| ConvNeXt-T | Pl@ntDINO | **71,2** | **61,2** | **71,4** | **56,5** | **41,3** | **23,89** |
| ConvNeXt-B | DINOv3 | 58,9 | 56,3 | 63,6 | 55,4 | 38,3 | **23,25** |
| ConvNeXt-B | Pl@ntDINO | **72,5** | **61,2** | **71,3** | **57,4** | **42,1** | 25,26 |
| ViT-L/16 | DINOv3 | 69,8 | 64,4 | 73,9 | **65,1** | 43,9 | 20,62 |
| ViT-L/16 | Pl@ntDINO (profesor) | **75,8** | **64,7** | **75,7** | 64,9 | **45,4** | **17,05** |

Notas de composicion: Especies agrupa 12 puntuaciones (linear, 20-NN, few-shot, parcelas de vegetacion, herbario); Enfermedad agrupa 4 puntuaciones; Variedad es precision lineal en 3 cultivos; Segmentacion es IoU medio sobre 4 datasets; Deteccion es mAP medio en plantas y hojas de PhenoBench; Conteo es error absoluto medio en TPC-268 (menor es mejor). El desglose por dataset no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada por el autor. Con 85,7M de parametros, el modelo en FP32 requiere aproximadamente 0,35 GB solo de pesos; en FP16/BF16, aproximadamente 0,17 GB, mas activaciones dependientes de la resolucion de entrada. La model card no detalla el uso de memoria.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion disponible. Por tamano, un entrenamiento o inferencia intensiva con feature maps a alta resolucion se beneficia de GPU con al menos 16 GB (por ejemplo, RTX 4090 o similares), si bien no se han confirmado cifras.
- Compatibilidad con GPU de consumo: no confirmada de forma explicita en la model card; por numero de parametros es viable en tarjetas de consumo contiene, aunque no se aportan datos de VRAM concretos.
- Opciones de despliegue: libreria `transformers` (AutoImageProcessor, AutoModel); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica o no disponible para un modelo de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento (Especies / Enfermedad / Variedad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pl@ntDINO ViT-B/16 (distilled) | 85,7M | Multiples de 16; 256x256 por defecto | 74,3 / 62,6 / 69,4 | DINOv3 license | Hugging Face PlantNet |
| DINOv3 ViT-B/16 (base) | No disponible | No disponible | 64,3 / 61,2 / 64,9 | DINOv3 license | Hugging Face facebook |
| Pl@ntDINO ViT-S/16 (distilled) | No disponible (variante S) | Multiples de 16 | 68,9 / 60,6 / 69,8 | DINOv3 license | Hugging Face PlantNet |
| Pl@ntDINO ViT-L/16 (profesor) | 290M | Multiples de 16 | 75,8 / 64,7 / 75,7 | DINOv3 license | Hugging Face PlantNet |

Comparativa complementaria en ConvNeXt: Pl@ntDINO ConvNeXt-T y ConvNeXt-B superan a los DINOv3 de mismo tamano en especies, enfermedad, variedad y segmentacion (por ejemplo, ConvNeXt-B: 72,5 de especies frente a 58,9). El detalle de parametros de esas variantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un clasificador de especies: no dispone de cabeza de clasificacion ni de vocabulario de etiquetas; es obligatorio anadir un linear probe, k-NN o tarea especifica.
- Sesgos conocidos: el entorno de entrenamiento es la coleccion Pl@ntNet e ImageNet-1K; se desconoce el sesgo por geografia, calidad fotografica o especies subrepresentadas (no disponible).
- Riesgo de alucinacion: no aplica en el sentido textual, pero la extraccion de caracteristicas puede dar embeddings poco fiables en imagenes fuera de dominio; no se recomienda como unica fuente de decision en produccion.
- Preprocesado especifico: el modelo espera normalizacion con estadisticas de Pl@ntNet, no de ImageNet; usar las estadisticas incorrectas degradara los resultados.
- Limitaciones de resolucion: solo soporta alturas y anchuras multiplos de 16; el procesador redimensiona a 256x256 por defecto y las resoluciones mayores pueden incrementar el coste de memoria y computo.
- Restricciones de licencia: se distribuye bajo DINOv3 license (licencia custom de Meta), no bajo Apache/MIT; conviene revisar los terminos de uso comercial antes de desplegarlo en produccion.
- Fuera de dominio: el modelo es especializado en plantas y biodiversidad; en tareas generales de vision puede ser inferior a un backbone generico como DINOv3, como refleja la menor metrica de deteccion (35,5 frente a 38,5) y segmentacion (63,0 frente a 64,2).
- Sin informacion disponible sobre cuantizacion, latencia o benchmarks por dataset individual.

## Enlaces

- Hugging Face: https://huggingface.co/PlantNet/plantdino-vitb-distilled
- Modelo profesor (Pl@ntDINO ViT-L/16): https://huggingface.co/PlantNet/plantdino-vitl-290m
- Variante ViT-S/16 distilada: https://huggingface.co/PlantNet/plantdino-vits-distilled
- Variante ConvNeXt-T distilada: https://huggingface.co/PlantNet/plantdino-cnxt-distilled
- Variante ConvNeXt-B distilada: https://huggingface.co/PlantNet/plantdino-cnxb-distilled
- Modelo base DINOv3 ViT-B/16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- /Pl@ntNet: https://plantnet.org
- Web del proyecto: https://ilyassmoummad.github.io/plantdino/
- Paper (arXiv): https://arxiv.org/abs/2612.30777
- Repositorio GitHub: https://github.com/ilyassmoummad/plantdino
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
