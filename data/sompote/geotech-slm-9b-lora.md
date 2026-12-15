# Sompote/GeoTech-SLM-9B-LoRA

## Resumen

GeoTech-SLM-9B-LoRA es un conjunto de adaptadores LoRA (PEFT) publicados por Sompote (Youwai, Universidad Tecnologica King Mongkut, KMUTT) sobre el modelo base Qwen/Qwen3.5-9B, entrenados especificamente para calculos de diseno geotecnico. El repositorio contiene dos subcarpetas de adaptadores: `sd-a30/` (supervised distillation) y `grpo-60/` (refinamiento con GRPO), que se aplican de forma secuencial sobre el modelo base para mejorar la precision y reducir la longitud de las respuestas en tareas de ingenieria geotecnica.

El modelo resuelve un problema concreto: los modelos generalistas de 9B tienden a producir respuestas largas y a menudo truncadas en tareas de calculo tecnico con razonamiento extendido. El ajuste reduce la tasa de truncamiento a 14k tokens del 46,4 % (base) al 32,8 % (SD+GRPO) y mejora la precision en respuestas cortas, manteniendose estadisticamente empatado con el base en presupuestos de 32k. Es relevante porque demuestra un patron de despliegue hibrido: un SLM local especializado con fallback a un agente frontera, y porque documenta con rigor estadistico (test exacto de McNemar) que el ajuste fino solo aporta ganancias significativas en regimenes de contexto limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptadores LoRA sobre Qwen/Qwen3.5-9B) |
| Parametros totales | No disponible (modelo base de 9B; el repo contiene solo adaptadores LoRA, 1,3 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenado/evaluado con presupuestos de 14k y 32k tokens) |
| Tipos de cuantizacion | No disponible (los adaptadores se aplican en bf16; el modelo base soporta cuantizacion estandar de Qwen) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste por adaptadores LoRA de bajo rango sobre Qwen/Qwen3.5-9B, un transformer decoder-only de 9B parametros. El entrenamiento se divide en dos fases: primero un adaptador `sd-a30` (supervised distillation, 30 pasos o epocas, segun la nomenclatura) que se fusiona con `merge_and_unload()` en el modelo base en bf16; despues un adaptador `grpo-60` entrenado con GRPO (Group Relative Policy Optimization) que debe aplicarse como LoRA en tiempo de ejecucion y no fusionarse, ya que segun el autor la mayor parte de la actualizacion GRPO se perderia si se fusiona en bf16.

La evaluacion se realiza con GeoTechBench v0.4.1 (holdout, N = 338) en modo thinking con presupuestos de 14k y 32k tokens, y con una estrategia de vote-of-8 (8 muestras con temperatura 0,8, top-p 0,95, top-k 20 y votacion mayoritaria). El autor reporta tests exactos de McNemar para comparar contra el modelo base, lo que aporta rigor estadistico poco habitual en model cards de adaptadores LoRA.

## Capacidades

- Generacion de texto tecnico en ingles orientada a calculos de diseno geotecnico (capacidad de carga, asentamientos, estabilidad de taludes, muros, cimentaciones, etc., segun el dominio declarado).
- Razonamiento multi-paso en modo thinking (etiquetas think), con presupuestos de hasta 32k tokens.
- Generacion de codigo y calculos matematicos dentro del dominio de ingenieria civil/geotecnica.
- Soporte de vote-of-8 para mejorar la fiabilidad mediante muestreo multiple y votacion mayoritaria.
- Capacidades heredadas del modelo base Qwen/Qwen3.5-9B (no detalladas en la informacion proporcionada).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la informacion proporcionada (el paper menciona un patron de "frontier-agent fallback", pero no se detalla en la model card).
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Calculo preliminar de capacidad de carga y asentamientos: el modelo genera memorias de calculo paso a paso en modo thinking, utiles como borrador que un ingeniero colegiado revisa y firma. El ajuste reduce el truncamiento a 14k tokens, lo que permite obtener respuestas completas en GPUs de gama media.
- Asistencia en diseno de muros y taludes: dado un enunciado con parametros del terreno (angulo de friccion, cohesion, nivel freatico), el modelo produce el desarrollo de formulas y el resultado numerico, sirviendo como comprobacion cruzada de hojas de calculo.
- Generacion de informes tecnicos y memoria de calculo: el modelo redacta secciones de justificacion geotecnica en ingles a partir de datos de entrada, aprovechando la ventana de 32k para incluir normativa y antecedentes del proyecto.
- Integracion en pipelines de revision documental: desplegado con vLLM (modelo `sd-a30` fusionado y `grpo-60` como LoRA en runtime con `--enable-lora --max-lora-rank 32`), puede procesar lotes de consultas tecnicas en un servidor local sin enviar datos sensibles a la nube.
- Patron SLM local con fallback a agente frontera: el modelo resuelve la mayoria de consultas geotecnicas en local y solo deriva a un modelo frontera los casos de baja confianza, reduciendo coste y latencia, tal como propone el paper.
- Formacion y evaluacion de ingenieros: el modelo sirve como tutor que explica el razonamiento detras de cada calculo, con la ventaja de que el modo thinking expone los pasos intermedios.
- Vote-of-8 para verificacion de resultados criticos: en calculos con impacto estructural, se generan 8 muestras y se vota la respuesta mayoritaria, estrategia que el autor valida estadisticamente en el benchmark.

