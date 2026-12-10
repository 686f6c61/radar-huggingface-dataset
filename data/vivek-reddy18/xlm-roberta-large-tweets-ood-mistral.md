# Vivek-Reddy18/xlm-roberta-large-tweets-ood-mistral

## Resumen

xlm-roberta-large-tweets-ood-mistral es un clasificador de texto basado en XLM-RoBERTa-large (560M parámetros) afinado por Vivekananda Reddy Tippireddy (Vivek-Reddy18) para la detección binaria de texto generado por IA en tuits cortos. El modelo se entrena con textos humanos y generaciones de Qwen3 (4B/8B/14B) y Llama3 (1B/3B/8B), y se evalúa en modo zero-shot sobre generaciones de una familia de modelos no vista durante el entrenamiento: Mistral-7B (v1/v2/v3). El objetivo es medir la generalización real ante generadores desconocidos, un escenario crítico en atribución de autoría LLM.

Forma parte de un estudio empírico más amplio sobre atribución de autoría de LLM y detección de texto generado por máquina, que compara transformadores afinados frente a detectores estadísticos zero-shot en varios benchmarks (Tweets, Ghostbuster, MGTBench y Oliveira en portugués). La relevancia actual reside en que la mayoría de detectores se degradan cuando el generador evaluado no estaba en el conjunto de entrenamiento; este checkpoint aborda explícitamente ese problema mediante un protocolo leave-one-family-out.

El modelo trabaja sobre textos cortos (unas 23 palabras por tuit de media) y produce una etiqueta fina entre las clases vistas (humano o variantes de LLM conocidos), que en la evaluación se mapea a binario humano/IA. Su licencia MIT y su reducido tamaño lo hacen desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) para clasificación de secuencias |
| Parametros totales | 559.897.607 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncación habilitada en entrenamiento e inferencia) |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas; al ser un encoder de 560M es cuantizable a FP16, INT8 e INT4 con herramientas estándar) |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Se trata de un XLM-RoBERTa-large estándar, un transformer encoder de 24 capas y 560M parámetros, con una cabeza de clasificación sobre las etiquetas finas del conjunto de entrenamiento (humano más variantes de Qwen3 4B/8B/14B y Llama3 1B/3B/8B). El entrenamiento usa el optimizador Adafactor con `scale_parameter`, `relative_step` y `warmup_init` activados, batch efectivo de 64 (batch 16 con acumulación de gradientes de 4), longitud máxima de 512 tokens con truncación, hasta 10 épocas con early stopping de paciencia 5 seleccionando el mejor checkpoint por Macro F1 de validación, weight decay de 0,01, precisión FP16 con gradient checkpointing y semilla 42. El conjunto de entrenamiento contiene 23.116 ejemplos y el de validación 2.562.

La innovación metodológica no está en la arquitectura sino en el protocolo de evaluación: se retiene por completo una familia de LLM (Mistral-7B en sus versiones v1, v2 y v3) fuera de entrenamiento y validación, de modo que el test mide generalización ante un generador nunca visto. El conjunto de test tiene 2.590 ejemplos (650 humanos y 1.940 generados por Mistral). Las predicciones sobre clases finas se colapsan a binario (humano frente a cualquier etiqueta de LLM) para calcular las métricas. No se documenta en la información disponible el uso de RLHF, DPO ni datos de preferencias, algo esperable en un clasificador encoder.

## Capacidades

- Clasificación binaria de texto: distingue entre texto escrito por humanos y texto generado por IA en tuits cortos en inglés.
- Detección cross-family: generaliza a generadores no vistos durante el entrenamiento (evaluado con Mistral-7B).
- Clasificación fina auxiliar: el checkpoint conserva etiquetas para las clases vistas (humano y variantes de Qwen3 y Llama3), que pueden mapearse a binario.
- Atribución de autoría LLM: orientado a investigación sobre qué modelo o familia generó un texto.
- Manejo de textos cortos: entrenado específicamente con tuits de unas 20-30 palabras.
- Integración con el pipeline `text-classification` de transformers y compatibilidad con text-embeddings-inference y endpoints.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un clasificador, no un modelo generativo.

## Casos de uso

