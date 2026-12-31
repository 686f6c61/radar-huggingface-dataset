# PixilabAI/OpenWashed

## Resumen

OpenWashed es un modelo de clasificación de texto desarrollado por PixilabAI que analiza textos de licencias de software y devuelve un veredicto binario sobre si la licencia es de código abierto, junto con puntuaciones para 14 tipos de restricciones y los fragmentos de texto que justifican cada alerta. Está construido como un fine-tuning del encoder Ettin 32M de Johns Hopkins CLSP, con arquitectura ModernBERT y 32.191.902 parámetros totales.

El modelo resuelve un problema concreto: comprobar de forma automática y trazable si los términos de una licencia permiten vender inferencia, entrenar modelos competidores o si incluyen cláusulas de revocación discrecional, entre otras restricciones. Su salida incluye offsets de caracteres para cada cita, lo que permite verificar manualmente el pasaje original, y aplica coincidencia exacta SHA-256 contra 121 documentos canónicos antes de activar la ruta neuronal.

Es relevante ahora porque la proliferación de licencias de modelos abiertos con términos heterogéneos hace inviable la revisión manual a escala. La ficha se publica con fecha de creación del 30 de diciembre de 2026 y, en el momento de la consulta, el repositorio registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder) con dos cabeceras de clasificación |
| Parametros totales | 32.191.902 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 512 tokens con solapamiento de 64 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | pesos PyTorch (checkpoint personalizado); el repo ocupa 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte del encoder Ettin 32M de Johns Hopkins CLSP, con licencia MIT, y lo adapta a una tarea de clasificación multietiqueta. Procesa el documento en ventanas de 512 tokens con un solapamiento de 64 tokens. La primera cabecera puntúa pasajes en contexto; una segunda cabecera lee de forma aislada los tres candidatos mejor puntuados por etiqueta y aporta el 20 % del logit combinado. Además, existe una ruta determinista de coincidencia exacta SHA-256 contra 121 documentos canónicos que devuelve una puntuación de 1 y el identificador del documento coincidente; cualquier modificación del texto, aunque sea un carácter, activa la ruta neuronal.

El run v3 seleccionado continuó el entrenamiento desde v2 con 2.551 ejemplos de entrenamiento del dataset PixilabAI/OpenWashed-Training. El verificador se entrenó con pasajes de entrenamiento. La selección de modelo y la calibración usaron 162 documentos reales de validación y 42 pares sintéticos. La configuración del run, los umbrales y el hash del checkpoint están en el fichero `config.j` del repositorio (la model card corta el nombre del fichero). No se indica en la información disponible si hubo RLHF o DPO; al tratarse de un encoder de clasificación, no se menciona ninguno de los dos.

## Capacidades

- Clasificación binaria de licencias: devuelve `open_source_license` y las probabilidades complementarias `open_source_probability` y `bullshit_probability`.
- Clasificación multietiqueta con 14 tipos de restricción, con puntuación individual por categoría en `reasons` y etiquetas activadas en `flagged_reasons` (umbral actual de 0,30).
- Extracción de evidencia: devuelve pasajes con offsets de caracteres (extremo final excluido) sobre el texto decodificado en UTF-8, con `top_k` configurable (por defecto 1 pasaje por etiqueta; `--top-k 3` añade hasta dos alternativas; `--all-evidence` devuelve las 14 categorías).
- Señal de revisión: `review_flags` marca discrepancias entre el veredicto binario y las razones activadas.
- Ruta de referencia exacta por SHA-256 contra 121 documentos canónicos, desactivable con `--neural-only`.
- Inferencia local: funciona sin conexión una vez descargado el snapshot y las dependencias, en CPU por defecto o en CUDA con `--device cuda`.
- Procesamiento por lotes en un mismo proceso Python mediante importación directa de `predict`.
- Soporte de entrada por fichero UTF-8 o por entrada estándar (`-`).
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un modelo exclusivamente de clasificación.

## Casos de uso

- Auditoría de licencias en pipelines de ingestión de modelos: antes de incorporar un checkpoint a un catálogo interno, el modelo puntúa el fichero LICENSE y activa alertas si aparece revocación discrecional u otras restricciones, permitiendo bloquear la incorporación de forma automática.
- Revisión jurídica asistida: el equipo legal recibe `reasons`, `flagged_reasons` y `evidence` con offsets de caracteres, de modo que puede saltar directamente al pasaje exacto del documento y verificar la cláusula sin releer la licencia completa.
- Cumplimiento de políticas internas de código abierto: comparar la salida del modelo con los criterios de la Open Source AI Definition y con la política corporativa para clasificar licencias en categorías de riesgo.
- Monitorización de cambios en licencias de modelos populares: mantener una lista de documentos canónicos (que activan la ruta SHA-256) y detectar cuándo un repositorio modifica sus términos, ya que cualquier cambio de texto fuerza la ruta neuronal y puede cambiar el veredicto.
- Filtrado previo en estudios sobre el ecosistema de modelos abiertos: procesar grandes conjuntos de licencias para cuantificar la prevalencia de cada tipo de restricción entre modelos publicados, usando `--all-evidence` para conservar las 14 categorías.
- Integración en formularios o herramientas de revisión: el Space asociado y el script `predict.py` permiten exponer la clasificación a usuarios no técnicos que suben un fichero de licencia y obtienen el veredicto y las citas.
- Detección de incoherencias internas: usar `review_flags` para identificar documentos en los que el veredicto binario y las razones activadas no coinciden, y enviarlos a revisión humana prioritaria.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la información disponible son los siguientes:

