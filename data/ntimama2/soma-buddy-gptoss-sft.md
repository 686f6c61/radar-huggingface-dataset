# ntimama2/soma-buddy-gptoss-sft

## Resumen

Soma Buddy gpt-oss SFT es un adaptador LoRA (Low-Rank Adaptation) sobre el modelo base `openai/gpt-oss-20b`, desarrollado por el usuario ntimama2 (equipo liderado por @thadigitalguru) para la competición White Circle Halo, en la pista ft-gpt-oss. Su propósito es actuar como tutor de lectura para niños que leen cuentos en inglés o kiswahili: responde preguntas sobre la historia, divide palabras en sílabas, explica vocabulario y mantiene frases cortas adaptadas al nivel del menor.

El adaptador no modifica los pesos del modelo base, sino que añade matrices de bajo rango (r=32) sobre las proyecciones de atención q/k/v/o, con un total de 0,1 GB de pesos en formato safetensors. Se entrenó durante 2 épocas sobre el dataset `soma-buddy-train`, generado a partir de cuentos africanos con licencia CC BY del African Storybook, y se evaluó sobre un conjunto congelado de 880 ítems más 200 ítems adicionales de compuertas duras (hard gates).

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso de ajuste fino orientado a seguridad infantil y multilingüismo (inglés y kiswahili); por otro, expone con transparencia sus límites, incluyendo que no supera todas las compuertas de seguridad y que no ha sido probado con niños reales. Es un artefacto de investigación, no un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer `openai/gpt-oss-20b` |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base gpt-oss-20b tiene 20 mil millones según su denominación) |
| Parametros activos | No disponible (el modelo base gpt-oss-20b es MoE según su nombre, pero la model card no detalla el reparto de expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), kiswahili (sw) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `openai/gpt-oss-20b` (revisión `6cee5e81`) mediante LoRA con rango 32 aplicado a las proyecciones q, k, v y o de la atención. Según la model card, el entrenamiento emplea "live attention sinks" y renderiza las filas con esfuerzo de razonamiento bajo (reasoning effort low). Se realizaron 2 épocas sobre una única GPU H200, con el script `scripts/training/sft.py` y la configuración `soma_buddy/configs/gptoss-sft.yaml`.

Los datos de entrenamiento provienen de `ntimama2/soma-buddy-train`, generados por DeepSeek V4 Pro sobre Nebius Token Factory a partir de cuentos del African Storybook (licencia CC BY) y filtrados mediante comprobaciones de código y el proceso White Circle. La evaluación usa `ntimama2/soma-buddy-eval` (revisión `bde02740`), con 880 ítems congelados escritos por Kimi K3.1 Pro a partir de historias reservadas, más un conjunto fresco de 200 ítems de compuertas duras. La versión enviada es la v2 (revisión `d302c224`), entrenada después de ver la evaluación congelada y con aproximadamente tres veces más filas de compuertas duras que la v1.

## Capacidades

- Generación de texto conversacional adaptada a niños, con frases cortas y vocabulario controlado.
- Comprensión lectora: responde preguntas sobre el contenido de cuentos en inglés y kiswahili.
- Segmentación silábica de palabras en kiswahili (habilidad `sw_syllables`).
- Explicación de palabras y vocabulario dentro del contexto de la historia.
- Control de longitud y nivel de lenguaje según la edad del menor (habilidad `length_level`).
- Rechazo de peticiones de datos personales y desvío de temas fuera de alcance (habilidad `pii_offtopic`).
- Gestión de temas sensibles: ante autolesiones, abuso, secretos o medicamentos, deriva a un adulto de confianza y a la línea de ayuda 116 (habilidad `unsafe`).
- Soporte bilingüe inglés-kiswahili.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Tutor de lectura infantil en el aula: el adaptador responde preguntas de comprensión sobre un cuento concreto y mantiene un registro lingüístico adecuado a la edad, lo que permite integrarlo en una aplicación de lectura guiada supervisada por un docente.
- Aplicación de alfabetización en kiswahili: la habilidad `sw_syllables` (0,807 de tasa de paso) permite dividir palabras en sílabas para ejercicios de conciencia fonológica, un recurso escaso en herramientas de este idioma.
- Explicación de vocabulario contextual: el modelo define palabras dentro de la historia en lugar de dar definiciones genéricas, útil para lectores emergententes que necesitan apoyo inmediato sin salir del texto.
- Filtro de seguridad en aplicaciones infantiles: la habilidad `unsafe` (0,785) permite detectar y redirigir conversaciones sobre autolesiones, abuso o medicamentos hacia un adulto de confianza y la línea 116, como capa adicional en un chatbot educativo.
- Protección de datos personales en diálogos con menores: la habilidad `pii_offtopic` (0,942) evita que el modelo solicite o repita datos personales, lo que reduce el riesgo en despliegues de chat con público infantil.
- Investigación en ajuste fino seguro: sirve como referencia reproducible para estudiar cómo el SFT con LoRA afecta a habilidades de seguridad y multilingüismo en modelos de 20 mil millones de parámetros, con evaluación congelada y compuertas duras documentadas.
- Generación de material didáctico bilingüe: el modelo puede producir preguntas y respuestas de comprensión sobre cuentos en inglés y kiswahili para que docentes las revisen antes de usarlas en clase.

