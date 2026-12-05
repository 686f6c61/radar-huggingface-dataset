# tadiecool29/STL-amroberta-sentiment-UnNorm

## Resumen

STL-amroberta-sentiment-UnNorm es un modelo de clasificación de sentimiento obtenido mediante fine-tuning del modelo base uhhlt/am-roberta, un RoBERTa adaptado al amhárico por el grupo UHH-LT de la Universidad de Hamburgo. Lo publica el usuario tadiecool29 en Hugging Face y está pensado para tareas de análisis de sentimiento en amhárico, un idioma de bajos recursos para el que existen pocos modelos ajustados y menos aún con pesos abiertos.

El modelo tiene 442.877.187 parámetros (aproximadamente 443 millones), lo que coincide con la arquitectura RoBERTa-base, y se distribuye en formato safetensors con un tamaño de repositorio de 1,8 GB. La licencia es MIT, lo que permite uso comercial sin restricciones significativas, y es compatible con endpoints de Hugging Face.

La relevancia de esta ficha es limitada pero concreta: se trata de un checkpoint de investigación generado automáticamente con Trainer, sin model card detallada ni benchmarks publicados más allá de las métricas de validación internas. Su interés radica en ser uno de los pocos artefactos abiertos de clasificación de sentimiento en amhárico y en servir como punto de partida para quien necesite un clasificador de sentimiento en ese idioma, siempre con las cautelas propias de un modelo sin documentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base, fine-tuning de uhhlt/am-roberta) |
| Parámetros totales | 442.877.187 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/fp16; admite cuantización estándar vía transformers/bitsandbytes) |
| Idiomas soportados | amhárico (presumible por el modelo base; no declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de uhhlt/am-roberta, que a su vez es un RoBERTa-base adaptado al amhárico. La arquitectura es un transformer encoder de tipo RoBERTa con 443 millones de parámetros, cabeza de clasificación de sentimiento y tokenizador heredado del modelo base. El fine-tuning se realizó con la librería Transformers 5.24.0 sobre PyTorch 2.14.1, usando el Trainer de Hugging Face con precisión mixta nativa (AMP).

Los hiperparámetros declarados son: learning rate de 1e-05, batch de entrenamiento de 16, batch de evaluación de 32, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con 300 pasos de warmup y 10 épocas. El dataset de entrenamiento no está especificado en la model card ("unknown dataset"). No se documenta el número de tokens, la composición del corpus ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de clasificación. La pérdida de validación aumenta a partir de la época 3 (0,7422) hasta 1,0660 en la época 7, mientras que el F1 se estabiliza alrededor de 0,67, lo que sugiere sobreajuste a partir de las primeras épocas.

## Capacidades

- Clasificación de sentimiento (presumiblemente binaria o multiclase, no especificado) sobre texto en amhárico.
- Generación de etiquetas de sentimiento con probabilidades asociadas mediante la cabeza de clasificación.
- Ajuste fino adicional sobre el checkpoint para nuevas tareas de clasificación en amhárico.
- No soporta tool calling ni function calling (es un modelo encoder de clasificación, no un modelo generativo con instrucciones).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al amhárico y, en menor medida, a idiomas relacionados por transferencia del modelo base.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de opiniones en redes sociales en amhárico: el modelo puede clasificar publicaciones y comentarios como positivos o negativos, aprovechando el ajuste específico sobre el dominio del sentimiento en ese idioma.
- Monitorización de reputación de marca en medios amháricos: integrado en un pipeline de scraping y clasificación por lotes, permite agregar el tono de las menciones de una empresa en prensa y foros.
- Moderación de contenido y detección de toxicidad indirecta: como señal auxiliar de polaridad en sistemas de moderación que ya operen en amhárico, complementando clasificadores de toxicidad específicos.
- Investigación en PLN de bajos recursos: sirve como baseline reproducible para experimentos de clasificación de sentimiento en amhárico, dado que el checkpoint y los hiperparámetros están publicados.
- Enriquecimiento de datasets: etiquetado automático de grandes volúmenes de texto amhárico para construir corpus de sentimiento que luego se revisen manualmente.
- Análisis de encuestas y feedback de usuarios: clasificación de respuestas abiertas en amhárico para obtener métricas de satisfacción agregadas en productos o servicios desplegados en Etiopía.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas de validación declaradas por el autor durante el entrenamiento. No hay comparación con otros modelos ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K no aplican a un clasificador).

