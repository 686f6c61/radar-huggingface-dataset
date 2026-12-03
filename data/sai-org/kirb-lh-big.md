# sai-org/Kirb-LH-Big

## Resumen

Kirb-LH-Big es un modelo de lenguaje causal de aproximadamente 7.000 millones de parametros publicado por sai-org (mantenido por Kabilan M, SAI) bajo licencia MIT. Se construye sobre la arquitectura Qwen2 y se presenta como un checkpoint de ingenieria orientado a razonamiento matematico, tareas de investigacion, tareas de horizonte largo y benchmarks en ingles. No es un lanzamiento de modelo fundacional nuevo, sino un ajuste o fusion de pesos sobre una base Qwen2 de ~7B, con un enfasis explicito en la honestidad de la evaluacion: el autor separa lo que son medidas de ingenieria de lo que serian puntuaciones oficiales de benchmarks.

El modelo configura una longitud de contexto de 131.072 tokens y distribuye sus pesos en formato `safetensors` fragmentado, en precision float16, con un tamano de repositorio de 15,2 GB. Su relevancia actual es doble: por un lado, ofrece una ventana de contexto muy amplia para su tamano, util para tareas de horizonte largo; por otro, la model card documenta con inusual transparencia resultados negativos en razonamiento muestreado, lo que lo convierte en un caso interesante para estudiar la brecha entre mejoras medidas con prompts cortos y mejoras en generacion libre.

