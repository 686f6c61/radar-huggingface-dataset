# OpenTeam-AI/Form14C-7B-v0.1

## Resumen

Form14C-7B-v0.1 es un checkpoint de investigación publicado por OpenTeam-AI, presentado como parte de su flujo "Form 14C" para convertir notas de un asunto legal en un documento Word listo para presentar ante un tribunal. En esta versión v0.1 el modelo no genera el documento completo: se limita a una tarea concreta de extracción de información, seleccionar la dirección de notificación ("address for service") de una persona nombrada a partir de notas en inglés y devolver el texto exacto junto con sus desplazamientos de caracteres.

El modelo parte de `cross-encoder/nli-deberta-v3-base` (a su vez derivado de Microsoft DeBERTa v3 Base) y OpenTeam lo ha expandido en profundidad y anchura hasta alcanzar 7,02B parámetros en el modelo principal, con el encoder congelado y adaptaciones de bajo rango en la etapa final. El repositorio ocupa 14,0 GB en safetensors con pesos mayoritariamente BF16 y componentes FP32, y la inferencia se plantea capa por capa en CPU. Es relevante como ejemplo de "Workspace Model": un modelo entrenado sobre el trabajo recurrente de un equipo, con etiquetas docentes generadas por modelo sobre ejemplos sintéticos y sin bucle de retroalimentación del abogado.

La información pública es escasa: cero descargas, cero likes, licencia no indicada y una model card que se corta a mitad de la sección "Scope and review".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional tipo DeBERTa v3 expandido (encoder de 34 capas, 3.968 dimensiones ocultas, 62 cabezas de atención, 16.128 dimensiones feed-forward) |
| Parametros totales | 7,02B (modelo principal expandido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos principalmente BF16 con componentes FP32) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch) |
| Modelo base | cross-encoder/nli-deberta-v3-base |
| Tamaño del repositorio | 14,0 GB |
| Runtime previsto | inferencia en CPU capa por capa |

## Arquitectura y entrenamiento

La arquitectura es un encoder Transformer bidireccional derivado de NLI DeBERTa v3 Base y, en última instancia, de Microsoft DeBERTa v3 Base. OpenTeam ha expandido el encoder en profundidad y anchura replicando y reescalando cabezas de atención y canales feed-forward hasta 34 capas, 3.968 dimensiones ocultas, 62 cabezas de atención y 16.128 dimensiones feed-forward, lo que da los 7,02B parámetros citados. La adaptación a la tarea se hace con pesos del encoder congelados, actualizaciones de bajo rango aprendidas, gating y capas de puntuación específicas en la etapa final.

El pipeline de extracción tiene cuatro pasos: localizar pasajes candidatos con sus posiciones de carácter, codificar el contexto y las instrucciones posteriores con el Transformer bidireccional, combinar las representaciones con coincidencias de nombre, orden de registros y pistas de redacción para puntuar candidatos frente a tres alternativas (missing, conflict, undetermined), y copiar literalmente la evidencia seleccionada para que el espacio de trabajo pueda verificar `notes[start:end] == quote`. El entrenamiento se hizo sobre ejemplos sintéticos con etiquetas docentes generadas por modelo; no se detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. El runner incluido no recoge retroalimentación del abogado ni se reentrena.

## Capacidades

- Extracción de la dirección de notificación de una persona nombrada a partir de notas de asunto en inglés.
- Devolución de la cita textual exacta con desplazamientos de caracteres en base cero (el offset final es exclusivo), verificable por el espacio de trabajo.
- Distinción entre menciones repetidas: dos apariciones de la misma dirección siguen siendo distinguibles y dos personas con el mismo apellido en posiciones distintas se resuelven por nombre y contexto.
- Decisiones explícitas de ausencia o ambigüedad: `found`, `missing`, `conflict` y `undetermined`; en los tres últimos casos la cita y los offsets son nulos.
- Lectura de instrucciones posteriores para evaluar si una corrección propuesta ha tenido efecto sobre el registro existente.
- No soporta generación de texto libre, código, matemáticas, visión, audio ni tool calling: es un modelo de extracción, no un LLM conversacional.
- No genera el documento Word completo ni presenta nada ante un tribunal; eso queda fuera del alcance de esta versión.

