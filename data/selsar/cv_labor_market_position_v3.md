# selsar/cv_labor_market_position_v3

## Resumen

`selsar/cv_labor_market_position_v3` es un modelo de clasificación de texto publicado en Hugging Face por el usuario selsar. Por su identificador y su arquitectura base (DeBERTa-v2), está orientado a la clasificación de currículos vitae o perfiles profesionales en categorías del mercado laboral, aunque el autor no documenta explícitamente la tarea concreta ni las etiquetas de salida. Se distribuye como un checkpoint de `transformers` con pesos en `safetensors` y está etiquetado como compatible con Text Embeddings Inference y endpoints.

El modelo cuenta con 278.810.882 parámetros totales, lo que corresponde a una variante grande de la familia DeBERTa-v2 (previsiblemente DeBERTa-v2-xlarge, de 24 capas y 900 de dimensión oculta, aunque el autor no lo confirma). Su relevancia es limitada en el ecosistema actual: apenas 6 descargas y 0 likes en el momento de la consulta, y una model card generada automáticamente que no aporta información sobre datos de entrenamiento, etiquetas, métricas ni licencia.

La ficha siguiente se basa exclusivamente en los metadatos del repositorio y en la arquitectura inferida de las etiquetas. Cualquier dato no documentado por el autor se marca como "no disponible" en lugar de inferirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder, atención desacoplada; variante concreta no confirmada por el autor) |
| Parametros totales | 278.810.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DeBERTa-v2 emplea posiciones relativas; el autor no declara límite) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantización dinámica estándar de PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | transformers |
| Tamano del repositorio | 2.2 GB |
| Compatibilidad de despliegue | text-embeddings-inference, endpoints_compatible |
| Fecha de creacion | 2026-09-16 |
| Ultima actualizacion | 2026-09-21 |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo DeBERTa-v2, una evolución de BERT que introduce atención desacoplada (contenido y posición calculados en flujos separados) y posiciones relativas en lugar de embeddings posicionales absolutos. Con 278,8 millones de parámetros, el tamaño encaja con la configuración xlarge de la familia (24 capas, 16 cabezas, dimensión oculta 900), aunque el autor no especifica la configuración exacta ni confirma la variante.

