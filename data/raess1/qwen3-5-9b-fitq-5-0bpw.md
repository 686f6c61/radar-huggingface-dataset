# raess1/Qwen3.5-9B-FITQ-5.0bpw

## Resumen

Qwen3.5-9B-FITQ-5.0bpw es una cuantización del modelo Qwen/Qwen3.5-9B (desarrollado por el equipo Qwen de Alibaba) realizada por el usuario raess1 mediante el formato FITQ de Morrowmake, con un objetivo de 5,0 bits por peso. No se trata de un fine-tuning: es exclusivamente una conversión de precisión que busca reducir el espacio en disco y la memoria necesaria para la inferencia manteniendo una fidelidad alta respecto al original en BF16. El modelo conserva la torre de visión en BF16 (sin cuantizar) y la capa MTP (multi-token prediction) del modelo original, también en BF16, destinada a decodificación especulativa.

El modelo base Qwen3.5-9B es un transformer denso multimodal (image-text-to-text) de 9 mil millones de parámetros con capacidades de visión y tool calling. Esta cuantización empaqueta el modelo de lenguaje en un único fichero `model.fitq` de 6,95 GB, la torre de visión en 0,91 GB y la capa MTP en 0,49 GB, sumando un repositorio de 8,4 GB. La licencia es Apache 2.0, igual que el original.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización de 5,0 bpw de un modelo multimodal reciente; por otro, advierte de una limitación crítica de disponibilidad: el formato FITQ requiere TensorFold, y esta versión concreta no funciona en TensorFold 1.4.2 sin aplicar un parche, ni es compatible con llama.cpp, vLLM o Transformers. El autor solo lo ha probado en Windows con una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text) con torre de visión y capa MTP para decodificación especulativa |
| Parametros totales | 9 mil millones (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de despliegue usa `--context 12288`) |
| Tipos de cuantizacion | FITQ a 5,0 bits por peso (modelo de lenguaje); torre de visión y capa MTP en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.fitq` (formato FITQ propietario) + `model.safetensors` para visión y MTP |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer denso de 9 mil millones de parámetros con pipeline image-text-to-text, lo que implica una torre de visión acoplada a un modelo de lenguaje. Incluye una capa MTP (multi-token prediction) propia del modelo original, que en esta cuantización se conserva en BF16 y se usa como drafter para decodificación especulativa. Esta cuantización no modifica la arquitectura: solo reduce la precisión de los pesos del modelo de lenguaje a 5,0 bits por peso mediante FITQ.

El proceso de conversión se realizó con `fitq quantize` en su ajuste de calidad por defecto, usando el texto de calibración incluido con el conversor: 256 filas de 2.048 tokens compuestas por código, uso de herramientas, matemáticas, texto multilingüe, chat y salida estructurada. No hubo entrenamiento adicional ni RLHF/DPO en esta etapa; es una conversión pura de cuantización. La fidelidad respecto al original BF16 se midió con `fitq eval` sobre 48 documentos retenidos del conversor: KL media forward de 0,0035 nats/token, percentil 95 de 0,013 y percentil 99 de 0,032, frente a 0,0005 del original contra sí mismo (batch 1 contra batch 8).

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-9B.
- Comprensión de imágenes y texto (pipeline image-text-to-text): la torre de visión se mantiene en BF16, por lo que las capacidades visuales no se degradan por la cuantización.
- Razonamiento, código y matemáticas: el calibrador FITQ incluyó explícitamente código, matemáticas y uso de herramientas, lo que sugiere que estas capacidades se preservan razonablemente.
- Tool calling / function calling: soportado por el modelo base y presente en el conjunto de calibración.
- Decodificación especulativa: la capa MTP en BF16 actúa como drafter, con `TF_MTP_DRAFTS=1` configurable para generar un token borrador a la vez.
- Capacidades multilingües: el calibrador incluyó texto multilingüe; el autor menciona pruebas con sueco, pero no se detalla la lista de idiomas.
- Salida estructurada: incluida en el conjunto de calibración.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Despliegue local de un modelo multimodal de 9B en una GPU de consumo: con 9,3 GiB de VRAM reportados por el autor usando `--embedding-residency host`, cabe en GPUs como la RTX 5090 (probado) y potencialmente en otras con 12-16 GB, siempre que se use TensorFold con el parche.
- Asistente conversacional con imágenes: la torre de visión en BF16 permite responder preguntas sobre capturas, diagramas o fotos en un chatbot local, sin depender de APIs externas.
- Generación de código asistida en local: el calibrador incluyó código y el modelo base soporta tool calling, lo que lo hace apto para autocompletado y refactorización en entornos con requisitos de privacidad.
- Razonamiento matemático y resolución de problemas paso a paso: el conjunto de calibración incluyó matemáticas, y el formato FITQ a 5,0 bpw busca mantener la fidelidad en tareas sensibles a la precisión.
- Prototipado de agentes con decodificación especulativa: la capa MTP permite acelerar la generación en flujos multi-paso, útil para experimentar con agentes que encadenan llamadas a herramientas.
- Evaluación de la calidad de cuantizaciones FITQ: investigadores que quieran medir la degradación de un modelo multimodal a 5,0 bpw frente al BF16 pueden usar este repositorio como referencia, con métricas KL ya publicadas.
- Servidor compatible con OpenAI en local: el binario `tensorfold-native serve` expone una API compatible con OpenAI, lo que facilita integrarlo en aplicaciones existentes sin reescribir clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que no ha ejecutado benchmarks públicos. La única métrica de fidelidad publicada es la evaluación KL frente al original BF16:

| Metrica | Valor |
|---|---|
| KL media forward (FITQ vs BF16) | 0,0035 nats/token |
| Percentil 95 | 0,013 |
| Percentil 99 | 0,032 |
| Original vs original (batch 1 vs batch 8) | 0,0005 |
| Documentos de evaluación | 48 documentos retenidos del conversor |

## Requisitos de hardware

- VRAM estimada: 9,3 GiB en el setup del autor con `--embedding-residency host` (frente a 11,2 GiB sin esa opción), sobre una RTX 5090.
- GPU recomendadas: RTX 5090 (única probada por el autor). Por tamaño, debería caber en GPUs con 12 GB o más, pero no hay confirmación.
- GPU de consumo: sí, al menos en RTX 5090; no verificado en otras.
- Opciones de despliegue: exclusivamente TensorFold (build nativo con Zig 0.17.0 y CUDA, aplicando `tvillingen.patch` sobre la etiqueta v1.4.2). No funciona en llama.cpp, vLLM ni Transformers.
- Latencia y throughput: no disponibles; el autor solo menciona que `TF_MTP_DRAFTS=1` fue la configuración más rápida para sueco, sin cifras.
- Sistema operativo: solo probado en Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-FITQ-5.0bpw (este) | 9B | no disponible | FITQ + safetensors | Apache 2.0 | Requiere TensorFold con parche; no compatible con llama.cpp/vLLM/Transformers |
| Qwen/Qwen3.5-9B (original BF16) | 9B | no disponible | safetensors | Apache 2.0 | Estándar, compatible con Transformers, vLLM, etc. |
| Otras cuantizaciones de Qwen3.5-9B (GGUF, AWQ, etc.) | 9B | no disponible | GGUF / safetensors | Apache 2.0 | Amplia, según el formato |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: no funciona en TensorFold 1.4.2 sin aplicar un parche, ni en llama.cpp, vLLM o Transformers. El soporte para Qwen 3.5 denso en FITQ está pendiente de un pull request a TensorFold.
- Solo probado en Windows con una RTX 5090; no hay validación en Linux, macOS ni otras GPU.
- No se han ejecutado benchmarks públicos, por lo que el rendimiento real en tareas downstream es incierto más allá de la métrica KL.
- La cuantización a 5,0 bpw puede degradar tareas sensibles a la precisión numérica (matemáticas complejas, código de baja tolerancia a errores), aunque la KL media es baja.
- Riesgo de alucinación inherente al modelo base; la cuantización no lo elimina y podría amplificarlo ligeramente en casos límite.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base Qwen3.5-9B.
- Idiomas soportados no documentados; el autor solo menciona pruebas con sueco.
- Longitud de contexto efectiva no especificada; el ejemplo de despliegue usa 12.288 tokens, pero el máximo del modelo base no se indica.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de TensorFold (y de un parche no oficial) añade riesgo operativo para producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/raess1/Qwen3.5-9B-FITQ-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- TensorFold (ashhart): https://github.com/ashhart/TensorFold
- Parche del autor: https://github.com/robinandreeklund-collab/robin/tree/main/brain/tensorfold