La informacion disponible es limitada en cuanto a datos de entrenamiento (no se especifican tokens, composicion del dataset ni si hubo RLHF o DPO), y el propio autor declara haber entrenado bajo restricciones de computo en GPU T4. Por tanto, debe tratarse como un artefacto de investigacion y evaluacion controlada, no como un modelo listo para produccion sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, arquitectura Qwen2 |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (configurada) |
| Tipos de cuantizacion | Pesos en float16 en el repositorio; evaluaciones de ingenieria realizadas en 4-bit NF4 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` fragmentado (sharded) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal basada en Qwen2, con aproximadamente 7,6 mil millones de parametros y una ventana de contexto configurada de 131.072 tokens. Los pesos se publican en float16 y en `safetensors` fragmentado. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; esa informacion figura como no disponible.

Lo que si se documenta es el proceso de evaluacion y el contexto de entrenamiento: el autor indica que entreno el checkpoint bajo restricciones de computo en GPU T4, lo que limito los pasos de entrenamiento y las decisiones de batch efectivo, learning rate y schedule. Tambien se mencionan experimentos de "weight-space patching" (WSP) tratados como artefactos de auditoria y no como mejoras automaticas: ningun candidato WSP se promueve sin pasar la misma puerta de ingenieria sin regresiones y una auditoria pareada de razonamiento. El repositorio incluye scripts de evaluacion (`scripts/kirb_eval.py`) y artefactos (`evals/`) para reproducibilidad.

## Capacidades

- Generacion de texto causal en ingles con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento matematico guiado por formato, con salida de respuesta final en `\boxed{}`.
- Razonamiento de multiples pasos y tareas de horizonte largo gracias a la ventana de 131.072 tokens.
- Soporte de conversaciones multi-turno con roles de sistema, usuario y asistente.
- Comportamiento de identidad configurable mediante prompt de sistema (se autodenomina Kirb-LH).
- Capacidad de evaluacion en estilo ARC-Challenge, GSM8K y HotpotQA segun los conjuntos de ingenieria publicados.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Evaluacion controlada de razonamiento: usar el modelo con prompts cortos y decodificacion greedy para reproducir la puerta de ingenieria del autor y comparar contra la base 4-bit en las mismas condiciones.
- Investigacion sobre brecha de evaluacion: analizar por que las mejoras en prompts cortos no se trasladan a razonamiento muestreado (temperatura 0,6, top-p 0,95, 2.048 tokens), usando los artefactos `evals/official/`.
- Prototipado de asistentes de matematicas: el formato de respuesta en `\boxed{}` y el razonamiento paso a paso lo hacen adecuado para demos de resolucion de problemas aritmeticos y algebraicos con revision humana.
- Procesamiento de documentos largos en ingles: la ventana de 131.072 tokens permite resumir o extraer informacion de contratos, articulos o transcripciones extensas en una sola pasada.
- Experimentos de weight-space patching: el repositorio y los scripts permiten auditar candidatos WSP contra la puerta de ingenieria y la auditoria pareada antes de cualquier promocion.
- Educacion y tutoria supervisada: generar explicaciones paso a paso de problemas, siempre con filtrado de salidas y revision por parte de un docente.
- Analisis de sensibilidad a formato de prompt: estudiar como varian identidad y razonamiento segun el formato de prompt y los ajustes de decodificacion, un caso util para investigacion de robustez.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de ingenieria del propio autor, no puntuaciones oficiales de leaderboards. Se presentan dos conjuntos.

Puerta de ingenieria (prompts cortos, greedy, 4-bit NF4):

| Categoria | Base (4-bit) | Kirb-LH-Big | Delta |
|---|---:|---:|---:|
| GSM8K-style | 42/60 | 46/60 | +4 |
| ARC-Challenge-style | 31/60 | 40/60 | +9 |
| HotpotQA-style | 4/30 | 5/30 | +1 |
| Identity-engineering (solapamiento con entrenamiento) | 12/20 | 20/20 | +8 |

Auditoria pareada de estilo oficial (reducida, `official_protocol = false`, temperatura 0,6, top-p 0,95, 2.048 tokens maximos, 2 muestras por pregunta):

| Benchmark | Base | Merged | Delta | Truncados (base a merged) |
|---|---:|---:|---:|---:|
| AIME 2024 (30) | 2/60 | 0/60 | -2 | 60 a 47 |
| MATH-500 (60) | 61/120 | 46/120 | -15 | 67 a 17 |
| GPQA Diamond (30) | 8/60 | 8/60 | 0 | 49 a 3 |
| LiveCodeBench (8) | 2/16 | 0/16 | -2 | 13 a 9 |

Sonda de identidad retenida: la celda de identidad retenida citable (preguntas nuevas, formato entrenado) mejoro de 14/20 a 20/20; la identidad con prompt crudo retenido se mantuvo en 0/20 a 0/20, y una celda de prompt crudo solapada retrocedio de 4/20 a 3/20. El autor advierte que el comportamiento de identidad es sensible al formato de prompt y no debe presentarse como uniformemente sin regresiones.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: en torno a 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 131.072 tokens la cache KV crece de forma significativa y puede requerir decenas de GB adicionales.
- VRAM estimada en 4-bit NF4: aproximadamente 4-5 GB para pesos, mas cache KV; viable en GPU de consumo con suficiente memoria para contextos moderados.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo en float16; RTX 4090 (24 GB) para float16 con contexto reducido o para 4-bit con contexto amplio; RTX 3090/4080 para 4-bit con contexto moderado.
- Cabe en GPU de consumo: si, en cuantizacion 4-bit (por ejemplo RTX 3060 12 GB o superior con contexto limitado); en float16 requiere al menos 24 GB y contexto recortado.
- Opciones de despliegue: `transformers` (soporte nativo, con `device_map="auto"`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Kirb-LH-Big | ~7,6B | 131.072 | MIT | Hugging Face | Ajuste sobre Qwen2; evaluacion de ingenieria con regresiones en razonamiento muestreado |
| Qwen2-7B (base) | ~7,6B | 131.072 (segun variante) | Apache 2.0 (segun variante) | Hugging Face | Base de referencia directa; el autor lo usa como comparador 4-bit |
| Mistral-7B | ~7,2B | 32.768 | Apache 2.0 | Hugging Face | Alternativa de 7B con contexto menor; datos de benchmark oficiales no comparables directamente |
| Llama 3.1 8B | ~8B | 131.072 | Llama 3.1 Community License | Hugging Face | Contexto comparable y ecosistema amplio; licencia con restricciones de uso comercial |

La comparacion con Qwen2-7B es la mas directa porque Kirb-LH-Big se construye sobre esa arquitectura y el propio autor lo emplea como base de referencia en sus evaluaciones. No se dispone de resultados de benchmarks oficiales comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Regresiones documentadas en razonamiento muestreado: MATH-500 cae de 61/120 a 46/120 y AIME 2024 de 2/60 a 0/60 en la auditoria pareada; las mejoras de la puerta de ingenieria no se trasladan de forma uniforme.
- Restricciones de computo en entrenamiento: el autor declara haber entrenado en GPU T4, con pasos, batch efectivo y schedule limitados, lo que acota la cantidad de datos nuevos absorbidos.
- Evaluaciones pequenas: el slice de HotpotQA-style tiene solo 30 elementos y la auditoria oficial usa recuentos reducidos; los deltas deben interpretarse con cautela.
- Sensibilidad al prompt: identidad y razonamiento varian segun formato de prompt y ajustes de decodificacion; la identidad con prompt crudo retenido se mantiene en 0/20.
- Riesgo de alucinacion y sesgos: el autor advierte de salidas incorrectas, enganosas, sesgadas o inseguras; requiere evaluacion especifica por tarea, filtrado y revision humana.
- Uso fuera de alcance: no apto para decisiones de alto riesgo sin supervision (medico, legal, financiero o de seguridad).
- Idioma: solo ingles documentado; no se garantiza calidad en castellano u otros idiomas.
- Licencia MIT: permite uso comercial, pero exige mantener intacto `THIRD_PARTY_NOTICES.txt` en redistribuciones y releases derivados.
- No debe presentarse como puntuacion oficial de leaderboard ni la conformidad con prompts de identidad como evidencia de capacidad general o seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/sai-org/Kirb-LH-Big
- Scripts de evaluacion: `scripts/kirb_eval.py` y `scripts/README.md` (incluidos en el repositorio)
- Artefactos de evaluacion: `evals/` (incluye `base.json`, `merged.json`, `identity_probe.json`, `official/base_official.json`, `official/merged_official.json`)
- Avisos de terceros: `THIRD_PARTY_NOTICES.txt` (incluido en el repositorio)
- Contacto del autor: sai.org.india@gmail.com
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
