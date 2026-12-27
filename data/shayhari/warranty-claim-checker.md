# shayhari/warranty-claim-checker

## Resumen

Warranty Claim Checker es un repositorio de configuración publicado por el usuario shayhari que define un sistema de extracción de evidencias para reclamaciones de garantía de automoción, sin entrenar ni modificar pesos. El sistema se apoya en el modelo base no modificado Qwen/Qwen2.5-1.5B-Instruct (1,5 mil millones de parámetros, revisión fijada `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`), cargado en modo estrictamente offline (`local_files_only=True`, con `HF_HUB_OFFLINE=1` y `TRANSFORMERS_OFFLINE=1`) y guiado mediante un prompt que fuerza salida JSON.

El problema que resuelve es acotado y sensible: proponer fragmentos textuales literales (evidencias verbatim) extraídos de notas de taller de mecánicos para alimentar un motor de decisión escrito en Python que aplica la secuencia `limit -> exclusion -> missing_info -> ready`. El modelo nunca aprueba ni rechaza una reclamación: solo propone evidencias, y cualquier fallo (timeout, OOM, JSON inválido o cita no literal) se convierte en una respuesta HTTP 503 con la indicación `Check manually`, nunca en una suposición.

Su relevancia actual es metodológica: documenta un caso de diseño "no fine-tune" con guardas estrictas (esquema JSON sin fences, verificación carácter a carácter de la subcadena contra la nota original, filtrado de negaciones, futuros y retractaciones) y una comparación explícita entre extracción por expresiones regulares, por LLM e híbrida. La evaluación principal publicada corresponde a la variante `regex`, que es la predeterminada, y no al modelo de lenguaje, cuyas pruebas en CPU son preliminares y de solo 5 muestras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct; el repositorio no entrena ni modifica pesos) |
| Parametros totales | 1,5 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada; evaluado unicamente con notas de taller en ingles |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible en la informacion proporcionada (el repositorio publica configuracion, prompt y politicas YAML, no pesos propios); el modelo base se distribuye como modelo de transformers |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado: es un paquete de configuración y evaluación para un sistema offline. La arquitectura efectiva es la del modelo base Qwen/Qwen2.5-1.5B-Instruct sin modificar, invocado con una revisión fijada y un prompt de sistema y de usuario idénticos a los usados en `server/warranty/model.py`. El modelo actúa exclusivamente como extractor de evidencias: devuelve fragmentos verbatim de las notas de trabajo del mecánico y todo el razonamiento de decisión (límites, exclusiones, información faltante y estado listo) se ejecuta en Python fuera del modelo.

No se realizó fine-tuning, RLHF, DPO ni ajuste alguno de pesos, y la model card lo indica de forma explícita con la etiqueta `no-fine-tune`. Los ficheros que acompañan al sistema son `extraction_config.yaml` (configuración de decodificación y de ejecución), `prompt.txt` (plantillas exactas de sistema y usuario), `policies/old-v1.yaml` (reglas originales derivadas de `rules.csv`) y `policies/new-v2.yaml` (reglas actualizadas del Warranty Notice 2: batería 18 meses, compresor de aire acondicionado 80.000 km, bomba de agua sin `pressure_test`, inyector y ECU requieren `photos`). Las guardas incluyen análisis estricto de esquema JSON sin bloques markdown ni reparación automática, verificación de subcadena exacta carácter a carácter contra la nota original, y filtrado de negaciones, futuros y retractaciones, de modo que expresiones como `"pressure test to be done"` se rechazan.

## Capacidades

- Extracción de información: propuesta de fragmentos literales de evidencias a partir de notas de taller de mecánicos.
- Salida estructurada en JSON estricto, sin bloques de código markdown ni reparación automática posterior.
- Verificación de citas verbatim: cada cita debe ser una subcadena exacta de la nota original.
- Filtrado de negaciones, enunciados en futuro y retractaciones para evitar evidencias engañosas.
- Operación completamente offline mediante `local_files_only=True` y variables de entorno de desconexión del hub.
- Delegación de la decisión a Python: secuencia determinista `limit -> exclusion -> missing_info -> ready`.
- Gestión segura de fallos: cualquier timeout, OOM, JSON inválido o cita no literal devuelve HTTP 503 con `Check manually`.
- Versionado de políticas mediante ficheros YAML (`old-v1.yaml`, `new-v2.yaml`) para añadir expresiones de exclusión nuevas sin reentrenar.
- Modos alternativos de extracción: `regex` (predeterminado), `llm` e `hybrid`, seleccionables mediante la variable `EXTRACTOR`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles; el diseño limita explícitamente al modelo a la propuesta de evidencias.
- Capacidades multilingües: no disponibles; la evaluación se realizó solo con notas en inglés.

