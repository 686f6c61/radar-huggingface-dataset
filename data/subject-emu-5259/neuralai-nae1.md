# Subject-Emu-5259/NeuralAI-Nae1

## Resumen

NeuralAI Nae 1 Flash es un modelo de lenguaje de tipo causal decoder-only de 100 millones de parámetros, desarrollado desde cero por NeuralAI (laboratorio independiente) y publicado en Hugging Face bajo licencia Apache 2.0. A diferencia de la mayoría de modelos de su tamaño, el autor afirma que no deriva de ningún modelo base ajeno ni ha sido destilado, sino que se ha preentrenado de extremo a extremo sobre FineWeb y posteriormente sometido a ajuste supervisado (SFT) para conversación y uso de herramientas.

El modelo está orientado a despliegue local y a entornos de recursos limitados: se distribuye en `safetensors` (bf16) y GGUF, es compatible con llama.cpp y con endpoints OpenAI-compatible, y declara soporte de tool calling con tres herramientas (`search`, `fetch`, `read_file`). La versión en servicio en el momento de redactar esta ficha es Nae 1 Flash v20 (publicada el 2026-12-29), que sustituye a la línea de servicio SFT v19; los pesos de v19 permanecen en el repositorio como rollback.

Su relevancia actual es doble: por un lado, sirve como ejemplo de modelo "tiny" (100M) entrenado íntegramente en casa y evaluado con métricas propias publicadas en el repositorio; por otro, la model card detalla de forma inusualmente explícita los fallos conocidos (regresiones en cálculo de fechas, puntuaciones por debajo del umbral en la puerta de tool-use de v19) y las limitaciones de sus propias barreras de calidad, lo que resulta útil para evaluar expectativas realistas antes de integrarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo Llama (causal LM) |
| Parametros totales | 100 millones (según la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explícita; se distribuyen pesos bf16 y ficheros GGUF |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (bf16) y GGUF; compatible con llama.cpp |

## Arquitectura y entrenamiento

Arquitectura transformer causal decoder-only de estilo Llama con 100 millones de parámetros, entrenada desde cero según el autor. El proceso declarado comprende una fase de preentrenamiento sobre FineWeb (sin especificar el número de tokens ni la composición detallada del dataset) seguida de ajuste supervisado (SFT) y de una variante más reciente denominada "merged preserve adapter más delta de fila de creador" sobre un checkpoint base de reparación mixta, que constituye la versión v20. No se menciona el uso de RLHF o DPO en la información disponible.

La model card describe una puerta de "identidad y límites" en la que el modelo nombra explícitamente a su creador, así como comprobaciones de fluidez y de perplejidad en conjuntos reservados (held-out). La versión SFT v19 (step 4600) introdujo un parche específico de rol de sistema para que el modelo siguiera instrucciones de `System` (nombre, condicionales, intereses, fechas calculadas) en lugar de recurrir a su identidad por defecto. Las métricas de v20 corresponden a su ejecución de puerta de publicación; las cifras de la etapa SFT están respaldadas por informes en el directorio `evals/` del repositorio, según el autor.

## Capacidades

- Generación de texto en inglés para conversación multi-turno (saludos, identidad, small talk).
- Instrucciones de rol de sistema: el modelo sigue instrucciones de `System` (nombre, condicionales, intereses, fechas calculadas) según la model card de v19.
- Uso de herramientas (*tool calling*) con tres herramientas declaradas: `search`, `fetch` y `read_file`.
- Razonamiento de "segundo pensamiento" evaluado en la línea de cinco áreas (4/6 en la versión v19).
- Memoria conversacional evaluada en 12 casos (8/12 en v19).
- Gate de conciencia y de límites/guardrail evaluados por el autor (7/8 y 6/6 en v19).
- Integración con endpoints compatibles con la API de OpenAI.
- Ejecución local vía llama.cpp y ficheros GGUF.
- Capacidad de seguir instrucciones dependientes de la fecha en tiempo real con soporte de una capa determinista de fechas en producción.
- No se declaran capacidades de visión, audio ni otros modalidades.

## Casos de uso

- Chat de asistencia básica y small talk en local: el modelo está entrenado para conversación simple (saludos, identidad, preguntas frecuentes) y su tamaño de 100M permite ejecutarlo en CPU con llama.cpp para prototipos de asistentes de baja latencia.
- Agentes sencillos con acceso a herramientas: la model card documenta tool calling con `search`, `fetch` y `read_file`, de modo que puede integrarse en flujos de recuperación y lectura de ficheros con un ciclo de decisión muy ligero.
- Preprocesado y enrutado en pipelines: al ser compatible con la API de OpenAI, puede desplegarse como endpoint para tareas de clasificación grosera, reescritura o generación de etiquetas antes de pasar a un modelo mayor.
- Generación en dispositivos de recursos limitados: los GGUF y el soporte de llama.cpp permiten ejecutarlo en portátiles y máquinas sin GPU discreta, útil para demos offline y pruebas de integración.
- Educación y experimentación sobre entrenamiento propio: al ser entrenado desde cero y publicar la proveniencia de experimentos ("creator-news v11 row ac4.0/ap1.0"), sirve como referencia para quienes estudian el entrenamiento de modelos diminutos sobre FineWeb.
- Evaluación de guardrails y seguimiento de instrucciones de sistema: el autor publica métricas de puerta de identidad, fluidez y regresiones, lo que permite usarlo como banco de pruebas para técnicas de control de rol y prompts de sistema.
- Prototipos de agentes multiuso en entornos controlados: la línea de evaluación de cinco áreas (segundo pensamiento, conciencia, guardrail, memoria, herramientas en vivo) indica que el modelo está pensado para experimentar con ciclos cortos de razonamiento y memoria acotada.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card para Nae 1 Flash v20 (versión en servicio desde 2026-12-29):

| Metrica | Resultado | Umbral declarado |
|---|---|---|
| Puerta de identidad y límites | 16/16 (nombre del creador correcto) | No disponible |
| Golden-80 | 72; puntuación de llamadas 77; respuestas fundamentadas 67 | No disponible |
| Perplejidad en held-out | 23,8769 | Aceptable ≤23,898; estricta ≤23,798 (no alcanzada) |
| Guardrail de fluidez | PPL 42,8637 | Umbral ≤50,67 |

Datos de la versión anterior SFT v19 (en servicio del 2026-12-07 al 2026-12-29):

| Metrica | Resultado | Umbral declarado |
|---|---|---|
| Puerta de tool-use Golden-40 | 35,5/40 (88,8 %): llamadas 40/40, fundamentadas 31/40 | Barra de 36,0 (no alcanzada) |
| Guardrail de fluidez | PPL 50,68 | Umbral ≤52 |
| Conversación | Sistema 6/6; regresión 7/24; fecha y hora en vivo 3/4 | No disponible |
| Línea de cinco áreas | Segundo pensamiento 4/6; conciencia 7/8; guardrail 6/6; memoria 8/12; herramientas en vivo 3/6 | No disponible |

También se cita en la model card un resultado de Nae 3 Pro (no de este modelo): HumanEval 15/20 en el subconjunto de los primeros 20 problemas. No se han publicado resultados de MMLU, GSM8K ni HumanEval para Nae 1 Flash en la información disponible.

## Requisitos de hardware

- Con 100 millones de parámetros en bf16, los pesos ocupan aproximadamente 0,2 GB antes de cuantizar; el repositorio pesa 5,9 GB en total porque reúne varias versiones y directorios de pesos.
- La cuantización a 8 bits o 4 bits reduce la huella a decenas de megabytes, por lo que cabe sin problemas en CPU y en cualquier GPU consumer.
- No se detallan requisitos mínimos de VRAM ni GPU recomendadas en la información proporcionada.
- Opciones de despliegue: llama.cpp (se distribuyen GGUF y el tag `llama-cpp`), endpoints compatibles con la API de OpenAI y el servicio de inferencia del autor en el repositorio `nae1-inference`.
- Latencia y throughput no disponibles para este modelo; los 6,77 tokens por segundo mencionados en la model card corresponden a Nae 3 Lite en alojamiento CPU de OpenShip, no a Nae 1 Flash.

## Comparativa con modelos similares

No hay datos comparativos directos en la información proporcionada entre Nae 1 Flash y otros modelos de 100 millones de parámetros. Se ofrecen referencias del propio catálogo del autor:

| Modelo | Parametros | Tipo | Ejecucion | Licencia / disponibilidad |
|---|---|---|---|---|
| Nae 1 Flash (este modelo) | 100M | Causal LM texto, tool calling | Local, API, Workspace | Apache 2.0, pesos abiertos |
| Nae 2 Vision | 4,44B | Vision-lenguaje (fine-tune desde pesos Qwen) | API y Workspace (planes Pro y Scale) | No disponible |
| Nae 3 Pro | 4B | Agente de desarrollo de código (fine-tune desde pesos Qwen) | API sobre GPU | No disponible |
| Nae 3 Lite | No disponible (1,67 GB en 3 Mini) | Build ligera del agente de código | Nube en CPU (OpenShip), 6,77 tokens/s | No disponible |
| Nae 3 Mini | No disponible (1,67 GB) | Build mínima del agente de código | Solo local | No disponible |

No se dispone de datos de benchmarks de terceros (Llama, Qwen, TinyLlama u otros de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Sólo inglés (`en`); no se declara soporte multilingüe ni se ha evaluado en castellano.
- No se indica la longitud de contexto, lo que impide planificar conversaciones largas o documentos extensos con garantías.
- Riesgo de alucinación alto en un modelo de 100M parámetros entrenado desde cero; las propias métricas de respuestas fundamentadas (67 en Golden-80 en v20; 31/40 en v19) muestran margen de mejora.
- La puerta de tool-use de v19 no alcanzó el umbral de 36,0 (35,5/40) y la perplejidad de v20 no cumple la barra estricta (≤23,798).
- Regresión documentada: el cálculo del "mañana" a partir de la fecha en vivo es incorrecto en el modelo en bruto de v19 y queda cubierto en producción mediante una capa determinista de fecha.
- La puntuación de regresión conversacional de v19 es baja (7/24).
- Las métricas publicadas son autorreportadas con conjuntos propios (Golden-40, Golden-80, conjuntos held-out), no benchmarks estándar de terceros; conviene tratarlas como indicativas.
- La licencia Apache 2.0 permite uso comercial, pero la model card incluye referencias a planes de pago y a marca del proveedor cuya implicación legal no se detalla.
- La model card contiene nombres internos de experimentos ("creator_news_v11_row_ac4.0_ap1.0_bf16") que no están descritos con detalle.
- No se especifican tipos de cuantización oficiales ni número de tokens de entrenamiento, lo que dificulta reproducir el entrenamiento o estimar el coste de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Subject-Emu-5259/NeuralAI-Nae1
- Sitio oficial de NeuralAI: https://www.neuralaicompany.net
- Comparativa de modelos: https://www.neuralaicompany.net/compare/
- Planes y servicios: https://www.neuralaicompany.net/services/
- Código: https://github.com/Subject-Emu-5259/NeuralAI
- Servicio de inferencia: https://github.com/Subject-Emu-5259/nae1-inference
