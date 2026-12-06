# Sristi101/banglabert-text-jepa-fake-news

## Resumen

banglabert-text-jepa-fake-news es un modelo de clasificación de texto en bengalí especializado en la detección de noticias falsas (fake news). Lo desarrolla el usuario Sristi101 y se construye mediante fine-tuning del backbone csebuetnlp/banglabert (110,027M de parámetros) aplicando una adaptación de Text-JEPA (Joint-Embedding Predictive Architecture), una arquitectura de aprendizaje autosupervisado en el espacio latente que separa el aprendizaje de representaciones semánticas (etapa 1) del entrenamiento supervisado del clasificador (etapa 2).

El modelo resuelve un problema binario: clasificar un texto en bengalí como real (etiqueta 0) o falso (etiqueta 1). Su relevancia radica en que aborda la detección de desinformación en un idioma con recursos limitados como el bengalí, con un rendimiento declarado del 97,42 % de accuracy y 0,9911 de ROC-AUC sobre un split de test balanceado de 800 muestras.

Con 110,323M de parámetros activos en inferencia, un peso de 420,85 MB en FP16 y una latencia de 13,42 ms por muestra en una NVIDIA Tesla T4, el modelo está pensado para triaje automatizado y apoyo a la decisión con intervención humana. La licencia es Apache 2.0 y los pesos se distribuyen en formato PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Text-JEPA (Joint-Embedding Predictive Architecture) sobre backbone BERT (csebuetnlp/banglabert) |
| Parametros totales | 110,027M (backbone) + 0,296M (cabeza clasificadora); 110,323M activos en inferencia |
| Parametros activos | 110,323M (solo el context encoder y la cabeza de clasificación están activos en inferencia) |
| Longitud de contexto | 256 tokens (max_length usado en entrenamiento e inferencia) |
| Tipos de cuantizacion | FP16 (torch.float16 con AMP); no se documentan otras cuantizaciones |
| Idiomas soportados | Bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint de 420,93 MB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Text-JEPA de dos etapas. En la etapa 1 (representación JEPA) se aprende una representación semántica autosupervisada en el espacio latente: un context encoder (el backbone banglabert, 110,027M de parámetros) y un target encoder congelado del mismo tamaño, junto con un predictor head de 0,592M de parámetros. En la etapa 2 se entrena una cabeza de clasificación ligera de 0,296M de parámetros sobre las representaciones aprendidas. En inferencia solo permanecen activos el context encoder y la cabeza clasificadora, lo que resulta en 110,323M de parámetros activos.

El entrenamiento se realiza sobre el dataset BanglaFakeNews2025 (DOI: 10.17632/c6hf7g5f3t.3) para clasificación binaria. La etapa 1 tarda de media 147,39 s con un pico de VRAM de 4618,5 MB, y la etapa 2 tarda 157,36 s con 3843,1 MB de pico, medidos en una Tesla T4. El modelo usa precisión FP16 (AMP) y una longitud máxima de secuencia de 256 tokens. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Clasificación binaria de texto en bengalí: distingue entre noticias reales (etiqueta 0) y falsas (etiqueta 1).
- Detección de desinformación en bengalí con alta especificidad (99,5 % sobre la clase Real en el seed 2025).
- Calibración de probabilidades: ECE de 0,0149 y Brier score de 0,0247, lo que permite usar las probabilidades de salida en umbrales de decisión.
- Inferencia eficiente: 13,42 ms por muestra en T4 y throughput de 225,8 muestras/s con batch de 32.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking; es un clasificador de texto puro.
- Capacidad multilingüe limitada al bengalí; no se documenta soporte para otros idiomas.

## Casos de uso

- Triaje automatizado de noticias en redacciones: el modelo clasifica titulares y cuerpos de noticia en bengalí con 13,42 ms de latencia por muestra, lo que permite procesar flujos de entrada en tiempo casi real y derivar solo los casos dudosos a revisión humana.
- Monitorización de desinformación en redes sociales: con un throughput de 225,8 muestras/s en batch de 32 sobre T4, puede puntuar grandes volúmenes de publicaciones bengalíes y priorizar las que superen un umbral de probabilidad de fake.
- Apoyo a la decisión con intervención humana: las probabilidades calibradas (ECE 0,0149) permiten fijar umbrales operativos y presentar al analista una puntuación de riesgo fiable en lugar de una etiqueta binaria opaca.
- Investigación en PLN de bajos recursos: sirve como baseline reproducible para experimentos de detección de fake news en bengalí, con métricas declaradas sobre 3 semillas y intervalos de confianza bootstrap.
- Verificación de contenido en plataformas de noticias: integrado como servicio de clasificación previo a la publicación, ayuda a marcar artículos sospechosos antes de que lleguen a los lectores.
- Benchmarking de arquitecturas JEPA en texto: el modelo permite comparar el enfoque Text-JEPA frente a fine-tuning BERT estándar en una tarea downstream concreta, dado que documenta el desglose de parámetros y costes de entrenamiento por etapa.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test balanceado de BanglaFakeNews2025 (n=800; 400 reales, 400 falsas), media de 3 semillas (42, 1024, 2025) en NVIDIA Tesla T4. Los valores no están verificados de forma independiente.

