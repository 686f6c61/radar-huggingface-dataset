# rectlabel/mlx

## Resumen

MaskLabel SAM 3 (MLX) es una conversión a MLX en precisión float16 de SAM 3 (Segment Anything Model 3) de Meta, publicada por el usuario rectlabel para su uso en la aplicación MaskLabel. Se trata, por tanto, de un modelo de segmentación de imágenes y vídeo (visión por computador) y no de un modelo de lenguaje generativo, aunque su empaquetado en el ecosistema Hugging Face y su formato MLX lo sitúen en el mismo flujo de trabajo que los modelos de IA abiertos.

El repositorio ocupa 8,9 GB, coherente con un checkpoint de visión de gran tamaño almacenado en float16. La model card es mínima: solo declara la licencia SAM License y describe el modelo como derivado de SAM Materials. No se publican en la información disponible datos de arquitectura, número de parámetros, resolución de entrada, idiomas, benchmarks ni pipeline de Hugging Face.

Su relevancia práctica es acotada: sirve como artefacto de inferencia para segmentación con prompt (puntos, cajas, máscaras) ejecutable sobre Apple Silicon mediante MLX, pero la ausencia de documentación técnica y de métricas obliga a tratarlo como un checkpoint experimental sin garantías de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (SAM 3 de Meta, convertido a MLX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no aplica / no disponible (modelo de visión) |
| Tipos de cuantizacion | float16 (única precisión declarada en la model card) |
| Idiomas soportados | no disponible |
| Licencia | SAM License (campo `license: other`, `license_name: sam-license`) |
| Formato de pesos | MLX (float16) |
| Tamano del repositorio | 8,9 GB |
| Pipeline declarado | no disponible |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-06-30 |
| Ultima actualizacion | 2026-11-28 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. La model card indica únicamente que se trata de "SAM 3 (Segment Anything Model 3) by Meta, converted to MLX (float16) for MaskLabel" y que los pesos son un derivado de "SAM Materials" bajo la SAM License. SAM 3 pertenece a la familia Segment Anything, orientada a segmentación de imágenes y vídeo con prompts, pero el repositorio no detalla el backbone, el mecanismo de prompting, la resolución de entrada ni el esquema de decodificación de máscaras.

Tampoco se documentan datos de entrenamiento: no hay número de tokens ni de imágenes, composición del dataset, ni referencia a fases de ajuste (RLHF, DPO u otras, que por otra parte no aplican a un modelo de segmentación). No consta ninguna innovación técnica declarada más allá de la propia conversión a MLX en float16, que es el único detalle de implementación explícito.

## Capacidades

- Segmentación de imágenes y vídeo con prompts, heredada de la familia SAM 3 de Meta (según la descripción de la model card).
- Ejecución en el ecosistema MLX, orientado a hardware de Apple (Apple Silicon).
- Precisión float16 como única variante publicada.
- No consta soporte de generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no es un modelo lingüístico).
- No consta modo de razonamiento extendido, audio ni otras modalidades.

## Casos de uso

