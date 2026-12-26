# tysirai/Midnight-12k

## Resumen

Midnight-12k es un modelo de tipo encoder para la extracción de embeddings en patología digital, especializado en imágenes de histopatología (parches H&E). Lo publica TysirAI como "rebuild" verificado del modelo Midnight original de kaiko-ai, vinculado al artículo de Karasikov et al. (arXiv:2504.05186) sobre entrenamiento de modelos fundacionales en patología con órdenes de magnitud menos datos.

El modelo transforma un lote de imágenes de parches H&E en un vector de características de 3072 dimensiones (concatenación del token de clase de la última capa con la media de sus tokens de parche), pensado para alimentar un clasificador lineal (linear probe) en tareas de clasificación y análisis histopatológico. La versión v2 elimina la réplica de pesos del repositorio: en la primera carga descarga el archivo `model.safetensors` original desde Hugging Face y garantiza el mismo SHA-256.

Es relevante por su enfoque de eficiencia de datos: entrenado sobre aproximadamente 12.000 imágenes de portaobjetos completas (whole slide images) FFPE del dataset TCGA, frente a los cientos de miles de diapositivas habituales en modelos fundacionales de patología. El repositorio ocupa 4,5 GB y la librería de carga es `tysirai`, no estándar en el ecosistema habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de patología (fundacional; detalles de backbone no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y el repo indica 4,5 GB; no se infiere tamaño) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: entrada de imágenes con resize bilineal y center crop a 224×224 |
| Tipos de cuantizacion | No disponible (pesos safetensors en fecha; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de visión; no se documentan idiomas) |
| Licencia | MIT (pesos); Apache-2.0 (código); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors (descarga del `model.safetensors` original de kaiko-ai/midnight, commit adc6b156) |

## Arquitectura y entrenamiento

Midnight-12k es un encoder convolucional o transformer de patología (el backbone específico no se detalla en la model card) que produce dos tipos de embeddings: el token de clase de la última capa y la media de los tokens de parche, concatenados en un vector de 3072 valores, siguiendo la especificación del README de kaiko-ai/midnight. El preprocesado es fijo: parches H&E con redimensionado bilineal y recorte central a 224×224, normalización con media y desviación típica de 0,5.

El entrenamiento se realizó sobre aproximadamente 12.000 imágenes de portaobjetos completas (whole slide images) FFPE del dataset TCGA, según el artículo de Karasikov et al. (arXiv:2504.05186). No se documentan en la información disponible el número total de tokens/imágenes de entrenamiento, la composición detallada del dataset ni el uso de técnicas de alineamiento (RLHF/DPO) —que en un encoder de visión no resultan de aplicación estándar. La fidelidad del rebuild está verificada: las características coinciden con el modelo original `kaiko-ai/midnight` (transformers AutoModel, commit adc6b156) dentro de 3,8e-06 en el conjunto de fidelidad; las tolerancias declaradas son atol 0,001 y rtol 0.

## Capacidades

- Extracción de embeddings de imágenes de histopatología (parches H&E): entrada `images` de tipo imagen, salida `features` de forma `Tensor(B, F)` con 3072 dimensiones por muestra.
- Representación de nivel de parche orientada a clasificación, recuperación y clustering mediante linear probe (receta `probe/1`).
- Encoder de solo inferencia: no genera texto ni responde a instrucciones; su salida es un vector denso.
- Compatibilidad verificada con la interfaz `tysirai.load("hf://tysirai/Midnight-12k@v2")` y equivalencia numérica con el modelo original de kaiko-ai.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo.
- No se documentan capacidades multimodales más allá de la entrada de imagen única; sin soporte de audio ni vídeo.

## Casos de uso

