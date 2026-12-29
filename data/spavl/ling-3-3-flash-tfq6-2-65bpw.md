# spavl/Ling-3.3-flash-TFQ6-2.65bpw

## Resumen

Ling-3.3-flash-TFQ6-2.65bpw es una cuantización experimental del modelo inclusionAI/Ling-3.3-flash (560.000 millones de parámetros totales, 25.000 millones activos, arquitectura MoE) realizada por el usuario spavl con la herramienta TFQ de TensorFold. El pack está pensado para ejecutar el modelo en un único Mac con 256 GB de memoria unificada, algo inviable con los pesos FP8 originales.

La cuantización reduce los expertos enrutados (capas 4 a 71, 512 expertos por capa) a 2,5 bits mediante esquema TFQ6 (172,3 GB), mientras que las 630 matrices restantes se mantienen en 6 bits (11,1 GB) y el router, el indexador de atención dispersa, las normas y los embeddings conservan su precisión BF16 original (3,2 GB). El resultado son unos 2,67 bits por parámetro y un repositorio de 186,7 GB. El modelo es solo de texto: los pesos de visión no están incluidos.

Es relevante ahora porque demuestra una vía práctica de inferencia local de un MoE de 560.000 millones de parámetros en Apple Silicon, con decodificación especulativa mediante el drafter oficial Ling-3.3-flash-dspark. No obstante, su estado es experimental y depende exclusivamente del motor TensorFold: ningún otro runtime puede cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención dispersa (tipo bailing_moe_v3_vl), transformer |
| Parametros totales | 560.000 millones (modelo base); 1.599.244.864 en metadatos de pesos del Hub |
| Parametros activos | 25.000 millones |
| Longitud de contexto | 32.768 tokens en la configuración de referencia (soporta al menos 82.000 en pruebas de lectura) |
| Tipos de cuantizacion | TFQ6: 2,5 bits en expertos enrutados y 6 bits en el resto de matrices; BF16 en router, indexador, normas y embeddings |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | TFQ6 propietario (.tffp6 + tfq6_manifest.json); no compatible con safetensors convencional ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 560.000 millones de parámetros con 25.000 millones activos por token, y 512 expertos enrutados por capa desde la capa 4 hasta la 71. Incluye atención dispersa con un indexador específico, router, normas y embeddings que en este pack se conservan en BF16 tal como en el original. La cuantización se aplicó directamente desde los pesos FP8 originales con TFQ (commit `b937a2f`), en modo rápido y sin datos de calibración: la relación señal-ruido medida es de 14,08 dB para los expertos y 33,74 dB para las matrices de 6 bits (el modo exacto alcanzó 14,41 dB en los expertos con unas diez veces más tiempo de conversión).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base. La innovación destacable de este pack es el propio esquema TFQ6 combinado con la decodificación especulativa: el modelo acepta el drafter Ling-3.3-flash-dspark (revisión `75169994` o posterior, ya que los ficheros subidos el 25 de diciembre estaban corruptos), lo que casi duplica el rendimiento de escritura (de 22,4–22,6 a 55,7–65,6 tokens por segundo en código). El `config.json` incluido es el original y todavía declara FP8; TensorFold identifica el pack por los ficheros `.tffp6` y `tfq6_manifest.json`.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento matemático y resolución de problemas aritméticos (GSM8K).
- Generación de código en múltiples lenguajes (Python y JavaScript medidos) y con modo de pensamiento activado.
- Conocimiento general y respuesta a preguntas de cultura general (MMLU).
- Seguimiento de instrucciones complejas, con 20 de 20 aciertos en la prueba de instruction following.
- Manejo de contexto largo: 8 de 8 aciertos en pruebas de contexto largo; lectura eficiente de prompts de hasta 82.000 tokens.
- Soporte de esquemas JSON y llamadas a herramientas (tool calls requeridos) mediante `libtfgrammar`.
- Modo de pensamiento (thinking) activable, con etiquetas think, y decodificación especulativa mediante drafter.
- No incluye capacidades de visión: los pesos visuales del modelo base no se han incluido.

## Casos de uso

- Asistencia de código en local: el modelo genera código Python y JavaScript a 40–65 tokens por segundo con thinking y drafter; encaja en flujos de autocompletado y revisión de parches sobre un único Mac Studio sin enviar código a la nube.
- Agentes de código con tool calling: gracias al soporte de esquemas JSON y llamadas a herramientas mediante `libtfgrammar`, puede integrarse en agentes que ejecutan comandos o editan archivos, como se documenta para Claude Code en el repositorio de TensorFold.
- Atención al cliente multilingüe (inglés y chino): conversaciones multi-turno con 32.768 tokens de contexto, con reutilización del prompt cacheado entre mensajes de seguimiento para reducir latencia perceptual.
- Análisis de documentos largos en local: la lectura de prompts de 16K a 82K tokens a 730–790 tokens por segundo permite resumir o extraer información de contratos o informes sin conexión externa.
- Razonamiento matemático y tutoring: los resultados de GSM8K (94/100) y el modo thinking lo hacen adecuado para asistencia educativa offline en entornos con requisitos de privacidad.
- Investigación en cuantización de MoE: el pack y su proceso de conversión (TFQ, sin calibración, SNR medido) sirven como referencia reproducible para estudiar el impacto de 2,5 bits en expertos sobre calidad de salida.
- Inferencia privada on-premise en hardware Apple: organizaciones que ya disponen de Mac con 256 GB (M5 Ultra) pueden desplegar un modelo de 560.000 millones sin GPUs dedicadas ni costes de API.

## Benchmarks y rendimiento

Resultados medidos en un Mac Studio con M5 Ultra (64 núcleos GPU, 256 GB), contexto de 32.768 tokens, una petición a la vez y temperatura 0:

