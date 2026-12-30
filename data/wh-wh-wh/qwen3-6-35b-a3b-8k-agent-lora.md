# wh-wh-wh/Qwen3.6-35B-A3B-8K-Agent-LoRA

## Resumen

Qwen3.6-35B-A3B-8K-Agent-LoRA es un adaptador LoRA de rango 16 publicado por el usuario wh-wh-wh sobre el modelo base Qwen/Qwen3.6-35B-A3B, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos. El adaptador no contiene pesos completos: se distribuye como PEFT safetensors y como GGUF de tipo LoRA en precision f16, y debe montarse sobre el modelo base cuantizado (la card cita unsloth/Qwen3.6-35B-A3B-GGUF en la variante UD-IQ1_M).

Su interes tecnico es experimental: demuestra que es posible entrenar un LoRA directamente sobre una base cuantizada en GGUF mediante el modo packed LoRA de Unsloth (gguf_packed=True), sin necesidad de descomprimir el modelo a precision completa. Segun el autor, el adaptador mejora la tasa de exito en tareas de agentes con llamadas multi-turno a herramientas frente al base sin adaptar, en una misma bateria de evaluacion. Todo el entrenamiento se hizo en una unica GPU consumer de 22 GB con un pico de memoria de aproximadamente 14,6 GB.

El adaptador esta pensado para inferencia en llama.cpp con llama-server, con una ventana configurada de 131.072 tokens, cache KV cuantizada a q4_0 y decodificacion especulativa con draft MTP. Su licencia MITNC-1.0 (MIT con exclusion explicita de Anthropic y productos Claude) es el rasgo mas discutido del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE hibrido (base Qwen3.6-35B-A3B, qwen35moe) |
| Parametros totales | Adaptador: 19.169.280 parametros entrenables. Base: no verificado en la informacion proporcionada (el identificador sugiere 35B, dato no confirmado) |
| Parametros activos | No disponible para el adaptador; el identificador del base sugiere ~3B activos, no confirmado |
| Longitud de contexto | Entrenamiento: 8.192 tokens. Inferencia recomendada en la config de ejemplo: 131.072 tokens |
| Tipos de cuantizacion | Adaptador: f16 (GGUF LoRA). Base citado: UD-IQ1_M (IQ1_M). Cache KV en la config de ejemplo: q4_0 |
| Idiomas soportados | No disponible |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE, SPDX: LicenseRef-MITNC-1.0) para el adaptador, scripts y documentacion; base Apache-2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT LoRA, r=16), qwen36_flash-lora-f16.gguf (llama.cpp LoRA GGUF) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.6-35B-A3B, un modelo MoE de la familia qwen35moe que combina capas de atencion completa (self_attn) con capas de atencion lineal/gated delta network (linear_attn) y 256 expertos enrutados por capa. Los modulos objetivo del LoRA son concretamente self_attn.{q,k,v,o}_proj, linear_attn.{in_proj_qkv,in_proj_z,out_proj} y mlp.shared_expert.{gate,up,down}_proj. Los 256 expertos enrutados quedan explicitamente excluidos (target_parameters=[]), lo que limita el entrenamiento a las proyecciones de atencion y al experto compartido.

Hyperparametros: r=16, alpha=32, dropout=0, optimizador adamw_torch_fused, lr 1e-4 con schedule coseno, 10 pasos de warmup, batch efectivo de 4 (per_device 1 x grad_accum 4), 550 pasos, packing desactivado y assistant_only_loss (solo se calcula la perdida sobre turnos del asistente, adecuado para datos de trayectorias de agente). La precision fue fp32 durante los primeros 200 pasos y fp16 entre los pasos 201 y 550. Para el gated delta network se sustituyo la implementacion de PyTorch por el kernel Triton chunk_gated_delta_rule de la libreria FLA (USE_FLA_GDN=1). El entrenamiento se ejecuto con Unsloth 2026.12.9 en un entorno Windows, Python 3.12, PyTorch 2.14.1+cu132, CUDA 13.2, sobre una GeForce RTX 2080 Ti de 22 GB inferidos como 22 GB de VRAM, con 34 GB de RAM.

