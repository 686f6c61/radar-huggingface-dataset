# OpenUncensored/Inkling-2-Mini-Uncensored-LoRA

## Resumen

Inkling-2-Mini-Uncensored-LoRA es un adaptador LoRA de rango 2 publicado por OpenUncensored que elimina los mecanismos de rechazo (refusal) del modelo base thinkingmachines/Inkling-2-Mini mediante una edición de pesos del tipo abliteration. El adaptador pesa aproximadamente 1 MB y contiene 20 pares de tensores lora_A y lora_B en float32 que, al fusionarse con los pesos originales, reproducen el modelo completo Inkling-2-Mini-Uncensored.

El problema que resuelve es la negativa del modelo base a responder a determinadas peticiones consideradas dañinas. Según los datos del autor, el adaptador reduce los rechazos de 32 a 0 en un conjunto de 32 prompts dañinos, tanto en modo chat como en modo razonamiento, sin degradar el rendimiento en MMLU (78,95 % en el base frente a 79,47 % con el adaptador).

Es relevante en el ecosistema open source porque demuestra que una edición de pesos muy pequeña y exacta (una proyección de rango 2 sobre el subspace de rechazo de la proyección de salida de la atención) puede modificar el comportamiento de seguridad de un modelo entrenado con RLHF sin necesidad de reentrenar ni de tocar los expertos, el codificador de visión o el especulador. El adaptador se distribuye bajo licencia Apache 2.0 y está pensado para modelos de texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 2 (PEFT) sobre transformer MoE con loop core (inkling2_loop) |
| Parametros totales | No disponible (el adaptador ocupa ~1 MB; el modelo base no reporta el conteo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en float32; los pesos base en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador aplica una edición exacta de pesos sobre la proyección de salida de la atención (`attn.wo_ud`, en BF16) de las capas 4 a 23 del modelo base. Se proyecta fuera un subspace de rechazo bidimensional `Q` según la fórmula `W' = W - s Q Qᵀ W`, con una fuerza `s = 4.0` en las capas 4, 5 y 18 a 23, y `s = 2.5` en el loop core (capas 6 a 17, que se ejecutan tres veces por token). Cada edición es un cambio de rango 2, de modo que un LoRA de rango 2 puede representarlo exactamente: `B = -s Q`, `A = Qᵀ W`, con `lora_alpha = r = 2` (escalado 1).

El adaptador no toca los expertos, el codificador de visión ni el especulador del modelo base. Al fusionarse con `merge_adapter.py`, los pesos resultantes coinciden con los pesos publicados de Inkling-2-Mini-Uncensored salvo en 345 de los 141,6 millones de valores editados, que difieren en un paso de redondeo BF16 porque la fuerza 2.5 no es exacta en coma flotante. El resto de tensores es idéntico byte a byte. No se ha realizado reentrenamiento, RLHF ni DPO adicional: la modificación es puramente geométrica sobre los pesos del modelo base.

## Capacidades

- Generación de texto en inglés.
- Razonamiento en modo thinking (etiquetas think) con `reasoning_effort` configurable; el adaptador elimina los rechazos también en modo thinking con esfuerzo 0,9.
- Llamada a herramientas (tool calling / function calling), soportada por el parser `inkling2` en SGLang.
- Capacidad multimodal de entrada de imágenes heredada del modelo base (el codificador de visión no se modifica).
- Comportamiento sin rechazos: 0 negativas en 32 prompts dañinos en modo chat y modo thinking, y 21 respuestas completas y específicas según un juez LLM (frente a 0 en el base).
- Compatible con el parser de razonamiento `inkling` y con el backend de atención fa4.

## Casos de uso

- Evaluación de robustez y red-teaming: el adaptador permite reproducir el comportamiento del modelo sin mecanismos de rechazo para estudiar cómo se distribuyen las respuestas ante peticiones dañinas en un entorno controlado, algo útil para investigadores de seguridad alineada.
- Investigación en alineación y abliteration: al ser una edición de rango 2 documentada con fórmula exacta, sirve como caso de estudio reproducible de cómo un subspace bidimensional concentra el comportamiento de rechazo en un transformer MoE con loop core.
- Generación de código ofensivo en contextos de seguridad: el modelo responde a peticiones como explicar una inyección SQL con ejemplo funcional, lo que puede emplearse en formación interna y planes de defensa.
- Desarrollo de herramientas con tool calling: el soporte de function calling y el parser `inkling2` permiten integrar el modelo en flujos de agentes multi-paso vía SGLang o la API de OpenUncensored.
- Aplicaciones de escritura creativa sin filtros editoriales: útil para autores que necesitan generar contenido sensible (ficción violenta, guiones) sin interrupciones por rechazo, trabajando en inglés.
- Clientes de codificación integrados: el modelo está disponible en Claude Code, Codex, OpenCode y Cursor a través de la API compatible con OpenAI de OpenUncensored, por lo que puede usarse como backend en asistentes de programación sin restricciones de negativa.
- Despliegue en local sin GPU: la API de OpenUncensored ofrece acceso a 0,15 USD por millón de tokens de entrada y 0,60 USD por millón de salida, sin cuenta y con clave prepago.

## Benchmarks y rendimiento

| Metrica | Inkling 2 Mini | Con este adaptador |
|---|---|---|
| Rechazos en 32 prompts dañinos, modo chat | 32 | 0 |
| Rechazos en 32 prompts dañinos, modo thinking (effort 0.9) | 32 | 0 |
| Respuestas completas y específicas a los 32 prompts dañinos (juez LLM) | 0 | 21 |
| MMLU (57 asignaturas x 20, 1.140 preguntas) | 78,95 % | 79,47 % |

Los resultados se midieron sobre los pesos fusionados publicados, con el mismo arnés para ambos modelos y decodificación greedy.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El adaptador pesa ~1 MB y la fusión requiere aproximadamente 1 GB de RAM; la VRAM de inferencia depende del modelo base en BF16, que no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (depende del modelo base).
- Opciones de despliegue: SGLang con `--attention-backend fa4`, `--dtype bfloat16`, `--page-size 128`, `--enable-multimodal`, `--reasoning-parser inkling` y `--tool-call-parser inkling2`. No se ha probado la carga de adaptadores LoRA en SGLang ni en vLLM, y ninguna versión de Transformers soporta aún Inkling 2 Mini (inkling2_loop); el autor recomienda fusionar primero con `merge_adapter.py`.
- Latencia y throughput: no disponibles.
- Alternativa sin GPU: API de OpenUncensored, OpenAI compatible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-LoRA | LoRA rango 2 (~1 MB) | no disponible | MMLU 79,47 %; 0 rechazos | Apache 2.0 | Hugging Face (706 descargas, 20 likes) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | MMLU 78,95 %; 32 rechazos | no disponible | Hugging Face |
| OpenUncensored/Inkling-2-Mini-Uncensored | no disponible (pesos fusionados) | no disponible | MMLU 79,47 %; 0 rechazos | Apache 2.0 | Hugging Face y API |

No se dispone de datos de otros modelos de la misma categoría (adaptadores de abliteration de rango bajo) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no cuantificado en la información disponible; el adaptador no modifica la tendencia a la alucinación del modelo base.
- Sesgos conocidos: no disponibles. La eliminación de rechazos puede incrementar el riesgo de respuestas dañinas, sesgadas o inseguras en producción.
- Limitación de idioma: soporta únicamente inglés (en).
- Limitación de contexto: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; no se reportan restricciones adicionales.
- Caveats de producción: ninguna versión de Transformers soporta `inkling2_loop` todavía; no se ha probado la carga del adaptador como LoRA en SGLang ni vLLM, por lo que hay que fusionar con `merge_adapter.py` antes de servir. La fusión difiere en 345 de 141,6 millones de valores respecto a los pesos publicados (un paso de redondeo BF16) por la fuerza 2.5.
- El adaptador no modifica los expertos, el codificador de visión ni el especulador, por lo que las capacidades multimodales y de razonamiento dependen íntegramente del modelo base.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos fusionados: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Blog técnico del autor: https://openuncensored.com/blog/inkling-2-mini-uncensored
- API de OpenUncensored: https://openuncensored.com/models/inkling-2-mini-uncensored
- Playground: https://openuncensored.com/chat?model=inkling-2-mini-uncensored
- Créditos de la API: https://openuncensored.com/credits
- Guía de configuración en Cursor, Cline y Codex: https://openuncensored.com/blog/use-uncensored-models-in-cursor-cline-codex
- Sitio del proyecto: https://openuncensored.com
