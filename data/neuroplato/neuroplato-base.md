# NeuroPlato/neuroplato-base

## Resumen

NeuroPlato base es un modelo fundacional para decodificación y codificación de respuestas cerebrales desarrollado por NeuroPlato. Proyecta estímulos visuales y respuestas neuronales en un espacio común de 1.024 dimensiones, lo que permite tres tareas principales: recuperación (retrieval) de imágenes candidatas a partir de respuestas cerebrales, codificación (encoding) de actividad neuronal predicha a partir de una imagen y conversión entre sistemas de registro. El modelo cubre EEG y MEG humanos, fMRI y actividad multiunitaria (MUA) y potenciales de campo local (LFP) en macacos.

Con 91.698.776 parámetros, la arquitectura combina un tokenizador neuronal con 64 fuentes latentes para señales temporales, 256 parches espaciales para fMRI y ocho bloques Transformer. El modelo se distribuye bajo licencia Apache 2.0 con pesos en safetensors (366,9 MB) y está pensado exclusivamente para investigación sobre respuestas visuales a estímulos controlados, no para uso clínico ni diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador neuronal (8 bloques Transformer, 64 fuentes latentes temporales, 256 parches espaciales fMRI) |
| Parametros totales | 91.698.776 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No aplica (modelo multimodal cerebro-estimulo, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (783 tensores almacenados, 366,9 MB) |

## Arquitectura y entrenamiento

El modelo descompone sus 91.698.776 parámetros en cinco componentes: 48.296.576 en el tokenizador neuronal y Transformer, 8.401.112 en la cabeza de lectura (read-out), 15.034.368 en la torre de imagen, 9.480.960 en la cabeza de generación y 10.485.760 en la proyección compartida de fMRI. El codificador de imagen (OpenCLIP ViT-H/14) y las proyecciones fMRI específicas por participante están congelados y excluidos del recuento. Para señales temporales emplea 64 fuentes latentes y para fMRI 256 parches espaciales, con ocho bloques Transformer como núcleo de procesamiento.

El conjunto de entrenamiento documentado en el estudio incluye 98 individuos de entrenamiento y 15 individuos adicionales reservados (held-out) distribuidos en 12 datasets, entre ellos THINGS-EEG2, THINGS-data (MEG y fMRI contabilizados por separado), TVSD (MUA y LFP de macaco), Alljoined-1.6M, THINGS-EEG1, Active Visual Semantics, Natural Scenes Dataset y CNeuroMod-THINGS. No se especifica en la información disponible el número total de tokens ni si se aplicaron técnicas de RLHF o DPO, algo esperable dado que no es un modelo generativo de lenguaje.

## Capacidades

- Recuperación (retrieval): dado un conjunto de respuestas visuales (simples o repetidas) y una galería fija de imágenes, devuelve índices candidatos y similitudes coseno.
- Codificación (encoding): dada una embedding de imagen y una tarjeta de fuente, predice la actividad en cada sensor o vóxel.
- Conversión entre sistemas: a partir de respuestas cerebrales y tarjetas de origen y destino, predice respuestas en el sistema de registro objetivo.
- Soporte multimodal de registro: EEG humano, MEG humano, fMRI humano y MUA/LFP de macaco.
- Espacio latente compartido de 1.024 dimensiones entre estímulos visuales y respuestas neuronales.
- No dispone de generación de texto, tool calling, agentes ni capacidades lingüísticas: es un modelo especializado en neurociencia, no un LLM.

## Casos de uso

- Investigación en decodificación visual: recuperar qué imagen de una galería conocida vio un participante a partir de su señal EEG o MEG, usando la tarea de retrieval con similitudes coseno para rankear candidatos.
- Estudios de codificación predictiva: predecir la actividad neuronal esperada ante un estímulo visual concreto para contrastarla con la respuesta medida y evaluar modelos de procesamiento visual.
- Armonización entre modalidades: convertir respuestas registradas en un sistema (por ejemplo EEG) a otro (por ejemplo fMRI) mediante la tarea de conversión, facilitando análisis comparativos entre datasets.
- Validación de pipelines de preprocesado: usar los conjuntos de referencia incluidos (`reference/<dataset>/<individual>.npz`) para comprobar numéricamente que la instalación y el preprocesado producen salidas coherentes.
- Análisis de representaciones compartidas: proyectar estímulos e imágenes en el espacio común de 1.024 dimensiones para estudiar alineamiento entre representaciones neuronales y visuales en distintos individuos.
- Investigación con modelos animales: emplear las capacidades MUA y LFP sobre datos de macaco (TVSD) para estudiar la codificación visual en la vía ventral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo arXiv:2612.24909 para los resultados experimentales, pero no incluye tablas de métricas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 366,9 MB; en fp32 serían aproximadamente 0,37 GB de pesos, más overhead de activaciones y del codificador de imagen opcional. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería poder cargar los pesos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna de consumo (GTX 1060 6 GB o superior), aunque no hay confirmación oficial.
- Opciones de despliegue: paquete de inferencia propio `neuroplato` (instalación vía pip según el quickstart del repositorio de GitHub), con `from_pretrained()` que descarga desde el Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (decodificación cerebral multimodal) ni datos de rendimiento que permitan establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sin validación clínica, diagnóstica ni para toma de decisiones individuales: el uso previsto es exclusivamente investigación.
- La tarea de retrieval asume una galería conocida y registros sincronizados temporalmente; no puede inferir pensamientos privados ni reconstruir experiencias arbitrarias.
- Participantes nuevos requieren una tarjeta (card) compatible con su geometría de registro, calibración y preprocesado; la ausencia de una proyección fMRI específica del participante modifica la ruta de inferencia para los datasets afectados.
- Las predicciones están en unidades normalizadas del modelo; deben evaluarse mediante correlación entre imágenes compartidas, no mediante correlación de patrón dentro de una misma imagen.
- Sesgo de distribución: los conjuntos de validación cubren un rango limitado de estímulos visuales, tareas y hardware de registro; el rendimiento fuera de esas condiciones es desconocido.
- Fuera del alcance de esta release: reconstrucción de imágenes, registros de ratón y entrenamiento del modelo.
- Licencia Apache 2.0 en los pesos, pero los datasets de entrenamiento tienen términos propios (algunos CC BY-NC-SA 4.0 o con acuerdos específicos como NSD), lo que puede condicionar usos derivados.
- Uso de grabaciones con consentimiento y permisos apropiados obligatorio según el autor.

## Enlaces

- Hugging Face: https://huggingface.co/NeuroPlato/neuroplato-base
- Artículo arXiv: https://arxiv.org/abs/2612.24909
- Repositorio de inferencia: https://github.com/NeuroPlato/NeuroPlato
- Página del proyecto: https://neuroplato.github.io
- Demo en vivo: https://huggingface.co/spaces/NeuroPlato/NeuroPlato
- Codificador de imagen OpenCLIP ViT-H/14: https://huggingface.co/h94/IP-Adapter/tree/main/models/image_encoder
- Dataset THINGS-EEG2: https://osf.io/3jk45/
- Dataset THINGS-data: https://doi.org/10.25452/figshare.plus.c.6161151
- Dataset TVSD: https://doi.gin.g-node.org/10.12751/g-node.hc7zlv/
- Dataset Alljoined-1.6M: https://huggingface.co/datasets/Alljoined/Alljoined-1.6M
- Dataset THINGS-EEG1: https://openneuro.org/datasets/ds003825
- Dataset Active Visual Semantics: https://www.kietzmannlab.uni-osnabrueck.de/avs/data_access.html
- Dataset Natural Scenes Dataset: https://naturalscenesdataset.org/NSD_Data_Manual_v1.5.pdf#page=18
- Dataset CNeuroMod-THINGS: https://docs.cneuromod.ca/contents/license.html
