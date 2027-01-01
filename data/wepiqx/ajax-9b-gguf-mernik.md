# wepiqx/Ajax-9B-GGUF-MERNIK

## Resumen

Ajax-9B-GGUF-MERNIK es una redistribución cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-9B con un adaptador LoRA denominado Ajax ya fusionado (merged) en los pesos. Lo publica el usuario wepiqx y combina dos piezas: el adaptador PEFT oficial de Ajax (r=32, alpha=64) y un pipeline de cuantización propio llamado MERNIK (política Gnom v5.3.3 con reparación multi-métrica v533.1). El resultado son dos ficheros GGUF de 5508 MiB y 4524 MiB que no requieren cargar el LoRA por separado en inferencia.

El interés práctico del artefacto es doble: por un lado empaqueta un ajuste fino sobre la pila híbrida de Qwen3.5-9B (atención lineal más capas transformer clásicas) en un formato listo para llama.cpp, con el cabezal MTP/nextn preservado en Q8_0; por otro, documenta una metodología de cuantización orientada a presupuestos de bytes concretos (5500 MiB y 4500 MiB) que aspira a reducir la pérdida de fidelidad frente a un Q4_K_M estándar. Según el autor, en el modelo base sin fusionar la receta mide un KLD medio de 0,0265 frente a 0,0442 de Q4_K_M sobre wiki-64 con referencia Q8.

No obstante, la información publicada es escasa: no hay datos de benchmarks del modelo fusionado, no se declaran idiomas soportados y el repositorio figura con 0 descargas y 0 likes en el momento de la consulta. Cualquier evaluación en producción debe hacerse por cuenta propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal (base Qwen3.5-9B) y LoRA fusionado |
| Parametros totales | 9B (según nomenclatura del modelo base Qwen3.5-9B; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (el ejemplo de uso sugiere `-c 8192`, no es una cifra oficial) |
| Tipos de cuantizacion | GGUF con tiers IQ y Q4_K (piso Q4_K por encima del tamaño todo-Q4; cabezal MTP/nextn en Q8_0) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (inferencia); adaptadores también en safetensors PEFT y GGUF LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, una pila híbrida que combina capas de atención clásica con capas de atención lineal. Sobre esa base se aplicó un adaptador PEFT LoRA con rango 32, `lora_alpha=64` y dropout 0, que cubre las proyecciones `q/k/v/o_proj`, las del MLP (`gate/up/down`) y las específicas de la atención lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). La fusión se realizó con `llama-export-lora`: se integraron 200 tensores LoRA y se escribieron 394 tensores en total, conservando el cabezal MTP/nextn.

La cuantización corre a cargo de MERNIK (Gnom v5.3.3 con reparación v533.1 multi). Su red de política predice el mapa de tiers por tensor a partir de características de pesos e imatrix (corpus `rl_reasoning_v0.3`) y del presupuesto de bytes objetivo. La versión v5.3.3 añade cabezales de regresión para cinco métricas de daño (KLD medio, máximo y mediano, RMS Δp y fracción de mismo top token), y el paso de reparación ordena los movimientos de bytes según un compuesto estandarizado de esos cabezales en lugar de usar solo el KLD medio. El autor reporta, sobre el base sin fusionar, KLD medio 0,0265 y same-top 93,35 % frente a 0,0442 y 91,75 % de Q4_K_M estándar en wiki-64 con referencia Q8; no hay mediciones publicadas del modelo con Ajax fusionado. Se desconoce si el adaptador Ajax se entrenó con RLHF o DPO.

## Capacidades

- Generación de texto en inglés y otros idiomas: no se declara cobertura lingüística oficial.
- Razonamiento de varios pasos y generación de código, heredados del modelo base Qwen3.5-9B; el autor menciona generaciones funcionales en un intento, como una escena 3D interactiva completa.
- Atención lineal combinada con atención clásica, lo que favorece contextos largos en el modelo base (longitud exacta no disponible).
- Cabezal MTP/nextn activo en los GGUF, que habilita decodificación especulativa multihilo en llama.cpp.
- Compatibilidad con plantillas Jinja (`--jinja` en llama-server), lo que permite usar el formato de chat del modelo base.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información proporcionada.

## Casos de uso

