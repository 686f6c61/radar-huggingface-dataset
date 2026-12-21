# tysirai/Hibou-B

## Resumen

Hibou-B es un codificador visual fundacional (Vision Transformer) especializado en histopatología, desarrollado originalmente por HistAI y empaquetado por TysirAI bajo el identificador `tysirai/Hibou-B`. Su función es convertir parches de imagen de tejido teñido con hematoxilina y eosina (H&E) en vectores de características de 768 dimensiones, pensados para alimentar clasificadores posteriores mediante sondas lineales o para tareas de recuperación y agrupamiento en patología computacional.

El modelo se basa en una arquitectura ViT-B/14 con cuatro tokens de registro (*register tokens*) y activación SwiGLU, implementada con `Dinov2WithRegistersModel` de la librería `transformers`. La entrada son parches H&E redimensionados por interpolación bicúbica y recortados al centro a 224x224 píxeles, normalizados según el `preprocessor_config.json` del modelo original.

Su relevancia radica en que ofrece un codificador de propósito general para imagen histológica con licencia Apache-2.0, lo que facilita su integración en pipelines de investigación sin restricciones comerciales sobre pesos y código. El propio autor advierte que es de uso exclusivamente investigador y no debe emplearse para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/14 con 4 register tokens y SwiGLU (`Dinov2WithRegistersModel`) |
| Parametros totales | no disponible (arquitectura ViT-B, aproximadamente 86M por convención, no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de parche 224x224) |
| Tipos de cuantizacion | float32 (pesos) y float16 bajo `torch.autocast` |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors (cargados desde `histai/hibou-b` en el commit `7fdc8cce`) |

## Arquitectura y entrenamiento

Hibou-B es un Vision Transformer de tamaño base con parches de 14x14 píxeles, cuatro tokens de registro y capas feed-forward con SwiGLU. Se ejecuta mediante la implementación `Dinov2WithRegistersModel` de `transformers`, sin recurrir al código remoto del repositorio original (que requiere `transformers < 5`). La salida `features` corresponde al token de clase tras la última normalización de capa, con 768 valores, equivalente al `pooler_output` del modelo `histai/hibou-b`.

Los datos de entrenamiento no están revelados por el autor. La model card cita el artículo de Nechaev et al., *Hibou: A Family of Foundational Vision Transformers for Pathology* (arXiv:2406.05074), como referencia metodológica, pero no detalla número de tokens, composición del dataset ni si hubo ajuste por refuerzo o preferencias. Tampoco se documentan innovaciones adicionales más allá del uso de register tokens y SwiGLU.

## Capacidades

- Extracción de características visuales de parches histopatológicos H&E en forma de vectores de 768 dimensiones.
- Generación de embeddings aptos para sondas lineales (el autor menciona la receta `probe/1` para añadir un clasificador).
- Soporte de entrada de imagen con preprocesado específico: redimensionado bicúbico, recorte central a 224x224 y normalización con media y desviación estándar del `preprocessor_config.json`.
- Ejecución en float16 bajo `torch.autocast` (los pesos permanecen en float32) o en float32 puro configurando el nodo `enc`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un codificador puramente visual.
- No se documenta modo de razonamiento (*thinking mode*), visión de vídeo, audio ni otras modalidades.

## Casos de uso

- Clasificación de subtipos tumorales: los embeddings de 768 dimensiones pueden alimentar una sonda lineal entrenada sobre un conjunto etiquetado de parches H&E, permitiendo distinguir tejido sano de tejido tumoral o clasificar grados histológicos sin reentrenar el codificador.
- Recuperación de imágenes patológicas (image retrieval): indexar los vectores de características en una base vectorial para localizar parches morfológicamente similares en un archivo histológico, útil en control de calidad y búsqueda de casos análogos.
- Agrupamiento no supervisado de morfologías: aplicar clustering (k-means, UMAP) sobre los embeddings para descubrir patrones tisulares o anomalías sin etiquetas previas, aprovechando que el codificador está entrenado de forma fundacional.
- Detección de artefactos de tinción o preparación: entrenar un clasificador ligero sobre los embeddings para identificar parches con artefactos (pliegues, desenfoque, tinción deficiente) antes de análisis posteriores.
- Preprocesado para modelos de visión-lenguaje en patología: usar Hibou-B como torre visual congelada en pipelines que combinen los embeddings con un cabezal de texto para generar informes descriptivos o responder preguntas sobre regiones del tejido.
- Investigación en biomarcadores morfológicos: extraer características cuantitativas de cohortes histológicas para estudios correlacionales con variables clínicas, aprovechando la licencia Apache-2.0 que permite uso académico y comercial.
- Validación de pipelines de patología digital: comparar los embeddings frente a la implementación original de `histai/hibou-b` (la fidelidad documentada es de 4,8e-06 en float32 y 7,5e-03 en float16 sobre 8 parches sintéticos de 224x224) para verificar reproducibilidad en despliegues propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad numérica frente al modelo original de HistAI sobre un conjunto sintético de 8 parches de 224x224:

| Metrica | Valor |
|---|---|
| Diferencia maxima en float32 | 4,8e-06 |
| Diferencia maxima en float16 | 7,5e-03 |
| Tolerancia de fidelidad (`features`) | atol 0,05, rtol 0 |

No se aportan cifras de MMLU, HumanEval, GSM8K ni de tareas histológicas estándar (por ejemplo, CAMELYON16 o TCGA), por lo que no es posible comparar rendimiento clínico con otros codificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Por el tamaño de un ViT-B (del orden de decenas de millones de parámetros) y parches de 224x224, el modelo cabe holgadamente en GPUs de consumo, aunque no se publican cifras exactas.
- GPU recomendadas: no se especifican. El autor menciona ejecución en float16 bajo `torch.autocast`, práctica compatible con GPUs NVIDIA con soporte de tensor cores (por ejemplo, RTX 4090, A100, H100) y con GPUs de gama media.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de la arquitectura ViT-B, aunque no hay medición oficial en la ficha.
- Opciones de despliegue: la librería `tysirai` (carga mediante `tysirai.load("hf://tysirai/Hibou-B@v1")`), `transformers` con `Dinov2WithRegistersModel`, y el repositorio original `HistAI/hibou` con su código remoto (requiere `transformers < 5`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un codificador visual de este tipo.
- Latencia y throughput: no disponibles.
- Nota de despliegue: el repositorio `histai/hibou-b` está restringido (*gated*); es necesario aceptar sus términos en el Hub y configurar un token de Hugging Face. Los pesos no se alojan en `tysirai/Hibou-B`, sino que se cargan desde `histai/hibou-b` en el commit `7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c` con verificación SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Hibou-B | no disponible (ViT-B/14) | Parche 224x224 | no disponible (solo fidelidad frente a histai/hibou-b) | Apache-2.0 (pesos y código) | Hub, con pesos externos en `histai/hibou-b` (gated) |
| histai/hibou-b | ViT-B/14 | Parche 224x224 | no disponible en esta ficha | Apache-2.0 | Hub (gated) |
| H-optimus-0 | no disponible | no disponible | no disponible | no disponible | Hub (mencionado en la model card como referencia de `torch.autocast`) |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría (por ejemplo, otros codificadores histopatológicos como UNI, Virchow o CTransPath). Las únicas referencias explícitas son `histai/hibou-b` (modelo original del que deriva) y H-optimus-0 (citado únicamente por su recomendación de usar `torch.autocast` en float16).

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica explícitamente «Research use only; not for diagnosis». No debe emplearse en decisiones clínicas ni diagnósticas.
- Datos de entrenamiento no revelados: no se conoce la composición del dataset, lo que impide evaluar sesgos poblacionales, de tinción o de dominio.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir clasificaciones erróneas si la sonda lineal se entrena con datos poco representativos.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada está restringida a parches H&E de 224x224 con el preprocesado específico del `preprocessor_config.json`. Otros tipos de tinción o resoluciones pueden degradar la calidad de las características.
- Restricciones de licencia: código y pesos bajo Apache-2.0, pero los datos de entrenamiento son «undisclosed», lo que puede afectar a la trazabilidad legal en entornos regulados.
- Dependencia de un repositorio restringido: la carga de pesos requiere aceptar los términos de `histai/hibou-b` y disponer de un token de Hugging Face; sin ello, el modelo no se puede ejecutar.
- Fidelidad numérica: la comparación frente al modelo original se hizo sobre solo 8 parches sintéticos, con tolerancia de 0,05 en float16; no hay validación a gran escala.
- Compatibilidad de versiones: el código remoto original requiere `transformers < 5`; la implementación de TysirAI evita ese código remoto usando `Dinov2WithRegistersModel`.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, y tamaño de repo 0,0 GB (los pesos se cargan externamente), lo que refleja que es un paquete de integración más que un modelo autónomo.

## Enlaces

- Hugging Face (paquete TysirAI): https://huggingface.co/tysirai/Hibou-B
- Pesos originales: https://huggingface.co/histai/hibou-b
- Commit de pesos referenciado: https://huggingface.co/histai/hibou-b/resolve/7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c/model.safetensors
- Código original: https://github.com/HistAI/hibou
- Artículo: Nechaev et al., *Hibou: A Family of Foundational Vision Transformers for Pathology*, arXiv:2406.05074 (https://arxiv.org/abs/2406.05074)