- Clasificación de subtipos tumorales en TCGA: el modelo produce embeddings de 3072 dimensiones que alimentan un linear probe para discriminar tipos de tumor en parches H&E; es adecuado porque el modelo está entrenado precisamente con datos TCGA FFPE y su representación está pensada para ese protocolo.
- Búsqueda de casos similares (retrieval) en archivos de patología: los vectores permiten indexar parches y recuperar morfologías cercanas por distancia coseno o producto escalar, útil para recuperar casos histológicamente parecidos en registros hospitalarios.
- Control de calidad de portaobjetos: agrupando embeddings por clústeres se detectan artefactos, regiones fuera de foco o tejido no representativo antes de la revisión por patólogos.
- Análisis de estudios de cohorte multicéntricos: al estar entrenado con TCGA y seguir la normalización fija del modelo original, los embeddings permiten comparar parches entre centros aplicando el mismo preprocesado (224×224, bilineal, center crop).
- Extracción de características para modelos de pronóstico (supervivencia): los embeddings pueden usarse como entrada de modelos de supervivencia o de predicción de biomarcadores con un conjunto de anotaciones relativamente pequeño.
- Soporte a pipelines de investigación reproducible: la versión v2 mantiene el mismo SHA-256 que los pesos originales, lo que facilita auditorías de reproducibilidad en estudios publicados.
- Despliegue en entornos con pocos datos etiquetados: al ser un encoder fundacional entrenado con ~12.000 WSI, permite entrenar clasificadores con menos datos que los modelos que requieren cientos de miles de diapositivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros no está verificado y la model card no permite inferir tamaño de pesos ni VRAM; el repositorio ocupa 4,5 GB, pero parte es lógica de carga y no un único archivo de pesos (en v2 los pesos se descargan del repositorio original en la primera carga).
- GPU recomendadas: no disponible. Al ser un encoder de visión con entradas de 224×224, la inferencia por lotes suele ser viable en GPU de gama media si el backbone no supera unos cientos de millones de parámetros, pero no hay datos del autor para confirmarlo.
- Dispositivo consumer: no disponible con los datos proporcionados.
- Opciones de despliegue: librería `tysirai` (requiere una release posterior a v0.1.6 para v2; releases anteriores cargan v1). Compatible conceptualmente con `transformers` AutoModel si se usan los pesos de `kaiko-ai/midnight` (commit adc6b156), según la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un encoder de visión sin generación de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Midnight-12k | Encoder de patología (rebuild) | No disponible | Imagen 224×224, salida 3072 dims | MIT (pesos), Apache-2.0 (código) | Hugging Face (35 descargas, 0 likes en fecha) |
| kaiko-ai/midnight (original) | Encoder de patología | No disponible | Imagen 224×224 | No verificada aquí | Hugging Face, commit adc6b156 |
| Otros encoders/ modelos fundacionales de patología (p. ej. basados en vision transformers entrenados en WSI) | Encoders de patología | Varía | Varía | Varía | No disponible en la información proporcionada |

Datos de rendimiento comparativo: no disponibles. Se recomienda consultar el artículo arXiv:2504.05186 para cifras comparativas frente a modelos fundacionales de patología habitualmente usados.

## Limitaciones y advertencias

- Sesgos: el entrenamiento se limita a ~12.000 WSI TCGA FFPE; la generalización a tinción no-FFPE, a otros escáneres o a distribuciones demográficas distintas a la de TCGA no está documentada.
- La información disponible no indica un conjunto de tests propios del autor ni métricas de rendimiento; no hay evidencia publicada de desempeño para tareas concretas.
- Dependencia de la interfaz `tysirai`: el modelo se carga con esa librería y requiere una release posterior a v0.1.6 para v2; v2 descarga los pesos originales de kaiko-ai/midnight en la primera ejecución (de ahí el SHA-256 idéntico), lo que implica disponibilidad de red y autorización para acceder a ese repositorio.
- Licencia: pesos MIT y código Apache-2.0, pero la licencia de los datos de entrenamiento (TCGA) figura como "unknown" en la model card; conviene revisar los términos de TCGA antes de uso comercial o redistribución.
- Sin soporte documentado de cuantización: no hay versiones GGUF/4-bit ni recetas de despliegue ligeras para entornos sin GPU.
- Al ser un encoder, no resuelve tareas de razonamiento textual, generación ni tool calling: no debe presentarse como un modelo generalista.
- Riesgo de uso clínico: se trata de un modelo de investigación para embeddings; no se documenta validación regulatoria, ni calibración probabilística por defecto (requiere linear probe adicional), ni garantías de robustez clínica.
- La model card no documenta idiomas; cualquier uso multilingüe en texto (metadatos, informes) queda fuera del alcance del modelo.
- La equivalencia numérica está verificada solo en el conjunto de fidelidad declarado (atol 0,001, rtol 0), no en condiciones de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Midnight-12k
- Modelo original: https://huggingface.co/kaiko-ai/midnight
- Pesos originales: https://huggingface.co/kaiko-ai/midnight/resolve/adc6b15679c981cce6f9b018bbad09d16eeeda9f/model.safetensors
- Artículo: https://arxiv.org/abs/2504.05186 (Karasikov et al., Training state-of-the-art pathology foundation models with orders of magnitude less data)
