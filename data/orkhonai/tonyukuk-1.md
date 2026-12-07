# OrkhonAI/Tonyukuk-1

## Resumen

Tonyukuk-1 (v0.1) es un adaptador LoRA de generación de texto desarrollado por OrkhonAI para el modelo base Qwen4-35B-A3B. Su propósito es concreto y acotado: reducir la aparición de palabras en inglés y caracteres CJK no deseados en las respuestas en turco del modelo base. El adaptador contiene 6.389.760 parámetros aprendidos y se distribuye en formato GGUF con un tamaño de 12,8 MB, por lo que requiere descargar el modelo base por separado.

El nombre homenajea a Bilge Tonyukuk, estadista del siglo VIII cuyas inscripciones forman parte del corpus de inscripciones turcas antiguas del valle del Orkhon. El adaptador se entrenó con un único epoch supervisado sobre 2.000 pares instrucción/respuesta en turco y 500 pares de replay en inglés (425 de prosa y 75 de código), con el objetivo de preservar capacidades previas mientras se corrige la deriva lingüística hacia el inglés.

La relevancia del modelo es acotada pero práctica: cuantifica con métricas de superficie (palabras desconocidas para el diccionario, inserciones en inglés, respuestas con caracteres CJK) la mejora obtenida sobre el modelo base, y documenta explícitamente el compromiso entre calidad lingüística en turco y rendimiento en código. No es un modelo fundacional sino un ajuste fino de bajo rango sobre una arquitectura MoE de tercera generación de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen4-35B-A3B (MoE transformer) |
| Parametros totales | 6.389.760 (adaptador); modelo base: 35B (designación nominal) |
| Parametros activos | no disponible (depende del enrutamiento MoE del modelo base) |
| Longitud de contexto | 8.192 tokens configurados en la evaluación y en el comando de despliegue recomendado |
| Tipos de cuantizacion | GGUF Q4_K_M para el base; adaptador en F16 |
| Idiomas soportados | Turco (tr); el base soporta adicionalmente otros idiomas no documentados en esta ficha |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA en F16, 140 tensores de factores) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha de entrenamiento 32, aplicado sobre 70 proyecciones de atención distribuidas en 40 capas del modelo base Qwen4-35B-A3B. El entrenamiento empleó una única época supervisada con 2.500 actualizaciones del optimizador sobre 2.000 pares instrucción/respuesta en turco y 500 pares de replay en inglés, partiendo de la revisión `849378c8db0d4537b7c6731738147378729d8920` del checkpoint de Qwen. No se documenta el uso de RLHF ni DPO.

Una innovación destacable es la gestión de la fuerza de inferencia. El GGUF almacena alpha 24 en sus formas de factor, mientras que el entrenamiento usó alpha 32; el runtime aplica un multiplicador de 1,5 (24/16) frente al 2 del entrenamiento, resultando en una fuerza efectiva de 0,75 respecto al adaptador original. El autor advierte explícitamente de que cargar el adaptador con escala 1.0 en el runtime ya incorpora ese ajuste, y que aplicar de nuevo 0,75 en una interfaz gráfica degradaría la fuerza a 0,5625. La conversión a GGUF se atribuye a ggml-org y el despliegue recomendado es llama.cpp build b12992 con los tres shards del base Q4_K_M fijados por revisión.

## Capacidades

- Generación de texto en turco con reducción medible de palabras en inglés y caracteres CJK no deseados.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Modo de pensamiento (thinking) configurable: la evaluación cubre modos "off" y "high", con hasta 4.096 tokens de pensamiento y 2.048 de respuesta.
- Generación de código: el adaptador mantiene capacidad de código, aunque con una ligera regresión agregada en HumanEval canónico.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible; depende de las capacidades del base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información proporcionada.
- Capacidades multilingües: el adaptador está orientado exclusivamente al turco; el multilingüismo del base no se detalla.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente en turco: el adaptador reduce la deriva hacia el inglés en respuestas generadas, lo que mejora la consistencia lingüística en conversaciones multi-turno con 8.192 tokens de contexto.
- Generación de contenido editorial en turco: útil para redactar textos donde la presencia de términos en inglés o caracteres CJK espurios resulta inaceptable, con una reducción del 64,5% en palabras desconocidas para el diccionario en modo sin pensamiento.
- Asistentes conversacionales locales: el despliegue con llama.cpp y GGUF Q4_K_M permite ejecutar el sistema en hardware de consumo o estaciones de trabajo sin GPU de datacenter, manteniendo el adaptador en 12,8 MB.
- Traducción y localización asistida: como capa de ajuste sobre un modelo multilingüe, sirve para producir respuestas en turco más idiomáticas en pipelines de localización, aunque requiere validación humana de corrección e idiomaticidad.
- Evaluación de calidad lingüística: el modelo incluye métricas reproducibles (palabras desconocidas, inserciones en inglés, CJK por cada 100 respuestas) que permiten monitorizar regresiones en producción.
- Prototipado de asistentes con modo de razonamiento: el soporte de thinking alto con hasta 4.096 tokens permite escenarios de razonamiento multi-paso en turco, con la advertencia de que la mejora lingüística se reduce ligeramente (59,7% frente a 64,5%).
- Investigación sobre ajuste fino de bajo rango: el caso documenta con precisión el compromiso entre corrección lingüística y rendimiento en código, útil como referencia metodológica para experimentos LoRA sobre modelos MoE.