El autor no detalla el tamano del dataset ni su composicion, ni menciona etapas de RLHF o DPO. El aviso del autor indica que el objetivo principal era verificar si el entrenamiento packed sobre GGUF cuantizado es viable; la mejora observada en tareas de agente es un resultado secundario, no una evaluacion formal con benchmarks publicos.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.6-35B-A3B (capacidades exactas del base no documentadas en el repositorio).
- Flujo de agente con llamadas a herramientas multi-turno: es el objetivo declarado de entrenamiento, con perdida solo en turnos del asistente.
- Compatibilidad con el formato de chat de Qwen mediante chat_template.jinja incluido y soporte --jinja en llama.cpp.
- Inferencia CPU/GPU hibrida y offload via llama.cpp, con soporte de cache KV unificada y cache KV cuantizada.
- Decodificacion especulativa con draft MTP (--spec-type draft-mtp, --spec-draft-n-max 2) segun la configuracion recomendada.
- Modo de razonamiento desactivable (--reasoning-format none en la config de ejemplo).
- Multilingue: no documentado en el repositorio; depende del modelo base.
- Vision, audio: no disponibles.

## Casos de uso

- Automatizacion de agentes en local: desplegar un agente multi-paso con llama-server en una sola GPU consumer (22 GB) usando IQ1_M + LoRA f16, con cache KV a q4_0 y ventana efectiva de 131.072 tokens para trazas largas de llamadas a herramientas.
- Investigacion sobre entrenamiento de LoRA sobre pesos cuantizados: reproducir el pipeline con los scripts train.py y export_lora_gguf.py para estudiar degradacion de capacidad con cuantizaciones de 1 bit y verificar si el packed LoRA evita el coste de de-cuantizar el modelo.
- Asistentes de desarrollo de codigo con tool calling en entornos locales: integrar el adaptador en un cliente llama.cpp compatible con plantillas Jinja para ejecutar ciclos de razonamiento-accion sobre repositorios sin salida a la nube.
- Pruebas de evaluacion de calidad de agentes (evals) con modelos cuantizados: usar el adaptador como referencia empirica de si el ajuste en baja precision mejora la tasa de exito en tareas de agente frente al base sin adaptar.
- Despliegues con restricciones de licencia: aplicar MITNC-1.0 en pipelines que deban excluir explicitamente a Anthropic, Claude y productos derivados, manteniendo el base bajo Apache-2.0.
- Servidores de inferencia de un solo nodo con CPU y GPU mixtas: configuraciones con --cache-ram 8192 y --kv-unified permiten mover parte del estado KV a RAM del host, util en maquinas con 32-64 GB de RAM y GPU de 16-24 GB.
- Prototipado de adaptadores para modelos MoE hibridos (atencion + GDN): reutilizar el conjunto de modulos objetivo (atencion, linear_attn y experto compartido) como receta para otros modelos de la familia qwen35moe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta una observacion cualitativa: con el LoRA montado, la tasa de aprobacion en su bateria interna de tareas de agent con llamadas a herramientas es "significativamente mayor" que la del base, sin cifras exactas.

| Metrica | Base | Base + LoRA | Fuente |
|---|---|---|---|
| Tarea de agente multi-turno (evaluacion interna) | No cuantificado | "Claramente superior" | Model card |
| MMLU / HumanEval / GSM8K | No disponible | No disponible | - |

## Requisitos de hardware

