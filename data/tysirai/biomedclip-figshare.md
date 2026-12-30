# tysirai/BiomedCLIP-Figshare

## Resumen

`tysirai/BiomedCLIP-Figshare` v3 es un modelo de clasificación de imágenes médicas publicado por TysirAI, distribuido como un paquete de tipo `rebuild` sobre el encoder BiomedCLIP de Microsoft. Concretamente, clasifica imágenes de resonancia magnética cerebral en tres clases de tumor: meningioma, glioma y tumor pituitario. No entrena un encoder nuevo, sino que congela el encoder de BiomedCLIP y le añade una cabeza lineal (regresión logística) entrenada sobre el conjunto `tysirai/Figshare-Brain-Tumor-Cls@v1`.

El modelo es relevante como ejemplo de reutilización eficiente de un modelo multimodal biomédico preentrenado (BiomedCLIP, entrenado sobre 15 millones de pares imagen-texto de PMC-15M) para una tarea de clasificación cerrada, con una adaptación ligera. El repositorio no almacena los pesos originales: la primera carga descarga el archivo original desde Hugging Face y reconstruye el modelo. El paquete incluye una cabeza adicional en `head.safetensors`.

Por su naturaleza, se trata de un componente de investigación para clasificación multiclase de imágenes médicas, no de un dispositivo clínico. La licencia de los pesos es MIT y el código es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de imagen ViT-Base/16 (BiomedCLIP, con PubMedBERT como encoder de texto) congelado, más cabeza lineal de clasificación multiclase |
| Parametros totales | No disponible (recuento sin verificar; el repo ocupa 0.3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; entrada tipo `image`) |
| Tipos de cuantizacion | No disponible (el paquete usa `model.safetensors` y `head.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Pesos MIT; código Apache-2.0; datos de entrenamiento desconocidos / CC-BY-4.0 (Figshare) |
| Formato de pesos | `safetensors` (encoder reconstruido desde el archivo original y cabeza en `head.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de BiomedCLIP de Zhang et al. (arXiv:2303.00915): un encoder de imagen ViT-Base con parches de 16x16 y resolución de 224x224, emparejado con PubMedBERT como encoder de texto y preentrenado de forma contrastiva sobre PMC-15M (15 millones de pares imagen-texto biomédicos). En este paquete el encoder de texto no se usa para la tarea; se emplea únicamente el encoder de imagen como extractor de características, con la salida `enc:embeddings`.

Sobre esas características se ajusta una regresión logística (scikit-learn) con estandarización plegada en la cabeza, regularización C = 0.01 seleccionada por exactitud balanceada sobre una retención del 10 % de las filas agrupadas por paciente (269 filas), semilla 0. El entrenamiento final usa 2,522 filas procedentes de los pliegues fold2–fold5 del dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`; el encoder permanece congelado. El ajuste se realizó en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1 y Python 3.12.16, con batch de 32 y máximo de 1,000 iteraciones. La versión v2 eliminó la copia de pesos del encoder (se descarga al vuelo), y v3 solo corrige una nota sobre el intervalo de la métrica; el modelo es idéntico.

## Capacidades

- Clasificación de imágenes de RM cerebral en tres clases: meningioma, glioma y tumor pituitario.
- Salidas estructuradas: `cls:logits` (Tensor B x C), `cls:probs` (opcional) y `cls:label` (índice entero, opcional).
- Procesamiento por lotes de imágenes RGB (forma 1, 3, H, W en el ejemplo de uso).
- Empleo del encoder BiomedCLIP congelado para extraer características de imagen biomédica.
- No dispone de generación de texto, tool calling, capacidades de agente ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni de audio/vídeo.
- Interfaz específica del runtime `tysirai` (`tysirai.load("hf://tysirai/BiomedCLIP-Figshare@v3")`).

## Casos de uso

- Clasificación automática de resonancias cerebrales en investigación oncológica: el modelo asigna una de tres etiquetas a cada corte o imagen, lo que permite etiquetar grandes volúmenes de imágenes en estudios poblacionales sin revisión manual exhaustiva.
- Desarrollo de modelos base de clasificación médica como referencia: sirve de línea base para comparar nuevas cabezas o encoders en tareas de clasificación de tumores cerebrales.
- Generación de features para pipelines downstream: usando `enc:embeddings`, se pueden extraer representaciones de imagen para entrenar clasificadores o modelos de recuperación con datos propios.
- Prototipado rápido de asistentes de triaje experimental: en entornos de I+D se puede integrar la salida `cls:probs` como señal de apoyo para revisar casos con mayor incertidumbre, siempre con supervisión humana.
- Evaluación comparativa de técnicas de adaptación: al ser una sonda lineal sobre un encoder congelado, permite medir el valor añadido de los datos Figshare frente a fine-tuning completo.
- Reproducción de resultados de investigación: el paquete documenta el recipe, la semilla, las métricas y los ficheros de fidelidad, lo que facilita replicar y auditar experimentos en ML médica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (tipo MMLU o HumanEval) por tratarse de una tarea de clasificación de imagen. El autor reporta la evaluación del pliegue 1 (protocolo brain/figshare@v1):

| Metrica | Valor |
|---|---|
| Exactitud balanceada | 0.929 (IC 95 %: 0.905 a 0.950, remuestreando cortes) |
| Exactitud | 0.930 |
| Macro F1 | 0.920 |
| Retención de selección de C (balanced accuracy, 269 filas) | 0.9308 |
| Conjunto de fidelidad (atol `cls:probs`) | 0.0001 |
| Conjunto de fidelidad (atol `cls:logits`) | 0.001 |
| Conjunto de fidelidad (atol `cls:label`) | 0 |

Nota del propio autor: el intervalo se calcula remuestreando cortes; un tablero de comparación que remuestree pacientes completos dará un intervalo más ancho.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Este tipo de modelo ViT-Base/16 en BF16 suele ocupar unos pocos cientos de MB; la cabeza lineal añade un coste despreciable.
- GPU recomendadas: el autor entrenó el probe en una NVIDIA L4; para inferencia cabe en cualquier GPU consumer reciente (RTX 3060 o superior) con margen amplio.
- Opciones de despliegue: el paquete está pensado para el runtime `tysirai` (`tysirai.load("hf://tysirai/BiomedCLIP-Figshare@v3")`). Para usarlo con otro stack sería necesario rehacer la carga del encoder original y la cabeza; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además están orientados a modelos de lenguaje y no a este tipo de clasificador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura / tarea | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-Figshare v3 | ViT-Base/16 congelado + regresión logística; clasificación de tumores cerebrales | No disponible (repo 0.3 GB) | Imagen (ViT 224x224) | MIT (pesos) | Hugging Face (repo `tysirai`) |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | CLIP biomédico (imagen + texto) preentrenado en PMC-15M | No disponible en la información | 256 tokens de texto, ViT-Base/16 | No disponible en la información | Hugging Face (repo oficial) |
| BiomedCLIP (paper, arXiv:2303.00915) | Modelo fundacional biomédico multimodal | No disponible en la información | No disponible | No disponible | Paper |

No se dispone de más modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Investigación únicamente: el autor indica explícitamente "research use only; not for diagnosis".
- Sesgos y dominio estrecho: la clasificación se limita a tres clases de tumor cerebral y se entrenó con datos de Figshare, por lo que no generaliza a otras patologías ni a otras modalidades de imagen sin validación adicional.
- Riesgo de alucinación y falsos positivos: como todo clasificador, puede asignar una etiqueta errónea con alta confianza en casos fuera de distribución; la salida no debe usarse como diagnóstico.
- Licencias mixtas: pesos bajo MIT y código bajo Apache-2.0, pero la procedencia de los datos de entrenamiento se declara como "unknown"; los datos Figshare están bajo CC-BY-4.0. Para producción comercial conviene revisar los términos de los datos y del modelo original de Microsoft.
- Dependencia del runtime `tysirai`: la versión v2/v3 requiere una release posterior a v0.1.6 para cargar los pesos; versiones anteriores solo cargan v1.
- Reconstrucción desde el repo original: la primera carga descarga los pesos desde Hugging Face; sin acceso a ese repositorio no hay paquete autocontenido.
- El modelo no está en formato abierto para usarse con librerías estándar de clasificación; su uso fuera de `tysirai` requiere trabajo adicional.
- No hay información sobre rendimiento en otros idiomas, demografía de los pacientes ni validación externa.

## Enlaces

- https://huggingface.co/tysirai/BiomedCLIP-Figshare
- https://arxiv.org/abs/2303.00915
- https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- https://github.com/tysirai/tysirai/blob/b1effe72e024a8211349f61881dcacf72b76d93d/src/tysirai/packs/brain/recipes/biomedclip-figshare-v1.yaml
- https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