| Prueba | Resultado |
|---|---|
| GSM8K, 100 preguntas | 94/100 |
| MMLU, 100 preguntas | 88/100 |
| Instruction following | 20/20 |
| Contexto largo | 8/8 |
| HumanEval, thinking activado, límite de 6.000 tokens | 157/164 |

Los 7 fallos de HumanEval alcanzaron el límite de 6.000 tokens; reintentados con 16.000 tokens pasaron 5 de 7. Las tareas 47 y 116 fallaron siempre (los ejemplos contradicen el enunciado). En una build más reciente del test branch: 209/228 en los cuatro primeros tests (frente a 210); HumanEval detenido en la tarea 116 con 109 aprobadas, y 34/40 en cuatro repeticiones de las 10 tareas fallidas (31/40 en una build anterior).

Velocidad en tokens por segundo (escritura de 512 tokens tras prompt corto, thinking desactivado, dos ejecuciones):

| Prueba | `main` | PR #12217 |
|---|---|---|
| Código, drafter, temperatura 0 | 55,7 | 65,6 |
| Código, drafter, muestreo recomendado | 47–49 | 55–58 |
| Chat, drafter, temperatura 0 | 38,4 | 45,4 |
| Chat, drafter, muestreo recomendado | 39 | 46–47 |
| Escritura sin drafter | 22,4–22,6 | 24,1–24,4 |
| Lectura de prompt de 8.192 tokens | 188 | 205 |
| Lectura de prompt de 32.000 tokens | 184 | 201 |

En el test branch actual: lectura de prompt a ~790 tok/s por servidor (16K), 840 tok/s en prueba de motor a 8K, 782 a 32K y 730 a 82K; escritura de 51 tok/s de media en 40 respuestas de HumanEval con thinking y muestreo recomendado; 28–33 tok/s sin drafter en una build anterior.

## Requisitos de hardware

- Un único Mac con 256 GB de memoria unificada (referencia: Mac Studio M5 Ultra, 64 núcleos GPU); con el drafter cargado queda aproximadamente un 22 % de los 256 GB libre y sin swap.
- No cabe en GPUs de consumo (RTX 4090, etc.) por tamaño del pack (186,7 GB) y por dependencia exclusiva de TensorFold en Apple Silicon.
- Motor de inferencia: TensorFold (rama `main`, build con Zig 0.17.0) o el test branch `ling33-tfq6`; el test branch lee prompts unas cuatro veces más rápido según el autor, pero solo debe usarse con Ling.
- Decodificación especulativa: drafter Ling-3.3-flash-dspark en revisión `75169994` o posterior.
- Llamadas a herramientas y JSON: requiere `libtfgrammar`.
- Latencia estimada: hasta 65,6 tokens por segundo generando código con drafter y 201–205 tokens por segundo leyendo prompts de 32K; los prompts de seguimiento reutilizan lo ya leído.
- Opciones de despliegue: servidor `tensorfold-native serve` con flags `--context 32768 --parallel 1 --prompt-cache-gib 8 --loop-guard`; no hay soporte en vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros (total / activos) | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-TFQ6-2.65bpw (este pack) | 560.000 M / 25.000 M | 32.768 (pruebas hasta 82K) | MIT | Solo TensorFold (experimental) | 89 descargas, 0 likes; creado 26-12-2026 |
| inclusionAI/Ling-3.3-flash (original FP8) | 560.000 M / 25.000 M | No disponible | No disponible en esta ficha | No especificado | Modelo base oficial de inclusionAI |
| inclusionAI/Ling-3.3-flash-dspark (drafter) | No disponible | No disponible | No disponible en esta ficha | TensorFold | Complemento oficial para decodificación especulativa |

No se dispone de datos de benchmarks ni especificaciones de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al linaje del propio modelo.

## Limitaciones y advertencias

- Estado experimental: ninguna versión publicada de TensorFold carga este pack; solo `main` tras el PR #12153 (27 de diciembre de 2026) y el test branch del autor, que modifica código TFQ6 compartido con otros modelos y no está probado con ellos.
- Exclusividad de motor: incompatible con vLLM, llama.cpp, Ollama, TGI y cualquier runtime que no sea TensorFold.
- El `config.json` conserva la configuración FP8 del original; no debe usarse como fuente fiable de dtype.
- Pensamiento en bucle: el autor documenta que una build anterior se quedaba atascada en dos tareas de HumanEval a temperatura 0; de ahí la recomendación de `--loop-guard`.
- Sin visión: los pesos visuales del modelo base están excluidos; no sirve para tareas multimodales pese al sufijo `_vl` de la arquitectura.
- Idiomas limitados a inglés y chino; rendimiento en otros idiomas no evaluado.
- Riesgo de alucinación y sesgos inherentes al modelo base: no se han publicado evaluaciones de seguridad, sesgo o toxicidad en la información disponible.
- Dependencia de revisiones concretas del drafter: las revisiones hasta `209b980d` (25 de diciembre) estaban corruptas.
- El README no documenta restricciones adicionales más allá de la licencia MIT, que permite uso comercial, pero combinada con la dependencia de un runtime experimental sin garantías de estabilidad.

## Enlaces

- Repositorio del pack en Hugging Face: https://huggingface.co/spavl/Ling-3.3-flash-TFQ6-2.65bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Motor TensorFold: https://github.com/ashhart/TensorFold
- Herramienta de cuantización TFQ: https://github.com/ashhart/TFQ
- PR de soporte en main: https://github.com/ashhart/TensorFold/pull/12153
- PR de optimización de escritura: https://github.com/ashhart/TensorFold/pull/12217
- Test branch del autor: https://github.com/spavlenko/TensorFold/tree/ling33-tfq6
