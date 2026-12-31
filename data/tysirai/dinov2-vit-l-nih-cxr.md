# tysirai/DINOv2-ViT-L-NIH-CXR

## Resumen

DINOv2-ViT-L-NIH-CXR es un modelo de clasificación multietiqueta de radiografías de tórax publicado por TysirAI, que reutiliza el codificador ViT-L/14 de DINOv2 (Facebook Research, TMLR 2024) congelado y le añade una cabeza lineal para las 14 patologías del conjunto NIH ChestX-ray14. El modelo se distribuye como "hosted" dentro del ecosistema TysirAI: no publica los pesos del codificador en su propio repositorio, sino que los carga desde `timm/vit_large_patch14_dinov2.lvd142m` en un commit fijado y verificados por SHA-256; el repositorio contiene únicamente la cabeza lineal.

La propuesta es un linear probe clásico sobre características visuales auto-supervisadas: 14 regresiones logísticas independientes (una por hallazgo) entrenadas sobre 86.524 imágenes del split train_val, con selección del hiperparámetro C mediante validación agrupada por paciente. El rendimiento comunicado en el test oficial es de 0,751 de AUROC medio (intervalo del 95 %: 0,747-0,756).

Su relevancia es doble: por un lado, sirve como referencia reproducible de cómo un backbone de visión generalista preentrenado en imágenes naturales (LVD-142M) transfiere a radiología torácica sin fine-tuning; por otro, ilustra un formato de empaquetado de modelos (grafo + pesos externos versionados) orientado a trazabilidad y auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (DINOv2) congelado + cabeza lineal de regresiones logisticas (14 salidas) |
| Parametros totales | No disponible (el repo tiene 0,0 GB: solo aloja la cabeza; el codificador se carga externamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision, sin componente textual) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no publicos, sujetos a los terminos del NIH Clinical Center |
| Formato de pesos | safetensors (cabecera lineal); codificador cargado desde timm en el commit 4741e1cafbf45415e77074bb0cb42dba76c8684a |

Otras especificaciones: biblioteca `tysirai`, pipeline `image-classification`, tarea `medical/classification/multilabel`, versión v1, creado el 2026-12-28, 190 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

El codificador es un Vision Transformer grande con parches de 14x14 (`vit_large_patch14_dinov2.lvd142m`), preentrenado por DINOv2 mediante aprendizaje auto-supervisado sobre el conjunto LVD-142M de imágenes naturales. En este modelo el codificador se mantiene congelado y actúa como extractor de características (`enc:features`); sobre esas características se ajustan 14 regresiones logísticas independientes, una por cada hallazgo de NIH ChestX-ray14, con estandarización previa plegada en la propia cabeza.

El ajuste se realizó con la receta `probe/1` sobre el split train_val de `tysirai/NIH-ChestXray14-Cls@v1` (86.524 filas, 14 clases). Se probó una rejilla de 9 valores de C (1e-05 a 10,0) y se seleccionó C = 0,001 según el AUROC medio en un holdout del 10 % dibujado por pacientes completos (8.652 filas, AUROC medio 0,7782). Semilla 0, `max_iter` 1000, `batch_size` 32; el ajuste se ejecutó sobre una NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16.

Un detalle relevante de trazabilidad: la model card indica que el ajuste no registró un commit que contenga su código, por lo que la receta ejecutada se incluye literalmente en JSON. La salida es doble: `multilabel:logits` (Tensor B x K) y `multilabel:probs` (opcional), con tolerancias de fidelidad de `atol` 0,001 y 0,0001 respectivamente.

## Capacidades

- Clasificación multi-etiqueta de 14 hallazgos radiológicos a partir de una radiografía de tórax en entrada RGB (los logits y las probabilidades se emiten por etiqueta de forma independiente).
- Extracción de características visuales mediante el backbone DINOv2 congelado, reutilizable para otras tareas de imagen si se accede al grafo subyacente.
- Inferencia por lotes: la interfaz acepta tensores `(B, 3, H, W)` y devuelve `(B, K)`, lo que permite procesar series completas.
- Salida con logits crudos y probabilidades, apta para umbralización ajustable por hallazgo.
- Sin capacidad de texto, generación, tool calling, agentes, razonamiento multi-paso ni multilingüismo: es exclusivamente un clasificador de imagen.

## Casos de uso