## Benchmarks y rendimiento

Evaluación en turco sobre 100 prompts, muestreo único por modo, con 8.192 tokens de contexto por slot:

| Medida en turco | Stock, off | v0.1, off | Stock, high | v0.1, high |
|---|---:|---:|---:|---:|
| Palabras desconocidas por 1.000 palabras | 10,10 | 3,59 | 13,86 | 5,59 |
| Inserciones en inglés por 1.000 palabras | 2,88 | 0,67 | 4,60 | 1,28 |
| Respuestas con caracteres CJK por 100 | 4 | 0 | 24 | 1 |
| Total de palabras evaluadas | 21.193 | 16.449 | 29.357 | 26.656 |

La reducción de palabras desconocidas fue del 64,5% con thinking off (intervalo bootstrap pareado del 95%: 53,7–75,0%) y del 59,7% con thinking high (50,5–68,1%).

Evaluación de código (generaciones pareadas, una respuesta greedy por tarea, backend Metal):

| Panel de código | Stock | v0.1 | Diferencia en puntos porcentuales (intervalo pareado del 90%) |
|---|---:|---:|---:|
| HumanEval | 151/164 | 150/164 | −0,61 (−4,27 a +3,05) |
| MBXP Python supplement | 25/36 | 27/36 | +5,56 (−2,78 a +13,89) |
| Combinado | 176/200 | 177/200 | +0,50 (−3,00 a +4,00) |

La fuerza 0,50 también superó las puertas preestablecidas: 149/164 en HumanEval y 175/200 en código combinado, con tasas de palabras desconocidas de 4,30/7,16 por 1.000 y conteos CJK de 1/5 por 100. El adaptador a fuerza completa sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition obtuvo 144/164 en HumanEval frente a 153/164 del stock (diferencia pareada de −5,49 puntos porcentuales, intervalo del 90%: −9,15 a −1,83), regresión que motivó la evaluación de fuerzas reducidas. Estas cifras provienen de paneles compartidos y no constituyen confirmación independiente del ajuste elegido; el control a fuerza completa en Metal y la comparación final del barrido estaban pendientes en el momento del corte de evidencia.

## Requisitos de hardware

- VRAM estimada: el adaptador requiere 12,8 MB adicionales; el modelo base Q4_K_M en tres shards condiciona el consumo principal (no se especifica el total exacto en la información disponible).
- GPU recomendadas: el autor valida el despliegue en Apple silicon con backend Metal y en NVIDIA RTX PRO 6000 Blackwell Server Edition; no se documentan otras GPU.
- Cabe en GPU de consumo: no confirmado en la información proporcionada; el base de 35B en Q4_K_M excede la VRAM de la mayoría de GPU de consumo, aunque el adaptador en sí es trivial.
- Opciones de despliegue: llama.cpp build b12992 mediante `llama-server`, con el adaptador cargado con `--lora`; no se documentan vLLM, TGI ni Ollama para esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonyukuk-1 (v0.1) | 6,39M (adaptador) sobre base 35B | 8.192 | Corrección lingüística en turco | Apache-2.0 | Hugging Face (GGUF) |
| Qwen4-35B-A3B (stock) | 35B (base) | no disponible | Modelo fundacional MoE | Apache-2.0 | Hugging Face |
| Adaptadores LoRA de corrección lingüística para turco | no disponible | no disponible | Ajuste de deriva lingüística | no disponible | no disponible |

No se dispone de información sobre otros adaptadores comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Las métricas de evaluación miden errores de superficie (palabras desconocidas, inserciones en inglés, CJK), no corrección, idiomaticidad, seguridad ni capacidad de código fuera de las tareas muestreadas.
- Nombres propios, flexiones, préstamos léxicos y términos técnicos legítimos pueden influir en los conteos y sesgar las métricas.
- La regresión en HumanEval canónico a fuerza completa (−5,49 puntos porcentuales) indica un compromiso real entre calidad lingüística en turco y rendimiento en código.
- Los paneles compartidos usados para elegir la fuerza de inferencia no ofrecen confirmación independiente; el control a fuerza completa en Metal estaba pendiente.
- El adaptador está orientado exclusivamente al turco; su efecto sobre otros idiomas no se documenta.
- No se documentan sesgos conocidos, riesgo de alucinación ni comportamientos de seguridad del modelo.
- La licencia Apache-2.0 aplica al base y al adaptador, pero la redistribución exige proporcionar la licencia, identificar cambios, conservar avisos y mantener las atribuciones NOTICE del upstream.
- El despliegue requiere una revisión fijada del base y una build concreta de llama.cpp; otras cuantizaciones o runtimes no han sido evaluados.
- Cargar el adaptador con una escala distinta de 1.0 en el runtime altera la fuerza efectiva y puede degradar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrkhonAI/Tonyukuk-1
- Organización Orkhon: https://orkhon.ai/
- Base Qwen4-35B-A3B (revisión fijada): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8d
- GGUF del base (revisión fijada): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/d41263c4956a3c8eaec6b6f3b7139b0f82fb7f2e
- Build de llama.cpp b12992: https://github.com/ggml-org/llama.cpp/releases/tag/b12992