| Evaluación | v2 | v3 |
|---|---|---|
| Pares sintéticos con un cambio de cláusula (70 pares), ambos lados correctos | 33 de 70 | 50 de 70 |
| Documentos reales | más veredictos binarios correctos | más restricciones detectadas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible, lo que es coherente con que el modelo sea un clasificador de licencias y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 32,2 millones de parámetros y pesos en precisión estándar de PyTorch, el modelo ocupa del orden de decenas de MB, y el repositorio completo pesa 0,1 GB.
- GPU recomendadas: no se especifican en la información disponible; el modelo es lo bastante pequeño para ejecutarse en cualquier GPU consumer con CUDA.
- Cabe en GPU consumer: sí, con amplio margen, dado su tamaño; por defecto se ejecuta en CPU.
- Opciones de despliegue: script `predict.py` incluido en el repositorio, con inferencia en CPU o CUDA y uso por lotes importando el scorer; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (formato de checkpoint PyTorch personalizado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenWashed (PixilabAI) | 32.191.902 | ventanas de 512 tokens con solapamiento de 64 | Clasificación de licencias y 14 restricciones con evidencia | MIT | Hugging Face, checkpoint PyTorch |
| Ettin encoder 32M (JHU CLSP) | no disponible | no disponible para este uso | Encoder base, sin cabeceras de clasificación de licencias | MIT | Hugging Face, modelo base |
| Alternativas específicas de clasificación de licencias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la información proporcionada otros modelos comparables orientados específicamente a clasificar cláusulas de licencias con extracción de evidencia; la referencia más cercana es el encoder base Ettin 32M, del que OpenWashed deriva.

## Limitaciones y advertencias

- El veredicto describe únicamente el texto de licencia suministrado; un repositorio puede tener términos distintos para código, pesos y datos, y la salida no establece que la publicación cumpla la Open Source AI Definition.
- Las puntuaciones estiman restricciones presentes en el texto y no dicen nada sobre la intención del autor.
- En documentos reales, v3 detecta más restricciones pero v2 daba más veredictos binarios correctos; en los 70 pares sintéticos v3 acertó ambos lados en 50, lo que implica 20 pares con alguna parte incorrecta.
- El umbral de activación de razones es 0,30, bajo; conviene revisar `review_flags` cuando el veredicto y las razones discrepen.
- Los offsets de caracteres son sensibles al texto decodificado: hay que preservar los finales de línea y decodificar en UTF-8 antes de indexar.
- La coincidencia SHA-256 solo se activa con el documento idéntico; cualquier cambio en el texto pasa a la ruta neuronal y puede alterar el resultado.
- La ruta neuronal depende de una segunda cabecera verificadora entrenada con pasajes de entrenamiento; los propios autores indican que el conjunto de calibración es reducido (162 documentos reales y 42 pares sintéticos).
- Idiomas soportados no disponibles: no se documenta el multilingüismo, por lo que documentos legales en idiomas distintos del inglés deben tratarse con precaución.
- Licencia MIT, sin restricciones comerciales conocidas, pero aplica al modelo; la licencia del texto auditado es responsabilidad del usuario.
- No es un modelo generativo y no debe usarse como asesoramiento legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PixilabAI/OpenWashed
- Space de demostración: https://huggingface.co/spaces/PixilabAI/OpenWashed
- Dataset de entrenamiento: https://huggingface.co/datasets/PixilabAI/OpenWashed-Training
- Modelo base Ettin 32M (JHU CLSP): https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Licencia de referencia auditada (DeepSeek R1): https://huggingface.co/deepseek-ai/DeepSeek-R1/blob/56d4cbbb4d29f4355bab4b9a39ccb717a14ad5ad/LICENSE
- Licencia de referencia auditada (Mundus Dev): https://huggingface.co/speridlabs/mundus-dev/blob/e8d27846d99cf34bee6b79e81c9761427a1cee76/LICENSE.md
- Open Source AI Definition: https://opensource.org/ai/open-source-ai-definition
