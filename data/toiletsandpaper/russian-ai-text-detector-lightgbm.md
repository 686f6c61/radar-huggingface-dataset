# toiletsandpaper/russian-ai-text-detector-lightgbm

## Resumen

`russian-ai-text-detector-lightgbm` es un clasificador binario que estima la probabilidad de que un texto en ruso haya sido generado por un modelo de lenguaje y no por una persona. Lo desarrolla el autor de GitHub `ormeilu` dentro del proyecto aiw-ru (`avoid-ai-writing-russian`) y se publica bajo el identificador `toiletsandpaper/russian-ai-text-detector-lightgbm`. No es una red neuronal profunda: es un modelo LightGBM entrenado sobre unas 100 características estilométricas y léxicas interpretables (marcadores de plantilla y lenguaje administrativo, longitud y ritmo de las frases, riqueza léxica, puntuación, frecuencias de palabras funcionales).

El modelo se entrenó con la parte rusa del corpus LLMTrace, que incluye textos de ChatGPT (GPT-3.5, GPT-4, GPT-4o, o1, o3), GigaChat, YandexGPT, Qwen, Llama, Gemma, DeepSeek, Mistral, Command R y otros. Funciona solo en CPU, sin GPU ni transformers, y el artefacto pesa aproximadamente 10 MB. Sobre la partición de test (52 521 textos no vistos) alcanza ROC AUC 0,943 y accuracy 0,868. Es relevante como alternativa ligera y auditable a los detectores basados en transformers para filtrar "AI slop" en ruso en entornos con pocos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGBM (gradient boosting sobre árboles de decisión) con ~100 características tabulares estilométricas y léxicas |
| Parametros totales | No disponible (el artefacto completo ocupa aproximadamente 10 MB; número de árboles y hojas no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador por documento; no hay ventana de tokens de un LLM) |
| Tipos de cuantizacion | No aplica (modelo de árboles; no se cuantiza) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | MIT |
| Formato de pesos | Artefacto LightGBM (no safetensors ni GGUF); `library_name: lightgbm` |

## Arquitectura y entrenamiento

El clasificador es un LightGBM que opera sobre características extraídas por el detector aiw-ru: plantillas y giros administrativos típicos de texto generado ("является", "играет ключевую роль", "в рамках"), longitud y ritmo de las oraciones, diversidad de vocabulario, puntuación y frecuencias de palabras funcionales. Al ser un modelo de árboles sobre características tabulares, cada decisión es inspeccionable mediante importancia de variables, a diferencia de un detector neuronal opaco.

El entrenamiento usó 237 929 textos del split de train de `iitolstykh/LLMTrace_classification` (parte rusa); el número de árboles se seleccionó por pérdida sobre 49 747 textos de validación y las métricas finales se calcularon sobre 52 521 textos de test. El umbral de decisión es probabilidad ≥ 0,5 para etiquetar como IA. El script de entrenamiento está en `scripts/train.py` del repositorio aiw-ru. No se documentan en la información disponible detalles de regularización, hiperparámetros concretos ni composición exacta del corpus por generador.

## Capacidades

- Clasificación binaria de texto ruso en las clases `human` e `ai` con probabilidad asociada.
- Detección de texto generado por múltiples LLM: ChatGPT (GPT-3.5, GPT-4, GPT-4o, o1, o3), GigaChat, YandexGPT, Qwen, Llama, Gemma, DeepSeek, Mistral, Command R y otros presentes en LLMTrace.
- Funciona sobre distintos géneros: artículo, noticia, reseña, poesía, pregunta, relato, texto factual y texto corto (métricas desglosadas por género en la model card).
- Inferencia solo en CPU, sin GPU ni dependencias de transformers.
- Características interpretables: permite auditar qué rasgos estilométricos empujan la predicción.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Moderación de contenido en foros y redes en ruso: filtrar publicaciones sospechosas de ser "AI slop" antes de revisión humana, aprovechando que el modelo corre en CPU y permite procesar lotes grandes sin GPU.
- Verificación editorial de artículos y noticias: aplicar el clasificador a borradores o piezas recibidas de colaboradores externos; las métricas por género (accuracy 0,893 en artículo, 0,797 en noticia) orientan el umbral según el tipo de texto.
- Detección de reseñas falsas generadas por LLM: el rendimiento en la categoría `review` (accuracy 0,894, ROC AUC 0,960) lo hace adecuado para triaje de opiniones en plataformas de comercio.
- Filtrado de respuestas y preguntas en plataformas de QA: con accuracy 0,898 y ROC AUC 0,951 en la categoría `question`, sirve para marcar respuestas automatizadas en foros técnicos o de soporte.
- Control de integridad académica en trabajos en ruso: señal complementaria para tutores, con la advertencia de que un clasificador estilométrico no es prueba concluyente.
- Pipeline de curación de datos para entrenamiento: descartar textos sintéticos en ruso de un corpus antes de usarlo para fine-tuning, reduciendo contaminación por datos generados.
- Integración en el propio flujo de escritura aiw-ru: el modelo es opcional dentro del proyecto y se instala solo si el usuario lo solicita, para comprobar si un texto reescrito conserva rasgos de IA.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el split de test de `iitolstykh/LLMTrace_classification` (52 521 textos), umbral 0,5:

