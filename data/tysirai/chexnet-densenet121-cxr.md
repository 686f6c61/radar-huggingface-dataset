# tysirai/CheXNet-DenseNet121-CXR

## Resumen

CheXNet-DenseNet121-CXR es un modelo de clasificación multilabel de radiografías de tórax desarrollado y empaquetado por tysirai a partir de la reimplementación pública de CheXNet (arnoweng/CheXNet). Clasifica cada imagen en las 14 patologías del conjunto NIH ChestX-ray14 (atelectasia, cardiomegalia, derrame, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural y hernia) y devuelve un tensor de probabilidades por clase. La arquitectura es DenseNet-121 preentrenada en ImageNet y ajustada de forma supervisada con pérdida de entropía cruzada binaria sobre las etiquetas del dataset.

El interés ahora es doble: por un lado, recupera un punto de referencia muy citado en clasificación de radiografía de tórax (AUROC medio de 85,05 en el test publicado); por otro, el propio autor advierte de que el entrenamiento usa una partición aleatoria 70/10/20 del dataset, no la partición oficial, por lo que imágenes del test oficial pueden estar en el conjunto de entrenamiento y las métricas no son estrictamente comparables con las de la literatura original.

No es un modelo generativo: no hay ventana de contexto ni decodificación de tokens. El repositorio no contiene los pesos en sí; es un contenedor de reconstrucción (kind: rebuild) que regenera los pesos desde el fichero original de arnoweng/CheXNet antes de la primera carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN con conexiones densas, backbone preentrenado en ImageNet) |
| Parametros totales | no disponible (DenseNet-121 clasico: ~8 M, no confirmado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes; entrada una radiografia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible |
| Licencia | desconocida (codigo: Apache-2.0; pesos: unknown; datos: NIH Clinical Center terms) |
| Formato de pesos | no disponible en el repo (0,0 GB; los pesos se reconstruyen con `tysirai models rebuild` desde el `model.pth.tar` original de arnoweng/CheXNet) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Tarea | image-classification, medical/classification/multilabel |
| Número de clases | 14 patologías de tórax |
| Entrada | `images`, tipo `image` (tensor B x 3 x H x W) |
| Salida | `multilabel:probs`, Tensor(B, K) |
| Preprocesado en test | ten-crop test: promedio de las probabilidades de 10 recortes por imagen |
| Dataset de entrenamiento | tysirai/NIH-ChestXray14-Cls (train), partición aleatoria 70/10/20 |
| Librería | tysirai |
| Descargas / likes | 805 / 0 (a 2026-12-29) |
| Creado / actualizado | 2026-12-15 / 2026-12-29 |

## Arquitectura y entrenamiento

El modelo usa DenseNet-121 como extractor de características, con una cabeza de clasificación sigmoide de 14 salidas (una por patología, pérdida de entropía cruzada binaria por clase). Es la arquitectura empleada en la reimplementación arnoweng/CheXNet del trabajo original de Rajpurkar et al. (arXiv:1711.05225), y sigue el esquema del modelo publicado en ese repositorio, incluido el protocolo de diez recortes (ten-crop) en la fase de test, en el que se promedian las probabilidades de diez recortes de cada radiografía.

El entrenamiento se realizó sobre el dataset NIH ChestX-ray14 con una partición aleatoria 70/10/20 de las imágenes (etiquetas de ChestX-ray14/labels de arnoweng/CheXNet). El autor indica explícitamente que esta partición no es la oficial, de modo que imágenes del split de test oficial pueden haber formado parte del entrenamiento. No se información sobre composición exacta del dataset, número de épocas, hiperparámetros, aumentos de datos ni técnicas de regularización. Tampoco hay datos sobre RLHF/DPO, por ser un modelo discriminativo y no generativo.

## Capacidades

- Clasificación multilabel de radiografías de tórax en 14 patologías del conjunto NIH ChestX-ray14.
- Salida de probabilidades por clase (`multilabel:probs`, Tensor(B, K)), lo que permite aplicar umbrales por patología.
- Procesamiento por lotes de imágenes (dimensión B en entrada y salida).
- Protocolo ten-crop en test para reducir varianza de la predicción por imagen.
- Integrable vía la librería `tysirai` (`tysirai.load("hf://tysirai/CheXNet-DenseNet121-CXR@v1")`).
- No soporta generación de texto, tool calling, agentes, visión multimodal general, audio ni razonamiento de múltiples pasos.
- Capacidades multilingües: no aplica (no hay componente lingüístico).

## Casos de uso

- Preclasificación en un pipeline de radiología de urgencias: dado un lote de radiografías PA, devuelve probabilidades de 14 patologías para priorizar las imágenes con mayor probabilidad de neumotórax, derrame o cardiomegalia antes de la lectura del radiólogo.
- Investigación y reproducción de baselines: recupera una versión empaquetada y reproducible de CheXNet sobre NIH ChestX-ray14 para comparar pipelines propios, sabiendo que las métricas no son comparables con las del split oficial.
- Anotación asistida para construcción de datasets: las probabilidades por clase sirven como sugerencia inicial para etiquetado humano en estudios propios, con revisión posterior obligatoria.
- Filtrado de calidad en cohortes retrospectivas: cribar grandes archivos de radiografías para identificar subconjuntos de interés (por ejemplo, sospecha de consolidación o edema) antes de un estudio clínico observacional.
- Educación y demostración técnica: servir de ejemplo ejecutable de la librería `tysirai` y de la interfaz `multilabel:probs` en tutoriales de clasificación médica.
- Auditoría de sesgo en IA médica: al ser un baseline público, permite medir diferencias de rendimiento por subgrupos demográficos si se dispone de metadatos del dataset, aunque el autor no documenta este análisis.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre el test de NIH14 (`tysirai/NIH-ChestXray14-Cls`, revisión v1) y sobre nuevos promedios de `tysirai/Chest-X-ray-Leaderboard-results` (revisión 2026.2, ejecución d15e4c85bcb03bb1). Las dos tablas coinciden en todos los valores publicados.

| Patología | AUROC (%) |
|---|---|
| Atelectasis | 81,40 |
| Cardiomegaly | 92,78 |
| Consolidation | 78,66 |
| Edema | 87,00 |
| Effusion | 85,79 |
| Emphysema | 93,52 |
| Fibrosis | 86,86 |
| Hernia | 93,66 |
| Infiltration | 74,01 |
| Mass | 88,27 |
| Nodule | 80,90 |
| Pleural_thickening | 81,07 |
| Pneumonia | 76,07 |
| Pneumothorax | 90,68 |
| **Media** | **85,05** |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) porque el modelo no es generativo. No hay comparativa numérica contra CheXNet original en la información disponible; el autor advierte además de la diferencia de partición (aleatoria frente a oficial), lo que impide comparar directamente con las cifras publicadas en el paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por el tamaño típico de DenseNet-121 (del orden de 8 M de parámetros) cabría esperar menos de 1 GB en fp32 para el modelo solo, más memoria de activaciones según el tamaño de lote y resolución de entrada, pero el autor no publica estas cifras.
- GPU recomendadas: no disponibles. Un modelo de este tamaño es plausible en cualquier GPU consumer reciente (RTX 30/40, por ejemplo), pero no se documenta soporte ni requisitos mínimos.
- Cabe en GPU consumer: previsiblemente sí por tamaño, sin dato oficial; no confirmado en la ficha.
- Opciones de despliegue: librería `tysirai` (ejemplo oficial con `urlopen` + `PIL` + `torchvision`), reconstrucción previa con `tysirai models rebuild tysirai/CheXNet-DenseNet121-CXR@v1 --original FILE` a partir del fichero `model.pth.tar` del repositorio arnoweng/CheXNet. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador CNN de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dataset | AUROC medio (autor) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/CheXNet-DenseNet121-CXR (este) | DenseNet-121, 14 clases | NIH ChestX-ray14, split aleatorio 70/10/20 | 85,05 % | no aplica | desconocida (repositorio, pesos unknown) | Hugging Face, librería tysirai |
| CheXNet original (Rajpurkar et al., arXiv:1711.05225) | DenseNet-121, 14 clases | NIH ChestX-ray14, split oficial | no disponible en esta ficha (referencia) | no aplica | no disponible | paper y código de terceros |
| arnoweng/CheXNet (reimplementación) | DenseNet-121, 14 clases | NIH ChestX-ray14 | no disponible en esta ficha | no aplica | sin licencia (issue #50 abierto) | GitHub |
| Otras alternativas de clasificación CXR | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa de contexto y disponibilidad: este modelo es un empaquetado reproducible sobre una reimplementación concreta; el original de CheXNet y el repositorio de arnoweng son las referencias directas. No hay otros modelos comparables documentados en la información consultada.

## Limitaciones y advertencias

- Riesgo de fuga de datos: el entrenamiento usa un split aleatorio 70/10/20 del dataset y no el split oficial, por lo que imágenes del test oficial pueden estar en el conjunto de entrenamiento. Las métricas publicadas no son comparables con las de la literatura y probablemente sobreestiman el rendimiento real.
- Licencia ambigua: la licencia del repositorio es `unknown`, los pesos son `unknown` y el código original de arnoweng/CheXNet no tiene licencia (issue #50 abierto). No se puede asumir uso comercial sin revisión legal.
- Los datos de entrenamiento están sujetos a los términos del NIH Clinical Center; conviene verificar restricciones de redistribución y uso derivado.
- No es una herramienta clínica: el propio autor indica en el ejemplo que la salida no es un diagnóstico. No debe usarse en decisiones médicas sin validación local, supervisión profesional y evaluación regulatoria.
- Sesgos conocidos no documentados explícitamente en la información disponible; el dataset NIH ChestX-ray14 tiene limitaciones conocidas de etiquetado (etiquetas generadas con NLP a partir de informes) que afectan a la fiabilidad de las etiquetas de entrenamiento y test.
- Al ser un clasificador CNN de 14 clases cerradas, no detecta patologías fuera de ese conjunto ni puede ofrecer explicaciones en lenguaje natural.
- El repositorio no incluye los pesos: hay que reconstruirlos a partir del fichero `model.pth.tar` externo, lo que añade un paso manual y un punto de fallo reproducible.
- No hay información sobre calibración de probabilidades, umbrales recomendados por clase ni procedimiento de validación clínica.
- La entrada de ejemplo es una única radiografía PA; no se documenta soporte de otras modalidades (CT, RM, ecografía) ni de otras vistas de tórax.
- El campo `library_name: tysirai` y la API de carga son específicos de esa librería; la portabilidad a `transformers` u otras herramientas no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CheXNet-DenseNet121-CXR
- Dataset de entrenamiento: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
- Tablero de resultados: https://huggingface.co/datasets/tysirai/Chest-X-ray-Leaderboard-results/tree/2026.2
- Paper original: https://arxiv.org/abs/1711.05225
- Repositorio original de CheXNet: https://github.com/arnoweng/CheXNet
- Pesos originales: https://github.com/arnoweng/CheXNet/raw/63c159f973ecaef5c6de85597de60d6729fc87b4/model.pth.tar
- Issue de licencia en el repositorio original: https://github.com/arnoweng/CheXNet/issues/50
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/cxr/chest-pa.jpg
- README de ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
