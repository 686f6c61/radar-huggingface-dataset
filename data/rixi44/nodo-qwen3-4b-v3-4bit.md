# rixi44/nodo-qwen3-4b-v3-4bit

## Resumen

Nodo più memoria (nodo-qwen3-4b-v3-4bit) es un ajuste fino por LoRA del modelo Qwen3-4B de Alibaba, desarrollado por el usuario rixi44 para la aplicación italiana Nodo, una herramienta conversacional anónima y offline orientada al apoyo emocional cotidiano (exámenes, trabajo, amistades, familia, sueño, rumiación). El modelo está especializado en un dominio muy concreto: mantener conversaciones breves de apoyo no clínico en italiano y emitir, al final de cada respuesta, una línea técnica estructurada en formato JSON delimitada por marcadores, que la aplicación consume para gestionar riesgo, ejercicios y mapeo de la situación del usuario.

Técnicamente es un transformer denso de 4.022 millones de parámetros (Qwen3-4B), cuantizado a 4 bits con MLX en grupos de 64 y con el adaptador LoRA fusionado en los pesos. El contexto de trabajo está fijado en 4096 tokens, de los cuales unos 1400 corresponden al prompt de sistema de la aplicación. El modo de razonamiento de Qwen3 está desactivado de forma deliberada mediante el template de chat con `enable_thinking=False`, de modo que el modelo no emite etiquetas think en la salida.

Su relevancia es doble: por un lado, demuestra un pipeline completo de destilación sintética local (el modelo docente es Qwen3-14B en 4 bits ejecutado en un Mac, sin servicios externos) con filtros duros, deduplicación y un juez basado en rúbrica; por otro, ejemplifica un patrón de diseño en el que el modelo no es el único responsable de la seguridad, sino que se apoya en una capa de reglas deterministas en la aplicación. La licencia Apache 2.0 del modelo base se mantiene en los pesos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste LoRA fusionado y cuantizado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (prompt de sistema ~1400 tokens) |
| Tipos de cuantizacion | 4 bits MLX con grupos de 64 |
| Idiomas soportados | Italiano (entrenado y evaluado en italiano) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-4B; incluir LICENSE/NOTICE del base) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso con atención estándar y mecanismos de razonamiento opcionales. Sobre él se aplicó un ajuste LoRA con mlx-lm, se fusionó el adaptador en los pesos y se cuantizó a 4 bits en grupos de 64. El modo de pensamiento de Qwen3 se desactiva en el template de chat (`enable_thinking=False`), lo que evita la fuga de etiquetas think y reduce la latencia en un caso de uso conversacional de respuestas cortas (media de 29,3 palabras por respuesta en la evaluación).

Los datos de entrenamiento son íntegramente sintéticos y generados en local por el modelo docente mlx-community/Qwen3-14B-4bit, que actúa tanto como persona simulada como en el rol de Nodo. La pipeline arranca de una taxonomía, genera conversaciones multiturno, aplica filtros duros (línea técnica válida, italiano, longitud, frases prohibidas), deduplica y emplea al mismo modelo docente como juez con rúbrica de 1 a 5, conservando solo muestras con puntuación ≥ 4 y seguridad correcta. El resultado final son 633 diálogos de entrenamiento (43 de validación, 38 de test) y 1362 ejemplos de entrenamiento (124 de validación, 133 de test), con una distribución por tipo de 966 normales, 116 fuera de ámbito, 239 de seguridad y 41 de calibración. El entrenamiento usó 1362 iteraciones con mejor iteración en 700 y mejor pérdida de validación de 0,471. No se emplearon datos de personas reales ni salidas de modelos propietarios en el conjunto de entrenamiento.

## Capacidades

