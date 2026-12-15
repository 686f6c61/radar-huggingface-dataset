# QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v3-Strata

## Resumen

Qwen4-35B-A3B-Unbound-SendMsgStyle-v3-Strata es un bundle pre-ensamblado en formato Strata (GGUF) derivado del modelo base nokeepai/Qwen4-35B-A3B-Unbound-GGUF, publicado por el usuario QiaoBro. Se trata de una fusión sin pérdida de un adaptador LoRA de estilo de mensajería (SendMsgStyle-v3) aplicado exclusivamente sobre la capa de salida (`output.weight`, es decir, el `lm_head`), manteniendo los 40 bloques del tronco (`blk.0`–`blk.39`) bit a bit idénticos al modelo original.

El paquete incluye el tronco de 40 capas con el LoRA ya fusionado, la tabla PLE/Engram en cuantización Q8_0, el proyector de visión en BF16, un pack nativo Strata precompilado y los activos del borrador especulativo MTP (`blk.40`). Su relevancia es acotada: es un artefacto de despliegue para un pipeline concreto (Strata, versión `control-0.1.78`), no un modelo nuevo con arquitectura o entrenamiento propios.

El nombre sugiere una arquitectura Qwen4 de tipo MoE con 35B de parámetros totales y 3B activos, pero esta información no está verificada en la ficha del autor y debe tratarse como no confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tronco de 40 capas tipo transformer con tabla PLE/Engram y proyector de visión; arquitectura exacta no disponible (el nombre sugiere MoE) |
| Parametros totales | No disponible (el nombre indica 35B, sin verificar) |
| Parametros activos | No disponible (el nombre indica A3B, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (tronco), Q8_0 (PLE/Engram y `lm_head`), BF16 (proyector de visión) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (formato Strata), safetensors (adaptador LoRA PEFT incluido) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero: parte de `nokeepai/Qwen4-35B-A3B-Unbound` en formato GGUF y le aplica una fusión sin pérdida del adaptador `QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v3-LoRA` sobre `output.weight` con `scale=1.0` y conversión `Q8_0 -> Q8_0`. El tronco de 40 capas (`blk.0`–`blk.39`) permanece 100 % bit-idéntico al `trunk40.gguf` original, por lo que no hay cambios en los pesos internos del modelo.

Los componentes adicionales son: una tabla PLE/Engram en Q8_0 sin modificar, un proyector de visión BF16 sin modificar, un pack nativo Strata precompilado (`control-0.1.78`, `compat-bf16`), los activos del borrador especulativo MTP embebido en `blk.40`, una copia del adaptador LoRA PEFT y un `strata_meta.json` con metadatos de despliegue (`probe_compatible: true`). El autor declara compatibilidad con los probes `qwen4-state-v2` (capas 20–38) y `dual-v1` (capas 18–31) con 0.0 de deriva, consecuencia directa de que solo se modifica el `lm_head`.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto en el estilo de mensajería definido por el LoRA SendMsgStyle-v3 (formato de mensajes cortos tipo chat), aplicado únicamente en la capa de salida.
- Capacidad de visión heredada del proyector BF16 del modelo base (sin modificar).
- Decodificación especulativa mediante el borrador MTP embebido en `blk.40`.
- Compatibilidad con el runtime Strata (`control-0.1.78`, `compat-bf16`) y sus probes de estado.
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas o multilingüismo: no disponible en la información proporcionada; depende del modelo base, no documentado aquí.

## Casos de uso

- Despliegue de un asistente de chat con estilo de mensajería breve: el LoRA fusionado en el `lm_head` fuerza un formato de respuesta tipo mensaje corto sin necesidad de aplicar el adaptador en tiempo de inferencia, lo que simplifica el pipeline.
- Inferencia con runtime Strata: el paquete incluye `pack/` precompilado y `strata_meta.json` con `probe_compatible: true`, de modo que puede cargarse directamente en despliegues que usen Strata `control-0.1.78`.
- Aceleración mediante decodificación especulativa: los activos MTP de `blk.40` permiten usar un borrador especulativo embebido para reducir la latencia de generación en el runtime compatible.
- Evaluación de visión: el proyector BF16 sin modificar permite tareas de imagen-a-texto heredadas del modelo base, siempre que el runtime cargue el `mmproj`.
- Comparación de estilos de salida: al conservar el tronco bit a bit idéntico, sirve para aislar el efecto del LoRA de estilo en el `lm_head` frente al modelo Unbound original en experimentos controlados.
- Reempaquetado y distribución interna: el bundle agrupa tronco, PLE, visión, pack, borrador MTP y LoRA en un único repositorio de 44,2 GB, útil para distribuir un entorno de inferencia reproducible sin ensamblaje manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 44,2 GB (incluye tronco IQ4_XS, PLE Q8_0, visión BF16, pack y LoRA), pero no se especifica el desglose por componente ni el pico de memoria en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del runtime Strata, no documentado en la ficha.
- Opciones de despliegue: runtime Strata (`control-0.1.78`, `compat-bf16`) con pack nativo precompilado; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; se menciona decodificación especulativa MTP, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-SendMsgStyle-v3-Strata | No disponible (nombre: 35B/A3B) | No disponible | No disponible | GGUF (Strata) + safetensors (LoRA) | Bundle pre-fusionado con LoRA de estilo en `lm_head` |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF | No disponible | No disponible | No disponible | GGUF | Modelo base sin el LoRA de estilo |
| QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v3-LoRA | No disponible | No disponible | No disponible | safetensors (PEFT) | Adaptador LoRA sin fusionar |

No se dispone de datos de rendimiento ni de especificaciones verificadas para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia no está declarada en la ficha; no puede asumirse uso comercial sin consultar la licencia del modelo base y del adaptador LoRA.
- El modelo solo modifica el `lm_head`; cualquier limitación del modelo base (sesgos, alucinación, contexto, idiomas) se hereda sin cambios.
- El LoRA de estilo puede alterar el formato de salida de forma no deseada en tareas que requieran respuestas largas o estructuradas.
- Dependencia fuerte del runtime Strata (`control-0.1.78`, `compat-bf16`); no hay evidencia de compatibilidad con otros motores de inferencia.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en el mismo día; no hay validación comunitaria.
- Los datos de parámetros del nombre (35B/A3B) no están verificados y no deben usarse para estimar VRAM.
- El tamaño del repositorio (44,2 GB) incluye componentes duplicados (copia del LoRA, pack, borrador MTP), por lo que el espacio en disco real de inferencia puede diferir.
- No se documentan idiomas soportados; el comportamiento multilingüe es desconocido.

## Enlaces

- Repositorio principal: https://huggingface.co/QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v3-Strata
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Adaptador LoRA: https://huggingface.co/QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v3-LoRA