- Detección de contenido sintético en redes sociales: el modelo clasifica tuits cortos en inglés como humanos o generados por IA, útil para moderación y análisis de campañas de spam automatizado en plataformas con textos de 20-30 palabras.
- Investigación en atribución de autoría LLM: sirve como línea base afinada para comparar con detectores estadísticos zero-shot en estudios académicos sobre procedencia de texto.
- Evaluación de robustez de detectores: al estar diseñado con protocolo leave-one-family-out, permite medir cómo degrada un detector ante generadores nuevos y establecer comparativas entre arquitecturas.
- Filtrado de datasets: puede aplicarse para marcar o descartar muestras sospechosas de generación sintética en corpus de tuits antes de usarlos en otros entrenamientos.
- Monitorización de integridad académica o editorial en textos cortos: como señal auxiliar (nunca como prueba única) para revisar publicaciones breves o comentarios generados automáticamente.
- Análisis de bots y cuentas automatizadas: integrado en un pipeline de preprocesado de tuits, aporta una puntuación de probabilidad de generación por IA que se puede agregar por cuenta para detectar patrones.
- Benchmarking de nuevos generadores: al evaluar zero-shot sobre Mistral-7B, el checkpoint sirve para estimar la dificultad de detección de una familia de modelos concreta frente a las ya vistas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el benchmark propio Tweets Cross-Family OOD (Unseen Mistral), con 2.590 ejemplos (650 humanos y 1.940 Mistral), evaluación zero-shot:

| Metrica | Valor |
|---|---|
| Macro F1 (binario) | 0,7075 |
| Accuracy (binario) | 0,7811 |
| Weighted F1 | 0,7806 |
| Weighted Precision | 0,7801 |
| Weighted Recall | 0,7811 |
| F1 clase IA / F1 clase humano | 0,85 / 0,56 |

El autor indica que es el mejor modelo (#1 de 6 transformadores afinados) en detección de Mistral-7B no visto, con un recall de clase IA del 86%. No se han publicado en la información disponible resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16 unos 1,1-1,2 GB de pesos más overhead de activaciones; en FP32 unos 2,2 GB; cuantizado a INT8 en torno a 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100, L4, T4, RTX 3090 y RTX 4090 lo ejecutan con holgura y permiten lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1660, RTX 3060, RTX 4060 o superiores; también puede correr en CPU con latencias aceptables para clasificación por lotes.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference (el repo está marcado como compatible con endpoints), TorchServe o FastAPI con transformers, y exportación a ONNX para inferencia optimizada. No hay variantes GGUF publicadas, aunque es convertible con herramientas estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 560M con secuencias de hasta 512 tokens, el throughput en GPU moderna es alto para clasificación por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlm-roberta-large-tweets-ood-mistral | 560M | 512 tokens | Detección binaria IA/humano en tuits, OOD cross-family | MIT | Hugging Face, 0 descargas |
| Detectores estadísticos zero-shot (p. ej. perplexity-based) | No aplica | Depende del modelo base | Detección de texto generado | Variable | Referenciados en el estudio del autor |
| Otros checkpoints del mismo portfolio (8 en total) | 560M (base XLM-R) | 512 tokens | Atribución y detección OOD en otros dominios | MIT | Hugging Face (perfil Vivek-Reddy18) |

No se dispone de datos numéricos de los modelos competidores en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento más allá de la afirmación del autor de que este checkpoint es el mejor de 6 transformadores afinados en su benchmark.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con tuits en inglés, puede presentar sesgos de dominio, registro y estilo propios de esa fuente.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y negativos; el F1 de la clase humano es bajo (0,56) frente al de la clase IA (0,85), lo que indica una tendencia a clasificar como IA.
- Limitaciones de contexto e idioma: ventana de 512 tokens y entrenamiento solo en inglés; los textos cortos (20-30 palabras) aportan poca señal estilística y la precisión mejora en pasajes largos según el autor.
- Generalización limitada: aunque se evalúa con Mistral no visto, el rendimiento ante familias muy distintas a Qwen3, Llama3 y Mistral no está garantizado.
- Restricciones de licencia: licencia MIT, permite uso comercial; aun así, el autor restringe el uso previsto a investigación, benchmarking y exploración educativa.
- Caveat para producción: el autor advierte explícitamente de que los detectores automáticos de texto IA nunca deben usarse como única evidencia en decisiones de integridad académica, moderación o disciplinarias.
- Madurez: repositorio con 0 descargas y 0 likes, creado en diciembre de 2026; sin validación externa ni resultados verificados (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vivek-Reddy18/xlm-roberta-large-tweets-ood-mistral
- Perfil del autor: https://huggingface.co/Vivek-Reddy18
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Paper de XLM-RoBERTa: https://arxiv.org/abs/1911.02116
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios o demos adicionales del autor.