No hay información sobre el entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo ajuste fino supervisado, RLHF o DPO. Tampoco se documenta el procedimiento de preprocesado, los hiperparámetros, el hardware empleado ni el impacto ambiental. La model card es la plantilla automática de Hugging Face con todos los campos marcados como "More Information Needed", por lo que no es posible verificar la calidad ni la procedencia de los datos de ajuste. El nombre del modelo sugiere un ajuste fino para clasificar posiciones o perfiles del mercado laboral a partir de CV, pero esta interpretación no está respaldada por documentación alguna.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, con salida de etiquetas y puntuaciones de confianza.
- Codificación de texto: al ser un encoder DeBERTa-v2, puede emplearse para extraer representaciones contextuales, aunque el checkpoint está ajustado para clasificación.
- Compatibilidad con Text Embeddings Inference: el tag `text-embeddings-inference` indica que puede servirse con el motor de embeddings de Hugging Face.
- Compatibilidad con endpoints: el tag `endpoints_compatible` permite desplegarlo en Hugging Face Inference Endpoints.
- Tool calling / function calling: no soportado (no es un modelo generativo).
- Razonamiento multi-paso y agentes: no soportado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Clasificación de currículos por categoría profesional: dado un CV en texto plano, el modelo devolvería una etiqueta de posición o familia ocupacional. Es el uso que sugiere el identificador `cv_labor_market_position`, aunque las etiquetas concretas no están documentadas y habría que verificarlas antes de producción.
- Triaje de candidaturas en un ATS: integrar el modelo como paso de clasificación previa para enrutar candidaturas a los reclutadores correspondientes, siempre que se valide el conjunto de etiquetas con una muestra real.
- Análisis de ofertas de empleo: clasificar descripciones de puestos en categorías del mercado laboral para estudios de demanda o paneles de tendencias.
- Enriquecimiento de bases de datos de perfiles: etiquetar automáticamente registros de candidatos en un CRM o base de talento para segmentación.
- Investigación académica sobre mercados de trabajo: usar las predicciones como variable proxy en estudios de movilidad ocupacional, con la cautela de que no hay métricas publicadas que respalden la fiabilidad.
- Servicio de inferencia de baja latencia: al ser un encoder de 279 millones de parámetros, puede desplegarse con Text Embeddings Inference o Inference Endpoints para clasificar lotes de documentos con latencia de decenas de milisegundos por muestra en GPU moderna.
- Filtrado previo en pipelines de selección: descartar o priorizar candidaturas por categoría antes de una revisión humana, únicamente como señal auxiliar y nunca como decisión automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB solo para pesos (278,8 M × 4 bytes), más activaciones y overhead; en la práctica, 2-3 GB.
- VRAM estimada en FP16/BF16: alrededor de 0,6 GB para pesos; 1,5-2 GB con activaciones para lotes pequeños.
- VRAM estimada con cuantización int8: en torno a 0,3 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o T4 es suficiente para lotes moderados.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante), e incluso en CPU para volúmenes bajos.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (tag declarado), Hugging Face Inference Endpoints (tag declarado), ONNX Runtime y TorchScript tras exportación.
- Latencia y throughput: no disponibles; no hay mediciones publicadas por el autor. Por el tamaño del modelo, se espera un throughput de cientos a miles de muestras por segundo en GPU para secuencias cortas, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| selsar/cv_labor_market_position_v3 | 278,8 M | no disponible | Clasificación de texto | no disponible | Hugging Face, 6 descargas |
| microsoft/deberta-v2-xlarge | 278,8 M (arquitectura base probable) | 512 tokens típicos | Encoder general, ajustable | MIT | Hugging Face, ampliamente usado |
| microsoft/deberta-v3-base | 86 M | 512 tokens | Encoder general, ajustable | MIT | Hugging Face, muy usado |
| distilbert-base-uncased | 66 M | 512 tokens | Clasificación y encoder | Apache 2.0 | Hugging Face, muy usado |

La comparación con la familia DeBERTa de Microsoft es la más pertinente por arquitectura, pero conviene señalar que este checkpoint no documenta su procedencia exacta ni su licencia, a diferencia de los modelos oficiales de Microsoft, que sí declaran licencia permisiva. Para una tarea de clasificación de CV en producción, un modelo con model card completa y métricas publicadas sería una elección más defendible.

## Limitaciones y advertencias

- Model card vacía: todos los campos están sin rellenar, incluidos datos de entrenamiento, etiquetas, métricas y uso previsto. No es posible evaluar su calidad sin probarlo.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de integrarlo en un producto.
- Idiomas no declarados: se desconoce si está entrenado en castellano, inglés u otros idiomas, lo que es crítico para un caso de uso en España.
- Etiquetas desconocidas: el conjunto de clases de salida no está documentado, por lo que el modelo no es directamente utilizable sin inspeccionar `config.json` y probar con ejemplos.
- Riesgo de sesgo: si se entrenó con datos de candidaturas, puede reproducir sesgos de género, edad, origen o nivel educativo en la clasificación de perfiles, con implicaciones legales en procesos de selección.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en entradas fuera de distribución.
- Sin benchmarks: no hay evidencia pública de precisión, recall ni F1 en ninguna tarea.
- Madurez: 6 descargas y 0 likes indican un modelo sin validación comunitaria; no se recomienda para producción sin una evaluación propia sobre datos representativos.
- Fecha de creación futura: los metadatos indican 2026-09-16, lo que puede deberse a un error de la plataforma o a una fecha manipulada; conviene verificarlo.

## Enlaces

- Hugging Face: https://huggingface.co/selsar/cv_labor_market_position_v3
- Paper de referencia de DeBERTa (citado en los tags): https://arxiv.org/abs/1910.09700
- Documentación de Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
- Documentación de Inference Endpoints: https://huggingface.co/docs/inference-endpoints
- Documentación de DeBERTa-v2 en transformers: https://huggingface.co/docs/transformers/model_doc/deberta-v2
