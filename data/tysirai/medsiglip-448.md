# tysirai/MedSigLIP-448

## Resumen

MedSigLIP-448 es un codificador de imágenes de tipo SigLIP orientado al ambito biomédico, publicado en el Hub por el usuario TysirAI como modelo alojado (`hosted`) para la tarea `medical/brain/embedding`. El modelo original fue entrenado por Google sobre pares de imagen y texto médicos anonimizados (incluidas cortes de volúmenes de TC y RM) junto con pares de imagen y texto naturales, según se describe en el informe técnico MedGemma (arXiv:2507.05201).

El repositorio de TysirAI no redistribuye los pesos: la grafica carga `model.safetensors` de `google/medsiglip-448` en un commit fijo (`9cea28a1a1195f665105faa6e8544c112fd960a4`) y verifica su SHA-256. La interfaz es mínima: recibe un lote de imágenes y devuelve `features`, un tensor de forma `(B, F)` con el embedding de imagen antes de normalizar (`pooler_output`, 1152 valores). Para clasificar es necesaria una sonda lineal externa.

Su relevancia radica en que ofrece representaciones visuales médicas reutilizables para recuperación, clasificación y ajuste con etiquetas escasas, sin necesidad de reentrenar el codificador. La licencia de los pesos es la Health AI Developer Foundations terms of use, de uso restringido y con aceptación obligatoria en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imágenes SigLIP (transformer de vision) con proyección a espacio compartido imagen-texto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 448 x 448) |
| Tipos de cuantizacion | no disponible (los pesos se cargan en safetensors, presumiblemente en fp32/bf16) |
| Idiomas soportados | no disponibles |
| Licencia | Health AI Developer Foundations terms of use (pesos); Apache-2.0 para el código de transformers |
| Formato de pesos | safetensors (`model.safetensors`, cargado desde google/medsiglip-448) |

## Arquitectura y entrenamiento

MedSigLIP-448 sigue la arquitectura SigLIP: un codificador de visión transformer que proyecta la imagen a un espacio de embedding alineado con texto mediante una funcion de perdida de tipo sigmoid. La salida `features` corresponde al `pooler_output` de 1152 dimensiones, es decir, el vector de imagen previo a normalizacion. El preprocesado canónico es: redimensionar el lado corto a 448 píxeles con interpolación bicúbica (Pillow), recortar el centro a 448 x 448 y escalar con `(x - 127.5) / 127.5`.

Los pesos fueron preentrenados por Google sobre pares de imagen y texto médicos anonimizados, que incluyen cortes de volúmenes de TC y RM, además de pares de imagen y texto naturales. No se ha publicado la composición exacta ni el volumen de tokens del conjunto de entrenamiento. No consta informacion sobre fases de RLHF o DPO, ya que se trata de un codificador y no de un modelo generativo. La grafica de TysirAI reproduce el preprocesado del `SiglipImageProcessor` del repositorio original; sobre imágenes cuadradas coincide con el procesador, aunque en imágenes no cuadradas el procesador redimensiona a cuadrado completo sin recorte.

## Capacidades

- Extraccion de embeddings de imagen médica: devuelve un vector de 1152 valores por imagen (`features`, `pooler_output`).
- Clasificacion mediante sonda lineal (receta `probe/1`) sobre los embeddings extraidos.
- Recuperacion imagen-texto e imagen-imagen en el espacio compartido de MedSigLIP.
- Procesamiento de imágenes médicas: cortes de TC y RM y otras modalidades incluidas en el preentrenamiento.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no disponibles (el modelo opera sobre representaciones visuales, no sobre texto generado).

## Casos de uso

- Recuperacion de casos similares: indexar los embeddings de 1152 dimensiones de estudios radiológicos y recuperar por similitud coseno estudios visualmente parecidos, útil para busqueda de casos previos en un PACS.
- Clasificacion con etiquetas escasas: entrenar una sonda lineal sobre los embeddings congelados para tareas como deteccion de hallazgos o categorizacion de modalidad, sin ajustar el codificador.
- Filtrado y triaje de imágenes: puntuar estudios entrantes mediante un clasificador ligero construido sobre los embeddings para priorizar revisiones.
- Agrupamiento y exploracion de datos: clusterizar cortes de TC/RM para detectar duplicados, outliers o construir subconjuntos de entrenamiento.
- Recuperacion multimodal imagen-texto: usar los embeddings alineados con texto para buscar estudios a partir de descripciones textuales en el espacio compartido.
- Validacion de pipelines de preprocesado: comparar la salida del modelo con la referencia de `SiglipModel.get_image_features` (tolerancia de 0.0001 en `features`) para verificar la fidelidad de la implementacion.
- Base para ajuste fino supervisado: emplear el codificador congelado como extractor de características en modelos posteriores de vision médica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de fidelidad documentada es la comparacion con `SiglipModel.get_image_features`: diferencia de atol 0.0001 y rtol 0 en `features` sobre el conjunto sintetico de fidelidad, y concordancia de píxeles dentro de 2 niveles de gris (0.3 % de los valores difieren en 1 o 2) en 8 imágenes cuadradas sinteticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision, dado que no se publica el número de parámetros. Un codificador SigLIP procesando imágenes de 448 x 448 requiere habitualmente pocos GB, pero no consta medicion oficial.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: biblioteca `tysirai` con `tysirai.load("hf://tysirai/MedSigLIP-448@v1")`; tambien `transformers` (`SiglipModel`) cargando directamente `google/medsiglip-448`, que es la referencia de la que se leen los pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/MedSigLIP-448 | no disponible | imagen 448 x 448 | Health AI Developer Foundations terms of use | Hub (grafica hospedada; pesos externos en google/medsiglip-448) |
| google/medsiglip-448 | no disponible | imagen 448 x 448 | Health AI Developer Foundations terms of use | Hub, con acceso restringido (gated) |
| Otros codificadores médicos de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso de investigación únicamente: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse para diagnostico clínico.
- Licencia de los pesos: Health AI Developer Foundations terms of use; cada usuario debe aceptar los términos en el Hub, y el repositorio de origen está restringido (gated).
- Requiere sonda lineal para clasificacion: el modelo devuelve embeddings sin normalizar, no etiquetas.
- Preprocesado: en imágenes no cuadradas, el `SiglipImageProcessor` redimensiona a cuadrado completo sin recorte, a diferencia del recorte central a 448 x 448 descrito; los resultados pueden variar.
- Diferencia mayor de 0.0001 en `features` respecto a la referencia de los pesos puede romper la fidelidad del pipeline.
- Composición del conjunto de entrenamiento no publicada: no se conoce si imágenes de un conjunto de prueba propio pueden haber estado en el preentrenamiento.
- Sesgos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica a un codificador que no genera texto, aunque un clasificador construido sobre el puede dar predicciones erroneas con confianza alta.
- Idiomas y contexto: datos no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MedSigLIP-448
- Modelo original de Google: https://huggingface.co/google/medsiglip-448
- Commit de pesos referenciado: `9cea28a1a1195f665105faa6e8544c112fd960a4`
- Paper: Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201, 2025 (https://arxiv.org/abs/2507.05201)
- Código de referencia: `transformers` (Apache-2.0)
