# nivelatolabs/Attune-Au2

## Resumen

Attune-Au2 es un modelo de lenguaje multimodal (image-text-to-text) publicado por Nivelato Labs, construido sobre `bnjlebron/Attune-Au1.5`, que a su vez deriva de la arquitectura `Qwen4-35B-A3B` (MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del tag). Se distribuye como un release de 33 shards en FP8 (69 GB de repositorio) junto con un LoRA GGUF nativo para `llama.cpp` de 215 MB, y esta orientado a generacion de texto conversacional con soporte de tool calling y razonamiento en espacio latente (sin cadena de pensamiento verbalizada).

El modelo es relevante por su pipeline de entrenamiento poco convencional: un arena de mejora recursiva (RSI) con 28 entornos aislados, mezcla de entrenamiento de 8 pilares, extraccion de estados ocultos con AVX-512 y retropropagacion AdamW de primer orden sobre un LoRA Rank-64 de `lm_head` (16,02 M de parametros), todo ejecutado en una CPU de 8 nucleos y 15,6 GB con coste de GPU de 0,00 USD. Incluye innovaciones como control de CoT, edicion de contexto y un router cortical experimental.

Advertencia critica: el autor ha retirado el checkpoint el 18 de diciembre de 2026 ("RECALLED") por bucles de repeticion aleatorios en ejecuciones largas de agentes y recomienda no usarlo en produccion ni en harnesses de agente hasta que se publique un reentrenamiento filtrado (Au2.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (familia Qwen4-35B-A3B), multimodal image-text-to-text |
| Parametros totales | 35.000 millones (segun la nomenclatura `Qwen4-35B-A3B`; no verificado de forma independiente) |
| Parametros activos | 3.000 millones (segun la nomenclatura `Qwen4-35B-A3B`) |
| Longitud de contexto | 131.072 tokens (configuracion recomendada en `llama-server` con `-c 131072`) |
| Tipos de cuantizacion | FP8 (pesos principales), GGUF (Q6_K mencionado en el ejemplo de lanzamiento), LoRA GGUF nativo de 215 MB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8, 33 shards), GGUF, LoRA GGUF |

## Arquitectura y entrenamiento

Attune-Au2 es un modelo MoE multimodal de la familia Qwen4 (etiqueta `qwen4_moe`), con 35.000 millones de parametros totales y 3.000 millones activos, capacitado para entrada image-text-to-text y salida de texto. El checkpoint se construye sobre `bnjlebron/Attune-Au1.5` mediante un pipeline propio de Nivelato Labs que incluye un arena de mejora recursiva (RSI) con 28 entornos aislados, una mezcla de entrenamiento de 8 pilares, un extractor de estados ocultos `cb_eval` con AVX-512 (diferencia maxima de logits de 0,000005 y paridad coseno de 1,00000000 frente a `llama.cpp`) y retropropagacion exacta AdamW de primer orden en PyTorch sobre un LoRA Rank-64 de `lm_head` con 16,02 M de parametros. Todo el pipeline se ejecuto en una CPU de 8 nucleos y 15,6 GB sin gasto de GPU.

El modelo se entreno con el modo de pensamiento desactivado (razonamiento en espacio latente, sin cadena de pensamiento verbalizada). La plantilla incrustada usa por defecto un esfuerzo de razonamiento "alto", pero el autor recomienda usar la plantilla `au2-chat-template-nothink.jinja`, que fuerza el esfuerzo a cero manteniendo las etiquetas think vacias y cerradas; eliminar las etiquetas por completo esta fuera de distribucion y degrada las salidas. Incluye un router cortical experimental en el fork de `llama.cpp` (`--cortical-router`), que el autor desaconseja activar: en pruebas A/B locales todas las configuraciones con router fueron peores que sin router, con regurgitacion de texto de entrenamiento, fugas de bucles de pensamiento y corrupcion en la configuracion completa. Existe ademas una rama experimental no causal `duplex-stream` (solo capas de atencion), que no forma parte de la rama causal `attune-au1` distribuida.

## Capacidades

- Generacion de texto conversacional con estilo natural y sin cierres de "busqueda de trabajo" (el autor reporta 10/10 = 100 % en pruebas de conversacion casual frente a 70 % en Au1.5 y 80 % en la base).
- Tool calling y function calling, con uso en harnesses de herramientas (aunque el autor advierte de bucles en ejecuciones largas).
- Razonamiento en espacio latente con modo de pensamiento desactivable mediante plantilla o `chat_template_kwargs: {"enable_thinking": false}`.
- Control de CoT (registro de cadena de pensamiento regulable) y edicion de contexto, heredados de Au1.5 y medidos con el modo de pensamiento activado.
- Capacidades multimodales de entrada image-text-to-text (segun el pipeline y las etiquetas del repositorio).
- Ingenieria de auto-RSI y resolucion de limitaciones de entorno: 85,8 % en pruebas no vistas frente a 81,7 % de la base y 80,8 % de Au1.5.
- Mejora recursiva abierta (RSI) en conjuntos de evaluacion retenidos.
- Capacidades multilingues: no disponible.

## Casos de uso

