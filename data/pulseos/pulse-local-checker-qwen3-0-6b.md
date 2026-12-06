# PulseOS/pulse-local-checker-qwen3-0.6b

## Resumen

Pulse Local checker es un modelo Qwen3-0.6B afinado por PulseOS para una única tarea dentro de la aplicación de finanzas personales Pulse Local: leer una consulta sobre los registros económicos del usuario y devolver, en JSON estructurado, la operación de cálculo que esa consulta implica. No es un modelo conversacional; no responde preguntas ni genera frases, solo rellena un formulario fijo bajo una gramática JSON que restringe los valores a los nombres reales del hogar (categorías, cuentas, comercios).

La arquitectura de partida es Qwen3-0.6B, un transformer denso de 596 millones de parámetros con licencia Apache 2.0. El modelo se distribuye en formato GGUF y se ejecuta en local mediante `node-llama-cpp` dentro de la app de escritorio, con un contexto de 8.192 tokens y decodificación determinista (temperatura 0). Sustituye a Qwen3-4B-Instruct-2507 como segundo lector del sistema "Better understanding", reduciendo el tamaño del fichero de unos 2,5 GB a 0,4 GB.

Su relevancia reside en el diseño de verificación en dos vías: el código interpreta la consulta y el modelo la interpreta en paralelo, y solo se muestra una cifra cuando ambas lecturas coinciden. Según las pruebas publicadas por el autor en un conjunto sellado de 387 conversaciones, la tasa de respuestas con cifra incorrecta baja de aproximadamente el 23 % (solo código) al 6 % con este verificador, con un coste de latencia de 1,4 segundos por turno en un Mac con chip M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (configurado en la app); nativo de Qwen3-0.6B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles en la informacion proporcionada) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso con atención estándar y plantilla de chat propia de la familia Qwen3. No se trata de un modelo MoE ni híbrido. El autor no detalla en la model card el proceso de afinado (número de ejemplos, composición del dataset, uso de RLHF o DPO), por lo que esos datos no están disponibles. El entrenamiento está orientado a una tarea de extracción estructurada: mapear un mensaje en lenguaje natural a un esquema JSON con campos como `act`, `measure`, `subject_kind`, `period`, `from`, `to`, `breakdown`, `rank`, `exclude`, `min_amount`, `max_amount` o `top`.

La innovación principal no está en la arquitectura sino en el uso: el modelo opera bajo una gramática generada con `createGrammarForJsonSchema` de `node-llama-cpp`, que limita los valores de `subject` y `exclude` a los nombres presentes en los registros del hogar. La decodificación es determinista (temperatura 0, máximo 260 tokens, sin bloque de razonamiento) y el prompt de sistema inyecta la fecha actual, el mes en curso, los meses con datos y las listas de categorías, cuentas y comercios. Para consultas de seguimiento, el turno de usuario incluye los uno o dos mensajes previos con sus consultas antes del mensaje nuevo.

## Capacidades

- Extracción estructurada de intenciones de cálculo financiero a JSON con esquema fijo.
- Interpretación de consultas sobre transacciones propias: qué contar, sobre qué sujeto, en qué rango de fechas, con qué agrupación.
- Manejo de consultas de seguimiento que modifican solo parte de la consulta anterior.
- Restricción léxica a los nombres del hogar mediante gramática JSON, lo que evita inventar categorías o comercios.
- Decodificación determinista apta para verificación cruzada con código.
- No genera texto libre, no mantiene conversación y no responde preguntas.
- Sin soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Multilingüe limitado: solo inglés.

## Casos de uso

- Verificación de cálculos en una app de presupuesto personal: el modelo actúa como segundo lector que contrasta con el intérprete basado en código; si ambas lecturas coinciden se muestra la cifra, y si no, se pide confirmación al usuario. Es adecuado por su bajo coste (0,4 GB) y su salida JSON restringida.
- Extracción de intención en asistentes financieros de escritorio: convierte mensajes como "cuánto gasté en restaurantes en marzo" en una estructura de consulta ejecutable por el motor de la app, sin necesidad de un LLM grande.
- Desambiguación de consultas ambiguas sobre transacciones: al limitar los valores del esquema a los nombres reales del hogar, reduce interpretaciones erróneas de categorías o comercios inexistentes.
- Procesamiento de consultas de seguimiento en conversaciones multi-turno cortas: el prompt incluye los mensajes previos con sus consultas, lo que permite resolver "y en abril?" o "solo con la tarjeta".
- Aplicaciones de finanzas personales con requisito de privacidad estricta: al ejecutarse en local vía GGUF y `node-llama-cpp`, los registros y las preguntas no salen del dispositivo.
- Prototipado de pipelines de verificación en dos vías: sirve como ejemplo de patrón "código + modelo pequeño" para decidir cuándo mostrar un resultado y cuándo pedir confirmación.
- Filtrado previo de consultas antes de un modelo mayor: puede descartar o estructurar consultas simples y reservar el modelo grande para casos que requieran lenguaje natural.