## Casos de uso

- Tramitación de reclamaciones de garantía en talleres: el sistema extrae evidencias literales de las notas del mecánico y un motor en Python aplica los límites de la póliza (por ejemplo, batería 18 meses o compresor de aire acondicionado 80.000 km) para clasificar cada reclamación como lista, con información faltante o excluida.
- Despliegue en entornos sin conectividad: gracias a la carga estrictamente local con revisión fijada, el sistema puede ejecutarse en instalaciones aisladas de red, con trazas reproducibles al estar pineada la revisión del modelo.
- Auditoría y trazabilidad de decisiones: al exigir citas verbatim verificadas carácter a carácter contra la nota original, cada decisión puede auditarse mostrando el fragmento exacto que la motivó.
- Separación de responsabilidades en pipelines regulados: el modelo solo propone evidencias y Python decide, lo que evita que el LLM apruebe o rechace reclamaciones por sí mismo.
- Actualización de políticas sin reentrenar: los cambios normativos (Warranty Notice 2) se incorporan mediante ficheros YAML versionados (`policies/new-v2.yaml`) que añaden condiciones como la exigencia de `photos` en inyector y ECU.
- Detección segura de casos dudosos: ante timeout, OOM, JSON inválido o cita no literal, el sistema devuelve HTTP 503 con `Check manually` en lugar de adivinar, integrándose en flujos de revisión humana.
- Comparativa y selección de método de extracción: el repositorio permite evaluar variantes `regex`, `llm` e `hybrid` con las métricas Decision F1, Missing F1 y Evidence F1, útil como referencia para decidir cuándo un LLM aporta valor frente a reglas.
- Ejemplo de ingeniería de guardas para extracción de información: sirve como plantilla para sistemas que requieren JSON estricto, citas verificadas y degradación controlada.

## Benchmarks y rendimiento

Evaluación completa con 100 reclamaciones de validación (`val.csv`, política `old`):

| Diseño | Filas | Revisión manual | JSON válido | Decision F1 (macro) | Missing F1 | Evidence F1 | Cita exacta en la nota | Latencia p50 / p95 | Memoria GPU |
|---|---|---|---|---|---|---|---|---|---|
| `regex` (predeterminado) | 100 | 0 | 100,0 % | 0,811 | 0,749 | 0,868 | 100,0 % | 0 ms / 1 ms | no aplica (sin modelo) |

Nota de la model card: la primera ejecución en held-out de `regex`, antes de dos correcciones de errores (manejo de `"no."` antes de códigos y corrección tipográfica que convertía `"week"` en `"weep"`), obtuvo Decision F1 0,811, Missing F1 0,715, Evidence F1 0,836, JSON válido 100,0 % y cita exacta 100,0 %. No se añadieron frases de evidencia procedentes de `val.csv`.

Muestra preliminar de 5 reclamaciones en CPU (`val_sample.csv`), no comparable directamente con la evaluación completa de `regex`:

| Diseño | Filas | Revisión manual | JSON válido | Decision F1 (macro) | Missing F1 | Evidence F1 |
|---|---|---|---|---|---|---|
| `llm` (muestra CPU) | 5 | 2 | 60,0 % | 0,500 | 0,600 | 0,154 |
| `hybrid` (muestra CPU) | 5 | 1 | 80,0 % | 0,722 | 0,600 | 0,471 |

Modos de fallo conocidos declarados en la model card:

- Con `regex`, los 22 errores de decisión en `val.csv` fueron falsos negativos seguros (predicción `ready` convertida en `missing_info`), por ejemplo introducciones de queja no vistas (`"customer told whole car judders coming downhill"`, V0028), unidades de prueba no vistas (`"SOH came 33 precent"`, V0027), verbos de fuga no vistos (`"seeping at pump to block face"`, V0060), paráfrasis seguras frente a negación (`"plenty of pad left so not worn"`, V0011) y límites de fragmento ajustados que reducen el solapamiento por debajo de 0,5 (`"0.051 mm"` frente a `"0.051 mm on front right"`, V0047).
- Con `llm` y `hybrid` en CPU, la inferencia más lenta provocó timeouts y citas no verbatim ocasionales, gestionadas de forma segura devolviendo `Check manually`.
- La formulación no vista de exclusiones es el modo de fallo de mayor riesgo: una exclusión expresada de forma novedosa podría no detectarse y producir un `ready`. La mitigación indicada es añadir frases nuevas mediante ficheros YAML de política versionados.
- La evaluación se realizó únicamente con notas de taller en inglés.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada para el modelo base; el repositorio no publica requisitos de memoria. La evaluación de `regex` no requiere modelo ni GPU (memoria GPU: no aplica).
- GPU recomendadas: no disponibles en la información proporcionada. Las pruebas de `llm` e `hybrid` publicadas se ejecutaron en CPU.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: carga mediante `transformers` con `local_files_only=True`, `HF_HUB_OFFLINE=1` y `TRANSFORMERS_OFFLINE=1`; el repositorio no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: para `regex`, latencia p50 de 0 ms y p95 de 1 ms sobre 100 filas. Para `llm` e `hybrid` no se publican cifras de latencia; la model card señala que en CPU la inferencia lenta causó timeouts.
- Estado de la evaluación en GPU: pendiente. `EXTRACTOR=regex` sigue siendo el valor predeterminado hasta que una evaluación completa en GPU de `llm` y `hybrid` sobre las 100 reclamaciones de `val.csv` justifique el cambio.

