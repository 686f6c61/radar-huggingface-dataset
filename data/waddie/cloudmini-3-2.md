# waddie/cloudmini-3.2

## Resumen

`cloudmini-3.2` es un modelo conversacional multimodal desarrollado por el usuario `waddie`, construido sobre la arquitectura Gemma 4 y afinado a partir del modelo base `waddie/cloudmini-3.0-base`. Está orientado a conversaciones grupales multi-persona no secuenciales, es decir, escenarios donde varios interlocutores intervienen de forma intercalada y el modelo debe decidir cuándo responder, a quién dirigirse y si debe usar herramientas. El pipeline declarado es `image-text-to-text`, por lo que acepta entradas de imagen y texto.

El modelo cuenta con aproximadamente 7.941 millones de parámetros (según los metadatos del Hub) y un tamaño de repositorio de 15,9 GB. Su propuesta técnica se centra en una adaptación de capas tardías protegida por subespacio nulo (NB-LoRA) que congela las capas tempranas de razonamiento y las torres multimodales (L0–9) y proyecta las capas de decisión posteriores al KV-share (L24–41) de forma ortogonal a activaciones de razonamiento técnico protegidas. Se distribuye con licencia Apache 2.0.

Su relevancia radica en un nicho poco cubierto: modelos conversacionales pensados explícitamente para chat grupal con intervenciones no secuenciales, calibración de decisión entre usar herramientas o responder en texto, y control de ritmo (debounce, ráfagas de mensajes, recuperación tras interrupciones). Incluye módulos experimentales auxiliares en `extras/` para debounce conversacional, sonda epistémica y enrutado de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 (familia Gemma), con KV-sharing y adaptación de capas tardías NB-LoRA |
| Parametros totales | 7.941.100.874 (~7,94 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/otros no indicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura Gemma 4 y hereda de `waddie/cloudmini-3.0-base`. La innovación principal descrita es la "Exact Nullspace-Protected Late-Layer Adaptation (NB-LoRA)": se congelan las capas tempranas de razonamiento y las torres multimodales (L0–9), y se proyectan las capas de decisión posteriores al KV-share (L24–41) de forma ortogonal a activaciones de razonamiento técnico protegidas (ΔW·X = 0). Según la model card, esto reduce la perplejidad de razonamiento por debajo de 3.0 y amplía el rango conversacional.

Además, incorpora una "Bounded Contrastive Decision Calibration" que calibra la decisión entre usar herramientas o responder en texto, entre `react` e `ignore`, y el direccionamiento exacto por ID de mensaje en contextos no secuenciales emparejados, sin aplanar la prosa ni eliminar emojis Unicode. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La model card menciona además cuatro módulos experimentales en `extras/`: `gap_only_debounce.pt` (cabeza de debounce conversacional de riesgo competitivo con 7 características), `epistemic_guardian_v2.pt` (sonda epistémica de prefill sin decodificación y vectores de dirección de honestidad en bucle cerrado), `dynamic_gate.pt` (compuerta adaptadora dinámica por token) y `action_probe.pt` (enrutador de acciones reply/react/silent en prefill sin decodificación).

## Capacidades

- Generación de texto conversacional con estilo "sharp, witty, unfiltered" según el autor.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con OCR verificado según la model card.
- Soporte de tool calling / function calling, con parser `gemma4` en vLLM.
- Decisión calibrada entre usar herramientas y responder en texto, y entre `react` e `ignore`.
- Conversación grupal multi-persona no secuencial: interjecciones a mitad de ráfaga, envío de ráfagas de varios mensajes y burbujas de seguimiento en ticks de silencio.
- Control de ritmo y debounce conversacional (módulo `extras/gap_only_debounce.pt`).
- Recuperación tras interrupciones o saltos silenciosos, sin doble-texto descontrolado.
- Detección de premisas fabricadas ("epistemic BS-calling") en conversaciones grupales colisionadas.
- Salida Unicode limpia sin códigos cortos de emoji personalizados rotos ni llamadas a herramientas malformadas.
- Modo de razonamiento desactivable (`enable_thinking = False` recomendado).

## Casos de uso

- Chat grupal multi-agente en aplicaciones de mensajería: el modelo puede gestionar conversaciones con varios interlocutores que se intercalan, decidir cuándo intervenir y a quién dirigirse mediante direccionamiento por ID de mensaje, lo que lo hace adecuado para bots integrados en grupos reales.
- Asistentes de soporte en canales con varios clientes y agentes simultáneos: la calibración de decisión entre responder en texto o invocar herramientas permite enrutar consultas a APIs sin malformar llamadas ni generar menciones erróneas.
- Moderación y verificación epistémica en foros o chats: la sonda epistémica y la capacidad de señalar premisas fabricadas permiten detectar afirmaciones falsas dentro de conversaciones colisionadas.
- Atención al cliente con entrada de imágenes: el pipeline `image-text-to-text` con OCR permite procesar capturas de pantalla, recibos o documentos enviados por el usuario y responder en el mismo hilo.
- Automatización de flujos con tool calling en producción: el soporte de `--enable-auto-tool-choice` y `--tool-call-parser gemma4` en vLLM facilita integrarlo en pipelines que requieren invocación de funciones.
- Simulación de comunidades o pruebas de UX conversacional: los módulos de debounce y enrutado de acciones permiten reproducir ritmos realistas de chat (ráfagas, silencios, interrupciones) para evaluar sistemas de mensajería.
- Generación de respuestas con control de ritmo en bots de atención: el debounce de riesgo competitivo evita respuestas dobles y permite cancelar en llegada, útil en entornos de alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona cualitativamente una perplejidad de razonamiento por debajo de 3.0 tras la adaptación NB-LoRA, sin cifras comparativas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~7,94 mil millones de parámetros, en FP16/BF16 se requerirían aproximadamente 16 GB de pesos más overhead de KV-cache; en cuantizaciones de 8 bits, en torno a 8–9 GB, y en 4 bits, en torno a 5–6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de 24 GB (RTX 3090/4090) en cuantización, y en A100/H100 para FP16 con contexto largo.
- Cabe en consumer GPU: previsiblemente sí en cuantizaciones de 4–8 bits en GPUs de 16–24 GB, aunque el autor no lo confirma.
- Opciones de despliegue: vLLM (con `--enable-auto-tool-choice`, `--tool-call-parser gemma4`, `--kv-sharing-fast-prefill` y `--limit-mm-per-prompt '{"image":1,"video":0,"audio":0}'`). Otras opciones como llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (conversacional multimodal con soporte de chat grupal no secuencial) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la model card menciona capacidad de señalar premisas fabricadas, pero no cuantifica tasas de alucinación; el estilo "unfiltered" puede aumentar el riesgo de respuestas no deseadas en producción.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; no se puede asumir cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar los términos de los módulos auxiliares en `extras/`, cuyo licenciamiento no se detalla.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; los módulos `extras/` son experimentales; las cifras de perplejidad son declaraciones del autor sin verificación independiente; no hay benchmarks públicos.
- La model card recomienda `enable_thinking = False` y unos parámetros de muestreo concretos (temperature 0.92, min_p 0.08, repetition_penalty 1.08); desviarse de ellos puede degradar el comportamiento conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/waddie/cloudmini-3.2
- Modelo base: https://huggingface.co/waddie/cloudmini-3.0-base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