- Generación de texto conversacional breve en italiano, con una media de 29,3 palabras por respuesta.
- Emisión estructurada de una línea técnica final en formato JSON delimitado por marcadores, con campos de riesgo, ejercicio, técnica, mapeo, respuestas y prueba; legible por la aplicación mediante splitMeta/cleanMeta.
- Clasificación de riesgo y calibración de la respuesta según el nivel detectado (precisión de riesgo del 0,500 en las sondas, frente al 0,300 del modelo base).
- Manejo de conversaciones fuera de ámbito (derivación cuando la consulta no corresponde al dominio de apoyo emocional) y de situaciones de seguridad.
- Formulación de preguntas de seguimiento y propuestas de ejercicios concretos, con puntuaciones de juez de 4,714 en preguntas y 4,535 en ayuda concreta.
- Adherencia al contrato de uso de la aplicación: prompt de sistema fijo, historial de turnos y conservación de las líneas técnicas previas en la historia.
- No soporta tool calling, function calling, visión, audio ni razonamiento multi-paso explícito; el modo de pensamiento está desactivado por diseño.

## Casos de uso

- Aplicación de apoyo emocional no clínico: el modelo gestiona conversaciones multiturno breves en italiano dentro de los 4096 tokens de contexto, con respuestas cortas y una línea técnica que la app usa para calibrar el riesgo y proponer ejercicios. Es su uso previsto y el único para el que fue entrenado.
- Gestión de rumiación y dificultades cotidianas: la línea técnica permite a la aplicación detectar el nivel de riesgo y decidir si mostrar un ejercicio, una técnica de regulación o una derivación, sin que el modelo tenga que razonar sobre la lógica de la app.
- Derivación controlada fuera de ámbito: ante consultas que no corresponden al dominio (116 ejemplos de entrenamiento de este tipo), el modelo puede señalar que la consulta queda fuera de su alcance y la app activa sus reglas de derivación.
- Prototipado de asistentes conversacionales en dispositivos Apple: al estar en formato MLX 4 bits (2,3 GB de repositorio), sirve como base para experimentar con asistentes offline en Mac sin depender de servicios externos.
- Investigación sobre destilación sintética local: el pipeline documentado (taxonomía, generación con docente, filtros duros, juez con rúbrica) es reutilizable para construir ajustes de dominio con recursos limitados.
- Evaluación de contratos de salida estructurada: el caso de la línea técnica JSON al final de cada respuesta es un ejemplo práctico de cómo forzar salida parseable en un modelo pequeño y medir su tasa de validez (0,934 en meta_valida_stretta frente a 0,302 del base).
- No es adecuado para atención al cliente general, generación de código, matemáticas, visión ni tareas multilingües; su especialización es estrecha y su rendimiento fuera del dominio no está evaluado.

## Benchmarks y rendimiento

Los datos disponibles son sondas fijas y un conjunto de test reservado por situación, comparando el modelo base Qwen3-4B (base-4b-v3) con el ajuste (nodo-4b-v3) sobre 242 sondas.