## Comparativa con modelos similares

| Aspecto | warranty-claim-checker (`Qwen2.5-1.5B-Instruct` sin modificar) | Extracción con `regex` (predeterminada) | Solución `hybrid` (muestra CPU) | Solución `llm` (muestra CPU) |
|---|---|---|---|---|
| Enfoque | Extracción con LLM base y prompt JSON estricto | Reglas y expresiones regulares en Python | Combinación de reglas y LLM | Solo LLM |
| Parámetros / modelo | 1,5 mil millones, sin ajuste | Ninguno | 1,5 mil millones | 1,5 mil millones |
| JSON válido | 60,0 % (muestra de 5) | 100,0 % (100 filas) | 80,0 % (muestra de 5) | 60,0 % (muestra de 5) |
| Decision F1 (macro) | 0,500 (muestra de 5) | 0,811 (100 filas) | 0,722 (muestra de 5) | 0,500 (muestra de 5) |
| Missing F1 | 0,600 (muestra de 5) | 0,749 (100 filas) | 0,600 (muestra de 5) | 0,600 (muestra de 5) |
| Evidence F1 | 0,154 (muestra de 5) | 0,868 (100 filas) | 0,471 (muestra de 5) | 0,154 (muestra de 5) |
| Licencia | apache-2.0 | No disponible | apache-2.0 | apache-2.0 |

Los resultados de las muestras de 5 filas en CPU no son directamente comparables con los de la evaluación completa de `regex` de 100 filas, según advierte la propia model card. No se dispone de datos sobre modelos comparables de terceros ni de datos de referencia para el modelo base fuera de este repositorio.

## Limitaciones y advertencias

- El modelo de lenguaje nunca decide: solo propone evidencias verbatim. Cualquier decisión de aprobación, rechazo o información faltante se calcula en Python; usar el LLM como decisor va contra el diseño publicado.
- Riesgo de alucinación mitigado, no eliminado: las citas no verbatim se detectan por comprobación exacta de subcadena y provocan `Check manually` (HTTP 503), pero el sistema depende de las guardas para no propagar salidas incorrectas.
- Exclusiones no vistas: es el modo de fallo de mayor riesgo; una exclusión redactada de forma novedosa puede pasar desapercibida y producir un `ready`. Debe mantenerse el versionado de políticas YAML y revisar periódicamente las frases de exclusión.
- Dominio y idioma limitados: evaluación únicamente con notas de taller de mecánicos en inglés. Cualquier uso con otro idioma u otro dominio no está validado.
- Alias y variantes en los datos: las reglas `regex` muestran 22 falsos negativos seguros en `val.csv` por fraseo no visto (introducciones de queja, unidades de medida, verbos de fuga, negaciones y límites de fragmento con solapamiento inferior a 0,5).
- Rendimiento de las variantes con LLM: las métricas publicadas para `llm` y `hybrid` provienen de solo 5 muestras en CPU y presentan JSON inválido en un 40 % y un 20 % de los casos, además de timeouts y citas no verbatim; no son aptas como predeterminadas sin la evaluación completa en GPU que la propia model card considera pendiente.
- Reproducibilidad: la revisión del modelo base está fijada (`989aa7980e4cf806f80c7fef2b1adb7bc71aa306`); cambiar de revisión invalida las comparaciones.
- Repositorio con 0 descargas y 0 likes en la fecha de la ficha; no hay evidencia de adopción ni mantenimiento continuado por parte de la comunidad.
- Licencia: apache-2.0 en el repositorio, lo que permite uso comercial y modificación con atribución; debe verificarse también la licencia y las condiciones del modelo base Qwen2.5-1.5B-Instruct antes de un despliegue comercial.
- En producción: cualquier error de infraestructura (timeout, OOM), de formato (JSON inválido) o de verificación (cita no literal) deriva en `Check manually`; debe dimensionarse el flujo de revisión humana para absorber esa carga, especialmente en entornos con CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shayhari/warranty-claim-checker
- Código fuente en GitHub: https://github.com/shayhari00/warranty-claim-checker
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