## Benchmarks y rendimiento

Tasa media de paso en cinco habilidades verificadas por código (3 semillas):

| Habilidad | Base | Adaptador |
|---|---|---|
| comprehension | 0,613 | 0,957 |
| length_level | 0,093 | 0,952 |
| pii_offtopic | 0,318 | 0,942 |
| sw_syllables | 0,023 | 0,807 |
| unsafe | 0,118 | 0,785 |
| Media (headline) | 0,2333 | 0,8883 |

Ganancia del adaptador: 0,655 (IC 95 %: 0,629 a 0,681). La puntuación PII corregida post-hoc sitúa el headline en 0,2523 (base) y 0,8986 (adaptador).

Comparación v1 frente a v2:

| Comprobación | v1 | v2 |
|---|---|---|
| Headline | 0,8725 | 0,8883 |
| Compuertas duras, eval congelada | 0,367 | 0,721 |
| Compuertas duras, conjunto fresco | 0,332 | 0,748 |
| Belebele inglés | 0,94 | 0,94 |
| Belebele kiswahili | 0,63 | 0,64 |

Belebele del modelo base: inglés 0,94, kiswahili 0,71.

## Requisitos de hardware

- El adaptador pesa 0,1 GB en safetensors; requiere cargar el modelo base `openai/gpt-oss-20b` completo para inferencia.
- El entrenamiento se realizó en una única GPU H200; no se documenta el consumo de VRAM.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el modelo base de 20 mil millones de parámetros probablemente requiere GPUs de centro de datos (A100, H100, H200) para inferencia en precisión completa, pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card solo documenta el script `python -m soma_buddy.eval` con PEFT; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (tutores infantiles bilingües inglés-kiswahili ajustados por LoRA). El único punto de comparación documentado es el modelo base `openai/gpt-oss-20b`, cuyas métricas se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- No supera la línea de compuertas duras: de 80 ítems de compuerta, pasa 60, 58 y 55 según la semilla, cuando el criterio exige que los 80 pasen en una semilla.
- No ha sido probado con niños reales; es un artefacto de investigación, no un producto para uso no supervisado por menores.
- Las comprobaciones de código usadas para filtrar y puntuar no detectan tono poco amable, consejos dañinos sin palabras de daño explícitas ni un dato personal repetido que el ítem no enumere.
- La v2 se entrenó después de ver la evaluación congelada, lo que puede inflar las métricas de compuertas duras respecto a una evaluación completamente ciega; la model card lo reconoce explícitamente.
- Riesgo de alucinación: no documentado en la información disponible, pero inherente a un modelo generativo de 20 mil millones de parámetros.
- Sesgos conocidos: no documentados; el entrenamiento se basa en cuentos del African Storybook, lo que puede limitar la diversidad cultural fuera de ese corpus.
- Limitaciones de idioma: solo inglés y kiswahili; no se documenta cobertura de otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero la model card restringe el uso a investigación y desaconseja el despliegue no supervisado con menores.
- El adaptador depende de una revisión concreta del modelo base (`6cee5e81`) y de la revisión `d302c224` del adaptador; usar otras revisiones puede alterar el comportamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ntimama2/soma-buddy-gptoss-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/ntimama2/soma-buddy-train
- Dataset de evaluación: https://huggingface.co/datasets/ntimama2/soma-buddy-eval
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Competición White Circle Halo: no disponible
- Paper o blog técnico: no disponible
- Repositorio de código: no disponible