| Metrica | Valor |
|---|---|
| Accuracy | 0,8678 |
| ROC AUC | 0,9431 |
| Macro F1 | 0,8631 |
| Precision (AI) | 0,8869 |
| Recall (AI) | 0,8904 |
| F1 (AI) | 0,8886 |
| Precision (human) | 0,8399 |
| Recall (human) | 0,8351 |
| F1 (human) | 0,8375 |

Desglose por subconjunto (test):

| Subconjunto | Accuracy | ROC AUC |
|---|---|---|
| Human vs generated from scratch | No disponible | 0,9464 |
| Article | 0,8928 | 0,9632 |
| Factual | 0,8101 | 0,8957 |
| News | 0,7970 | 0,8898 |
| Poetry | 0,8546 | 0,9322 |
| Question | 0,8980 | 0,9514 |
| Review | 0,8935 | 0,9601 |
| Short form | 0,8397 | 0,9420 |
| Story | 0,8989 | 0,9665 |

Validación: accuracy 0,8674 y ROC AUC 0,9422. No se han publicado resultados comparativos frente a otros detectores en la información disponible.

## Requisitos de hardware

- VRAM: 0 GB; la inferencia es exclusivamente en CPU.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier equipo consumer: portátil, Raspberry Pi o contenedor pequeño, dado el tamaño del artefacto (~10 MB) más las dependencias de LightGBM y la extracción de características.
- Despliegue: biblioteca LightGBM en Python; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje. La model card marca `inference: false` en el Hub, por lo que no hay endpoint de inferencia gestionado.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de árboles sobre ~100 características, se espera latencia muy baja por documento, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros detectores de texto IA en ruso en la información disponible. Como referencia estructural (no de rendimiento), este clasificador se diferencia de los detectores basados en transformers por funcionar en CPU, ocupar ~10 MB y ser interpretable, a cambio de depender de características estilométricas predefinidas y de estar entrenado solo para ruso.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| russian-ai-text-detector-lightgbm | LightGBM sobre ~100 características | No disponible (~10 MB el artefacto) | No aplica | MIT | Hugging Face |
| Detectores neuronales multilingües | Transformer encoder | No disponible | No disponible | Variable | No disponible en la información |
| Detectores comerciales (estilo GPTZero) | No disponible | No disponible | No disponible | Propietaria | API cerrada |

## Limitaciones y advertencias

- Solo ruso: no está entrenado ni evaluado para otros idiomas.
- Riesgo de falsos positivos y negativos: accuracy 0,868 implica que en torno al 13 % de los textos se clasifican mal en test; en noticias (accuracy 0,797) y texto factual (0,810) el rendimiento baja de forma notable.
- Sesgo de dominio: el modelo aprende plantillas y rasgos estilométricos del corpus LLMTrace; textos humanos con estilo administrativo o muy formal pueden recibir puntuaciones altas de "IA".
- Generalización limitada a generadores no vistos: la detección puede degradarse frente a modelos nuevos o a texto generado con prompts que eviten las plantillas típicas.
- Un clasificador estilométrico no constituye prueba concluyente de autoría; no debe usarse como única evidencia en contextos disciplinarios o legales.
- El umbral 0,5 es el documentado; para producción conviene calibrarlo según el coste relativo de falsos positivos y negativos.
- Licencia MIT: permite uso comercial y modificación con atribución; no hay restricciones adicionales documentadas.
- La model card indica `inference: false`: no hay inferencia gestionada en el Hub, hay que ejecutar el modelo localmente con la librería LightGBM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/toiletsandpaper/russian-ai-text-detector-lightgbm
- Dataset LLMTrace classification: https://huggingface.co/datasets/iitolstykh/LLMTrace_classification
- Artículo LLMTrace (arXiv): https://arxiv.org/abs/2509.21269
- Repositorio aiw-ru: https://github.com/ormeilu/avoid-ai-writing-russian
- Script de entrenamiento: https://github.com/ormeilu/avoid-ai-writing-russian/blob/master/scripts/train.py
- Informe de entrenamiento: https://github.com/ormeilu/avoid-ai-writing-russian/blob/master/docs/models/russian-ai-text-detector-lightgbm.md
