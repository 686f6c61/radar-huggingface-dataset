# smafroz/dlp-w10-mosquito-detection

## Resumen

`dlp-w10-mosquito-detection` es un paquete de modelos de visión por computador publicado por el usuario smafroz en Hugging Face, desarrollado como solución para una competición de Kaggle sobre detección y clasificación de mosquitos en fotografías de baja luminosidad. El repositorio contiene dos etapas: un detector de objetos Ultralytics YOLO11-L agnóstico de clase (una sola clase, "mosquito") y un conjunto de clasificadores de recorte basados en `timm` que asignan una de seis especies a cada imagen.

El modelo resuelve un problema de pipeline en dos fases: primero localiza el mosquito en la imagen y después clasifica la especie a partir del recorte. Las seis clases son `aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta` y `japonicus/koreicus`. El paquete incluye un `config.json` con tamaños de recorte y entrada, los pesos de los clasificadores y la regla que convierte probabilidades en una clase única por imagen.

Es relevante en el contexto de aplicaciones de salud pública y vigilancia entomológica, donde la identificación automática de especies de mosquitos vectores a partir de imágenes de campo (a menudo con poca luz) puede apoyar programas de control de enfermedades transmitidas por vectores. El repositorio ocupa 2,4 GB y tiene licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector Ultralytics YOLO11-L (class-agnostic) + clasificadores de recorte timm (dos etapas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch: `detector.pt` (Ultralytics) y `cls-*.pt` (state dicts de timm) |

## Arquitectura y entrenamiento

El sistema es un pipeline de dos etapas. La primera etapa es un detector YOLO11-L de Ultralytics configurado como class-agnostic, con una única clase "mosquito" y tamaño de entrada de 640 píxeles. La segunda etapa consiste en clasificadores de recorte basados en modelos `timm`, cuyos nombres concretos se especifican en `config.json`; se cargan con `timm.create_model(name, pretrained=False, num_classes=6)` y `load_state_dict`. El `config.json` también define los tamaños de recorte y de entrada, los pesos de los clasificadores y la regla que convierte las probabilidades en una clase por imagen.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de aumento de datos, ajuste fino o estrategias específicas para imágenes de baja luminosidad. Tampoco se documentan innovaciones técnicas como decodificación especulativa o mecanismos de atención lineal, que no aplican a este tipo de pipeline de visión. El código de inferencia de referencia es el notebook `inference.ipynb` de la competición, que descarga el repositorio mediante `huggingface_hub.snapshot_download`.

## Capacidades

- Detección de objetos: localiza un mosquito en la imagen mediante YOLO11-L con una clase única "mosquito".
- Clasificación de especies: asigna una de seis clases (`aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta`, `japonicus/koreicus`) a cada imagen a partir del recorte detectado.
- Procesamiento de imágenes de baja luminosidad: el modelo está orientado a fotografías de baja luz según la descripción de la competición.
- Pipeline en dos etapas: detección seguida de clasificación, con regla de agregación definida en `config.json` para producir una clase por imagen.
- Integración con Ultralytics y timm: carga directa mediante `ultralytics.YOLO("detector.pt")` y `timm.create_model` + `load_state_dict`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica (modelo de visión).
- Capacidades especiales: no se documentan modos de pensamiento, visión adicional ni audio.

## Casos de uso

- Vigilancia entomológica automatizada: el pipeline detecta y clasifica mosquitos en imágenes capturadas por trampas o cámaras de campo, permitiendo a programas de salud pública monitorizar la presencia de especies vectores sin revisión manual exhaustiva.
- Control de enfermedades transmitidas por vectores: la identificación de `aegypti`, `albopictus` o `anopheles` en fotografías de baja luminosidad ayuda a priorizar intervenciones en zonas con presencia de especies de riesgo.
- Procesamiento por lotes de imágenes de trampas: el detector YOLO11-L con entrada de 640 píxeles y el clasificador de recortes pueden ejecutarse sobre lotes de imágenes nocturnas para generar inventarios de especies.
- Investigación académica y docencia: el repositorio sirve como ejemplo reproducible de pipeline en dos etapas (detección + clasificación) con Ultralytics y timm, útil en cursos de visión por computador.
- Validación de modelos de detección en condiciones adversas: el modelo puede usarse como línea base para evaluar el impacto de la baja luminosidad en la precisión de detección y clasificación.
- Integración en aplicaciones móviles o de borde: al ser un paquete PyTorch con licencia MIT, puede desplegarse en dispositivos con GPU moderada para clasificación en campo, siempre que se validen los requisitos de memoria y latencia.
- Generación de datasets etiquetados: las predicciones del pipeline pueden servir como preetiquetado para acelerar la anotación de nuevas imágenes de mosquitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 2,4 GB, lo que da una cota superior del espacio en disco necesario para los pesos; la VRAM dependerá del tamaño concreto de YOLO11-L y de los clasificadores timm definidos en `config.json`.
- GPU recomendadas: no disponible. YOLO11-L con entrada de 640 píxeles es un modelo de tamaño medio-alto que normalmente se ejecuta en GPU; se recomienda una GPU con al menos 8-12 GB de VRAM para inferencia cómoda, aunque el dato no está confirmado en la información proporcionada.
- Cabe en consumer GPU: probablemente sí en GPUs consumer de gama media-alta (por ejemplo, RTX 3060/4070 o superiores), pero no hay confirmación en la documentación disponible.
- Opciones de despliegue: Ultralytics (carga directa con `ultralytics.YOLO`), PyTorch para los clasificadores timm, y el notebook `inference.ipynb` con `huggingface_hub.snapshot_download`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia genérica de la categoría, el detector se basa en YOLO11-L de Ultralytics y los clasificadores en modelos `timm`, pero no se han publicado métricas que permitan comparar su rendimiento con alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smafroz/dlp-w10-mosquito-detection | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo se entrenó para una competición concreta con seis especies y una imagen por mosquito, por lo que puede degradarse fuera de esa distribución.
- Riesgo de alucinación: en visión, el equivalente es la clasificación errónea o la detección falsa; no hay métricas publicadas que cuantifiquen la tasa de error.
- Limitaciones de contexto o idioma: no aplica idioma; la limitación principal es el dominio visual (mosquitos en baja luminosidad, una imagen por mosquito). Imágenes con varios mosquitos, otras especies o condiciones de luz distintas pueden no estar bien cubiertas.
- Restricciones de licencia para uso comercial: la licencia MIT permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no obstante, deben revisarse las licencias de Ultralytics YOLO11 y de los modelos timm subyacentes, que pueden tener condiciones propias.
- Caveats para producción: el repositorio depende de `config.json` para la regla de agregación de probabilidades; cualquier cambio en los clasificadores o en los tamaños de recorte requiere actualizar esa configuración. El tamaño del repositorio (2,4 GB) y la naturaleza de dos etapas implican una latencia mayor que un clasificador único. No se han publicado benchmarks ni validaciones externas, por lo que se recomienda evaluar el modelo en el dominio objetivo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/smafroz/dlp-w10-mosquito-detection
- Notebook de inferencia: `inference.ipynb` (incluido en el repositorio de Hugging Face)
- Ultralytics YOLO: https://github.com/ultralytics/ultralytics
- timm: https://github.com/huggingface/pytorch-image-models
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
