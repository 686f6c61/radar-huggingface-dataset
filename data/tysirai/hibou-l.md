# tysirai/Hibou-L

## Resumen

Hibou-L es un codificador de visión (vision transformer) de tipo fundacional especializado en histopatología, desarrollado originalmente por HistAI (Nechaev et al., 2024) y empaquetado aquí por TysirAI como modelo alojado bajo el identificador `tysirai/Hibou-L`. Su función es transformar parches de imagen de tejido teñido con H&E en representaciones vectoriales (embeddings) de 1024 dimensiones, que sirven como entrada para tareas posteriores como clasificación, recuperación o segmentación mediante sondas lineales.

El modelo se basa en una arquitectura ViT-L/14 con 4 tokens de registro y activaciones SwiGLU, implementada con `Dinov2WithRegistersModel` de transformers. No genera texto ni realiza razonamiento: es exclusivamente un extractor de características para imagen médica. Su relevancia radica en que ofrece una alternativa de pesos abiertos (Apache-2.0) para pipelines de patología computacional, donde la mayoría de los modelos fundacionales son propietarios.

El paquete de TysirAI no replica los pesos, sino que los carga desde el repositorio original `histai/hibou-L` en un commit fijado (`31a3b9fe`) verificando su SHA-256. El repositorio original está restringido (gated), por lo que se requiere aceptar sus términos en el Hub y disponer de un token de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-L/14 con 4 register tokens y SwiGLU (`Dinov2WithRegistersModel`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de parche 224 x 224) |
| Tipos de cuantización | no disponible (pesos en float32; inferencia con `torch.autocast` en float16) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors (cargados externamente desde `histai/hibou-L`) |

## Arquitectura y entrenamiento

El modelo es un ViT-L/14 con 4 tokens de registro y SwiGLU, construido sobre la clase `Dinov2WithRegistersModel` de transformers sin recurrir al código remoto del repositorio original. La entrada son parches H&E redimensionados con interpolación bicúbica y recorte central a 224 x 224, normalizados con la media y desviación típica de `preprocessor_config.json`. La salida `features` corresponde al token de clase tras la última layer norm (1024 valores), equivalente al `pooler_output` de `histai/hibou-L`.

El entrenamiento se describe en el artículo Nechaev et al., "Hibou: A Family of Foundational Vision Transformers for Pathology" (arXiv:2406.05074). La composición del dataset de entrenamiento no está revelada ("undisclosed"), y no se documentan en la información disponible detalles sobre número de tokens, uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del uso de register tokens y SwiGLU. La inferencia se ejecuta bajo `torch.autocast` en float16 manteniendo los pesos en float32, siguiendo la recomendación del README de H-optimus-0; es posible desactivar el autocast fijando `dtype` a float32 en el nodo `enc`.

## Capacidades

- Extracción de embeddings de parches histopatológicos H&E de 224 x 224, con salida de 1024 dimensiones por parche.
- Representación de imagen apta para sondas lineales (la receta `probe/1` añade un clasificador sobre `features`).
- Interfaz de entrada/salida tipada: entrada `images` (imagen), salida `features` (Tensor de forma `(B, F)`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de procesamiento de audio.
- Verificación de integridad de pesos mediante SHA-256 al cargar desde el repositorio externo.

## Casos de uso

- Clasificación de tejido en investigación oncológica: los embeddings de 1024 dimensiones se usan como entrada a una sonda lineal entrenada con etiquetas de diagnóstico para distinguir subtipos tumorales en parches H&E, aprovechando que el codificador ya ha aprendido representaciones morfológicas.
- Recuperación de imágenes similares (image retrieval): indexar los vectores de todos los parches de una biobanco y recuperar parches morfológicamente parecidos mediante búsqueda por similitud coseno, útil para curación de datasets y control de calidad.
- Detección de artefactos y control de calidad de portaobjetos: calcular la distancia de los embeddings de cada parche respecto al centroide del tejido sano para marcar regiones anómalas o mal teñidas antes del análisis.
- Segmentación débilmente supervisada: usar los mapas de características por parche como entrada a cabezales de segmentación (MIL, attention pooling) para localizar regiones de interés sin anotaciones a nivel de píxel.
- Búsqueda de casos en registros hospitalarios: construir un índice vectorial de biopsias y permitir consultas por similitud morfológica para apoyar la revisión de casos raros en investigación retrospectiva.
- Extracción de características para modelos multimodales de patología: servir como torre visual congelada en pipelines que combinan imagen e informes clínicos, reduciendo el coste de entrenamiento al no requerir ajuste del codificador.
- Análisis de cohorts en estudios de investigación: procesar lotes de parches en GPU con autocast en float16 para generar matrices de características que alimenten análisis estadísticos o de clustering.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un ViT-L/14 con pesos en float32 y ejecución bajo autocast en float16, el consumo depende del tamaño de lote y de la resolución de los parches (224 x 224).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el modelo es un ViT-L/14 y, en principio, cabe en GPU de consumo con lotes pequeños, pero no se aportan medidas concretas.
- Opciones de despliegue: carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/Hibou-L@v1")`), que a su vez carga `model.safetensors` de `histai/hibou-L` en el commit `31a3b9fe`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Hibou-L (ViT-L/14, histopatología) | no disponible | parche 224 x 224 | no disponible | Apache-2.0 (pesos y código); datos no revelados | Hub, con pesos cargados desde `histai/hibou-L` (gated) |
| histai/hibou-L (original) | no disponible | parche 224 x 224 | no disponible | Apache-2.0 | Hub, repositorio restringido (gated) |
| H-optimus-0 (mencionado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse para diagnóstico clínico.
- Los datos de entrenamiento no están revelados, lo que impide evaluar sesgos de composición, representatividad demográfica o posibles fugas de datos.
- El repositorio de pesos original (`histai/hibou-L`) está restringido: es necesario aceptar sus términos en el Hub y configurar un token de Hugging Face para cargar los pesos.
- La fidelidad numérica frente al modelo original es de 5,2e-06 en float32 y 7,3e-03 en float16 sobre un conjunto sintético de 8 parches de 224 x 224; en float16 se aplica una tolerancia de 0,05 para los productos en otros dispositivos, lo que puede introducir diferencias en tareas sensibles.
- El código remoto original requiere `transformers < 5`; el paquete de TysirAI evita ese código remoto usando `Dinov2WithRegistersModel`, pero conviene verificar compatibilidad de versiones en producción.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes, y no debe esperarse razonamiento multimodal.
- La licencia Apache-2.0 cubre código y pesos, pero no aclara restricciones sobre los datos de entrenamiento (no revelados), lo que puede afectar a usos comerciales según la jurisdicción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Hibou-L
- Pesos originales: https://huggingface.co/histai/hibou-L
- Commit de pesos referenciado: https://huggingface.co/histai/hibou-L/resolve/31a3b9fee16554c8552cb643d311733bce8faf7c/model.safetensors
- Artículo: Nechaev et al., "Hibou: A Family of Foundational Vision Transformers for Pathology", arXiv:2406.05074 — https://arxiv.org/abs/2406.05074
- Código original: https://github.com/HistAI/hibou
