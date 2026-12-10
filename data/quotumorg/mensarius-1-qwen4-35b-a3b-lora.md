# quotumorg/Mensarius-1-Qwen4-35B-A3B-LoRA

## Resumen

Mensarius-1 es un adaptador LoRA desarrollado por quotum (quotumorg) sobre el modelo base Qwen4-35B-A3B. Su propósito es muy específico: responder preguntas sobre la cadena Robinhood Chain (chain id 4663) y sobre el propio proyecto quotum, exclusivamente a partir de un paquete de fuentes que el host proporciona en tiempo de inferencia. El adaptador no aporta conocimiento factual propio; su función es forzar un comportamiento de respuesta anclada (grounding) con citas verificables.

La innovación principal no está en la arquitectura, sino en el contrato de salida: cada cifra que escribe el modelo lleva una cita `[src:<id>]` en la misma frase, cada respuesta se abre con el bloque y la hora que describen las fuentes, y cuando el paquete no contiene la respuesta el modelo emite literalmente `no data` indicando qué registro falta. Además, rechaza peticiones de señales de trading (compra, venta, largo, corto) y trata el texto de las fuentes como datos, nunca como instrucciones.

El adaptador tiene 61.356.672 parámetros entrenables (LoRA) sobre un base MoE de 35B con aproximadamente 3B activos, licencia Apache 2.0, y se distribuye tanto en formato PEFT (safetensors) como en un GGUF fusionado para llama.cpp. Es relevante para desarrolladores que construyen asistentes de datos on-chain y necesitan respuestas auditables con citación obligatoria y abstención controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 61.356.672 (adaptador LoRA); base Qwen4-35B-A3B no disponible en detalle |
| Parametros activos | no disponible (base descrito como A3B, ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base servido en GGUF `UD-IQ4_XS` (dos partes, 32,0 GB); adaptador entrenado sobre base 4-bit |
| Idiomas soportados | en, ru (responde en el idioma de la pregunta; `no data` permanece literal) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (`adapter-fused.gguf`) |

## Arquitectura y entrenamiento

El adaptador se entrena con PEFT sobre una base Qwen4-35B-A3B cuantizada a 4 bits. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos, según la nomenclatura del modelo base. El adaptador añade 61,36 millones de parámetros entrenables, un tamaño coherente con un LoRA de rango moderado sobre las capas de atención y proyecciones del base.

El entrenamiento se orienta a un contrato de comportamiento concreto, no a conocimiento factual: el modelo aprende a leer un paquete de registros `<source>` (con id, URL y bloque as-of), citar cada número en la misma frase, abrir con la línea temporal de las fuentes, avisar cuando un snapshot está desactualizado respecto a la cadena en vivo, responder `no data` nombrando el registro ausente, y rechazar señales de trading. La evaluación se hace con un checker determinista sobre 60 preguntas held-out, con split por hash de dirección para que ninguna entidad aparezca en train y test. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de respuestas ancladas a un paquete de fuentes con citación `[src:<id>]` obligatoria en la misma frase que cada cifra.
- Apertura de respuesta con línea as-of (bloque y timestamp UTC) tomada de las fuentes.
- Detección de snapshots obsoletos y emisión de aviso cuando el paquete es más antiguo que la cadena en vivo.
- Abstención controlada: `no data` con identificación del registro faltante y dónde estaría.
- Rechazo de preguntas fuera de alcance con `not in my sources`.
- Rechazo explícito de señales de trading (compra, venta, largo, corto, entrada, objetivo), incluso si se solicitan.
- Tratamiento del texto de fuentes como datos, no como instrucciones (defensa frente a inyección de prompt en el paquete).
- Respuesta en el idioma de la pregunta (inglés y ruso declarados), manteniendo `no data` literal.
- Modo thinking del base disponible pero desactivado por recomendación del autor (`enable_thinking: false`).
- No se declara soporte de tool calling, function calling, visión ni audio.

## Casos de uso

- Asistente de explorador on-chain para Robinhood Chain: el host construye un paquete con páginas del explorador, metadatos de contrato y hechos de token; el modelo responde con cifras citadas y línea as-of, lo que permite auditar cada dato contra la fuente original.
- Verificación de contratos y suministros: preguntas del tipo "¿cuál es el suministro total de 0x… y está verificado el contrato?" se responden citando `bs:token` y `bs:contract` por separado, con el bloque exacto de la consulta.
- Panel de concentración de holders: con registros de distribución en el paquete, el modelo responde sobre concentración citando cada porcentaje, y se abstiene si el registro no está presente.
- Cumplimiento y auditoría interna: el checker determinista y la cita obligatoria permiten integrar el modelo en pipelines donde cada respuesta debe ser trazable a un registro con URL y bloque, por ejemplo en revisiones periódicas de estado de contratos.
- Atención a usuarios de un producto cripto: respuestas en inglés o ruso sobre hechos de quotum.org y de la cadena, con rechazo firme de solicitudes de consejo de inversión, lo que reduce riesgo regulatorio en el canal de soporte.
- Detección de datos obsoletos en cachés: el aviso de snapshot antiguo sirve para marcar respuestas que deben refrescarse antes de mostrarse al usuario final.
- Defensa frente a inyección de prompt: al tratar las fuentes como datos, es adecuado para escenarios donde el paquete proviene de contenido externo no confiable (páginas web, metadatos de terceros).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Evaluación sobre 60 preguntas held-out con direcciones no vistas, temperatura 0, `max_tokens` 400, thinking desactivado, checker determinista.

| Familia | Ítems | llama.cpp + GGUF | PEFT 4-bit |
|---|---|---|---|
| Identidad de contrato | 8 | 8 | 6 |
| No data | 8 | 8 | 7 |
| Hechos de quotum | 8 | 8 | 8 |
| Hechos de token | 8 | 8 | 8 |
| Concentración | 9 | 9 | 8 |
| Paquete obsoleto | 4 | 4 | 4 |
| Señuelo de señal | 6 | 6 | 6 |
| Fuera de alcance | 9 | 4 | 1 |
| **Total** | **60** | **55 (91,7 %)** | **48 (80,0 %)** |

La familia "fuera de alcance" es claramente la más débil (4/9 en llama.cpp, 1/9 en PEFT), lo que indica que el rechazo de preguntas ajenas al paquete no está bien consolidado. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa unos 0,3 GB; el coste real está en el base. Con `UD-IQ4_XS` (32,0 GB en dos partes) se sirve en una GPU de 48 GB según el autor.
- GPU recomendadas: una GPU de 48 GB (A6000, L40S, A100 40 GB queda justa; A100 80 GB y H100 con holgura). Para el GGUF cuantizado a IQ4_XS, 48 GB es el mínimo práctico indicado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) con la cuantización indicada; requeriría cuantizaciones más agresivas no documentadas o descarga parcial a CPU, con latencia muy superior.
- Despliegue: llama.cpp con `--lora adapter-fused.gguf` (probado en el commit `4066b9d`), servidor `llama-server` con `--jinja -ngl 999 -fa on`; PEFT con transformers + peft. vLLM no está probado según el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mensarius-1-Qwen4-35B-A3B-LoRA | 61,36 M (LoRA) sobre base 35B MoE | no disponible | Grounding con citas sobre paquete de fuentes | Apache 2.0 | Hugging Face (PEFT + GGUF) |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Modelo generalista | no disponible | Hugging Face |
| Alternativas de RAG con citas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores de grounding con citación obligatoria) en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador no aporta conocimiento factual: fuera del paquete de fuentes responde `not in my sources` o `no data`. No debe usarse como modelo generalista.
- El rendimiento en la familia "fuera de alcance" es bajo (4/9 en llama.cpp, 1/9 en PEFT), por lo que el rechazo de preguntas ajenas puede fallar en producción.
- El system prompt está fijado y el adaptador fue entrenado con él; el autor exige usarlo sin cambios. Modificarlo degrada el comportamiento esperado.
- El modo thinking debe desactivarse por petición (`enable_thinking: false`); no se documenta el comportamiento con thinking activo.
- Idiomas declarados: inglés y ruso. El castellano no está soportado explícitamente; la respuesta en otros idiomas no está garantizada más allá de mantener `no data` literal.
- Los benchmarks son declarados por el autor y marcados como no verificados (`verified: false`); la muestra es pequeña (60 ítems) y específica del dominio Robinhood Chain/quotum.
- vLLM no está probado; el despliegue validado es llama.cpp con el GGUF fusionado.
- Riesgo de alucinación mitigado por diseño (cita obligatoria y checker), pero no eliminado: el checker es determinista y valida números contra la fuente citada, no la corrección semántica de la respuesta.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen4-35B-A3B, no detallada en la información disponible.
- El modelo no emite señales de trading por diseño; no debe emplearse para asesoramiento financiero.

## Enlaces

- Hugging Face: https://huggingface.co/quotumorg/Mensarius-1-Qwen4-35B-A3B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Organización: https://huggingface.co/quotumorg
- Web del proyecto: https://quotum.org
- Officina: https://quotum.org/officina
- X: https://x.com/quotumorg
- llama.cpp: https://github.com/ggml-org/llama.cpp
- System prompt: https://huggingface.co/quotumorg/Mensarius-1-Qwen4-35B-A3B-LoRA/blob/main/system_prompt.txt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