| Metrica | Media ± SD |
|---|---|
| Accuracy | 0,9742 ± 0,0007 |
| Macro-F1 | 0,9742 ± 0,0007 |
| Weighted-F1 | 0,9742 ± 0,0007 |
| Macro-Precision | 0,9749 ± 0,0008 |
| Macro-Recall | 0,9742 ± 0,0007 |
| MCC | 0,9490 ± 0,0015 |
| Cohen's Kappa | 0,9483 ± 0,0014 |
| ROC-AUC | 0,9911 ± 0,0014 |
| PR-AUC | 0,9937 ± 0,0006 |
| ECE | 0,0149 ± 0,0041 |
| Brier score | 0,0247 ± 0,0005 |

Desglose por semilla (accuracy con IC bootstrap del 95 %): semilla 42, 0,9738 [0,9637-0,9838]; semilla 1024, 0,9738 [0,9625-0,9850]; semilla 2025, 0,9750 [0,9637-0,9850]. Perfil de error en la semilla 2025: 398/400 reales correctamente clasificadas (99,5 % de especificidad) y 382/400 falsas correctamente clasificadas (95,5 % de recall en Fake); los errores se concentran en falsos negativos (18 falsas clasificadas como reales frente a 2 reales clasificadas como falsas).

No se han publicado resultados de benchmarks frente a modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1947,7 MB con batch de 1 y 2123,1 MB con batch de 32, en FP16 y max_length=256 (medido en Tesla T4).
- VRAM para entrenamiento: 4618,5 MB de pico en la etapa 1 y 3843,1 MB en la etapa 2.
- GPU recomendadas: NVIDIA Tesla T4 es la referencia medida; cualquier GPU con al menos 2-3 GB de VRAM libre puede ejecutar inferencia en FP16.
- Cabe en GPU de consumo: sí, dado el reducido tamaño (420,85 MB de pesos en FP16) y los menos de 2,2 GB de VRAM en inferencia; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes.
- Opciones de despliegue: el ejemplo de la model card usa transformers (AutoTokenizer y AutoModelForSequenceClassification) con PyTorch y FP16; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,42 ms de media por muestra (P95 de 14,01 ms) con batch de 1, unas 74,5 muestras/s; 141,7 ms con batch de 32, 225,8 muestras/s. Compute de 45,903 GFLOPs con B=1 y seq=256.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en csebuetnlp/banglabert (110,027M de parámetros, mismo backbone), pero no se han publicado en la información disponible resultados de banglabert sin la adaptación Text-JEPA sobre BanglaFakeNews2025 que permitan una comparación cuantitativa directa.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| banglabert-text-jepa-fake-news | 110,323M activos | 256 tokens | Clasificación fake news (bn) | Apache 2.0 |
| csebuetnlp/banglabert | 110,027M | no disponible en esta ficha | Modelo base de lenguaje (bn) | no disponible en esta ficha |
| Alternativas de detección de fake news en bengalí | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible; el rendimiento se ha medido únicamente sobre BanglaFakeNews2025.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir falsos negativos; en la semilla 2025, 18 de 400 noticias falsas se clasificaron como reales (95,5 % de recall en Fake), por lo que no debe usarse como único filtro.
- Limitaciones de contexto e idioma: entrenado y evaluado solo en bengalí estándar y con secuencias de hasta 256 tokens; textos más largos se truncan y el rendimiento en otros idiomas o dialectos no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; conviene revisar la licencia del modelo base csebuetnlp/banglabert y del dataset BanglaFakeNews2025 antes de un despliegue en producción.
- Caveat de producción: los resultados son declarados por el autor y no están verificados de forma independiente; el test split es pequeño (n=800) y balanceado, lo que puede no reflejar la distribución real de noticias.
- El modelo no incluye mecanismos de explicabilidad más allá de las probabilidades de salida; para decisiones editoriales de alto impacto se recomienda intervención humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sristi101/banglabert-text-jepa-fake-news
- Modelo base: https://huggingface.co/csebuetnlp/banglabert
- Dataset BanglaFakeNews2025 (DOI): https://doi.org/10.17632/c6hf7g5f3t.3