## Benchmarks y rendimiento

Los datos publicados corresponden a la aplicación completa, no al modelo aislado. Conjunto sellado BudgetBench v3 (387 conversaciones no vistas), regla estricta "coincide o no seguro":

| Configuracion | Cifra incorrecta | Cifra correcta | No seguro |
|---|---|---|---|
| Solo codigo | 89 | 169 | 99 |
| Codigo + Qwen3-4B-Instruct-2507 (Pulse Local 0.4.18) | 24 | 93 | 254 |
| Codigo + este modelo (Pulse Local 0.4.19) | 23 | 158 | 187 |

Tasa de cifra incorrecta con este modelo: aproximadamente 6 de cada 100 respuestas (intervalo del 95 %: 2,6 %–9,4 %), frente a aproximadamente 23 de cada 100 sin verificador. En BudgetBench v4 (380 conversaciones), la app con este modelo mostró cifra incorrecta en aproximadamente 5 de cada 100, frente a 22 de cada 100 con solo código.

Coste en un Mac M4 con 24 GB de memoria:

| Modelo verificador | Segundos por turno (mediana) | Percentil 90 | Memoria máxima del proceso |
|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 15,1 | 18,4 | 5.164 MB |
| Este modelo | 1,4 | 1,7 | 2.964 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 0,4 GB; en la app, el proceso completo (modelo de chat, modelo de embeddings y verificador) alcanza 2.964 MB de memoria máxima en un M4 con 24 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de memoria libre es suficiente para el verificador en solitario; en el contexto de la app se recomienda disponer de 8 GB o más.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o Apple Silicon con memoria unificada.
- Opciones de despliegue: `node-llama-cpp` (el usado por la app), llama.cpp, Ollama y cualquier runtime compatible con GGUF. vLLM y TGI no están indicados en la información disponible.
- Latencia y throughput: 1,4 segundos de mediana y 1,7 segundos en el percentil 90 por turno en un M4 con 24 GB, medidos sobre la app completa con contexto de 8.192 tokens y salida máxima de 260 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Pulse Local checker (este modelo) | 596 M | 8.192 (configurado) | GGUF | Apache 2.0 | Extraccion JSON para finanzas personales en local |
| Qwen3-0.6B (base) | 596 M | No disponible en la informacion proporcionada | Safetensors, GGUF | Apache 2.0 | Modelo generalista conversacional |
| Qwen3-4B-Instruct-2507 | 4 B | No disponible en la informacion proporcionada | Safetensors, GGUF | Apache 2.0 | Modelo generalista; verificar en la app con mayor coste (15,1 s/turno, 5.164 MB) |

La comparación con alternativas de la misma categoría (modelos pequeños especializados en extracción estructurada) no está disponible en la información proporcionada. Frente a su base y al 4B, la diferencia medible es de latencia y memoria: 1,4 s frente a 15,1 s por turno y 2.964 MB frente a 5.164 MB de pico de proceso.

## Limitaciones y advertencias

- No es un modelo conversacional: no responde preguntas ni genera frases; cualquier uso fuera del esquema JSON previsto producirá resultados sin sentido.
- Solo inglés: no se ha entrenado ni evaluado para otros idiomas.
- Dependencia estricta del prompt, la gramática y los parámetros de decodificación documentados; con otra configuración los resultados publicados no aplican.
- Riesgo de alucinación estructural: aunque la gramática limita los valores a los nombres del hogar, puede asignar la operación equivocada; por eso el sistema exige coincidencia con el lector basado en código.
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3-0.6B, puede heredar los de su base.
- Limitación de contexto: 8.192 tokens, suficiente para consultas cortas con uno o dos turnos previos, pero no para historiales largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento fuera de la app Pulse Local.
- Las métricas publicadas describen la app completa, no el modelo aislado; no deben interpretarse como una puntuación independiente.
- El conjunto sellado v3 ya se ha usado, por lo que futuras afirmaciones sobre verificadores requerirán nuevos casos sellados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PulseOS/pulse-local-checker-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo sustituido: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de la app (referenciado en la model card): `pulse-local/app/electron/llm/secondReader.ts` y `worksheet/learned.ts`
- Página de BudgetBench: mencionada en la model card, URL no disponible en la información proporcionada.
