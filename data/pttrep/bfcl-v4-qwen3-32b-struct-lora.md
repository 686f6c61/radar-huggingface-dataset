# PTTREP/bfcl-v4-qwen3-32b-struct-lora

## Resumen

BFCL v4 Qwen3-32B LoRA `struct` es un adaptador LoRA (QLoRA, r=16) entrenado sobre el modelo base Qwen/Qwen3-32B, publicado por el usuario PTTREP. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador (1,6 GB en el repositorio) que debe cargarse junto con el modelo base mediante `peft.PeftModel.from_pretrained`. Su proposito declarado es formar parte de un estudio sobre la representacion de documentacion de herramientas en BFCL v4 (Berkeley Function Calling Leaderboard), concretamente la variante de documentacion "struct" con semilla 42.

El adaptador esta orientado a la tarea de function calling / tool calling, un area donde los modelos necesitan interpretar esquemas de herramientas y emitir llamadas estructuradas correctamente. Al estar construido sobre Qwen3-32B, hereda la arquitectura transformer densa y la ventana de contexto del modelo base, aunque el adaptador en si no anade capacidades nuevas fuera del ajuste fino para el formato BFCL.

La relevancia de esta publicacion es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card extendida, sin licencia declarada y sin resultados de evaluacion publicados en la informacion disponible. Resulta util principalmente para reproducir el experimento del autor o para inspeccionar la configuracion de entrenamiento recogida en `run.json`, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA, r=16) sobre transformer denso Qwen3-32B |
| Parametros totales | no disponible (adaptador; el modelo base Qwen3-32B tiene 32 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion del adaptador (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA implica cuantizacion del base durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`), configuracion PEFT (`adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA con rango r=16, entrenado en modalidad QLoRA (cuantizacion del modelo base durante el ajuste) sobre la revision `9216db5781bf21249d130ec9da846c4624c16137` de Qwen/Qwen3-32B. El modelo base es un transformer denso de 32 mil millones de parametros de la familia Qwen3, con capacidad de razonamiento y soporte de tool calling. El adaptador no modifica la arquitectura del base: inyecta matrices de bajo rango en las capas seleccionadas.

El entrenamiento se enmarca en un estudio sobre la representacion de la documentacion de herramientas en BFCL v4, con la variante `struct` y semilla 42. El repositorio incluye `run.json` con la configuracion de entrenamiento y los datos tal como los registro el script, ademas de un checkpoint intermedio (`checkpoint-150`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO especificas para el adaptador.

## Capacidades

- Function calling / tool calling: el adaptador esta especificamente ajustado para la tarea BFCL v4 de interpretar documentacion de herramientas en formato estructurado y emitir llamadas.
- Generacion de texto y razonamiento: heredadas del modelo base Qwen3-32B.
- Capacidad de seguir esquemas JSON de funciones, condicionada al formato de documentacion `struct` usado en el entrenamiento.
- Soporte multilingue: no documentado para el adaptador; depende del modelo base.
- Modo thinking: no documentado en la informacion del adaptador.
- Capacidades de agente multi-paso: no evaluadas ni documentadas en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos BFCL v4: cargar el adaptador sobre Qwen3-32B con `peft.PeftModel.from_pretrained` para replicar la variante `struct` con semilla 42 y comparar con otras representaciones de documentacion de herramientas.
- Investigacion sobre representacion de esquemas de funciones: analizar como afecta el formato de la documentacion de herramientas al rendimiento en function calling, usando este adaptador como una de las condiciones del estudio.
- Base para ajustes posteriores de tool calling: partir de este adaptador como inicializacion para experimentos propios de function calling en dominios especificos.
- Evaluacion comparativa de adaptadores LoRA: contrastar el efecto de r=16 QLoRA frente a otras configuraciones sobre el mismo modelo base en tareas de llamada a funciones.
- Inspeccion de configuracion de entrenamiento: revisar `run.json` y el checkpoint-150 para entender hiperparametros y datos usados en el estudio.
- Docencia y formacion: ilustrar el flujo completo de entrenamiento y publicacion de un adaptador PEFT para una tarea concreta de evaluacion estandarizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: depende del modelo base Qwen3-32B. En bf16 se requieren aproximadamente 64 GB de VRAM; en cuantizacion de 8 bits, en torno a 32-35 GB; en 4 bits, alrededor de 18-20 GB. El adaptador LoRA anade una sobrecarga minima (1,6 GB en disco, menos en memoria).
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB o dos RTX 4090 en paralelo para 8 bits; una sola RTX 4090 (24 GB) es viable solo con cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion agresiva (4 bits) en RTX 3090/4090 o equivalentes con 24 GB.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores PEFT (carga del adaptador junto al base), llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTTREP/bfcl-v4-qwen3-32b-struct-lora (este) | adaptador sobre 32B | no disponible | Function calling BFCL v4 | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-32B (base) | 32B densos | no disponible en esta ficha | Proposito general, tool calling | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Otros adaptadores BFCL v4 sobre Qwen3-32B | adaptadores sobre 32B | no disponible | Function calling, otras representaciones de documentacion | no disponible | Depende del autor |

La comparacion con alternativas de la misma categoria (adaptadores LoRA para function calling sobre Qwen3-32B) no puede completarse con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base Qwen/Qwen3-32B en la revision indicada; no funciona por si solo.
- Licencia no declarada: no se puede asumir uso comercial sin verificar la licencia del modelo base y del adaptador.
- Sin resultados de evaluacion publicados: no hay evidencia cuantitativa del rendimiento del adaptador en BFCL v4 en la informacion disponible.
- Especificidad de formato: entrenado para la variante de documentacion `struct`; su rendimiento puede degradarse con otros formatos de esquema de herramientas.
- Semilla unica (42): los resultados pueden no ser robustos frente a variacion de inicializacion.
- Riesgo de alucinacion y sesgos: heredados del modelo base; no documentados especificamente para el adaptador.
- Idiomas: no documentados; depende del modelo base.
- Madurez: repositorio con cero descargas y cero likes, publicado como artefacto de investigacion; sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/PTTREP/bfcl-v4-qwen3-32b-struct-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- BFCL (Berkeley Function Calling Leaderboard): no disponible en la informacion proporcionada
- Paper del estudio de representacion de documentacion BFCL v4: no disponible en la informacion proporcionada
