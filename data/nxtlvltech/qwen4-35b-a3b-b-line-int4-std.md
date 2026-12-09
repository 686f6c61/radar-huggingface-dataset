# nxtlvltech/Qwen4-35B-A3B-B-Line-int4-std

## Resumen

Qwen4-35B-A3B-B-Line-int4-std es una cuantizacion a 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario nxtlvltech. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidades de vision y texto (pipeline image-text-to-text), disenado para tareas de razonamiento, generacion de codigo y comprension de imagenes. Esta version concreta reempaqueta la cuantizacion original de B-Line en el formato estandar AutoRound/GPTQ para que otros motores de inferencia puedan cargarla.

La relevancia de esta ficha radica en que el repositorio original de B-Line solo carga en el motor propietario de B-Line; esta copia en formato estandar permite usar los mismos pesos de expertos en int4 con vLLM y potencialmente otros motores. Los pesos de los expertos enrutados se copian bit a bit del build original, mientras que el resto de modulos (atencion, torre de vision, embeddings, tabla engram) se mantienen en BF16 original de Qwen.

El modelo cuenta con 28.920.654.483 parametros reales en safetensors (aunque el nombre comercial indica 35B-A3B, probablemente por parametros totales con engram y parametros activos de 3B), un contexto de 64K tokens verificado en la prueba con vLLM, licencia Apache 2.0 y un tamano de repositorio de 66 GB. La model card reporta un 81,9 % de acierto en un banco propio de 105 preguntas y 6 de 6 tareas de tool calling correctas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForConditionalGeneration) con Gated DeltaNet, torre de vision y tabla engram por capa |
| Parametros totales | 28.920.654.483 (safetensors); el nombre comercial indica 35B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 64K tokens (verificado en prueba con vLLM) |
| Tipos de cuantizacion | int4 group size 128 simetrico (AutoRound) para expertos enrutados; BF16 para atencion, Gated DeltaNet, shared expert, router, hyper-connection mixers, torre de vision, embeddings y lm_head; tabla engram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout AutoGPTQ para expertos: qweight int32, qzeros, scales fp16); incluye `alt/config-gptq.quantization_config.json` para motores que leen GPTQ plano |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos por capa (gate/up/down), ademas de proyecciones Gated DeltaNet, un shared expert, router, hyper-connection mixers y una torre de vision para entrada image-text-to-text. Incluye una tabla de embedding por capa (engram) de 20,5 B parametros y una capa MTP (multi-token prediction). En esta cuantizacion, los expertos enrutados se almacenan en int4 con group size 128 simetrico en layout AutoGPTQ, mientras que el resto de modulos permanecen en BF16 original de Qwen.

El proceso de cuantizacion se realizo con AutoRound en GPU: 200 pasos de tuning sobre 296 muestras de 2048 tokens (256 para tuning y 40 reservadas para validacion del loss), con datos publicos y un pequeno conjunto propio, sin datos privados. No se aplico rotacion a los pesos (el bake log de B-Line no muestra rotacion en ninguna de las 40 capas), y los pesos desquantizados de los expertos coinciden con los BF16 originales de Qwen con aproximadamente un 11 % de error relativo, lo esperable para int4 group-128 plano. La tabla engram se mantiene en BF16 (a diferencia del build de B-Line, que la guarda en int8), y la capa MTP se incluye en BF16 con expertos separados por experto (no en int4 como en B-Line).

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (reasoning budget de hasta 6.144 tokens en las pruebas reportadas).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) gracias a la torre de vision integrada.
- Tool calling / function calling: 6 de 6 tareas de agente dieron una llamada de herramienta correcta en la prueba con vLLM.
- Soporte de agentes y razonamiento multi-paso, con integracion en flujos que requieren invocacion de herramientas externas.
- Generacion de codigo y matematicas (capacidades inferidas del modelo base Qwen4, no detalladas en la informacion disponible).
- Capacidades multilingues: no disponible (idiomas no especificados en la model card).
- Modo de decodificacion especulativa: no disponible en esta version (la prueba con vLLM se realizo sin decodificacion especulativa).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 64K tokens de ventana, manteniendo el hilo de la conversacion y consultando historial extenso sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, revisar codigo o invocar herramientas de build y test a traves de function calling.
- Agentes autonomos con acceso a herramientas: las 6 de 6 tareas de agente correctas en la prueba con vLLM lo hacen adecuado para flujos que requieren invocar APIs externas, busquedas o calculos.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o formularios junto con texto para extraer informacion estructurada.
- Asistente de razonamiento con presupuesto controlado: el modo de razonamiento con budget de 6.144 tokens permite equilibrar coste y precision en tareas de analisis complejo.
- Despliegue en infraestructura con multiples GPU: el formato estandar AutoRound/GPTQ permite cargarlo en vLLM con pipeline parallel 3, adecuado para entornos con 3 GPU NVIDIA y RAM de host abundante (la tabla engram de 41 GB se mantiene en RAM de host).
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran comparar el rendimiento del build B-Line original frente a esta copia estandar en distintos motores.

