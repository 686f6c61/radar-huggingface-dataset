# turhancan97/visbench-orientation-dinov2_vits14

## Resumen

`visbench-orientation-dinov2_vits14` no es un modelo de base, sino una cabeza de sondeo (probe head) entrenada por turhancan97 sobre las características congeladas de `dinov2_vits14`. Su función es medir qué información sobre orientación (una tarea de bajo nivel) portan las representaciones del backbone ViT-Small de DINOv2, siguiendo el protocolo de VisBench (`visbench_structure_tensor_orientation_regression+std`). Está pensada para investigación en interpretabilidad de características visuales, no para producción.

La cabeza es lineal con `hidden_dim=512`, entrenada 10 épocas con AdamW, `lr=0.0005`, `weight_decay=0.0001` y una pérdida `coherence_weighted_angular`, usando normalización L2 de activaciones y estandarización previa. Está atada estrictamente a un backbone concreto (`dinov2_vits14`, clave `dinov2/dinov2_vits14/224/7764ea0f912e`), con `pooling=mean` y `feature_mode=dense_only`; la librería rechaza cualquier otra combinación para evitar fallos silenciosos.

Su relevancia es metodológica: proporciona métricas reproducibles (error angular, RMSE, d1, d2, mediana) que cuantifican hasta qué punto DINOv2 ViT-S/14 expone orientación a partir de features densas en una escala de 224 px.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Probe head lineal sobre ViT-Small/14 de DINOv2 congelado |
| Parametros totales | No disponible (cabeza lineal con hidden_dim=512; backbone ViT-S/14) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada 224 px por imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo visual) |
| Licencia | no disponible |
| Formato de pesos | No disponible (pesos de la cabeza; tamaño de repo 0.0 GB) |

## Arquitectura y entrenamiento

La pieza es una cabeza de sondeo lineal ligada a las características de `dinov2_vits14` extraídas con `pooling=mean` y `feature_mode=dense_only`, sin selección de capas (`layers=None`). El backbone es un ViT-Small de DINOv2 con parches de 14 px, usado congelado; solo se entrena la cabeza. Configuración de entrenamiento: `head=linear`, `hidden_dim=512`, `activation=l2_normalize`, `standardize=True`, optimizador AdamW con `lr=0.0005`, `weight_decay=0.0001`, `batch_size=8`, `epochs=10`, `warmup_epochs=1.5` y pérdida `coherence_weighted_angular`. El protocolo es `visbench_structure_tensor_orientation_regression+std`, orientado a regresión de orientación a partir del tensor de estructura.

La cabeza se rechaza al cargar si el backbone, pooling o modo de características no coinciden con los de entrenamiento, porque la librería asume que una incompatibilidad de pooling/feature mode produce formas correctas y métricas erróneas silenciosas. Este diseño de probing permite comparar cuánta información de orientación contienen las features de DINOv2 frente a otros backbones o configuraciones de extracción.

## Capacidades

- Predicción de orientación a nivel de imagen o región a partir de features densas de DINOv2 ViT-S/14.
- Regresión angular (no clasificación discreta), con errores medidos en grados.
- Integración con la librería VisBench mediante `load_probe_from_hub`.
- Evaluación reproducible de sesgos/escalas mediante métricas `d1`, `d2`, `median`, `orientation_error` y `rmse`.
- No es un modelo generativo: no hay generación de texto, tool calling ni razonamiento multi-paso.
- No soporta otros backbones ni otras configuraciones de pooling o modo de características.
- Multilingüe: no aplica.

## Casos de uso

- Investigación de representaciones visuales: cuantificar hasta qué punto las features densas de DINOv2 ViT-S/14 retienen información de orientación frente a un techo teórico; las métricas `ceiling_*` permiten comparar con la cota de referencia.
- Ablación de backbones en VisBench: sustituir `dinov2_vits14` por otros modelos y repetir el sondeo para estudiar qué arquitectura codifica mejor la orientación.
- Auditoría de pipelines de visión: comprobar con un conjunto reproducible si la normalización L2 y el pooling medio proporcionan features estables para tareas geométricas de bajo nivel.
- Validación de protocolos de probing: usar la configuración detallada (épocas, lr, batch, warmup, pérdida) para comprobar la reproducibilidad de resultados entre ejecuciones.
- Selección de features para tareas aguas abajo: si el probe demuestra alta capacidad de orientación, esa configuración de extracción puede justificarse como base para clasificadores o estimadores de pose orientativos.
- Docencia y formación técnica: ejemplo reproducible de cómo construir y validar una cabeza de sondeo sobre features congeladas, incluyendo protección frente a errores de compatibilidad.
- Detección de errores de configuración: el rechazo de combinaciones incompatibles sirve como caso práctico de diseño defensivo en librerías de ML.

## Benchmarks y rendimiento

| Metric | Value |
| --- | --- |
| `ceiling_d1` | 0.7321 |
| `ceiling_d2` | 0.8652 |
| `ceiling_median` | 4.7792 |
| `ceiling_orientation_error` | 11.0211 |
| `ceiling_rmse` | 19.7928 |
| `d1` | 0.5243 |
| `d2` | 0.6926 |
| `median` | 10.7706 |
| `orientation_error` | 20.8539 |
| `rmse` | 31.5917 |

## Requisitos de hardware

- No se dispone de datos de huella de memoria; el repo ocupa 0.0 GB y la cabeza lineal con `hidden_dim=512` tiene un coste despreciable.
- El cuello de botella es la extracción de features con `dinov2_vits14` (ViT-Small/14, entrada 224 px), que cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponibles; por tamaño de backbone ViT-S, cualquier GPU consumer reciente con 8 GB o más puede ejecutar la extracción de features.
- Opciones de despliegue: la model card referencia la librería VisBench (`visbench.hub.load_probe_from_hub`) y el repo `turhancan97/VisBench`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre cabezas de sondeo comparables ni de los backbones alternativos evaluados por VisBench. Los datos publicados son únicamente las métricas del peek frente a su propio techo (`ceiling_*`), que muestran un margen de mejora considerable: por ejemplo, `orientation_error` de 20,85 grados frente a un techo de 11,02, y `rmse` de 31,59 frente a 19,79.

## Limitaciones y advertencias

- No es un modelo de propósito general: es una cabeza de sondeo con cabeza lineal; no genera texto ni imágenes.
- Está ligada de forma estricta a `dinov2_vits14`, `pooling=mean`, `feature_mode=dense_only` y `layers=None`; cualquier otra combinación se rechaza por diseño.
- No hay licencia declarada en la model card ni en los metadatos, por lo que el uso comercial queda sin definir y requiere contacto con el autor.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni procedencia de los datos.
- Riesgo de sobreajuste o de dependencia a la estandarización del split de entrenamiento; las métricas publicadas no incluyen intervalos de confianza ni varianza entre semillas.
- El repo no contiene el backbone; la ejecución requiere descargar `dinov2_vits14` por separado y asegurar la versión exacta esperada.
- No apta como modelo de producción; su métrica de orientación se interpreta solo bajo el protocolo de VisBench y sobre el conjunto de evaluación correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-orientation-dinov2_vits14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
