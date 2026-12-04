# veripazari/xlm-roberta-base-turkish-ner

## Resumen

El modelo `veripazari/xlm-roberta-base-turkish-ner` es un ajuste fino (fine-tuning) de XLM-RoBERTa base para la tarea de reconocimiento de entidades nombradas (NER) en turco. Lo desarrolló originalmente el usuario akdeniz27 y la plataforma VeriPazarı lo ha reempaquetado y archivado con documentación en turco para preservar el recurso. Se trata de un modelo encoder-only de 277 millones de parámetros, con licencia MIT y un tamaño de repositorio de 2,2 GB, diseñado exclusivamente para etiquetar tokens en textos en turco.

La tarea que resuelve es la clasificación de tokens en tres tipos de entidad: persona (PER), organización (ORG) y localización (LOC), usando el esquema BIO (`O`, `B-PER`, `I-PER`, `B-ORG`, `I-ORG`, `B-LOC`, `I-LOC`). Es relevante porque el turco es una lengua aglutinante y de recursos medios en PLN, y los modelos NER específicos para turco de calidad siguen siendo escasos. El modelo se entrenó sobre una versión revisada del corpus NER turco publicado por stefan-it.

Arquitectura transformer encoder (XLM-RoBERTa base) con 277.458.953 parámetros, ventana de entrada de 512 tokens y cabecera de clasificación de tokens de 7 etiquetas. Reporta métricas de referencia: accuracy 0,9919, F1 0,9492, precisión 0,9407 y recall 0,9578.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabecera de token classification |
| Parametros totales | 277.458.953 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y pytorch; no se documentan GGUF ni ONNX) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, pytorch (bin) |

## Arquitectura y entrenamiento

El modelo parte de `xlm-roberta-base`, un transformer encoder multilingüe basado en RoBERTa con vocabulario SentencePiece, y se ajusta con una cabeza de clasificación de tokens (`AutoModelForTokenClassification`) para 7 etiquetas BIO. El ajuste se realizó sobre una versión revisada del corpus NER turco de stefan-it (`nerdata.txt`), con los siguientes hiperparámetros documentados: `batch_size = 8`, `max_length = 512`, `learning_rate = 2e-5`, `num_train_epochs = 2` y `weight_decay = 0.01`.

No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplica en un modelo encoder de clasificación). No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; es un ajuste fino estándar de clasificación de tokens.

## Capacidades

- Reconocimiento de entidades nombradas en turco con tres tipos: persona (PER), organización (ORG) y localización (LOC).
- Etiquetado a nivel de token con esquema BIO y agregación de entidades mediante `aggregation_strategy="simple"` en el pipeline `ner` de Transformers.
- Procesamiento de textos de hasta 512 tokens por pasada.
- No soporta generación de texto, razonamiento, código ni matemáticas: es un modelo encoder de clasificación.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al turco en la práctica, aunque el backbone XLM-RoBERTa es multilingüe.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Extracción de entidades en noticias turcas: dado un artículo de hasta 512 tokens, el modelo identifica personas, organizaciones y lugares mencionados, útil para indexación y motores de búsqueda internos.
- Anonimización de datos personales (PII): se puede usar para localizar nombres de persona (PER) en textos turcos antes de almacenarlos o compartirlos, como paso previo a su enmascaramiento.
- Enriquecimiento de bases de datos documentales: procesar lotes de documentos turcos para poblar tablas de entidades (empresas, ubicaciones) y facilitar consultas estructuradas.
- Análisis de redes de actores en textos periodísticos o informes: extraer organizaciones y personas para construir grafos de co-ocurrencia y detectar relaciones.
- Preprocesamiento para pipelines de RAG en turco: etiquetar entidades en los documentos antes de la indexación para permitir filtros por entidad en la recuperación.
- Moderación y compliance: detectar menciones de organizaciones o localizaciones en contenido generado por usuarios para aplicar reglas de negocio o revisión manual.
- Etiquetado asistido en anotación humana: usar las predicciones como pre-anotación para acelerar la creación de corpus NER turcos adicionales.

## Benchmarks y rendimiento

Resultados de referencia publicados en la model card (sobre el conjunto de evaluación del autor; no se especifica el split exacto):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9919 |
| F1 | 0,9492 |
| Precision | 0,9407 |
| Recall | 0,9578 |

No se han publicado resultados comparativos con otros modelos NER turcos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (277 M parámetros × 4 bytes), más overhead de activaciones; en la práctica cabe en GPUs consumer de 4 GB o más.
- En fp16: aproximadamente 0,55 GB de pesos, holgado en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090).
- GPU recomendadas para producción de alto throughput: A100, H100, L4 o T4; para desarrollo y lotes pequeños, RTX 3060/4090 son suficientes.
- Cabe en CPU para inferencia de baja concurrencia, aunque con mayor latencia.
- Opciones de despliegue: `transformers` con pipeline `ner`, `text-classification`/`token-classification` en TGI, ONNX Runtime si se exporta, y servidores de inferencia tipo FastAPI con batching. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/xlm-roberta-base-turkish-ner | 277 M | 512 | NER turco (PER/ORG/LOC) | MIT | Hugging Face |
| akdeniz27/xlm-roberta-base-turkish-ner (original) | 277 M | 512 | NER turco (PER/ORG/LOC) | MIT | Hugging Face |
| xlm-roberta-base (base sin ajustar) | 278 M | 512 | Representaciones multilingües | MIT | Hugging Face |
| Modelos NER turcos alternativos | no disponible | no disponible | NER turco | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo reconoce tres tipos de entidad (PER, ORG, LOC); no cubre MISC, fechas, cantidades ni otras categorías habituales en NER.
- Entrenado exclusivamente en turco; su uso en otros idiomas no está validado y probablemente degrade.
- Ventana máxima de 512 tokens: textos más largos requieren fragmentación, con riesgo de perder entidades en los límites.
- Riesgo de alucinación bajo en sentido generativo (no genera texto), pero puede producir falsos positivos y negativos en la clasificación de tokens.
- No se documentan sesgos específicos del corpus de entrenamiento; al ser un corpus NER de origen no especificado, puede heredar sesgos de dominio y de anotación.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar los avisos de copyright y la atribución al autor original (akdeniz27) y a la plataforma que lo reempaquetó.
- Es un reempaquetado: el repositorio `veripazari` archiva el modelo original de `akdeniz27`; para producción conviene verificar que los pesos y la tokenizadora son idénticos al original.
- No se documentan métricas por tipo de entidad ni por dominio, por lo que el rendimiento en dominios distintos al de entrenamiento es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/xlm-roberta-base-turkish-ner
- Modelo original: https://huggingface.co/akdeniz27/xlm-roberta-base-turkish-ner
- Corpus NER turco de referencia: https://github.com/stefan-it/turkish-bert/files/4558187/nerdata.txt
- Documentación del pipeline de token classification de Transformers: https://huggingface.co/transformers/_modules/transformers/pipelines/token_classification.html
- Plataforma que reempaqueta el modelo: https://veripazari.com.tr
