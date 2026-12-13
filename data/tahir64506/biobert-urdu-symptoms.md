# Tahir64506/biobert-urdu-symptoms

## Resumen

BioBERT Urdu Symptoms es un modelo de clasificación de texto derivado de BioBERT, ajustado por el usuario Tahir64506 para clasificar frases de síntomas en inglés dentro de 18 condiciones clínicas respiratorias y relacionadas. Forma parte de un proyecto de voz en urdu: el audio en urdu se transcribe y se traduce al inglés, y este modelo se encarga de mapear la frase resultante a una de las 18 categorías. El modelo tiene 108.324.114 parámetros y un repositorio de 0,4 GB en formato safetensors.

El modelo se presenta con la etiqueta de idioma "en" y pipeline de text-classification. A pesar del nombre, no procesa urdu directamente: la cadena de urdu se resuelve aguas arriba mediante ASR y traducción, y el clasificador opera solo sobre texto en inglés. Está pensado como componente de un sistema de triaje sintomático, no como herramienta diagnóstica.

La relevancia actual es limitada: se trata de un ajuste fino pequeño sobre datos sintéticos del dataset DDXPlus, sin licencia declarada y sin descargas ni interacciones en Hugging Face. Su interés es principalmente como ejemplo de pipeline multimodal (voz en urdu → texto en inglés → clasificación clínica) y por sus métricas reportadas en el conjunto de test de DDXPlus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BioBERT), transformer encoder |
| Parametros totales | 108.324.114 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (el pipeline completo incluye ASR y traduccion desde urdu) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un encoder BERT basado en BioBERT, con 108,3 millones de parámetros, ajustado para clasificación de secuencias en 18 clases. La model card no detalla hiperparámetros de entrenamiento, número de épocas, tasa de aprendizaje ni composición exacta del dataset más allá de indicar que las frases se generaron a partir de pacientes sintéticos del dataset DDXPlus (licencia CC BY 4.0). No se menciona uso de RLHF, DPO ni técnicas de alineación; es un ajuste supervisado estándar de clasificación.

Las 18 condiciones cubiertas son: URTI, Influenza, Pneumonia, Bronchitis, Viral pharyngitis, Acute laryngitis, Acute otitis media, Acute rhinosinusitis, Allergic sinusitis, Bronchospasm / acute asthma exacerbation, Acute COPD exacerbation / infection, Tuberculosis, GERD, Anemia, Panic attack, Cluster headache, Anaphylaxis y Whooping cough. El texto de entrenamiento es sintético y con plantillas, lo que constituye la principal limitación estructural del modelo.

## Capacidades

- Clasificación de texto en inglés en 18 condiciones clínicas predefinidas.
- Salida de etiqueta única (top-1) y probabilidades por clase, lo que permite calcular top-3.
- Integración en pipelines de voz: recibe la traducción al inglés de una transcripción en urdu.
- Compatible con text-embeddings-inference y endpoints de Hugging Face según los tags del repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene modo thinking, visión ni audio nativo.
- Capacidad multilingüe limitada al inglés en el clasificador; el urdu se gestiona fuera del modelo.

## Casos de uso

- Triaje sintomático en inglés: clasificar una frase como "I have fever, cough and chest pain" en una de las 18 condiciones para orientar la derivación, usando la probabilidad top-1 y top-3 como señal de confianza.
- Componente de un pipeline de voz en urdu: combinar ASR en urdu, traducción automática al inglés y este clasificador para construir un asistente de voz de síntomas; la model card reporta 62,00 % de top-1 y 82,67 % de top-3 en 150 clips sintéticos en ese escenario completo.
- Investigación sobre clasificación clínica con datos sintéticos: usar el modelo como línea base para comparar con clasificadores entrenados en datos reales y medir la brecha de dominio.
- Filtrado previo en sistemas de telemedicina: descartar o priorizar consultas según la condición detectada, siempre con revisión humana posterior.
- Generación de etiquetas auxiliares en datasets de síntomas: aplicar el clasificador a grandes volúmenes de frases en inglés para preetiquetar y luego revisar manualmente.
- Docencia y prototipado: demostrar el flujo completo de un sistema de clasificación clínica con transformers, text-embeddings-inference y endpoints, sin coste de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 94,39 % | DDXPlus test split (8.163 frases) |
| Macro-F1 | 94,54 % | DDXPlus test split (8.163 frases) |
| Top-3 accuracy | 99,29 % | DDXPlus test split (8.163 frases) |
| Top-1 accuracy (pipeline completo en urdu) | 62,00 % | 150 clips sintéticos |
| Top-3 accuracy (pipeline completo en urdu) | 82,67 % | 150 clips sintéticos |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB (108,3 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB.
- VRAM estimada en fp16: aproximadamente 0,22 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas para alto throughput: T4, L4, A10G, A100; el modelo es lo bastante pequeño para que la latencia esté dominada por el preprocesado y la red.
- Opciones de despliegue: transformers con pipeline de text-classification, text-embeddings-inference, endpoints de Hugging Face, ONNX Runtime y TorchServe.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioBERT Urdu Symptoms (este) | 108,3 M | no disponible | Clasificacion en 18 condiciones | no disponible | Hugging Face, 0 descargas |
| BioBERT base (dmis-lab/biobert-base-cased-v1.1) | 108,3 M | 512 tokens (BERT estándar) | Representaciones biomédicas, ajustable | Apache 2.0 | Hugging Face, ampliamente usado |
| ClinicalBERT (emilyalsentzer/Bio_ClinicalBERT) | 108,3 M | 512 tokens (BERT estándar) | Representaciones clínicas en inglés | MIT | Hugging Face, ampliamente usado |
| PubMedBERT (microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract) | 109,5 M | 512 tokens (BERT estándar) | Representaciones biomédicas | MIT | Hugging Face, ampliamente usado |

La comparación con los BERT biomédicos de referencia es aproximada: este modelo es un ajuste fino de clasificación, mientras que los otros son checkpoints base sin cabeza de clasificación específica para estas 18 condiciones.

## Limitaciones y advertencias

- El texto de entrenamiento es sintético y generado con plantillas a partir de DDXPlus; el rendimiento en habla real de pacientes será previsiblemente inferior, como sugiere la caída a 62,00 % de top-1 en el pipeline completo en urdu.
- Cualquier síntoma fuera de las 18 condiciones se fuerza a una de ellas: el modelo no tiene clase "otra" ni mecanismo de rechazo.
- No es un dispositivo médico ni sustituye el diagnóstico profesional; la propia model card lo advierte explícitamente.
- Licencia no declarada: no hay autorización explícita para uso comercial, lo que impide su adopción en producción sin aclaración del autor.
- El clasificador opera solo en inglés; el rendimiento en urdu depende de la calidad del ASR y de la traducción aguas arriba.
- Riesgo de alucinación de etiqueta: al ser un clasificador cerrado, siempre devuelve una de las 18 clases con una probabilidad, que puede ser alta incluso ante entradas irrelevantes.
- Sesgos potenciales derivados de la distribución sintética de DDXPlus, que no refleja necesariamente la prevalencia ni la presentación real de síntomas en poblaciones clínicas.
- Sin descargas ni validación externa conocida; no hay evidencia de uso en producción ni de evaluación por terceros.
- Contexto máximo no documentado; se asume el estándar de BERT (512 tokens), pero no está confirmado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tahir64506/biobert-urdu-symptoms
- Dataset DDXPlus: https://figshare.com/articles/dataset/DDXPlus_Dataset/20043374
- BioBERT (modelo base de referencia): https://huggingface.co/dmis-lab/biobert-base-cased-v1.1
- Documentación de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
