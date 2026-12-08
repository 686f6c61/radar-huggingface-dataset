# watermelonlalala/nusabert-text-only-s2

## Resumen

nusabert-text-only-s2 es un modelo de clasificación de texto multietiqueta (multi_label_classification) obtenido mediante fine-tuning de LazarusNLP/NusaBERT-base, un encoder BERT preentrenado en indonesio. Lo publica el usuario watermelonlalala en Hugging Face y su propósito es detectar cinco categorías de contenido tóxico en textos en indonesio: insultos, ataques a la identidad, amenazas e incitación a la violencia, obscenidad y contenido sexualmente explícito.

El modelo resuelve un problema concreto de moderación de contenido en una lengua con menos recursos que el inglés: clasificar un mismo texto en varias categorías de toxicidad de forma simultánea, en lugar de asignar una única etiqueta. Se apoya en la base NusaBERT, un BERT de aproximadamente 110 millones de parámetros adaptado al indonesio, lo que permite desplegarlo en hardware modesto.

Es relevante para equipos que construyen sistemas de moderación o análisis de discurso en indonesio y necesitan un clasificador ligero, con formato safetensors y compatible con transformers y text-embeddings-inference. La información pública es escasa: no se detallan datos de entrenamiento, métricas ni licencia, por lo que debe evaluarse con cautela antes de un uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base) |
| Parametros totales | 110.645.765 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de NusaBERT-base; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto multietiqueta |
| Etiquetas | insults, identity_attack, threat_incitement_to_violence, profanity_obscenity, sexually_explicit |
| Modelo base | LazarusNLP/NusaBERT-base |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |
| Descargas | 49 |
| Fecha de creacion | 2026-11-12 |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT base, heredado de LazarusNLP/NusaBERT-base, con una cabeza de clasificación de secuencias configurada para clasificación multietiqueta (probablemente una capa lineal con activación sigmoide sobre las cinco etiquetas). El modelo cuenta con 110.645.765 parámetros, coherente con un BERT base.

Según la model card, el fine-tuning se realizó buscando hiperparámetros con Optuna, lo que sugiere un proceso de optimización automática de la configuración de entrenamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF/DPO (poco habituales en clasificadores) ni detalles sobre el preprocesamiento exacto más allá de la recomendación de aplicar lowercase y normalización de emojis, menciones y URLs. No se documentan innovaciones técnicas adicionales.

## Capacidades

- Clasificación de texto multietiqueta en indonesio sobre cinco categorías de toxicidad: insults, identity_attack, threat_incitement_to_violence, profanity_obscenity y sexually_explicit.
- Asignación simultánea de varias etiquetas a un mismo texto, adecuada para contenido que combina, por ejemplo, insulto y obscenidad.
- Inferencia ligera y rápida propia de un encoder BERT base, apta para grandes volúmenes de texto.
- Integración con el ecosistema transformers mediante AutoTokenizer y AutoModelForSequenceClassification.
- Compatibilidad declarada con text-embeddings-inference y endpoints_compatible, lo que facilita su despliegue como servicio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al indonesio según la etiqueta de idioma declarada.

## Casos de uso

- Moderación de comentarios en plataformas de redes sociales en indonesio: el modelo etiqueta cada comentario con las cinco categorías de toxicidad, permitiendo priorizar revisiones humanas sobre los casos marcados como amenaza o ataque a la identidad.
- Filtrado previo en foros y comunidades online: se ejecuta sobre cada publicación entrante para bloquear o marcar contenido obsceno o sexualmente explícito antes de su publicación, aprovechando su bajo coste computacional.
- Análisis de discurso de odio en investigación social: permite cuantificar la prevalencia de ataques a la identidad y amenazas en corpus de texto indonesio de forma automatizada.
- Monitorización de canales de atención al cliente: clasifica mensajes de usuarios que contienen insultos o lenguaje obsceno para derivarlos a protocolos específicos o a agentes con formación adecuada.
- Enriquecimiento de datasets para entrenar otros modelos: las predicciones multietiqueta sirven como etiquetado preliminar de grandes corpus que después se revisan manualmente.
- Sistemas de alerta temprana en comunidades de moderación comunitaria: detecta incitación a la violencia para escalar el contenido a revisión urgente, dado que el modelo distingue esa etiqueta de las demás.
- Pipeline de análisis de contenido en tiempo casi real: al ser un BERT base de 110 millones de parámetros, puede desplegarse con text-embeddings-inference o endpoints compatibles y procesar lotes de textos con latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,45 GB solo para pesos, más memoria para activaciones y tokenización; en la práctica, menos de 2 GB para lotes pequeños.
- En fp16/bf16: alrededor de 0,25 GB para los pesos, con un consumo total inferior a 1 GB en inferencia por lotes.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; también tarjetas de datacenter como A100 o H100 para alto throughput por lotes.
- Cabe en GPU consumer y también en CPU para volúmenes moderados, dado su tamaño reducido.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference (soporte declarado en los tags) y endpoints compatibles; no se confirma soporte de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; por su tamaño, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nusabert-text-only-s2 | 110.645.765 | no disponible | Clasificación multietiqueta de toxicidad (indonesio) | no disponible | Hugging Face |
| LazarusNLP/NusaBERT-base | no disponible en la información | no disponible | Encoder base (indonesio) | no disponible | Hugging Face |
| Modelos de toxicidad multilingües tipo XLM-R base | no disponible en la información | no disponible | Clasificación de toxicidad | varía según modelo | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; la única referencia directa es el modelo base NusaBERT, del que este modelo hereda la arquitectura.

## Limitaciones y advertencias

- No se documenta la licencia, por lo que el uso comercial no está garantizado y requiere contactar con el autor o revisar el repositorio.
- No se publican métricas de evaluación (F1, precisión, recall) ni detalles del dataset de entrenamiento, lo que impide valorar su calidad de forma objetiva.
- Riesgo de alucinación y falsos positivos/negativos inherente a cualquier clasificador de toxicidad; las etiquetas son predicciones probabilísticas y no verdades absolutas.
- Sesgos potenciales derivados de la composición del dataset de fine-tuning, que no se describe; puede sobrerrepresentar ciertos registros lingüísticos o variedades del indonesio.
- Limitación idiomática: solo declara indonesio; su rendimiento en malayo, indonesio coloquial mezclado con inglés u otros idiomas no está verificado.
- Requiere replicar el preprocesamiento de entrenamiento (lowercase, normalización de emojis, menciones y URLs) para obtener predicciones consistentes, según advierte la model card.
- El modelo tiene pocas descargas y ningún like, lo que sugiere escasa validación por parte de la comunidad.
- La fecha de creación indicada (2026-11-12) es posterior a la fecha actual, lo que conviene verificar en el repositorio original.
- Es un clasificador, no un modelo generativo: no debe emplearse para tareas de generación, razonamiento o diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/watermelonlalala/nusabert-text-only-s2
- Modelo base NusaBERT: https://huggingface.co/LazarusNLP/NusaBERT-base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
