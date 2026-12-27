# nnumbers/Reflex-9B-DT3

## Resumen

Reflex-9B-DT3 es un adaptador LoRA (PEFT) desarrollado por nnumbers sobre el modelo base Qwen/Qwen3.5-9B, orientado a tomar decisiones estructuradas mediante tablas de decision (decision tables) y a su uso en agentes y flujos con tool use. El checkpoint, publicado el 24 de diciembre de 2026, esta declarado en Hugging Face con pipeline de clasificacion de texto, por lo que su rol esperado es emitir decisiones o etiquetas predefinidas a partir de una entrada, no generar texto libre arbitrario.

Se trata de un modelo de investigacion (research-checkpoint) con pesos en formato safetensors y libreria peft, con un tamano de repositorio de aproximadamente 0,4 GB, coherente con un adaptador LoRA y no con los pesos completos de 9B de parametros. Soporta ingles, espanol y portugues y se distribuye bajo la licencia nnumbers-open-model-license con acceso restringido (gated).

Su relevancia actual reside en la linea de trabajo de anadir capas de decision deterministas y auditables sobre un LLM, de modo que el comportamiento del agente se pueda verificar frente a una tabla, en lugar de depender unicamente de la generacion libre del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | Adaptador de 0,4 GB en repo; parametros del modelo base no disponibles |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador) |
| Idiomas soportados | Ingles (en), espanol (es), portugues (pt) |
| Licencia | nnumbers-open-model-license (licencia "other") |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

Metadatos adicionales: etiquetas peft, safetensors, lora, reflex, decision-model, decision-table, agents, tool-use, qwen, research-checkpoint, text-classification; acceso restringido (gated); descargas y likes registrados: 0.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA cargado con la libreria peft sobre Qwen/Qwen3.5-9B. No se dispone de informacion sobre el rango del adaptador, las capas modificadas, el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal.

Por las etiquetas del repositorio (decision-model, decision-table, agents, tool-use, research-checkpoint) se deduce que el entrenamiento busca mapear entradas a decisiones evaluables contra una tabla de decision, probablemente formulada como clasificacion en el pipeline declarado (text-classification). Todos los detalles concretos del procedimiento de entrenamiento figuran como no disponibles en la informacion proporcionada.

## Capacidades

- Clasificacion de texto y salida de decisiones estructuradas derivadas de una tabla de decision.
- Soporte nominativo de tool use y de agentes, segun las etiquetas del repositorio; la implementacion concreta no esta documentada.
- Multilingue limitado a ingles, espanol y portugues.
- Uso como checkpoint de investigacion, no como modelo conversacional general.
- Capacidades de generacion libre, razonamiento, codigo, matematicas o vision: no disponibles o no declaradas.
- Modo think o etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Enrutado de peticiones con reglas auditables: el modelo evalua una entrada frente a una tabla de decision para asignar prioridad, categoria o cola, permitiendo revisar la regla aplicada en lugar de depender de texto generado.
- Validacion previa a llamadas a herramientas en un agente: antes de invocar una herramienta externa, el adaptador clasifica si la accion cumple las condiciones de la tabla y evita ejecuciones no autorizadas.
- Clasificacion de tickets en soporte en espanol y portugues: el adaptador decide categoria y severidad segun una tabla definida por el equipo, con salida consistente y verificable.
- Control de calidad en pipelines de datos: filtrar registros que no cumplen criterios definidos, clasificandolos como aceptar, rechazar o revisar.
- Decisiones de moderacion o cumplimiento: aplicar politicas expresadas como tabla de decision a contenidos en los tres idiomas soportados.
- Investigacion academica: uso como checkpoint de referencia para estudiar la eficacia de LoRA sobre Qwen3.5-9B en tareas de decision estructurada frente a prompting directo del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base Qwen/Qwen3.5-9B y de la precision de carga; el adaptador suma solo 0,4 GB. Estimacion orientativa: ~18-20 GB en FP16/BF16 y ~6-8 GB en cuantizacion de 4 bits del modelo base (calculo aproximado, no confirmado por la fuente).
- GPU recomendadas: A100, H100 o H200 para inferencia batching; RTX 4090 o RTX A6000 para uso en precision reducida o cuantizacion.
- Consumer GPU: cabe en tarjetas de 24 GB si el modelo base se carga en 4 bits; en tarjetas de 8-12 GB no se recomienda la carga conjunto en BF16.
- Opciones de despliegue: peft/PEFT junto con transformers; vLLM, llama.cpp o Ollama requeririan integracion especifica del adaptador con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reflex-9B-DT3 (adaptador LoRA sobre Qwen3.5-9B) | Adaptador 0,4 GB; base 9B | No disponible | Sin benchmarks publicados | nnumbers-open-model-license | Gated en HF |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible en la fuente | Sin datos en la fuente | Licencia de Qwen (consultar) | Publico en HF |
| Otros adaptadores LoRA de clasificacion | No disponible | No disponible | No disponible | Variable | Variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma tarea; la comparacion se limita al modelo base.

## Limitaciones y advertencias

- Modelo de investigacion: la declaracion research-checkpoint indica que no esta validado para uso productivo.
- Sin benchmarks publicados; no hay evidencia de calidad frente a alternativas.
- Descargas y likes registrados a la fecha de la ficha: 0, sin feedback de la comunidad.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que limita la distribucion y el uso automatizado.
- Licencia propia (nnumbers-open-model-license): es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Capacidades limitadas a los idiomas en, es y pt; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion relevante al tratarse de un adaptador sobre un LLM generativo; la salida no puede considerarse determinista sin imponer decodificacion restringida al conjunto de acciones de la tabla.
- Dependencia obligada del modelo base Qwen/Qwen3.5-9B y de la libreria peft; la precision del adaptador puede variar si se cambia la base o su cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nnumbers/Reflex-9B-DT3
- Perfil del autor: https://huggingface.co/nnumbers
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria PEFT: https://huggingface.co/docs/peft
- Licencia: nnumbers-open-model-license (enlace oficial no disponible en la fuente)