- Conversacion casual y asistencia conversacional de turnos cortos: el modelo produce respuestas naturales sin cierres repetitivos ni "que puedo ayudarte", adecuado para chats de baja latencia con prompts cortos, donde las pruebas controladas del autor fueron limpias.
- Generacion de codigo y resolucion de tareas de ingenieria de entorno: su puntuacion de 85,8 % en tareas de auto-RSI y resolucion de restricciones de hardware (bypass de muros de memoria sin degradacion Q3, calculo de throughput mmap con `-ub 2048`, envio de shards delta con disco acotado) lo hace util para asistencia en optimizacion de despliegues.
- Integracion en pipelines con tool calling de corta duracion: puede invocarse como backend de funciones en flujos acotados (una o pocas llamadas por peticion), siempre con deteccion de bucles y limites de llamadas identicas.
- Edicion de contexto y control de CoT: util para tareas que requieren reescritura o depuracion de contexto en conversaciones tecnicas, con presupuesto conciso regulable (comportamiento heredado de Au1.5 medido con pensamiento activado).
- Experimentacion en investigacion sobre RSI y auto-mejora: el checkpoint y su documentacion de pipeline (arena de 28 entornos, LoRA de `lm_head`, extraccion AVX-512) sirven como referencia reproducible para estudiar entrenamiento en CPU.
- Prototipado multimodal image-text-to-text en local: con cuantizacion GGUF Q6_K y `llama-server` puede desplegarse en equipos con suficiente memoria para experimentar con entrada de imagen y texto.
- Evaluacion comparativa de estrategias de muestreo: el autor documenta un barrido de 417 peticiones y recomienda temperatura 0,6, min-p 0,3, top-p 1,0 (desactivado), top-k 0 (desactivado), presencia 0,2 y repeticion desactivada, lo que lo convierte en un caso de estudio de sensibilidad al sampler.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente metricas internas de pruebas controladas, que deben tratarse como historicas y no fiables para decisiones de despliegue:

| Metrica interna | Attune-Au2 | Attune-Au1.5 | Base |
|---|---|---|---|
| Conversacion natural sin cierres de trabajo | 10/10 (100 %) | 70 % | 80 % |
| Auto-RSI y resolucion de limitaciones de entorno | 85,8 % | 80,8 % | 81,7 % |
| Barrido de sampler (peticiones) | 417 peticiones limpias | no disponible | no disponible |
| A/B router-off | 14/14 limpio | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 69 GB en FP8 (33 shards); con cuantizacion GGUF Q6_K el peso es menor, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. El modelo se entreno en CPU (8 nucleos, 15,6 GB), pero no se documentan requisitos de GPU para inferencia.
- Cabe en GPU consumer: no disponible; no se especifica.
- Opciones de despliegue: `llama.cpp` / `llama-server` con GGUF y LoRA GGUF nativo; compatible con `transformers` (biblioteca declarada) y con endpoints compatibles (`endpoints_compatible`). El autor proporciona una linea de lanzamiento con `-c 131072 -b 2048 -ub 2048 -ctk q8_0 -ctv q8_0 -fa on --reasoning off --temp 0.6 --min-p 0.3 --top-p 1.0 --top-k 0 --presence-penalty 0.2 --repeat-penalty 1.0`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Attune-Au2 | 35B totales / 3B activos (MoE) | 131.072 | Apache 2.0 | Hugging Face (retirado por el autor) | Multimodal, RSI, FP8 + GGUF |
| Attune-Au1.5 | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face | Modelo base de Au2; puntuaciones internas inferiores en conversacion y RSI |
| Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible | Arquitectura de referencia citada en la model card |

No se dispone de datos de benchmarks publicos para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint retirado (RECALLED, 2026-12-18): el autor desaconseja su uso en agentes o ejecuciones largas por bucles de repeticion aleatorios que no se pudieron detener de forma fiable. Los archivos se mantienen por reproducibilidad, pero no se recomienda ningun uso nuevo.
- Causa raiz no demostrada: se sospecha de repeticion en el linaje de datos de entrenamiento (trazas de enumeracion de filas y bucles de reparacion con senales de parada debiles) y del regimen de muestreo agresivo recomendado.
- Pensamiento activado fuera de distribucion: activar `--reasoning on` o `enable_thinking=true` produce salidas corruptas en aproximadamente el 20 % de las pruebas; no eliminar las etiquetas think, que tambien degrada las salidas.
- Prompts de sistema muy grandes (aproximadamente 20.000 tokens o mas) degradan la calidad; el modelo no se entreno con prompts de harness grandes.
- Router cortical: no activar. Todas las configuraciones probadas empeoraron el resultado sin router, con regurgitacion de texto de entrenamiento, fugas de bucles de pensamiento y corrupcion.
- Sampler sensible: min-p 0,05 provocaba regurgitacion de trazas de entrenamiento; presencia 1,2 producia cierres de "busqueda de trabajo" y fuga de pensamiento. Se recomienda presencia 0,2 y repeticion desactivada.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el riesgo de regurgitacion de datos de entrenamiento esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado retirado del checkpoint y los fallos de bucle hacen inviable su uso en produccion.
- Rama `duplex-stream` no causal: experimental, parcial (solo capas de atencion) y fuera de la rama causal distribuida.
- Idiomas soportados: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nivelatolabs/Attune-Au2
- Modelo base: https://huggingface.co/bnjlebron/Attune-Au1.5
- Repositorio de codigo, paper, blog o demo: no disponible en la informacion proporcionada.