- Generación de código asistida en local: el GGUF de 5508 MiB cabe en una GPU de 8 GB con contexto moderado, permitiendo autocompletado y generación de fragmentos en entornos sin acceso a la nube.
- Prototipado de aplicaciones 3D o gráficas en el navegador: el autor reporta una escena 3D interactiva generada de una sola vez, útil como punto de partida para demos técnicas.
- Inferencia en estaciones de trabajo sin GPU dedicada: con el build de 4524 MiB y offload a CPU, se puede ejecutar en máquinas con 8 GB de RAM y un procesador moderno mediante llama.cpp.
- Evaluación y experimentación con recetas de cuantización: el repositorio incluye el adaptador original en safetensors y dos exportaciones GGUF del LoRA (nombres fusionados y legacy), lo que permite reproducir o variar la fusión y cuantización.
- Servidores de chat autoalojados con llama-server: la compatibilidad con Jinja y la decodificación especulativa del cabezal MTP ofrecen mayor throughput que un GGUF sin ese cabezal.
- Estudio comparativo de fidelidad de cuantización: los dos presupuestos de bytes (5500 y 4500 MiB) permiten medir el compromiso entre tamaño y calidad en tareas propias antes de fijar un despliegue.
- Fine-tuning adicional sobre base cuantizada: el LoRA archivado y su configuración permiten aplicar el ajuste sobre otras bases Qwen3.5-9B o reexportar con los nombres de tensor actuales de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo fusionado en la información disponible. El autor solo reporta métricas de fidelidad de cuantización sobre el modelo base sin fusionar:

| Metrica (base Qwen3.5-9B, wiki-64, ref Q8) | Ajax-9B-MERNIK (receta) | Q4_K_M estandar |
|---|---|---|
| KLD medio | 0,0265 | 0,0442 |
| Same-top token | 93,35 % | 91,75 % |

Estas cifras miden cuánto se aleja la cuantización de la referencia Q8, no la calidad del ajuste Ajax, y no deben interpretarse como rendimiento de tareas.

## Requisitos de hardware

- VRAM estimada: entre 4,5 GB (build de 4524 MiB) y 5,5 GB (build de 5508 MiB) para los pesos, más el espacio del KV cache según longitud de contexto.
- GPU recomendadas para uso cómodo: RTX 4090 (24 GB), A100 40/80 GB, H100; en este rango de tamaño la GPU no es el cuello de botella.
- GPU de consumo: cabe completo en tarjetas de 8 GB (RTX 3070, RTX 4060 Ti 8 GB) con contexto modesto; en 6 GB requeriría bajar contexto u offload parcial.
- Despliegue: llama.cpp (`llama-server` o `llama-cli` con `-ngl` y `--jinja`); vLLM, Ollama o TGI requieren conversión adicional a sus formatos, no se documenta soporte.
- Offload a CPU: el autor menciona `-ngl` reducido y técnicas tipo `--n-cpu-moe` para repartir capas; no hay cifras de latencia.
- Throughput y latencia: no disponibles; el autor afirma que el build fusionado muestra más tokens/s que el cuantizado base con el cabezal MTP activo, sin números publicados.

## Comparativa con modelos similares

| Aspecto | Ajax-9B-GGUF-MERNIK | Qwen3.5-9B Q4_K_M (sin adaptador) | Qwen3.5-9B BF16 base |
|---|---|---|---|
| Parametros | 9B (LoRA fusionado) | 9B | 9B |
| Contexto | No disponible | El del modelo base | El del modelo base |
| Fidelidad respecto a Q8 | KLD 0,0265 según autor (base sin fusionar) | KLD 0,0442 | Referencia |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Formato | GGUF | GGUF | safetensors/BF16 |
| Tamaño | 5508 MiB y 4524 MiB | Variable | Varios GB |

No hay comparativas publicadas con modelos equivalentes ajustados (por ejemplo otros LoRA sobre Qwen3.5) en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; hereda los sesgos del modelo base Qwen3.5-9B y los del adaptador Ajax, desconocidos.
- Riesgo de alucinación: no evaluado; sin benchmarks publicados no hay base para cuantificarlo.
- Idiomas: la model card no declara idiomas soportados; el prompt de ejemplo está en inglés.
- Licencia: Apache-2.0 permite uso comercial, pero el adaptador Ajax proviene de una publicación oficial cuyo origen y condiciones exactas no se detallan en la información disponible; conviene verificar antes de uso comercial.
- Cuantización: el propio autor advierte que la cuantización es pérdida y recomienda evaluar en tareas propias antes de producción.
- Validación incompleta: las métricas de fidelidad corresponden al modelo base sin fusionar; el modelo con Ajax fusionado está en validación.
- Repositorio sin tracción: 0 descargas y 0 likes, sin issues ni reportes de la comunidad en el momento de la consulta; el tamaño del repo figura como 0.0 GB pese a existir ficheros descritos de varios GB.
- Contexto no especificado: el ejemplo de uso propone 8192 tokens, pero no hay confirmación oficial de la longitud máxima soportada.
- Requiere llama.cpp reciente: la exportación GGUF del LoRA incluye nombres de tensor nuevos (`attn_qkv_gate`, `ssm_beta_alpha`) que no funcionarán en versiones antiguas sin reexportar con la variante legacy.

## Enlaces

- Hugging Face: https://huggingface.co/wepiqx/Ajax-9B-GGUF-MERNIK
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del autor: https://huggingface.co/wepiqx
- Proyecto MERNIK: https://github.com/wepiqx/MERNIK
