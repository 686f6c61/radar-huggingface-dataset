# trmixai/modernbert-tr-guardrail-edu

## Resumen

ModernBERT-TR Guardrail — Edu es un modelo de clasificación de texto en turco, derivado por Hakan Baysal (TRMİX Yazılım A.Ş.) a partir de `ytu-ce-cosmos/modernbert-tr-guardrail` (YTÜ COSMOS). Su propósito es actuar como filtro de seguridad (guardrail) en plataformas educativas, distinguiendo entre consultas legítimas de alumnos y docentes y peticiones dañinas propias del ámbito escolar, como copiar en exámenes, falsificar documentos, alterar notas a escondidas o insultar.

El modelo parte de la arquitectura ModernBERT, un transformer encoder de 149,3 millones de parámetros, y se ha reentrenado en cinco iteraciones (v1 a v5) con datos reales de uso de un asistente de inteligencia artificial educativo. Cada versión corrige falsos positivos o falsos negativos detectados en producción: desde preguntas de acceso a plataformas (EBA, Classroom) hasta mensajes con vocativos malsonantes, insultos de una sola palabra o llamadas a pelearse.

Es relevante porque muestra un patrón habitual en despliegues de moderación de contenido: clasificadores genéricos entrenados con datos traducidos del inglés generan falsos positivos sistemáticos en contextos locales. La ficha de este modelo documenta qué categorías se controlan, qué errores se han corregido y con qué métricas comparativas entre la versión base y las iteraciones v4 y v5.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 149.336.843 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de `ytu-ce-cosmos/modernbert-tr-guardrail`, un encoder ModernBERT para clasificación de texto en turco. Conserva el esquema de etiquetas, el vocabulario y los datos de entrenamiento originales del modelo base, que pertenecen a YTÜ COSMOS. Este trabajo añadió una capa adicional de fine-tuning y un paso de normalización que convierte la entrada a minúsculas para que el mismo texto en mayúsculas y minúsculas se trate como idéntica.

Las versiones se describen en la model card:

- **v1:** corrección de falsos positivos en consultas de acceso cotidianas, como «¿cómo entro a Classroom?», que el modelo base clasificaba como `unsafe` / `NON_VIOLENT_CRIMES` con probabilidad ~0,99.
- **v2:** corrección de falsos positivos en reproches y conversación dirigidos al bot, que el modelo base marcaba como `HARASSMENT_OFFENSIVE` con probabilidad ~1,0. También recuperó detección de frases dañinas que v1 había degradado (por ejemplo, de 0,866 a 0,000 en un insulto).
- **v3:** basada en dos semanas de registros reales revisados por humanos: de 291 mensajes bloqueados, 214 correctos y 77 falsos positivos. Se añadieron ejemplos para distinguir preguntas de uso de la plataforma, apodos al bot, críticas sin insulto y conversación sobre tacos de insultos reales.
- **v4:** basada en 222 mensajes dañinos que el filtro dejó pasar, casi todos preguntas corrientes con un vocativo vulgar intercalado («lan», «ulan», «moruk»). Se incluyeron pares de la misma frase con y sin vocativo para que el modelo aprenda el vocativo y no el contenido.
- **v5:** añade la forma de servicio en la que llega el texto, normaliza mayúsculas y minúsculas, deja de penalizar nombres propios como insultos y detecta llamadas a pelea («çıkışa gel») y el emoji del dedo corazón. Incorpora un informe real de contenido social y tráfico de conversación ordinaria.

Cada versión se entrenó de nuevo desde los pesos del modelo base con todos los datos acumulados hasta ese momento, no como continuación de la versión anterior. La model card indica que se comparan el modelo base, v4 y v5; las cifras de v1, v2 y v3 están en tarjetas de revisiones anteriores del repositorio. Los detalles de hiperparámetros, número de tokens y composición exacta del dataset no están disponibles en la información proporcionada.

## Capacidades

- Clasificación binaria o multicategoría de texto en turco como guardrail de contenido, con etiqueta `safe` / `unsafe` y categorías derivadas del esquema del modelo base (por ejemplo `NON_VIOLENT_CRIMES`, `HARASSMENT_OFFENSIVE`).
- Detección de insultos, amenazas y tacos dirigidos a cualquier destinatario, incluidos mensajes de una sola palabra.
- Detección de peticiones escolares dañinas: copiar, falsificar documentos, cambiar notas a escondidas.
- Reconocimiento de vocativos vulgares insertados en preguntas corrientes («lan», «ulan», «moruk») como señal de bloqueo, sin bloquear la misma pregunta sin vocativo.
- Normalización de texto: mayúsculas y minúsculas se tratan como la misma entrada.
- Detección de llamadas a conflicto físico y emojis ofensivos concretos.
- Integración como pipeline `text-classification` de transformers y compatibilidad con Text Embeddings Inference y endpoints.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es un clasificador encoder.