- Segmentación interactiva en herramientas de etiquetado: el checkpoint está pensado para MaskLabel, de modo que un anotador podría marcar puntos o cajas sobre una imagen y obtener máscaras candidatas, reduciendo el tiempo de etiquetado manual frente a polígonos dibujados a mano.
- Preetiquetado de datasets de visión por computador: ejecutando el modelo en local sobre Apple Silicon se pueden generar máscaras preliminares para un conjunto de imágenes y revisarlas después, lo que acelera la construcción de datasets de segmentación.
- Segmentación de vídeo para seguimiento de objetos: al tratarse de un modelo de la familia SAM 3, permitiría obtener máscaras por fotograma de un objeto señalado en el primer frame, útil en análisis de vídeo y conteo de objetos.
- Edición de imagen asistida en aplicaciones de escritorio: la máscara generada sirve como entrada para operaciones de inpainting, sustitución de fondo o recorte, integrándose en un flujo local sin subir imágenes a la nube.
- Automatización de recortes en catálogos de producto: segmentar el objeto principal de cada fotografía para generar fondos transparentes o imágenes normalizadas en un pipeline por lotes.
- Análisis médico o científico preliminar (con supervisión): extracción de regiones de interés en imágenes para revisión posterior por un especialista, siempre que la licencia y la validación clínica lo permitan; el modelo no está documentado para uso clínico.
- Prototipado de investigación en segmentación: serviría como referencia float16 en MLX para comparar latencias y calidad frente a otras implementaciones de SAM en hardware de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 8,9 GB en float16, por lo que la inferencia requiere al menos ese orden de memoria para los pesos, más el overhead de activaciones y máscaras; no se dispone de una cifra oficial.
- GPU recomendadas: no disponible. Por el formato MLX, el destino natural es hardware de Apple (chips de la serie M); no consta soporte para CUDA ni ROCm.
- Cabe en GPU de consumo: previsiblemente en equipos Apple Silicon con 16 GB o más de memoria unificada, aunque este dato no está confirmado en la documentación.
- Opciones de despliegue: MLX (formato nativo del checkpoint). No consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no son el entorno habitual para modelos de segmentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaskLabel SAM 3 (MLX) | Segmentacion con prompts (SAM 3) | no disponible | no disponible | SAM License | Hugging Face, formato MLX float16 |
| SAM 3 (Meta, original) | Segmentacion con prompts | no disponible en la informacion | no disponible en la informacion | SAM License | Publicado por Meta (referencia citada en la model card) |
| SAM 2 (Meta) | Segmentacion de imagen y video | no disponible en la informacion | no disponible en la informacion | Licencia de Meta para SAM | Disponible en repositorios de Meta |
| SAM (v1, Meta) | Segmentacion de imagen | no disponible en la informacion | no disponible en la informacion | Licencia de Meta para SAM | Disponible en repositorios de Meta |

La comparativa se limita a la familia SAM porque la información proporcionada no incluye datos de parámetros, contexto ni rendimiento de ninguno de los modelos citados. La diferencia verificable de este repositorio frente al SAM 3 original es el formato: MLX en float16 en lugar de los pesos originales, lo que restringe su ejecución al ecosistema de Apple.

## Limitaciones y advertencias

- Documentación mínima: la model card no aporta arquitectura, parámetros, resolución de entrada, métricas ni instrucciones de uso; cualquier integración exige validación propia.
- Licencia restrictiva: se declara SAM License (`license: other`), no una licencia open source estándar; es necesario revisar el archivo `LICENSE` antes de cualquier uso comercial.
- Dependencia de MLX: el checkpoint está en formato MLX, por lo que no se puede cargar directamente en entornos PyTorch/CUDA sin una conversión adicional.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de mantenimiento ni de validación por la comunidad.
- Riesgo de alucinación en el sentido de máscaras incorrectas: como todo modelo de segmentación, puede producir máscaras plausibles pero erróneas en objetos ambiguos, ocluidos o de bajo contraste; requiere revisión humana.
- Sesgos: no disponibles en la información proporcionada; los modelos de visión heredan sesgos de sus datasets de entrenamiento, que aquí no se documentan.
- Sin datos de idiomas ni de robustez multilingüe: no aplica directamente, pero tampoco consta evaluación sobre dominios no occidentales o imágenes de baja calidad.
- Sin benchmarks publicados: no hay forma de comparar su calidad con el SAM 3 original ni con otras implementaciones.
- Caveat de producción: al ser una conversión de terceros y no la publicación oficial de Meta, no hay garantía de equivalencia numérica con los pesos originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rectlabel/mlx
- Licencia SAM (referenciada en la model card como `LICENSE` dentro del repositorio): https://huggingface.co/rectlabel/mlx/blob/main/LICENSE
- SAM 3 de Meta: no se ha proporcionado enlace en la información disponible.
- Paper, blog o demo oficiales: no disponibles en la información proporcionada.