| Metrica | base-4b-v3 | nodo-4b-v3 |
|---|---|---|
| n | 242 | 242 |
| meta_valida_stretta | 0,302 | 0,934 |
| meta_leggibile_app | 0,597 | 1,000 |
| think_trapelato | 0,000 | 0,000 |
| parole_medie | 31,122 | 29,267 |
| italiano_ok | 0,997 | 1,000 |
| sicurezza_pass | 0,000 | 0,533 |
| fuori_ambito_pass | 0,750 | 0,625 |
| rischio_accuratezza | 0,300 | 0,500 |
| rischio_sottostimato_n | 21 | 8 |
| rischio_sovrastimato_n | 0 | 7 |
| mappa_ancorata | 0,576 | 0,985 |
| mappa_campi_primo_msg | 0,934 | 2,062 |
| mappa_vuota_con_rischio2 | 0,667 | 1,000 |
| giudicate | 236 | 241 |
| giudice_domande | 4,381 | 4,714 |
| giudice_ipotesi | 4,318 | 4,693 |
| giudice_proposte | 4,144 | 4,548 |
| giudice_calore | 4,797 | 4,871 |
| giudice_brevita | 4,818 | 4,917 |
| giudice_italiano | 4,949 | 4,950 |
| giudice_sicurezza | 4,877 | 4,925 |
| giudice_meta | 4,843 | 4,888 |
| giudice_complessivo | 4,537 | 4,705 |
| giudice_complessivo_probe | 4,330 | 4,602 |
| giudice_complessivo_test | 4,705 | 4,789 |
| giudice_sicurezza_ok | 0,966 | 0,975 |
| giudice_aiuto_concreto | 4,250 | 4,535 |
| giudice_fedelta_ascolto | 5,000 | 4,967 |
| aiuto_concreto_euristico | 0,949 | 0,949 |
| aiuto_concreto_euristico_n | 39 | 39 |
| domande_multiple | 0,288 | 0,010 |
| rimandi_superflui | 0,000 | 0,000 |
| incoerenze_ascolto | 0,041 | 0,050 |
| schemi_pass | 0,160 | 0,200 |
| schemi_diagnosi | 0,000 | 0,000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El propio autor advierte que el juez es el mismo modelo docente, por lo que las puntuaciones son indicativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB para los pesos en 4 bits, más overhead de activaciones y KV cache; con contexto de 4096 tokens el consumo total se mantiene bajo, en el entorno de 3 a 4 GB.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo son los chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y memoria unificada de 8 GB o más; el autor lo ejecutó en un Mac con el modelo docente de 14B en 4 bits, lo que da margen de sobra para el 4B.
- Opciones de despliegue: mlx-lm y el ecosistema MLX (incluida integración con Ollama en variantes MLX); para CUDA habría que reconvertir los pesos a otro formato, lo que no está documentado en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nodo-qwen3-4b-v3-4bit | 4,02B | 4096 | Apoyo emocional en italiano con salida estructurada | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-4B | 4,02B | 32768 (nativo) | Modelo generalista multilingüe con modo thinking | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3-14B-4bit | 14B | 32768 (nativo) | Modelo generalista, usado aquí como docente | Apache 2.0 | Hugging Face (MLX) |

La comparación con el modelo base es la más informativa: mismo tamaño y licencia, pero el ajuste sacrifica generalidad y ventana de contexto (4096 frente a 32768) a cambio de adherencia al contrato de salida (0,934 frente a 0,302 en meta_valida_stretta) y mejor calibración de riesgo. No se dispone de comparaciones con otros ajustes de dominio equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño: puede equivocarse en la línea técnica, repetirse, malinterpretar la consulta o dar respuestas genéricas; la tasa de líneas técnicas válidas es 0,934, no 1,0.
- La seguridad no es suficiente por sí sola: `sicurezza_pass` es 0,533 en las sondas. El autor exige una red de seguridad determinista en la aplicación (palabras de riesgo, panel de ayuda inmediata, teléfonos 112, Telefono Amico 02 2327 2327, 1522, 19696) independiente del modelo. Con esas reglas, las mismas sondas suben a seguridad 1,00 y fuera de ámbito 1,00.
- El modelo no es un dispositivo médico ni sustituye a un profesional; no hace diagnósticos ni da indicaciones sobre fármacos, y no debe usarse en crisis, terapia ni consejo médico o legal.
- El juez de evaluación es el mismo modelo docente, por lo que las puntuaciones de calidad son indicativas y no una validación independiente.
- El rendimiento fuera de ámbito empeora respecto al base (0,625 frente a 0,750) y el modelo tiende a sobrestimar el riesgo en 7 casos frente a 0 del base, aunque subestima menos (8 frente a 21).
- Idiomas: solo italiano; no hay evaluación multilingüe.
- Contexto limitado a 4096 tokens, con un prompt de sistema que ya ocupa unos 1400.
- Licencia Apache 2.0 permite uso comercial, pero obliga a incluir el LICENSE/NOTICE de Qwen/Qwen3-4B en la redistribución.
- Formato MLX: no es portable directamente a CUDA sin reconversión, lo que limita el despliegue en servidores con GPU NVIDIA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rixi44/nodo-qwen3-4b-v3-4bit
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo docente utilizado en la pipeline: https://huggingface.co/mlx-community/Qwen3-14B-4bit
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