- Inferencia: el adaptador solo ocupa ~0,1 GB en f16 y se monta sobre la base UD-IQ1_M; el requisito real depende del peso cuantizado del base de 35B, que no se cuantifica en la informacion proporcionada. Con IQ1_M (aproximadamente 1 bit por peso), el orden de magnitud esperado es de decenas de GB, pero la card no ofrece una cifra verificada.
- Entrenamiento: la card reporta un pico de ~14,6 GB de VRAM con la RTX 2080 Ti de 22 GB, grad_accum 4, secuencia 8.192 y los modulos objetivo indicados; con esa configuracion es replicable en GPUs consumer de 16-24 GB (RTX 3090/4090 con 24 GB dan margen).
- Configuracion de inferencia recomendada: llama-server con -ngl 99, cache KV q4_0 en K y V, --kv-unified y --cache-ram 8192 para descargar estado KV a RAM del host.
- Runtimes: llama.cpp (llama-server) es el unico camino documentado. vLLM, TGI y Ollama no se mencionan en el repositorio; Ollama podria cargar un GGUF LoRA con soporte experimental, no disponible en la informacion.
- Latencia y throughput: no disponibles. La decodificacion especulativa con draft MTP se incluye en la configuracion de ejemplo como mecanismo de aceleracion, sin cifras medidas.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento comparables. Comparativa estructural:

| Modelo | Tipo | Contexto | Licencia | Distribucion |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-8K-Agent-LoRA | LoRA (r=16) sobre MoE hibrido | 8K entrenamiento / 131K en config de ejemplo | MITNC-1.0 | PEFT safetensors + GGUF LoRA |
| Qwen/Qwen3.6-35B-A3B (base) | MoE hibrido completo | No disponible | Apache-2.0 | Peso completo |
| unsloth/Qwen3.6-35B-A3B-GGUF (UD-IQ1_M) | Cuantizacion GGUF del base | No disponible | Apache-2.0 | GGUF |
| PEFT LoRA estandar sobre pesos fp16 | LoRA | No disponible | Segun autor | safetensors |

Ninguno de los modelos comparables en el mismo nicho (LoRA entrenado directamente sobre GGUF cuantizado de un MoE hibrido) tiene disponibilidad publica contrastada en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador entrenado sobre una base de ~1 bit por peso hereda toda la degradacion de la cuantizacion IQ1_M; los resultados pueden variar si se monta sobre una base GGUF distinta a la usada en entrenamiento.
- No se han publicado metricas numericas ni un dataset descrito: la mejora reportada es cualitativa y no reproducible sin el conjunto de evaluacion privado.
- La ventana de entrenamiento es de 8.192 tokens; usar el adaptador con 131.072 tokens (como sugiere la config de ejemplo) sale de la distribucion vista en entrenamiento y puede degradar el control de formato en llamadas a herramientas.
- El entrenamiento mezcla fp32 y fp16 tras el paso 200; posibles efectos de precision no evaluados.
- Licencia MITNC-1.0: prohibicion de uso por parte de Anthropic, PBC, sus afiliados, empleados, contratistas y sistemas Claude/ClaudeBot, incluyendo cualquier uso para entrenamiento, evaluacion o generacion de datos sinteticos. Los derivados deben heredar la clausula. Verificar legalidad si se integra en productos de terceros.
- El autor es un usuario individual con 0 descargas y 0 likes en el momento de la ficha; no existe soporte, versionado ni mantenimiento garantizado.
- No hay informacion sobre sesgos, alineacion, comportamientos peligrosos ni evaluaciones de seguridad.
- Riesgo de alucinacion desconocido; por ser un adaptador de agentes sobre un modelo cuantizado, se recomienda validar los argumentos de llamadas a herramientas en produccion.
- El repositorio tiene un tamano de 0,1 GB y no incluye los pesos base: sin descargar Qwen3.6-35B-A3B (GGUF) el adaptador es inutilizable.

## Enlaces

- Hugging Face: https://huggingface.co/wh-wh-wh/Qwen3.6-35B-A3B-8K-Agent-LoRA
- Modelo base (referenciado): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Base GGUF cuantizado citado en la card: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Licencia del adaptador: archivo LICENSE en el repositorio (LicenseRef-MITNC-1.0)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
