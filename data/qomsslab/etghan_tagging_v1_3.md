# QomSSLab/etghan_tagging_v1_3

## Resumen

`etghan_tagging_v1_3` es un modelo de etiquetado de tokens (token classification) desarrollado por QomSSLab, obtenido mediante ajuste fino del modelo multilingüe FacebookAI/xlm-roberta-large. Su tarea principal es el reconocimiento y clasificación de entidades o etiquetas dentro de texto en persa (fa), tal como indican los metadatos del repositorio. Con 558.867.482 parámetros, se enmarca dentro de la categoría de modelos encoder grandes basados en la arquitectura XLM-RoBERTa.

El modelo se distribuye en formato safetensors y es compatible con la librería transformers y con endpoints de Hugging Face. Su relevancia actual es limitada pero específica: cubre una necesidad concreta de procesamiento de lenguaje natural en persa, un idioma con menos recursos que el inglés, donde los modelos de etiquetado de alta calidad siguen siendo escasos. El acceso al repositorio está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

El número de descargas (25) y de likes (0) sugiere un modelo reciente o de nicho, probablemente en fase temprana de adopción o de validación interna por parte del laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) |
| Parametros totales | 558.867.482 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (XLM-RoBERTa-large admite hasta 512 tokens, pero no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización posible con herramientas externas) |
| Idiomas soportados | Persa (fa) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa-large, un transformer encoder multilingüe preentrenado con enmascaramiento de tokens sobre datos de 100 idiomas. Sobre esa base, QomSSLab ha realizado un ajuste fino para la tarea de token classification (etiquetado a nivel de token), lo que implica una cabeza de clasificación superpuesta a las representaciones contextuales del encoder. Los metadatos indican `base_model:finetune:FacebookAI/xlm-roberta-large`, lo que confirma el proceso de fine-tuning.

No se dispone de información sobre el conjunto de datos de ajuste, el número de tokens utilizados, la composición del corpus, ni si se aplicaron técnicas de regularización o validación cruzada. Tampoco hay datos sobre si se empleó alguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). El tamaño del repositorio (9,0 GB) es superior al de los pesos del modelo, lo que probablemente incluye checkpoints intermedios, optimizador u otros artefactos de entrenamiento.

## Capacidades

- Etiquetado de tokens en texto persa: clasificación de entidades nombradas o etiquetas secuenciales a nivel de token.
- Procesamiento de lenguaje natural en persa (fa), con la cobertura multilingüe heredada del encoder XLM-RoBERTa.
- Integración con la librería transformers mediante la tarea `token-classification`.
- Compatibilidad con endpoints de Hugging Face (endpoints_compatible).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, modo thinking ni audio.
- No se documenta soporte multilingüe más allá del persa, aunque el encoder subyacente es multilingüe.

## Casos de uso

- Extracción de entidades nombradas en textos persas: el modelo puede etiquetar personas, organizaciones, lugares o cualquier categoría definida en la cabeza de clasificación, aplicable a pipelines de indexación y búsqueda en corpus en persa.
- Anonimización de documentos: al identificar entidades sensibles en textos persas, puede integrarse en flujos de redacción previa a la publicación o al análisis.
- Procesamiento de documentos legales o administrativos en persa: segmentación y clasificación de campos relevantes en formularios, contratos o expedientes.
- Alimentación de sistemas de búsqueda semántica: las etiquetas generadas a nivel de token pueden enriquecer índices invertidos o bases de datos vectoriales para recuperación de información en persa.
- Análisis de redes sociales en persa: detección de menciones, ubicaciones y organizaciones en publicaciones para monitorización de opinión o estudios de contenido.
- Preprocesamiento para pipelines de traducción automática: el etiquetado de entidades puede servir como paso previo para preservar nombres propios durante la traducción persa a otros idiomas.
- Clasificación de secuencias en entornos de investigación: como baseline o componente en experimentos de NLP para persa donde se requiera un encoder ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia orientativa para un encoder de 558 M de parámetros en FP32, se requerirían aproximadamente 2,2 GB solo para pesos, más memoria para activaciones y batch; en FP16 rondaría 1,1 GB de pesos. Estas cifras son estimaciones generales y no provienen de la información proporcionada.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en GPUs consumer como RTX 3090, RTX 4090 o superiores, así como en A100, H100 o L4 para despliegues en servidor.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM según la cuantización y el tamaño de batch, aunque no se confirma en la ficha.
- Opciones de despliegue: transformers (nativo), endpoints de Hugging Face (endpoints_compatible). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QomSSLab/etghan_tagging_v1_3 | 558,9 M | No disponible | Token classification (fa) | No disponible | Gated en Hugging Face |
| FacebookAI/xlm-roberta-large | 558,9 M | 512 tokens | Modelo base multilingüe | MIT (según ficha del modelo base) | Público en Hugging Face |
| Otros modelos de NER en persa | No disponible | No disponible | Token classification | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de información sobre alternativas específicas de etiquetado de tokens en persa en la documentación proporcionada. El modelo comparte arquitectura y tamaño con XLM-RoBERTa-large, diferenciándose únicamente por el ajuste fino para la tarea y el idioma.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al estar ajustado sobre datos no documentados, no se pueden evaluar sesgos de dominio, género o etnia.
- Riesgo de alucinación: en tareas de token classification el riesgo de "alucinación" es menor que en generación, pero puede producir etiquetas incorrectas o falsos positivos en entidades ambiguas.
- Limitaciones de contexto o idioma: el modelo está orientado al persa (fa); su rendimiento en otros idiomas no está documentado. La longitud máxima de contexto no se especifica, aunque el encoder base admite 512 tokens.
- Restricciones de licencia: la licencia no está disponible en la ficha, lo que impide confirmar si el uso comercial está permitido. Además, el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: el número reducido de descargas (25) y la ausencia de benchmarks publicados aconsejan validar el modelo con datos propios antes de desplegarlo. El tamaño del repositorio (9,0 GB) puede indicar artefactos adicionales no necesarios para inferencia.
- No se documentan mecanismos de tool calling, agentes ni modo thinking, por lo que no es adecuado para flujos que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/QomSSLab/etghan_tagging_v1_3
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
