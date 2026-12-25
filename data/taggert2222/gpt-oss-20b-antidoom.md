# Taggert2222/gpt-oss-20b-antidoom

## Resumen

`gpt-oss-20b-antidoom` es un ajuste fino (fine-tune) del modelo `openai/gpt-oss-20b` publicado por el usuario Taggert2222, que incorpora el método Antidoom de Liquid AI para reducir la aparición de bucles de repetición (repetition loops) en la generación de texto, especialmente con esfuerzo de razonamiento alto. El modelo mantiene intactas las capacidades originales de la base —generación de texto, razonamiento, uso de herramientas y formato harmony—, pero corrige de forma directa uno de los fallos conocidos de la familia gpt-oss.

La intervención técnica es un LoRA de preferencia de un solo token (FTPO, por sus siglas en inglés) entrenado con 2,959 pares de preferencia minados a partir de los propios bucles del modelo base, donde el token que inicia el bucle actúa como opción rechazada. El adaptador se fusiona en las matrices de atención en precisión bf16 (96 tensores) mientras los expertos MXFP4, embeddings, router y `lm_head` conservan los bytes originales, de modo que el modelo se sirve exactamente igual que el original, con el mismo tamaño y velocidad.

El interés práctico es inmediato para desarrolladores que ya usan `gpt-oss-20b` en pipelines de agentes o generación con razonamiento: en las evaluaciones del autor, la tasa de bucles cae del 8,5% al 0% con esfuerzo medio y del 39,5% al 1,0% con esfuerzo alto, mejorando además la precisión evaluada del 78,4% al 83,0%. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de gpt-oss-20b; el LoRA actúa sobre los tensores de atención (q_proj, k_proj, v_proj, o_proj) en las 24 capas |
| Parametros totales | No disponible (la información proporcionada remite a la del modelo base `openai/gpt-oss-20b`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 en los expertos; tensores de atención en bf16; etiquetas 8-bit y mxfp4 en la model card |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (library_name: transformers); incluye adaptador LoRA sin fusionar en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b` (arquitectura gpt-oss con formato de chat harmony y tokenizador propios). El ajuste consiste en un LoRA de rango 256 y alpha 128 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 24 capas, entrenado con tasa de aprendizaje 1,5e-5 y parada temprana en el paso 25. La fusión se realiza como `W + (alpha/r)·B·A` en fp32, incorporándose a los tensores de atención en bf16: 96 tensores en total. El resto de componentes —expertos MXFP4, embeddings, router y `lm_head`— mantienen los bytes originales del checkpoint base.

Los datos de entrenamiento son 2,959 pares de preferencia, cada uno formado por el token que inicia un bucle de repetición (opción rechazada) frente a las alternativas de mayor log-probabilidad del propio modelo (opción elegida). Los pares se minaron a partir de `LiquidAI/antidoom-mix-v1.0`, con prompts a esfuerzo medio y alto, incluyendo tareas de programación con llamadas a herramientas renderizadas con la plantilla de chat exacta del servidor. El método Antidoom proviene de Liquid AI y se basa en Antislop (arXiv:2510.15061). El entrenamiento se ejecutó en dos Intel Arc Pro B70 en bf16, con atención eager y longitud máxima de secuencia 5,120.

## Capacidades

- Generación de texto con modo de razonamiento configurable (reasoning effort medium/high).
- Razonamiento matemático y de sentido común (evaluado en GSM8K, MATH-500, MMLU y CommonsenseQA).
- Generación de código, tanto en texto libre como dentro de llamadas a herramientas.
- Llamada a herramientas (tool calling / function calling) compatible con el parser `--tool-call-parser openai` de vLLM.
- Sesiones multi-turno con streaming y uso de herramientas, con 0 fallos de formato en las pruebas del autor.
- Tareas de agente de programación con verificación en disco.
- Formato de chat harmony compatible con el modelo base, mismo tokenizador y plantilla.
- Corrección de bucles de repetición: 0/200 con esfuerzo medio y 2/200 con esfuerzo alto en el conjunto de prueba del autor.
- Etiquetas think para el razonamiento interno (según la convención del modelo base).

## Casos de uso

- **Agentes de programación en producción**: el modelo se ha usado como `gpt-oss` activo en agentes de código desde el 17 de octubre de 2026, con 20/28 tareas aprobadas frente a 17/28 del modelo base, gracias a la reducción de bucles que atascaban sesiones largas.
- **Atención al cliente multirronda**: las sesiones multi-turno con streaming y herramientas no registraron fallos de formato (0/16 en dos tandas), lo que permite gestionar conversaciones con llamadas a sistemas de backend sin roturas de protocolo.
- **Generación de código dentro de herramientas**: en un sondeo de 72 llamadas a herramientas con código embebido, mantiene 57/72 aciertos, idéntico al modelo base, por lo que es sustituible sin pérdida en pipelines de ejecución de código.
- **Razonamiento matemático de largo alcance**: con esfuerzo alto el modelo apenas entra en bucles (1,0% frente al 39,5% del base) y mejora la precisión consolidada (83,0% frente a 78,4%); encaja en problemas donde se exige cadena de razonamiento extensa y `max_tokens` generoso.
- **Despliegue en vLLM sobre Intel XPU**: el autor lo sirvió con vLLM 0.31 y flags `--served-model-name gpt-oss --tool-call-parser openai --enable-auto-tool-choice --reasoning-parser openai_gptoss`, con 5.180 peticiones en una sesión de 4 horas y 16 flujos, un error de proxy y cero errores de servidor.
- **Sustitución directa (drop-in) en infraestructura existente**: al conservar formato harmony, tokenizador y plantilla, y tener tensores y formas idénticos al base, el reemplazo no requiere cambios de código ni de memoria de inferencia.
- **Evaluaciones académicas comparativas**: utilizable como baseline corregido en experimentos sobre repetición y degeneración en modelos de razonamiento, dado que documenta la tasa de bucles antes y después.
- **Generación con plantillas de chat estrictas**: el cookbook del autor incluye un plugin `gptoss031` que añade gramática estricta de llamadas a herramientas y un tope de esfuerzo de razonamiento en vLLM 0.31.

## Benchmarks y rendimiento

Resultados propios del autor, sobre una sola máquina con Intel XPU y vLLM 0.31 (octubre de 2026), con el modelo base y este modelo servidos con el mismo build y flags. Los tamaños de muestra son pequeños y las diferencias de un dígito deben leerse como ruido.

| Metrica | gpt-oss-20b stock | gpt-oss-20b-antidoom |
|---|---|---|
| Bucles de repetición, 200 prompts reservados, effort medium | 17/200 (8,5%) | 0/200 (0%) |
| Bucles de repetición, mismos 200, effort high | 79/200 (39,5%) | 2/200 (1,0%) |
| Precisión evaluada, 700 ítems (GSM8K, MATH-500, MMLU, CommonsenseQA), medium | 78,4% | 83,0% |
| Código dentro de llamada a herramienta (sonda PTC), 72 llamadas, medium | 57/72 | 57/72 |
| Sesiones multi-turno con streaming y herramientas (2 × 16), fallos de formato | 0 | 0 |
| Tareas de agente de código en su harness, 28 cada una, verificadas en disco | 17 aprobadas | 20 aprobadas |

Nota estadística del autor: en la evaluación emparejada de 700 ítems, el modelo corrige 47 y rompe 15 (McNemar p < 0,001). En una sesión de 4 horas con 16 flujos (5.180 peticiones), aproximadamente el 0,1% de las generaciones entró en bucle. La longitud media de respuesta bajó a 305 tokens de finalización en el conjunto de bucles a effort medium, frente a 418 del base.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. El autor indica que el tamaño de pesos y la memoria de inferencia son idénticos al modelo base `openai/gpt-oss-20b` (repo de 14,3 GB).
- **GPU recomendadas**: el autor solo reporta ejecución sobre dos Intel Arc Pro B70 (entrenamiento) y servicio sobre Intel XPU con vLLM 0.31.
- **Otras GPU**: no se probaron otras GPU ni otros motores, según declara el autor.
- **Opciones de despliegue**: vLLM (build XPU 0.31) con los flags `--served-model-name gpt-oss --tool-call-parser openai --enable-auto-tool-choice --reasoning-parser openai_gptoss`. El modelo se sirve igual que el gpt-oss-20b original, por lo que cualquier pipeline compatible con el base debería funcionar sin cambios, aunque el autor no aporta las especificaciones del hardware de inferencia.
- **Latencia y throughput**: no disponibles como cifras concretas. El autor declara que la velocidad es inalterada respecto al base (tensores y formas idénticos) y que las respuestas son más cortas.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gpt-oss-20b-antidoom | openai/gpt-oss-20b | No disponible (idéntico al base) | No disponible | 0/200 bucles en effort medium; 83,0% en 700 ítems | Apache 2.0 | HF: Taggert2222/gpt-oss-20b-antidoom |
| openai/gpt-oss-20b (stock) | — | No disponible | No disponible | 17/200 bucles en effort medium; 78,4% en 700 ítems | Apache 2.0 | HF: openai/gpt-oss-20b |
| Antidoom (método, Liquid AI) | Aplicable a modelos con bucles | — | — | Método de preferencia de un token (FTPO) | Apache 2.0 | github.com/Liquid4All/antidoom |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Evaluaciones pequeñas y de un solo entorno**: todas las cifras provienen de evaluaciones propias del autor, ejecutadas una sola vez sobre Intel XPU con vLLM 0.31; no se probaron otras GPU ni otros motores de inferencia.
- **Llamadas a herramientas narradas**: igual que el modelo base, dentro de un prompt de agente largo el modelo puede escribir como texto una llamada a herramienta o un resultado inventado en lugar de invocarla. El autor atribuye el disparador a dos mensajes concretos del harness (una nota de estado con rol de usuario a mitad de turno y un resultado de herramienta que sugiere que la tarea ha terminado); modificar esos dos mensajes corrige la mayor parte, pero entrenar contra ello degradó otros comportamientos. Detalles en `docs/AGENT-HARNESS.md` del cookbook.
- **Conocimiento y comportamiento de seguridad**: son los del modelo base `openai/gpt-oss-20b`; el ajuste no introduce cambios en esas áreas.
- **Política de uso**: aplica la política de uso de gpt-oss de OpenAI, además de la licencia Apache 2.0.
- **Idiomas**: no se declaran idiomas soportados en la información disponible; el comportamiento multilingüe no está documentado.
- **Contexto y sesgos**: no se han publicado datos de longitud de contexto ni de sesgos en la información disponible. El entrenamiento usó longitud máxima de secuencia 5,120.
- **Etiquetas think**: el modelo puede seguir emitiendo bloques de razonamiento interno; conviene fijar un `max_tokens` generoso para effort alto.
- **Muestreo**: la recomendación seguida es la de OpenAI para gpt-oss: temperatura 1,0 y top_p 1,0.

## Enlaces

- Hugging Face: https://huggingface.co/Taggert2222/gpt-oss-20b-antidoom
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Método Antidoom (Liquid AI): https://github.com/Liquid4All/antidoom
- Cookbook de inferencia (página gpt-oss-20b, vLLM): https://github.com/Treggat/B70-Inference-Cookbook/tree/main/vllm/gpt-oss-20b
- Dataset de prompts: https://huggingface.co/datasets/LiquidAI/antidoom-mix-v1.0
- Paper Antislop: https://arxiv.org/abs/2510.15061
- Política de uso de gpt-oss (OpenAI): https://github.com/openai/gpt-oss/blob/main/USAGE_POLICY
