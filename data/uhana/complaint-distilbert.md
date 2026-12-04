# Uhana/complaint-distilbert

## Resumen

`complaint-distilbert` es un modelo de clasificación de texto en inglés desarrollado por Uhana Jyothi Chitti (organización Uhana) que enruta reclamaciones financieras de consumidores hacia una de seis colas de producto. Se trata de un fine-tuning de `distilbert-base-uncased` sobre un subconjunto equilibrado de 30.000 narrativas del Consumer Complaint Database de la CFPB (Consumer Financial Protection Bureau), con 21.000 ejemplos de entrenamiento, 4.500 de validación y 4.500 de test, repartidos de forma estratificada entre las seis clases.

El modelo resuelve un problema operativo concreto: la triage o enrutamiento automático de quejas hacia los equipos correctos (cuenta bancaria, tarjeta de crédito o prepago, informes de crédito, cobro de deudas, transferencias de dinero e hipotecas). Con 66.958.086 parámetros y un tamaño de repositorio de 0,5 GB, es un modelo compacto pensado para inferencia económica, no para generación de texto. La model card destaca explícitamente el soporte de explicabilidad mediante LIME en la demo interactiva, lo que resulta relevante para entornos regulados donde la decisión debe justificarse.

Su relevancia actual reside en que ofrece una línea base reproducible y ligera (DistilBERT, Apache 2.0) para una tarea de clasificación financiera real, con métricas publicadas y comparación frente a una línea base clásica de TF-IDF más regresión logística. No es un modelo generativo ni soporta tool calling: es un clasificador de secuencias de seis etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, DistilBERT (destilación de BERT), `DistilBertForSequenceClassification` |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens (`max_length` de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo DistilBERT, una versión destilada de BERT con 6 capas (frente a las 12 del original) y 66,9 millones de parámetros, sobre el que se añade una cabeza de clasificación de secuencias con 6 etiquetas de salida. Se parte de los pesos de `distilbert-base-uncased` y se realiza un fine-tuning supervisado estándar con `DistilBertForSequenceClassification`.

El entrenamiento usa el CFPB Consumer Complaint Database filtrado por narrativas de consumidor no vacías, con un split estratificado de 30.000 quejas (3.500 por clase en train, 750 por clase en validación y 750 por clase en test). Los hiperparámetros documentados son: `max_length=384`, optimizador AdamW con `lr=3e-5`, scheduler lineal con warmup y decay, 3 épocas, batch size 16 y precisión mixta fp16 sobre una NVIDIA T4. La elección de 384 tokens reduce la truncación del 33,6% (con 256 tokens) al 19,4%. No se documenta RLHF, DPO ni ningún otro ajuste por preferencias; es un fine-tuning supervisado puro. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal: la arquitectura es la estándar de DistilBERT.

## Capacidades

- Clasificación de texto multietiqueta cerrada en 6 clases: Bank account, Credit or prepaid card, Credit reporting, Debt collection, Money transfer y Mortgage.
- Enrutamiento (triage) de narrativas de quejas financieras de consumidor en inglés.
- Salida de probabilidades por clase mediante softmax sobre los logits, apta para umbrales de confianza y revisión humana.
- Explicabilidad local con LIME, según la model card, integrada en la demo interactiva del autor.
- Procesamiento de textos de hasta 384 tokens por muestra.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión, audio ni modo thinking.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Triage automático de quejas en un banco o fintech: el modelo clasifica cada narrativa entrante en una de las seis colas de producto, reduciendo el trabajo manual de enrutamiento antes de que un agente humano la revise.
- Priorización de la cola de cumplimiento normativo: al etiquetar automáticamente las quejas por producto, los equipos de compliance pueden agregar volúmenes por categoría y detectar picos (por ejemplo, en Credit reporting) con mayor rapidez.
- Filtrado previo en un pipeline de atención al cliente: las quejas que llegan por formulario web o correo se clasifican con el modelo y se derivan al equipo correspondiente, con la probabilidad de la clase como señal de confianza para derivar a revisión manual cuando sea baja.
- Análisis de tendencias sobre el CFPB: dado que el modelo se entrenó con las etiquetas del propio CFPB, sirve para etiquetar narrativas nuevas o históricas y construir series temporales por categoría de producto.
- Enrutamiento en un sistema de ticketing interno: integrado como microservicio de inferencia (por ejemplo, con Text Embeddings Inference o un endpoint de transformers), clasifica cada ticket en la cola adecuada con latencia baja gracias a sus 66,9 millones de parámetros.
- Auditoría y explicabilidad en entornos regulados: combinado con LIME, permite mostrar qué fragmentos del texto influyeron en la decisión de enrutamiento, lo que facilita la revisión por parte de equipos de riesgo y cumplimiento.
- Línea base para experimentación: sirve como referencia reproducible (métricas publicadas, licencia Apache 2.0) frente a la que comparar modelos más grandes o enfoques basados en LLM en la misma tarea.

## Benchmarks y rendimiento

Resultados publicados en la model card (macro-F1 y accuracy sobre el split de test del subconjunto CFPB de 30.000 quejas):

| Modelo | Val macro-F1 | Test macro-F1 | Test accuracy |
|---|---|---|---|
| TF-IDF + regresión logística (`C=4.0`) | 0.8357 | 0.8419 | 0.8418 |
| DistilBERT (`max_length=256`, `lr=3e-5`, 3 épocas) | 0.8421 | 0.8474 | 0.8473 |
| DistilBERT (`max_length=384`, `lr=3e-5`, 3 épocas) | 0.8475 | 0.8470 | 0.8469 |

La mejora frente a la línea base TF-IDF es modesta (en torno a 0,5 puntos de macro-F1 en test). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo y no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 270 MB solo para pesos (66,9 millones de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica, menos de 1 GB.
- En fp16: alrededor de 135 MB para los pesos, más overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una NVIDIA T4. Funciona también en CPU para volúmenes moderados.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series antiguas), GTX 10xx en adelante, y en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el repo está marcado como compatible con endpoints), ONNX Runtime si se exporta, y servicios de inferencia gestionados que acepten modelos de transformers. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la latencia por muestra es del orden de milisegundos en GPU T4 o superior, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Uhana/complaint-distilbert` | 66,9 M | 384 tokens | Clasificación 6 clases CFPB | Apache 2.0 | Hugging Face (31 descargas) |
| `distilbert-base-uncased` (base) | 66,9 M | 512 tokens | Modelo base, sin cabeza de clasificación específica | Apache 2.0 | Hugging Face, ampliamente usado |
| TF-IDF + regresión logística (línea base del autor) | no aplica (bolsa de palabras) | no aplica | Clasificación 6 clases CFPB | no aplica | Reproducible con scikit-learn |
| `bert-base-uncased` fine-tuned | 110 M | 512 tokens | Clasificación de secuencias | Apache 2.0 | Hugging Face |

La comparación con `bert-base-uncased` fine-tuned en la misma tarea no está disponible en la información proporcionada; el autor solo compara con TF-IDF y con su propia variante a 256 tokens. No se dispone de comparativas con otros modelos específicos de quejas CFPB.

## Limitaciones y advertencias

- Solo inglés: no soporta narrativas en otros idiomas, lo que limita su uso en mercados no anglófonos.
- Dominio estrecho: entrenado exclusivamente con quejas financieras de consumidor del CFPB; el rendimiento fuera de ese dominio (otros sectores, otros registros) no está evaluado.
- Truncación: con `max_length=384`, el 19,4% de las narrativas se truncan durante el entrenamiento, lo que puede degradar la clasificación de quejas muy largas.
- Riesgo de sesgo: el dataset CFPB refleja los patrones de presentación de quejas de la población que usa ese canal, no la distribución real de problemas financieros; el modelo puede heredar esos sesgos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza; se recomienda umbral de confianza y revisión humana.
- Métricas modestas: la macro-F1 en test (0,8470) es solo ligeramente superior a una línea base TF-IDF (0,8419), por lo que la ganancia frente a métodos clásicos es limitada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni documenta evaluación fuera del split de test.
- Enlaces incompletos en la model card: la demo de Streamlit figura como `YOUR-APP-NAME.streamlit.app` y el `model_id` del ejemplo como `YOUR-HF-USERNAME/complaint-distilbert`, por lo que no son URLs funcionales.
- Sin datos de cuantización ni de despliegue en llama.cpp/Ollama; el soporte GGUF no está documentado.
- Número de descargas muy bajo (31) y ningún like en el momento de la consulta: ecosistema de validación externa prácticamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Uhana/complaint-distilbert
- Repositorio GitHub: https://github.com/Uhana-USD/complaint-triage
- Demo interactiva (Streamlit, URL no funcional en la model card): https://YOUR-APP-NAME.streamlit.app
- Dataset de origen: CFPB Consumer Complaint Database (referenciado como `cfpb` en los tags y metadatos del modelo)
- Modelo base: https://huggingface.co/distilbert-base-uncased