## Benchmarks y rendimiento

Resultados en GeoTechBench v0.4.1 holdout (N = 338, modo thinking, presupuesto 32k salvo indicacion):

| Metrica | Base 9B | SD (sdA-30) | SD+GRPO-60 |
|---|---:|---:|---:|
| Respuesta unica a 32k (T 0,6) | 208 | 210 | 208 |
| Mismas respuestas cortadas a 14k | 154 | 163 | 179 |
| Longitud mediana de respuesta (tokens) | 13.820 | 12.847 | 12.031 |
| Truncadas a 14k | 46,4 % | 38,5 % | 32,8 % |
| Truncadas a 32k | 7,1 % | 7,7 % | 5,6 % |
| Precision de respuestas terminadas a 32k | 66,2 % | 67,3 % | 65,2 % |
| Vote of 8 (T 0,8), mayoria | 252 | 245 | 256 |
| Vote of 8, media por muestra | 217,0 | 213,4 | 216,5 |
| Vote of 8, pass@8 | 283 | 283 | 287 |
| Vote of 8 cortado a 14k, mayoria | 208 | 218 | 231 |

Significancia estadistica reportada por el autor (test exacto de McNemar): a 14k, SD+GRPO frente a base es +42/−17 (p = 0,0015); a 32k, las diferencias en respuesta unica no son significativas (p = 0,905 SD vs base; p = 1,0 GRPO vs base); con vote-of-8 a 32k, ajustado y base estan estadisticamente empatados (p = 0,31 SD vs base; p = 0,62 SD+GRPO vs base); la ganancia de GRPO a 14k con vote-of-8 es +31/−8 (p = 0,0003).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 9B en bf16 requiere aproximadamente 18-20 GB de VRAM (pesos mas KV cache); con cuantizacion de 8 bits, en torno a 10-12 GB; con 4 bits, en torno a 6-8 GB. Los adaptadores LoRA anaden menos de 1,3 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto largo (32k); RTX 3090/4080 (16-24 GB) con cuantizacion.
- Cabe en consumer GPU: si, en RTX 4090 con bf16 y en GPUs de 12-16 GB con cuantizacion 8/4 bits, siempre que se use llama.cpp, Ollama o vLLM con cuantizacion del modelo base fusionado.
- Opciones de despliegue: vLLM (servir `sd-a30` fusionado y adjuntar `grpo-60` con `--enable-lora --max-lora-rank 32`), transformers + PEFT (aplicacion secuencial con `merge_and_unload()` para `sd-a30` y LoRA en runtime para `grpo-60`), llama.cpp/Ollama (requiere fusionar `sd-a30` y convertir a GGUF; `grpo-60` no se puede fusionar sin perder rendimiento, por lo que su uso con llama.cpp no esta recomendado por el autor).
- Latencia y throughput: no disponible en la informacion proporcionada. La longitud mediana de respuesta de 12.031-13.820 tokens en modo thinking implica latencias altas por consulta; el patron vote-of-8 multiplica el coste por 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en GeoTechBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoTech-SLM-9B-LoRA (SD+GRPO) | 9B (base) + LoRA | no disponible (eval. 14k/32k) | 208/338 a 32k; 179/338 a 14k; 256/338 vote-of-8 | Apache 2.0 | Hugging Face (Sompote) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible (eval. 14k/32k) | 208/338 a 32k; 154/338 a 14k; 252/338 vote-of-8 | Apache 2.0 | Hugging Face (Qwen) |
| GeoTech-SLM-9B-LoRA (SD solo) | 9B (base) + LoRA | no disponible (eval. 14k/32k) | 210/338 a 32k; 163/338 a 14k; 245/338 vote-of-8 | Apache 2.0 | Hugging Face (Sompote) |

No se dispone de datos de otros SLM especializados en geotecnia para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo "no sustituye la verificacion de un ingeniero colegiado"; los resultados deben revisarse por un profesional habilitado antes de cualquier uso real.
- El adaptador `grpo-60` no debe fusionarse en bf16: si se fusiona, se pierde la mayor parte de la actualizacion GRPO. Debe aplicarse como LoRA en runtime sobre el modelo `sd-a30` ya fusionado.
- A 32k tokens, las mejoras frente al modelo base no son estadisticamente significativas en respuesta unica (p = 0,905 y p = 1,0); las ganancias se concentran en regimenes de contexto limitado (14k) y en vote-of-8.
- El modelo solo esta declarado en ingles; no hay soporte multilingue verificado.
- La precision de respuestas terminadas a 32k es del 65,2 % (SD+GRPO), lo que implica una tasa de error de aproximadamente un tercio en el benchmark; el riesgo de alucinacion en calculos tecnicos es relevante.
- Riesgo de truncamiento: incluso con el ajuste, el 32,8 % de las respuestas se truncan a 14k tokens y el 5,6 % a 32k.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el paper esta "under review"; no hay validacion independiente de terceros.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la responsabilidad por errores en diseno geotecnico recae en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Sompote/GeoTech-SLM-9B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Paper (referencia en la model card): Youwai, S. (2026), *A local small language model with frontier-agent fallback for geotechnical design calculations*, under review, KMUTT. No se proporciona URL directa.
