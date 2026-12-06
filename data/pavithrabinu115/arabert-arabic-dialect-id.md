# pavithrabinu115/arabert-arabic-dialect-id

## Resumen

AraBERT Arabic dialect identification es un modelo de clasificación de texto derivado de `aubmindlab/bert-base-arabertv02` (BERT-base, ~135 millones de parámetros) afinado por pavithrabinu115 para identificar la variedad dialectal de una frase en árabe entre cinco clases: egipcio (EGY), del Golfo (GLF), levantino (LAV), norteafricano/tunecino (NOR) y árabe estándar moderno (MSA). El modelo resuelve una tarea concreta de procesamiento del árabe: distinguir dialectos regionales que comparten escritura pero difieren en léxico, morfología y sintaxis, algo crítico para sistemas de moderación, análisis de opinión o atención al cliente en el mundo árabe.

El proyecto se presenta explícitamente como un trabajo de aprendizaje y reproducción para el hackathon de preparación del programa de prácticas de Hugging Face NeurIPS 2026. Se entrenó con fine-tuning completo sobre el conjunto `drelhaj/Arabic-Dialects` (El-Haj, Rayson y Aboelezz, LREC 2018) y se distribuye con licencia CC-BY-4.0, en formatos safetensors y ONNX, con soporte para transformers.js. Es relevante ahora porque demuestra un flujo completo y reproducible de clasificación dialectal árabe con métricas auditadas, incluido un análisis de solapamiento entre train y test poco habitual en modelos de este tamaño.

El modelo no es un LLM generativo: es un encoder BERT-base con una cabeza de clasificación de 5 clases, pensado para inferencia rápida y ligera. Su utilidad principal es como componente de preprocesado o enrutado en pipelines de PLN árabe, no como modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional) con cabeza de clasificación de 5 clases |
| Parametros totales | 135.197.189 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento); límite arquitectónico de BERT-base: 512 tokens |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | árabe (ar) |
| Licencia | CC-BY-4.0 (pesos); código de entrenamiento en GitHub bajo MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `aubmindlab/bert-base-arabertv02`, un BERT-base preentrenado específicamente para árabe, al que se le sustituye la cabeza por una capa de clasificación de 5 salidas. El fine-tuning es completo (no LoRA ni adaptadores), durante 3 épocas con learning rate 3e-05, schedule lineal con 10 % de warmup, weight decay 0.01, batch size 32, longitud máxima de 128 tokens, precisión fp16 y semilla 42. El checkpoint se selecciona por macro-F1 en el split de desarrollo (mejor valor: 0.781). El entrenamiento se ejecutó en un Mac con backend MPS de PyTorch.

Los datos provienen de `drelhaj/Arabic-Dialects`, con splits de 8.079 frases de entrenamiento, 1.010 de desarrollo y 1.013 de test (filas vacías eliminadas). Según el paper del dataset, las frases EGY, GLF, LAV y MSA son comentarios de lectores del Arabic Online Commentary dataset etiquetados por anotadores, mientras que las NOR proceden del foro de internet del corpus Tunisiya de árabe tunecino. El autor documenta un análisis de solapamiento train/test: 29 frases de test aparecen en train tras normalización (22 EGY, 6 LAV, 1 NOR), y reporta métricas con y sin esas frases. No se documenta RLHF, DPO ni innovaciones arquitectónicas adicionales; es un fine-tuning estándar de BERT.

## Capacidades

- Clasificación de texto en árabe en 5 clases dialectales: EGY, GLF, LAV, MSA y NOR.
- Inferencia rápida y ligera: encoder de ~135 M de parámetros, apto para CPU y dispositivos de borde.
- Exportación a ONNX y compatibilidad con transformers.js para ejecución en navegador o Node.js.
- Compatible con text-embeddings-inference y endpoints de Hugging Face (según tags del repo).
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada al árabe; no se documenta soporte de otros idiomas.
- No se documentan etiquetas think ni capacidades de razonamiento multi-paso.

## Casos de uso