## Benchmarks y rendimiento

Los datos disponibles son de la prueba propia del autor con vLLM (9 de diciembre de 2026, greedy, temperature 0), no de benchmarks academicos estandar:

| Prueba | Resultado | Notas |
|---|---|---|
| Banco propio de 105 preguntas (greedy, reasoning budget 6.144) | 86 correctas (81,9 %) y 83 correctas (79,0 %) en dos ejecuciones | 0 errores; greedy no es totalmente repetible con batching en vLLM |
| Tool calling (6 tareas de agente) | 6 de 6 correctas | - |
| Tool choice "none" con flags por defecto | 0 de 2 (respuesta vacia) | Falla; pasa 2 de 2 con `--exclude-tools-when-tool-choice-none` |
| 8 prompts cortos (128 tokens) | 8 de 8 respuestas sensatas | 5 de 8 comparten al menos 40 caracteres iniciales con B-Line; ninguna identica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El 97,1 % mencionado en la model card de B-Line corresponde a otro banco de preguntas distinto y no es comparable.

## Requisitos de hardware

- VRAM estimada para inferencia: en la prueba con vLLM y pipeline parallel 3, las tres GPU albergaron 6,8 GiB de pesos en la ultima etapa del pipeline. El repo ocupa unos 61 GiB en disco, de los cuales unos 41 GB son la tabla engram en BF16 que los motores mantienen en RAM de host (no medida en la prueba).
- GPU recomendadas: NVIDIA (la prueba se realizo en 3 GPU NVIDIA con pipeline parallel 3). Modelos concretos no especificados en la informacion.
- Cabe en consumer GPU: no confirmado; el requisito de RAM de host para la tabla engram (~41 GB) y el soporte multi-GPU sugieren que no es un modelo para una sola GPU de consumo.
- Opciones de despliegue: vLLM (unica opcion verificada, con la entrada de arquitectura Qwen4MoeForConditionalGeneration aplicada); SGLang no probado; Transformers no probado (el layout por experto puede requerir un paso de unfuse); vLLM en Intel XPU no soportado (el upstream rechaza esta arquitectura como "CUDA and ROCm only").
- Latencia y throughput: tiempo de carga de 208 s en la prueba con vLLM; throughput no reportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-B-Line-int4-std (este) | 28,9 B (safetensors) | 64K | int4 expertos + BF16 resto | Apache 2.0 | Hugging Face, carga en vLLM |
| nxtlvltech/Qwen4-35B-A3B-B-Line-int4 | no disponible | no disponible | int4 expertos + int8 engram + int4 MTP | Apache 2.0 | Solo carga en motor B-Line |
| Qwen/Qwen4-35B-A3B (base) | ~35 B (nominal) | no disponible | BF16 original | Apache 2.0 | Hugging Face, motores con soporte Qwen4 |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha probado en vLLM con una build concreta (nightly `0.35.0rc1.dev200+g708fea576` con la entrada de arquitectura Qwen4MoeForConditionalGeneration aplicada); otros motores no estan verificados.
- El soporte en Intel XPU esta explicitamente rechazado por el upstream de vLLM para esta arquitectura.
- El rendimiento no es token-exacto respecto al build de B-Line: distintos kernels, el tratamiento BF16 o int8 de otras capas y la tabla engram en BF16 provocan deriva en las respuestas. Una de las 8 respuestas de prueba derivo en texto extrano antes de volver a la tarea.
- Con `tool_choice: "none"` y flags por defecto de vLLM, las 2 pruebas fallaron con respuesta vacia; requiere `--exclude-tools-when-tool-choice-none` o no enviar `tools` desde el cliente.
- La tabla engram en BF16 (~41 GB) debe residir en RAM de host, lo que eleva los requisitos de memoria del sistema.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos generativos.
- Sesgos conocidos: no disponibles en la model card.
- Idiomas soportados: no especificados; el rendimiento multilingue no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado (la model card indica Apache 2.0 para este repositorio).
- El config GPTQ plano (`alt/config-gptq.quantization_config.json`) no se ha ejecutado en ningun motor; solo `config.json` esta probado.
- La capa MTP no se usa en esta version (a diferencia de B-Line), por lo que no hay decodificacion especulativa disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4-std
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build original de B-Line: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4
- PR de vLLM con la arquitectura Qwen4 (#71659): https://github.com/vllm-project/vllm/pull/71659
- Documentacion de AutoRound: no disponible en la informacion proporcionada
- Paper de Qwen4: no disponible en la informacion proporcionada