- Triaje de estudios en un servicio de radiología: procesar lotes de radiografías en un pipeline y ordenar las peticiones por probabilidad de hallazgos para priorizar la lectura del radiólogo; el modelo ofrece probabilidades por etiqueta que se pueden umbralizar según la sensibilidad requerida.
- Etiquetado asistido de datasets internos: usar las 14 probabilidades como sugerencias iniciales para preanotar estudios y reducir el coste de revisión manual, con auditoría humana posterior.
- Investigación epidemiológica sobre series retrospectivas: extraer distribuciones de probabilidad por hallazgo en cohortes de rayos X para análisis estadísticos, dado que el modelo se entrenó sobre datos a gran escala de NIH ChestX-ray14.
- Control de calidad de conjuntos y modelos de imagen médica: medir el AUROC medio por hallazgo frente al split oficial y detectar cambios de distribución en conjuntos nuevos comparando la calibración de las salidas.
- Implementación de referencia para evaluar transferencia de backbones auto-supervisados: permite comparar otros codificadores con la misma receta `probe/1`, usando el C elegido y la partición agrupada por paciente como protocolo reproducible.
- Educación y prototipado en ingeniería de modelos médicos: el ejemplo de código de la model card (descarga de una radiografía PA desde un repositorio público y consulta de logits y probs) sirve como plantilla mínima de integración de modelos "hosted" con pesos externos verificados.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| AUROC medio (14 hallazgos) en test | 0,751 (IC 95 %: 0,747-0,756) | Split oficial test de NIH ChestX-ray14, protocolo `cxr/nih14@v1` |
| AUROC medio en holdout de entrenamiento | 0,7782 | 10 % de train_val agrupado por paciente (8.652 filas), C = 0,001 |
| Fidelidad de salida `multilabel:logits` | atol 0,001, rtol 0 | Conjunto `fidelity` |
| Fidelidad de salida `multilabel:probs` | atol 0,0001, rtol 0 | Conjunto `fidelity` |

No se han publicado en la información disponible resultados desglosados por hallazgo ni comparaciones con otras cabezas sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Al ser un ViT-L/14 (tamaño no verificado en el repo, que ocupa 0,0 GB y solo aloja la cabeza) y recepcionar lotes `(B, 3, H, W)`, el consumo depende del tamaño de lote y la resolución de entrada; no se proporcionan cifras.
- GPU recomendadas: el ajuste se ejecutó en una NVIDIA L4; para inferencia no se indica una recomendación específica.
- GPU de consumo: no se confirma que quepa en tarjetas de consumo; el dato no está disponible.
- Opciones de despliegue: la librería `tysirai` (con `tysirai.load("hf://tysirai/DINOv2-ViT-L-NIH-CXR@v1")`); el codificador se obtiene desde `timm` en el commit fijado con comprobación de SHA-256, por lo que se necesita `timm` y `torchvision`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento comunicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/DINOv2-ViT-L-NIH-CXR | No disponible (pesos del codificador externos) | Imagen RGB, 14 salidas multilabel | AUROC medio 0,751 en test NIH | Apache-2.0 (codigo y pesos) | Hugging Face, formato hosted TysirAI |
| timm/vit_large_patch14_dinov2.lvd142m | No disponible | Imagen; backbone sin cabeza | No aplica (modelo de caracteristicas) | Apache-2.0 | Hugging Face (timm) |
| tysirai/DINOv2-ViT-L@v1 | No disponible | Imagen | No disponible | No disponible | Referenciado como encoder en la model card |

No se dispone en la informacion proporcionada de otros modelos comparables de clasificacion multilabel sobre NIH ChestX-ray14.

## Limitaciones y advertencias

- Aviso explícito del autor: "Research use only; not for diagnosis" (solo uso en investigación, no para diagnóstico clínico). Cualquier uso clínico exigiría validación regulatoria independiente.
- Licencia: código y pesos Apache-2.0, pero los datos de entrenamiento no son públicos y quedan bajo los términos del NIH Clinical Center; conviene revisar esas condiciones antes de cualquier uso comercial o de redistribución de datos derivados.
- Sesgos: no se documentan análisis de subgrupos por edad, sexo, institucion ni etnia; el diseño de la partición agrupada por paciente evita fugas, pero no demuestra equidad entre poblaciones.
- Riesgo de alucinación/falsos positivos y negativos no cuantificado por etiqueta: el AUROC medio de 0,751 no informa del umbral operativo ni de la calibración; las probabilidades requerirán recalibración y umbralización por hallazgo.
- El intervalo de confianza publicado resamplea imagenes, no pacientes, por lo que la model card advierte que en un análisis agrupado por paciente el intervalo sería más ancho.
- Limitaciones de trazabilidad: el ajuste no registró un commit con el código; solo la receta JSON del ajuste está documentada. Además, los pesos del codificador no se alojan en el repo y dependen de un commit externo de `timm` (riesgo operativo si ese repositorio cambia).
- Ausencia de datos de contexto o idioma: cualquier aplicación mixta (informes, metadatos) queda fuera del alcance del modelo.
- Coste de inferencia no documentado: no hay mediciones de latencia, throughput ni de memoria para lotes grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-NIH-CXR
- Paper de DINOv2: Oquab et al., DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024
- Codigo original de DINOv2: https://github.com/facebookresearch/dinov2
- Backbone en timm: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Commit del backbone: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
- Receta de ajuste: https://github.com/tysirai/tysirai/blob/4e05803b3758284c565d0bf5515e4b18cd9daec6/src/tysirai/packs/cxr/recipes/dinov2-vitl-nih14-v1.yaml
- Ejemplo de inferencia: https://github.com/tysirai/examples/blob/samples-v1/samples/cxr/chest-pa.jpg
- Conjunto de datos de entrenamiento: tysirai/NIH-ChestXray14-Cls@v1
