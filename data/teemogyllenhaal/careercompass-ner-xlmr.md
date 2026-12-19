# TeemoGyllenhaal/careercompass-ner-xlmr

## Resumen

CareerCompass NER XLM-R es un modelo de reconocimiento de entidades nombradas (NER) especializado en el dominio de reclutamiento y análisis de brechas de competencias (skill gap). Está desarrollado por el usuario de Hugging Face TeemoGyllenhaal y se obtiene mediante ajuste fino (fine-tuning) de `xlm-roberta-base`, una arquitectura transformer encoder de tipo XLM-RoBERTa con 277,5 millones de parámetros. El modelo resuelve la extracción estructurada de entidades relevantes en ofertas de empleo y currículos: competencias (`SKILL`), herramientas (`TOOL`), titulaciones (`DEGREE`), experiencia (`EXPERIENCE`) y certificaciones (`CERTIFICATE`), con un esquema de 11 etiquetas en formato BIO.

El repositorio no contiene solo los pesos del modelo, sino también un conjunto de umbrales de decisión calibrados por etiqueta (`optimal_label_thresholds.json`) y un índice vectorial FAISS `IndexFlatIP` (`faiss/jobs_vector.index` y `faiss/jobs_metadata.json`) pensado para búsqueda semántica de ofertas de empleo. El modelo declara soporte para vietnamita e inglés, lo que lo orienta a mercados de reclutamiento bilingües. Su relevancia actual radica en la combinación de extracción de entidades y recuperación vectorial en un mismo paquete reproducible, útil para construir sistemas de matching entre candidatos y vacantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 277.461.515 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (vi), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `xlm-roberta-base`, un encoder transformer multilingüe preentrenado con enmascaramiento de tokens sobre corpus en cien idiomas. Sobre esa base se ha realizado un ajuste fino para la tarea de clasificación de tokens (`token-classification`) con un esquema de 11 etiquetas en formato BIO que cubren las categorías `SKILL`, `TOOL`, `DEGREE`, `EXPERIENCE` y `CERTIFICATE`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de alineación como RLHF o DPO, ni detalles del procedimiento de ajuste (learning rate, épocas, tamaño de lote).

Como componente complementario, el repositorio incluye un índice FAISS `IndexFlatIP` (producto interior sobre vectores normalizados, equivalente a similitud coseno) con metadatos asociados, lo que sugiere que el pipeline completo combina la extracción de entidades con la recuperación de ofertas de empleo mediante embeddings. El archivo `optimal_label_thresholds.json` indica que se han calibrado umbrales de confianza por etiqueta para la fase de decodificación de entidades, una práctica habitual para equilibrar precisión y recall en NER de dominio específico.

## Capacidades

- Extracción de entidades nombradas en textos de reclutamiento con 11 etiquetas BIO en cinco categorías: `SKILL`, `TOOL`, `DEGREE`, `EXPERIENCE` y `CERTIFICATE`.
- Procesamiento bilingüe vietnamita-inglés, orientado a ofertas de empleo y currículos en ambos idiomas.
- Umbrales de decisión calibrados por etiqueta para ajustar la precisión y el recall de cada tipo de entidad.
- Recuperación vectorial de ofertas de empleo mediante el índice FAISS incluido en el repositorio.
- Soporte de análisis de brechas de competencias (skill gap) al comparar entidades extraídas de candidatos y vacantes.
- No se declara soporte de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Extracción estructurada de ofertas de empleo: el modelo identifica competencias, herramientas, titulaciones y años de experiencia en anuncios de vacantes, permitiendo convertir texto libre en campos indexables para bases de datos de reclutamiento.
- Análisis de brechas de competencias: comparando las entidades `SKILL` y `TOOL` extraídas de un currículo con las de una oferta, se puede generar un informe de habilidades faltantes para orientar la formación del candidato.
- Matching candidato-vacante: combinando las entidades extraídas con el índice FAISS `IndexFlatIP`, se pueden recuperar las ofertas más similares a un perfil y ordenarlas por similitud coseno.
- Construcción de taxonomías de habilidades: el etiquetado BIO permite agregar y normalizar competencias y herramientas a partir de grandes volúmenes de anuncios, útil para estudios de mercado laboral.
- Filtrado y enriquecimiento de currículos: extracción automática de titulaciones (`DEGREE`) y certificaciones (`CERTIFICATE`) para validar requisitos mínimos en procesos de selección.
- Búsqueda semántica en portales de empleo bilingües: el soporte vi/en permite indexar y consultar ofertas en vietnamita e inglés dentro del mismo pipeline.
- Detección de requisitos de experiencia: la etiqueta `EXPERIENCE` permite extraer años o niveles de experiencia exigidos y alimentar reglas de elegibilidad en sistemas ATS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (277,5 M de parámetros), más overhead de activaciones y tokenizador; en fp16/bf16 se reduce a unos 0,55 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para inferencia en precisión reducida; modelos como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionados para esta tarea.
- Cabe en GPU de consumo: sí, en tarjetas consumer con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) usando fp16 o cuantización de 8 bits.
- Opciones de despliegue: `transformers` con pipeline `token-classification`, servidores de inferencia tipo TGI o vLLM (aunque este último está más orientado a modelos generativos), exportación a ONNX Runtime para CPU y cuantización dinámica con `optimum`. Para el índice FAISS se requiere la librería `faiss-cpu` o `faiss-gpu`.
- Latencia y throughput estimados: no disponibles; al tratarse de un encoder de 277 M de parámetros, la inferencia por secuencia en GPU consumer suele situarse en el orden de milisegundos, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CareerCompass NER XLM-R | 277,5 M | No disponible | NER de reclutamiento + FAISS | vi, en | No disponible | Hugging Face |
| xlm-roberta-base | 278 M | 512 tokens (estándar XLM-R base) | Encoder multilingüe genérico | 100 idiomas | MIT | Hugging Face |
| bert-base-multilingual-cased | 178 M | 512 tokens | Encoder multilingüe genérico | 104 idiomas | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos base de referencia, ya que no se dispone de información sobre otros modelos NER especializados en reclutamiento con los que contrastar. CareerCompass se diferencia de `xlm-roberta-base` por el ajuste fino a etiquetas de dominio y por el paquete adicional de umbrales calibrados e índice FAISS, pero su cobertura lingüística declarada (vi, en) es mucho más reducida que la del modelo base.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible, por lo que no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor antes de desplegarlo en producción.
- El modelo solo declara soporte para vietnamita e inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- La longitud máxima de contexto no está documentada; al derivar de XLM-RoBERTa base, es previsible que herede el límite estándar de 512 tokens, pero no se confirma en la ficha.
- No hay benchmarks publicados, por lo que no se puede evaluar objetivamente su precisión frente a alternativas.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica que no ha sido validado por la comunidad.
- Riesgo de alucinación de entidades: como todo modelo NER, puede etiquetar incorrectamente fragmentos de texto o inventar límites de entidad; se recomienda validar con umbrales calibrados y revisión humana en dominios sensibles.
- El índice FAISS incluido está vinculado a un corpus concreto de ofertas de empleo no documentado; su utilidad fuera de ese corpus es limitada.
- Posibles sesgos derivados del dataset de ajuste fino, cuya composición no se detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeemoGyllenhaal/careercompass-ner-xlmr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/TeemoGyllenhaal/careercompass
- Modelo base XLM-RoBERTa: https://huggingface.co/xlm-roberta-base