- Enrutado dialectal en atención al cliente: clasificar el mensaje entrante de un usuario árabe para derivarlo a un agente o plantilla de respuesta en el dialecto adecuado (por ejemplo, egipcio frente a del Golfo), usando la inferencia ligera del encoder.
- Moderación y análisis de comentarios: etiquetar grandes volúmenes de comentarios en foros y redes árabes por variedad lingüística para segmentar análisis de opinión o detectar contenido por región.
- Preprocesado en pipelines de PLN árabe: usar la etiqueta dialectal como característica de entrada para modelos posteriores de traducción, resumen o análisis de sentimiento que necesiten normalizar a MSA.
- Investigación sociolingüística: cuantificar la distribución de dialectos en corpus de comentarios o foros, con métricas por clase y matriz de confusión documentadas.
- Filtrado de datos de entrenamiento: separar corpus por dialecto antes de entrenar modelos generativos árabes, aprovechando la distinción EGY/MSA/GLF/LAV/NOR.
- Demos en navegador: integración vía transformers.js u ONNX para una demo interactiva de identificación dialectal sin backend pesado.
- Evaluación de robustez lingüística: usar el modelo como baseline reproducible en experimentos de identificación dialectal árabe, con código de entrenamiento y análisis de errores publicados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de `drelhaj/Arabic-Dialects` (no verificados de forma independiente):

| Metrica | Test completo (n=1013) | Sin solapamiento con train (n=984) |
|---|---|---|
| Accuracy | 0.803 | 0.801 |
| Macro-F1 | 0.751 | 0.753 |
| F1 EGY | 0.993 | 0.992 |
| F1 GLF | 0.634 | 0.636 |
| F1 LAV | 0.600 | 0.600 |
| F1 MSA | 0.862 | 0.862 |
| F1 NOR | 0.667 | 0.673 |

Mejor macro-F1 en dev (selección de checkpoint): 0.781. El paper del dataset reporta 76,3 % de accuracy con SVM y validación cruzada de 10 folds sobre 16.494 frases, por lo que no es directamente comparable.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 270 MB de pesos más activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, Apple Silicon (MPS) y GPUs consumer como RTX 3060, RTX 4090 o superiores.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de memoria libre, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime, transformers.js, text-embeddings-inference y endpoints de Hugging Face. No se documenta soporte de vLLM, llama.cpp ni Ollama (no aplica a un encoder de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia de milisegundos por frase en CPU moderna y por lotes en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pavithrabinu115/arabert-arabic-dialect-id | ~135 M | 128 tokens (entrenamiento) | Clasificación dialectal árabe (5 clases) | CC-BY-4.0 | Hugging Face, ONNX |
| aubmindlab/bert-base-arabertv02 | ~136 M | 512 tokens | Modelo base árabe (MLM) | no disponible en la información | Hugging Face |
| MARBERT (UBC-NLP) | ~163 M | 512 tokens | Modelo base árabe (dialectal y MSA) | no disponible en la información | Hugging Face |
| CAMeLBERT-DA | ~110 M | 512 tokens | Modelo base dialectal árabe | no disponible en la información | Hugging Face |

No se dispone de resultados de benchmarks comparables de estos modelos sobre el mismo split de test en la información proporcionada.

## Limitaciones y advertencias

- El modelo se declara como proyecto de aprendizaje y reproducción, no como producto validado en producción.
- Desequilibrio de clases: EGY representa ~40 % del test, lo que infla la accuracy global; el macro-F1 (0.751) es la métrica más representativa.
- Rendimiento desigual por dialecto: F1 de 0.993 en EGY frente a 0.600 en LAV y 0.634 en GLF; las confusiones GLF/LAV son frecuentes (17-21 % de errores cruzados).
- Solapamiento train/test documentado: 29 frases de test aparecen en train tras normalización; el autor reporta métricas con y sin ellas, con impacto mínimo, pero conviene tenerlo en cuenta al comparar.
- Longitud máxima de entrenamiento de 128 tokens; frases más largas se truncan y pueden perder señal dialectal.
- Solo árabe; no se documenta soporte de code-switching árabe-inglés ni de transliteración.
- Riesgo de alucinación no aplica (no es generativo), pero sí de clasificación errónea en textos cortos, ambiguos o con ruido de scraping (el propio autor documenta fragmentos de página web como «طباعة» o «شارك»).
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código de entrenamiento es MIT, pero conviene revisar la licencia del dataset subyacente para usos derivados.
- No se documentan cuantizaciones GGUF/INT8 ni benchmarks de latencia, lo que limita la planificación de despliegue a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pavithrabinu115/arabert-arabic-dialect-id
- Modelo base: https://huggingface.co/aubmindlab/bert-base-arabertv02
- Dataset: https://huggingface.co/datasets/drelhaj/Arabic-Dialects
- Código de entrenamiento y análisis: https://github.com/pavithrabinu5/arabic-dialect-id
- Dashboard de entrenamiento (Trackio): https://huggingface.co/spaces/pavithrabinu115/trackio-dashboard
- Paper del dataset (El-Haj, Rayson y Aboelezz, LREC 2018): no disponible como enlace directo en la información proporcionada
- Paper del Arabic Online Commentary (Zaidan y Callison-Burch, 2014): no disponible como enlace directo en la información proporcionada
