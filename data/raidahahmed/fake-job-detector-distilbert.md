# RaidahAhmed/fake-job-detector-distilbert

## Resumen

El modelo `RaidahAhmed/fake-job-detector-distilbert` es un clasificador de texto en inglés, obtenido mediante ajuste fino (fine-tuning) de `distilbert-base-uncased` para estimar el riesgo de fraude de un anuncio de empleo. Lo desarrollan Ntale Raidah y Nawe Abaasa como proyecto de fin de máster (capstone) en Applied Data Science, y se publica en Hugging Face como un modelo de la tarea `text-classification` con un único artefacto de pesos en formato safetensors de 66.955.010 parámetros.

El problema que aborda es concreto y de interés práctico: detectar ofertas de trabajo fraudulentas (las típicas de phishing laboral, cobro por adelantado o suplantación de empresas) a partir del texto del anuncio. Se entrena sobre el corpus EMSCAD, el conjunto "Real / Fake Job Posting Prediction" de Kaggle, con aproximadamente 17.900 anuncios en inglés, mayoritariamente estadounidenses y del periodo 2012-2014.

Es relevante como referencia ligera y desplegable en CPU para tareas de triaje en plataformas de empleo, aunque su alcance es limitado: no cubre estilos de estafa locales de otros países, solo procesa los primeros 256 tokens y no debe usarse como prueba de fraude sin revisión humana. La licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada; el modelo solo lee los primeros 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización a GGUF/ONNX no documentada) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo DistilBERT: 6 capas, dimensión oculta 768, 12 cabezas de atención y aproximadamente 66,9 millones de parámetros, resultado de destilar `bert-base-uncased` conservando alrededor del 97 % del rendimiento del profesor con un 40 % menos de parámetros. Sobre esta base se añade una cabeza de clasificación binaria para la etiqueta `FRAUD`.

El ajuste fino se realizó sobre el corpus EMSCAD (Kaggle "Real / Fake Job Posting Prediction"), con unos 17.900 anuncios en inglés, mayoritariamente de EE. UU. y del periodo aproximado 2012-2014. La model card no detalla el número de épocas, la tasa de aprendizaje, el esquema de validación ni si hubo balanceo de clases o data augmentation; tampoco menciona RLHF ni DPO, algo esperable en un clasificador de este tipo. El autor publica además un archivo `thresholds.json` con dos umbrales calibrados sobre validación: score < 0,001 se etiqueta como "legitimate-looking", entre 0,001 y 0,421 como "suspicious" y ≥ 0,421 como "likely fraudulent". Esta calibración por tramos es el elemento técnico más destacable del modelo, ya que permite un triaje de tres niveles en lugar de una decisión binaria.

## Capacidades

- Clasificación binaria de texto (legítimo / fraudulento) con salida de probabilidad de fraude.
- Calibración por umbrales en tres tramos (legítimo, sospechoso, fraudulento) mediante `thresholds.json`.
- Procesamiento de anuncios de empleo en inglés, incluyendo descripciones de puesto, requisitos y texto de contacto.
- Entrada limitada a los primeros 256 tokens del anuncio (el resto se descarta).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo "thinking", visión, audio ni generación de texto libre.
- Capacidad multilingüe limitada al inglés; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Triaje de ofertas en portales de empleo: el modelo puntúa cada anuncio con una probabilidad de fraude y permite enrutar los casos con score ≥ 0,421 a revisión manual, reduciendo el volumen de moderación humana.
- Filtro previo en agregadores de ofertas: integrado como paso anterior a la publicación, descarta automáticamente los anuncios con score muy alto y marca los "sospechosos" para inspección.
- Moderación asistida en marketplaces de freelance: se aplica al texto de la propuesta de trabajo para detectar patrones de cobro por adelantado o suplantación de empresa antes de que el usuario reciba el mensaje.
- Señal complementaria en sistemas antifraude: la probabilidad de fraude se combina con reglas heurísticas (dominio de correo, país, salario anómalo) como una feature más en un motor de scoring.
- Investigación y docencia: sirve como baseline reproducible para experimentos de detección de fraude textual y para comparar con modelos mayores en el mismo corpus EMSCAD.
- Despliegue en entornos con recursos limitados: al ser un DistilBERT de 67 M de parámetros, se ejecuta en CPU con latencia de milisegundos, lo que permite procesar lotes grandes de anuncios sin GPU.
- Análisis retrospectivo de corpus históricos: clasificación masiva de anuncios archivados para estudiar la evolución de patrones de estafa en el periodo 2012-2014.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test, con umbral de decisión 0,5:

| Metrica | Valor |
|---|---|
| Precision (fraude) | 0,851 |
| Recall (fraude) | 0,811 |
| F1 (fraude) | 0,831 |
| PR-AUC | 0,883 |

No se han publicado resultados comparativos con otros modelos en la información disponible. No se documentan métricas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (67 M × 4 bytes), más activaciones; en la práctica cabe en cualquier GPU con 1-2 GB libres.
- En fp16 la huella de pesos baja a unos 0,13 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior procesa lotes grandes sin problema. Para entrenamiento o fine-tuning adicional, una RTX 3090/4090 o A100 acelera considerablemente.
- Cabe en CPU: es viable en portátiles y contenedores sin GPU, con latencia del orden de milisegundos por anuncio.
- Opciones de despliegue: `transformers` con PyTorch, ONNX Runtime, y exportación a GGUF para llama.cpp si se convierte manualmente (no se documenta un GGUF oficial). También es posible servirlo con TGI o con un endpoint de Hugging Face Inference.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RaidahAhmed/fake-job-detector-distilbert | 66,9 M | 512 (lee 256) | Clasificación fraude de empleo | no disponible | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 | Modelo base generalista | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 | Modelo base generalista | Apache 2.0 | Hugging Face |
| RoBERTa-base | 125 M | 512 | Modelo base generalista | MIT | Hugging Face |

La comparación directa con otros clasificadores de fraude de empleo no está disponible en la información proporcionada. Frente a los modelos base, este modelo aporta la cabeza de clasificación y la calibración de umbrales específicos para la tarea, a costa de una licencia no declarada y de un alcance geográfico y temporal muy acotado.

## Limitaciones y advertencias

- Entrenado solo con anuncios en inglés, mayoritariamente de EE. UU. y del periodo 2012-2014; los estilos de estafa locales de otros países (por ejemplo, Uganda, según la propia model card) no están representados.
- Solo procesa los primeros 256 tokens del anuncio; la información relevante que aparezca más adelante se ignora.
- El score es un indicador de riesgo, no una prueba de fraude; el autor advierte explícitamente de que no debe usarse para acusar a empleadores sin revisión humana.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos: la precisión y el recall publicados (0,851 y 0,811) implican un porcentaje no trivial de errores en ambos sentidos.
- Sesgos potenciales derivados del corpus: sobrerrepresentación de ciertos sectores y países, y posible desactualización frente a tácticas de fraude actuales.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin datos de calibración fuera de la distribución de validación; los umbrales pueden no transferirse a otros dominios o plataformas.
- No se documentan sesgos demográficos ni auditorías de equidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RaidahAhmed/fake-job-detector-distilbert
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset de referencia (Kaggle, Real / Fake Job Posting Prediction): https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Paper de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