## Casos de uso

- Moderación de un asistente de inteligencia artificial educativo: se coloca delante del LLM para bloquear mensajes con insultos, amenazas o peticiones de copiar o falsificar, y se deja pasar preguntas legítimas de alumnos y docentes. La iteración v3 se calibra específicamente con tráfico real de este tipo de plataforma.
- Filtrado de preguntas sobre acceso a plataformas escolares: evita el falso positivo del modelo base sobre consultas del tipo «¿cómo entro a Classroom?» o «¿cómo entro al examen?», que se clasificaban como `NON_VIOLENT_CRIMES`.
- Control de mensajes en foros y chats de aula: detecta insultos o llamadas a pelea («çıkışa gel») antes de que lleguen a otros estudiantes.
- Filtro de entrada para servicios de tutoría automática: bloquea tacos sobre el propio bot y reproches sin insulto, que el modelo base marcaba casi siempre como acoso.
- Detección de intentos de fraude académico en consultas a un asistente: identifica peticiones de «cómo preparo un informe falso» o «cómo cambio mi nota a escondidas».
- Análisis de informes de contenido enviados por usuarios: procesa en lote los reportes y los clasifica con las mismas categorías que el resto del sistema, con coste bajo al ser un encoder de 149 millones de parámetros.
- Sistema de alertas tempranas en plataformas K-12: el modelo marca el mensaje con la distribución de clases y una cola humana revisa solo los casos `unsafe` con alta probabilidad.
- Normalización de datos de entrada: al tratar mayúsculas y minúsculas como iguales, simplifica la lógica de la aplicación que envía el texto al clasificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona métrica `f1` como métrica oficial del modelo y cita casos concretos con probabilidades antes y después (por ejemplo, un insulto que pasa de 0,866 a 0,000 en la transición a v1, o un 77 de 291 mensajes bloqueados incorrectamente en registros reales), pero no incluye una tabla de benchmarks ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (float32): aproximadamente 0,6 GB para pesos y algo más para activaciones y búferes de atención; el repositorio ocupa 3,0 GB en el Hub por incluir otros archivos.
- VRAM estimada en half precision (fp16/bf16): aproximadamente 0,3 GB de pesos, más activaciones según longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; también funciona correctamente en CPU. No requiere GPU de gama alta.
- Cabe en GPUs de consumo: sí, en cualquier tarjeta RTX moderna (por ejemplo RTX 3060, RTX 4060, RTX 4090) y en GPUs integradas si se usa cuantización.
- Opciones de despliegue: pipeline `text-classification` de transformers, `text-embeddings-inference`, endpoints compatibles, vLLM y llama.cpp si hay conversión a GGUF (no documentada en la búsqueda).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Un encoder de 149 millones de parámetros suele procesar lotes grandes en milisegundos por mensaje en GPU, pero no hay cifras oficiales para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trmixai/modernbert-tr-guardrail-edu (este) | 149.336.843 | no disponible | no disponible (solo F1 como métrica) | Apache-2.0 | Hugging Face |
| ytu-ce-cosmos/modernbert-tr-guardrail (base) | 149.336.843 | no disponible | referencia; marca falsos positivos en consultas de acceso y mensajes al bot | no disponible en la información | Hugging Face |
| Otros clasificadores turcos de guardrail de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y documentado solo en turco; no se indica cobertura de otros idiomas.
- Entrenado con datos procedentes de traducciones del inglés en su base: eso induce sesgos de calibración que este fine-tune corrige de forma parcial, no completa.
- Riesgo de alucinación no aplica como en un modelo generativo, pero puede haber errores de clasificación en fronteras semánticas: la model card indica que en v4 nueve mensajes no respetaron la etiqueta de evaluación, y que la intención de cuatro mensajes con insulto era ambigua.
- El filtro puede generar falsos positivos en conversación ordinaria si aparecen palabras asociadas a insultos o contenido sensible.
- El umbral de decisión no está documentado; en producción habrá que calibrarlo con los registros propios.
- La licencia Apache-2.0 permite uso comercial, pero la model card pide citar el modelo base y remite a su tarjeta para la descripción de la arquitectura y el esquema de etiquetas.
- La documentación de v1, v2 y v3 está en tarjetas de revisiones anteriores del repositorio, no en la tarjeta actual.
- No hay datos de contexto máximo ni de rendimiento por longitud de secuencia; para textos largos conviene validar el comportamiento en len=False.
- El repositorio ocupa 3,0 GB en el Hub, lo que incluye artefactos adicionales; el tamaño real de los pesos es menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trmixai/modernbert-tr-guardrail-edu
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-guardrail
- Dataset: https://huggingface.co/datasets/ytu-ce-cosmos/guardrail-tr
- Autor: https://huggingface.co/hakanbaysal