## Casos de uso

- Relleno asistido de formularios judiciales: dado un conjunto de notas de asunto y el nombre de una parte, el modelo devuelve la dirección de notificación y su cita de respaldo para que el abogado la revise en el borrador de Word; encaja porque la salida es un campo verificable con offsets.
- Revisión contra la fuente en herramientas legales: el espacio de trabajo puede comprobar `notes[start:end] == quote` y llevar al revisor a la ocurrencia exacta, lo que reduce el tiempo de verificación manual de cada campo propuesto.
- Resolución de homónimos en expedientes: en el ejemplo incluido, "Reed Frank" y "Cora Reed" comparten apellido y el modelo selecciona la dirección correcta para Cora Reed (522 Bay Street, Toronto) sin tocar la de Reed Frank, útil en asuntos con partes con nombres parecidos.
- Detección de conflictos e información ausente: las salidas `conflict`, `missing` y `undetermined` permiten marcar campos que el abogado debe resolver antes de finalizar, en lugar de inventar un valor.
- Actualización selectiva de borradores: si una nota posterior cambia solo la dirección de una parte, el flujo puede actualizar esa entrada y dejar intactas las demás, gracias a que cada resultado viene ligado a su pasaje de origen.
- Investigación sobre modelos de espacio de trabajo: el checkpoint sirve como referencia reproducible para estudiar adaptación con encoder congelado, actualizaciones de bajo rango y etiquetas sintéticas en tareas de extracción legal.
- Procesamiento por lotes en CPU: el runner admite lotes con nombres de ejecución (`request-[a-z0-9]+`) e inferencia capa por capa en CPU, adecuado para entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, recall, F1 ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 14,0 GB y la model card indica unos 14,1 GB para los archivos del modelo, más espacio para dependencias y archivos de trabajo.
- GPU recomendadas: no disponibles; la model card describe inferencia en CPU capa por capa con pesos safetensors, principalmente BF16 con componentes FP32.
- Encaje en GPU de consumo: no confirmado; con 7,02B parámetros en BF16 el peso ronda los 14 GB, por lo que no cabría en GPUs de 8-12 GB sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: el repositorio incluye un runner propio (`infer7.py`) con Python 3.11 y un `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Form14C-7B-v0.1 | 7,02B | no disponible | Extracción de dirección de notificación en notas legales (inglés) | no disponible | Hugging Face, 0 descargas |
| cross-encoder/nli-deberta-v3-base | no disponible en la información | no disponible | NLI cross-encoder; base declarada de este modelo | no disponible | Hugging Face |
| microsoft/deberta-v3-base | no disponible en la información | no disponible | Encoder DeBERTa v3 base; origen de la línea | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de licencias de los modelos comparados en la información proporcionada, por lo que la comparación se limita a linaje y disponibilidad.

## Limitaciones y advertencias

- Alcance muy reducido: solo selecciona direcciones de notificación a partir de notas en inglés; no genera el documento Word ni presenta ante el tribunal.
- Idiomas: únicamente inglés; no hay soporte multilingüe declarado.
- Entrenamiento con datos sintéticos y etiquetas generadas por modelo: el propio autor indica que no se recoge retroalimentación del abogado ni se reentrena, por lo que el comportamiento en notas reales no está validado públicamente.
- Riesgo de alucinación mitigado solo parcialmente: la salida `found` copia caracteres literales de las notas y permite verificar `notes[start:end] == quote`, pero la selección del pasaje y la decisión `found` frente a `conflict` o `undetermined` pueden ser erróneas.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión ni de robustez.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026: es un preview de investigación sin adopción pública conocida.
- La model card está truncada en la sección "Scope and review", por lo que pueden faltar restricciones de uso.
- Requiere descargar 14,0 GB y ejecutar en CPU capa por capa; no se documentan opciones de cuantización ni de servido optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenTeam-AI/Form14C-7B-v0.1
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-base
- Origen de la línea DeBERTa v3: https://huggingface.co/microsoft/deberta-v3-base
