# QomSSLab/etghan_tagging_v3

## Resumen

Etghan Tagging v3 es un modelo de etiquetado de tokens (token classification) publicado por el laboratorio QomSSLab en Hugging Face. Está construido sobre la arquitectura XLM-RoBERTa, un transformer encoder multilingüe derivado de RoBERTa, y cuenta con 558.867.482 parámetros según los pesos en formato safetensors. Su propósito declarado es la anotación de secuencias, presumiblemente para algún tipo de etiquetado lingüístico o de entidades en persa (el tag del repositorio incluye "fa"), aunque la model card no detalla el esquema de etiquetas ni el dominio concreto de aplicación.

El modelo se distribuye bajo acceso restringido (gated), lo que obliga a aceptar condiciones en la plataforma antes de descargarlo, y no especifica licencia ni lista de idiomas soportados en los metadatos. Con apenas 9 descargas y ningún "like", se trata de un artefacto muy reciente (creado en diciembre de 2026) y de escasa tracción en la comunidad, lo que limita la información disponible sobre su entrenamiento y evaluación.

Por su tamaño y arquitectura, es un encoder de escala media-alta (comparable a la variante large de XLM-R) orientado a tareas de comprensión y etiquetado, no a generación de texto. Es relevante únicamente para quien necesite un modelo de NER o POS tagging en el ecosistema persa y esté dispuesto a asumir la opacidad documental del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | 558.867.482 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-R admite hasta 512 tokens por diseño, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización a int8/fp16 posible vía herramientas estándar, no documentada) |
| Idiomas soportados | no disponible en metadatos; el tag "fa" sugiere persa |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es XLM-RoBERTa, un transformer encoder de tipo BERT/RoBERTa preentrenado de forma multilingüe mediante masked language modeling sobre corpus masivos en más de cien idiomas. El modelo base emplea embeddings posicionales absolutos, atención bidireccional completa y está diseñado para tareas discriminativas (clasificación de secuencias y de tokens), no para generación autoregresiva. El tamaño de 558 millones de parámetros es consistente con la variante large de la familia XLM-R.

No se dispone de información sobre el proceso de ajuste fino: no se documentan el número de tokens de entrenamiento, la composición del dataset, el esquema de etiquetas, si hubo entrenamiento supervisado con anotaciones humanas, ni técnicas de regularización o aumento de datos. Tampoco se indica si el ajuste se realizó sobre el checkpoint multilingüe completo o sobre una variante específica para persa. Toda esta información debe considerarse no disponible.

## Capacidades

- Etiquetado de tokens (token classification): asignación de una etiqueta a cada token de una secuencia de entrada, típicamente para reconocimiento de entidades nombradas (NER), etiquetado gramatical (POS) u otras tareas de anotación de secuencias.
- Procesamiento de texto en persa: el tag "fa" del repositorio apunta a este idioma como objetivo principal, aunque no se confirma en la model card.
- Comprensión bidireccional del contexto: al ser un encoder, cada token se representa considerando toda la secuencia, lo que favorece tareas de desambiguación local.
- Integración con la librería transformers: pipeline `token-classification` disponible de forma nativa.
- Compatibilidad con endpoints de inferencia: el tag `endpoints_compatible` indica que puede desplegarse en la infraestructura de Hugging Face Inference Endpoints.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Extracción de entidades nombradas en textos persas: el modelo puede etiquetar personas, organizaciones y lugares en documentos, siempre que el esquema de etiquetas coincida con el usado en su ajuste fino (no documentado).
- Anotación lingüística asistida: útil como preetiquetador en flujos de anotación humana de corpus en persa, reduciendo el trabajo manual si el esquema de etiquetas es compatible.
- Procesamiento de documentos administrativos o periodísticos en persa: aplicación sobre párrafos de hasta 512 tokens para estructurar información.
- Enriquecimiento de pipelines de búsqueda: etiquetar entidades para indexación y filtrado semántico en motores de búsqueda orientados a contenido persa.
- Investigación en PLN persa: como baseline o punto de comparación en experimentos de etiquetado de secuencias.
- Despliegue en endpoints gestionados: gracias a la compatibilidad con Inference Endpoints, puede servirse como microservicio de anotación dentro de una arquitectura mayor.
- Filtrado y moderación de contenido: clasificación de fragmentos de texto según las etiquetas aprendidas, si el esquema incluye categorías relevantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos (558 M parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, entre 3 y 4 GB.
- VRAM estimada en fp16: alrededor de 1,1 GB para pesos; en la práctica, entre 2 y 3 GB con activaciones.
- VRAM estimada en int8: aproximadamente 0,6 GB para pesos; viable en GPUs de gama baja.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; una RTX 3060, RTX 4060 o superior es suficiente. Para alto throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: transformers con pipeline `token-classification`, Hugging Face Inference Endpoints, Text Embeddings Inference no aplica (no es un modelo de embeddings), vLLM no es adecuado (no es generativo), ONNX Runtime para optimización, o exportación a TorchScript.
- Latencia y throughput: no disponibles; para un encoder de este tamaño se espera un throughput de cientos a miles de secuencias por segundo en GPU moderna, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QomSSLab/etghan_tagging_v3 | 558 M | no disponible | Token classification (persa) | no disponible | Gated |
| xlm-roberta-large | 560 M | 512 | Encoder multilingüe base | MIT | Abierto |
| bert-base-multilingual-cased | 178 M | 512 | Encoder multilingüe base | Apache 2.0 | Abierto |
| HooshvareLab/bert-fa-base-uncased | 162 M | 512 | Encoder persa base | Apache 2.0 | Abierto |

La comparación directa con alternativas persas específicas (como los modelos de HooshvareLab o ParsBERT) resulta difícil porque no se conocen el esquema de etiquetas ni los resultados de evaluación de etghan_tagging_v3. XLM-RoBERTa large es el referente arquitectónico más cercano, pero es un modelo base sin ajuste para etiquetado.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no se documentan datos de entrenamiento, esquema de etiquetas, métricas ni limitaciones conocidas.
- Licencia no especificada: no puede asumirse uso comercial; es imprescindible contactar con el autor o revisar las condiciones del acceso restringido antes de cualquier despliegue en producción.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que puede añadir fricción en pipelines automatizados y en entornos de CI/CD.
- Idiomas no confirmados: el tag "fa" sugiere persa, pero no hay garantía de cobertura multilingüe ni de calidad en otros idiomas.
- Riesgo de alucinación y errores de etiquetado: como cualquier modelo discriminativo, puede producir etiquetas incorrectas en dominios distintos al de entrenamiento; sin benchmarks no es posible cuantificar la tasa de error.
- Sesgos desconocidos: al no documentarse la composición del corpus de ajuste, no pueden evaluarse sesgos de género, geográficos o culturales.
- Contexto limitado: si hereda la configuración estándar de XLM-R, la ventana máxima es de 512 tokens; secuencias más largas requerirán truncamiento o segmentación.
- Escasa validación comunitaria: con 9 descargas y 0 likes, no existe evidencia externa de su calidad ni de su robustez en producción.
- Fecha de creación futura en los metadatos (diciembre de 2026): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/QomSSLab/etghan_tagging_v3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