| Época | Pérdida validación | Precisión | Recall | F1 | Exactitud |
|---|---|---|---|---|---|
| 1 | 0,7255 | 0,6542 | 0,6575 | 0,6504 | 0,6633 |
| 2 | 0,7252 | 0,6741 | 0,6693 | 0,6673 | 0,6708 |
| 3 | 0,7422 | 0,6803 | 0,6748 | 0,6731 | 0,6771 |
| 4 | 0,8101 | 0,6912 | 0,6847 | 0,6865 | 0,6908 |
| 5 | 0,8850 | 0,6792 | 0,6808 | 0,6784 | 0,6858 |
| 6 | 0,9748 | 0,6763 | 0,6762 | 0,6750 | 0,6808 |
| 7 | 1,0660 | 0,6750 | 0,6712 | 0,6724 | 0,6771 |

El mejor F1 se alcanza en la época 4 (0,6865), con una exactitud de 0,6908. El checkpoint publicado parece corresponder a la época 7 (loss 1,0660, F1 0,6724), lo que implica que no se seleccionó el mejor checkpoint por F1.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,8 GB de pesos más overhead de activaciones; en la práctica cabe en cualquier GPU con 4 GB o más.
- VRAM estimada en fp16: alrededor de 0,9 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes se recomienda A100 o H100 por throughput.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con pipeline de text-classification, Text Generation Inference (TGI) no aplica por ser encoder, vLLM no soporta encoders de clasificación de forma nativa, llama.cpp no aplica (no hay GGUF publicado); ONNX Runtime y TorchScript son alternativas viables.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (443 M de parámetros) se espera un throughput alto en GPU, del orden de miles de secuencias por segundo en A100 con lotes grandes, aunque no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STL-amroberta-sentiment-UnNorm | 443 M | no disponible | Sentimiento en amhárico | MIT | Hugging Face |
| uhhlt/am-roberta | 443 M | no disponible | Modelo base en amhárico | no disponible | Hugging Face |
| XLM-RoBERTa-base | 278 M | 512 tokens | Multilingüe, fine-tuning | MIT | Hugging Face |
| AfroXLMR-base | 278 M | 512 tokens | Multilingüe africano, fine-tuning | MIT | Hugging Face |

La comparación es aproximada: no hay benchmarks comunes publicados para estos modelos en amhárico, por lo que no se puede afirmar superioridad de ninguno. AfroXLMR y XLM-RoBERTa son alternativas más documentadas y con mayor soporte de la comunidad para fine-tuning en idiomas africanos, aunque con menos parámetros.

## Limitaciones y advertencias

- Model card generada automáticamente y sin completar: no se especifica el dataset de entrenamiento, el esquema de etiquetas ni el idioma exacto.
- Riesgo de sobreajuste: la pérdida de validación aumenta desde la época 3 y el checkpoint publicado no es el de mejor F1.
- Métricas modestas: F1 de 0,6724 y exactitud de 0,6771 en validación, lejos de lo que se consideraría un clasificador robusto para producción.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no se puede evaluar el sesgo demográfico, político o dialectal del modelo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos fuera de dominio.
- Cobertura lingüística limitada: el amhárico tiene variación dialectal y el modelo base no documenta su cobertura; el rendimiento en variedades no estándar es incierto.
- Licencia MIT permite uso comercial, pero la ausencia de documentación sobre la procedencia de los datos de entrenamiento impide garantizar el cumplimiento de derechos de autor de terceros.
- No apto como único componente en sistemas de decisión automatizada de alto riesgo sin validación adicional y revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadiecool29/STL-amroberta-sentiment-UnNorm
- Modelo base uhhlt/am-roberta: https://huggingface.co/uhhlt/am-roberta
