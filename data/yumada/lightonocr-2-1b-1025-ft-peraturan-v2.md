# yumada/LightOnOCR-2-1B-1025-ft-peraturan-v2

## Resumen

LightOnOCR-2-1B-1025-ft-peraturan-v2 es un modelo publicado en Hugging Face por el usuario yumada bajo la librería transformers. Por el identificador se deduce que deriva de LightOnOCR-2, un modelo de 1B parámetros orientado a reconocimiento óptico de caracteres (OCR), y que ha sido sometido a un ajuste fino adicional (sufijo "ft") sobre un conjunto de datos denominado "peraturan" (normativa, en indonesio) en su versión 2. El modelo se creó y actualizó el 9 de diciembre de 2026.

La relevancia de esta ficha es limitada desde el punto de vista técnico: el repositorio tiene un tamaño de 0.0 GB, no registra descargas ni likes, y la model card es la plantilla automática de Hugging Face sin ningún dato rellenado. No se dispone de información sobre arquitectura, datos de entrenamiento, licencia, idiomas ni evaluación. Cualquier uso en producción requeriría inspeccionar directamente los pesos y el tokenizador del repositorio.

A pesar de la escasez de metadatos, el nombre sugiere un caso de uso concreto: OCR especializado en documentos normativos o legales en indonesio. Se recomienda tratar esta ficha como una evaluación preliminar basada en el identificador y en las convenciones de la familia LightOnOCR, no como una descripción verificada del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (por el identificador, se infiere un modelo OCR de la familia LightOnOCR, presumiblemente basado en transformer multimodal) |
| Parámetros totales | 1B (según el identificador del modelo) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el sufijo "peraturan" sugiere indonesio) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0.0 GB, sin pesos visibles) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card, que es la plantilla automática de Hugging Face sin contenido cumplimentado. El identificador "LightOnOCR-2-1B" apunta a un modelo de la familia LightOnOCR de LightOn, orientada a OCR y comprensión de documentos, con aproximadamente 1B parámetros. El sufijo "1025" podría corresponder a una fecha o a una versión interna del checkpoint base.

El sufijo "ft-peraturan-v2" indica un ajuste fino (fine-tuning) sobre un corpus denominado "peraturan", término indonesio para normativa o reglamento, en su segunda versión. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, inferido del identificador del modelo.
- Procesamiento de documentos normativos o legales en indonesio, presumiblemente por el ajuste fino "peraturan".
- El resto de capacidades (generación de texto libre, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, modo thinking, visión general, audio) no están documentadas y deben considerarse no disponibles.

## Casos de uso

- Digitalización de normativa y reglamentos: extracción de texto de PDFs escaneados de boletines oficiales o documentos legales indonesios, aprovechando el ajuste fino específico sobre el corpus "peraturan".
- Automatización de archivo documental en despachos jurídicos: conversión de expedientes en papel a texto estructurado para su indexación y búsqueda posterior.
- Extracción de campos en formularios administrativos: identificación de números de artículo, fechas y referencias legales en documentos normativos.
- Pipeline de cumplimiento normativo: alimentar sistemas de revisión de contratos o políticas internas con texto OCR de calidad a partir de documentos escaneados.
- Construcción de bases de conocimiento legales: generación de corpus textual a partir de archivos históricos para entrenar sistemas de búsqueda semántica o RAG.
- Procesamiento por lotes de documentos en la nube: al ser un modelo de 1B, puede desplegarse en GPUs de gama media para tareas de OCR masivo con coste contenido.

En todos los casos, la idoneidad real depende de verificar los pesos, el tokenizador y el procesador de imagen del repositorio, que actualmente no están disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 1B en fp16 se estiman en torno a 2-3 GB de pesos, más el overhead del procesador de imagen y del contexto.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar ejecución en GPUs consumer (RTX 3060 12 GB, RTX 4090) y en GPUs de datacenter (A100, H100) para despliegues por lotes.
- Cabe en GPU consumer: probablemente sí, dado el tamaño de 1B, aunque no está verificado.
- Opciones de despliegue: no disponible. Al ser un modelo transformers, podría integrarse con vLLM o TGI si la arquitectura es compatible, pero no hay confirmación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LightOnOCR-2-1B-1025-ft-peraturan-v2 | 1B (según identificador) | no disponible | no disponible | Repositorio vacío (0.0 GB) |
| LightOnOCR-2 base (LightOn) | ~1B (no verificado) | no disponible | no disponible | No verificado en esta búsqueda |
| Alternativas OCR open source (p. ej. Donut, TrOCR) | Rango variable (0.2B-1B) | no disponible | Variable según modelo | Disponibles en Hugging Face |

La comparación no puede completarse con datos verificados: no se dispone de benchmarks ni de especificaciones del modelo base. Se indica "no disponible" para cualquier comparación cuantitativa.

## Limitaciones y advertencias

- La model card es la plantilla automática de Hugging Face: no hay información sobre sesgos, riesgos ni limitaciones declaradas por el autor.
- El repositorio tiene un tamaño de 0.0 GB, lo que sugiere que los pesos podrían no estar subidos o que el repositorio está incompleto; verificar antes de cualquier uso.
- Riesgo de alucinación en la transcripción OCR no documentado; en modelos OCR es habitual que se inventen caracteres en imágenes de baja calidad.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados; el ajuste fino "peraturan" sugiere un dominio muy específico (normativa indonesia) con posible degradación fuera de ese dominio.
- Sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-09) respecto a la fecha habitual de consulta; verificar la autenticidad del repositorio.
- No se documentan restricciones de contexto, ni comportamientos en producción, ni requisitos de licencia para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/yumada/LightOnOCR-2-1B-1025-ft-peraturan-v2
- Paper de referencia citado en la model card (Machine Learning Impact calculator, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de carbono: https://mlco2.github.io/impact#compute
