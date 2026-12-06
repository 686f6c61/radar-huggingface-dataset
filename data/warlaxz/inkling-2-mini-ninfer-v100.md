# WarlaxZ/Inkling-2-Mini-NInfer-V100

## Resumen

Inkling-2-Mini-NInfer-V100 es un artefacto de inferencia publicado por WarlaxZ que empaqueta el modelo Inkling-2-Mini de Thinking Machines en el contenedor propietario `.ninfer` del motor NInfer (repositorio ashalliants/ninfer-3090). No es un checkpoint de Transformers ni un fichero GGUF estándar: es una conversión byte a byte del GGUF UD-Q8_K_XL de Unsloth, sin recuantizar, que incluye además el borrador especulativo DSpark del propio modelo y su torre de visión en un único fichero de 23,9 GB. Está pensado para ejecutarse exclusivamente sobre una Tesla V100 de 32 GB (sm_70, Linux, compilado desde fuente) o una RTX 3090 de 24 GB.

El modelo subyacente es un mixture-of-experts con bucles: 26,2B parámetros totales, 3,4B activos por pasada de capa y 5,4B por token, con 24 capas decodificadoras de las cuales las capas 6-17 se ejecutan tres veces por token (48 visitas de capa), 128 expertos enrutados con top-8 y enrutamiento sigmoide, y una ventana de contexto de 262.144 tokens. Es multimodal texto-imagen (sin vídeo) y conversacional.

La relevancia de esta ficha es doble: por un lado documenta una de las pocas vías prácticas de servir un MoE multimodal de 26B con contexto de 256K en hardware Volta, que carece de las instrucciones nativas de BF16 y de los formatos de cuantización modernos; por otro, ilustra un patrón creciente de artefactos atados a motores de inferencia específicos, con implicaciones claras para portabilidad, auditoría y despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (looped MoE), sin RoPE; sesgo posicional relativo aprendido (extensión 1024), attention sinks por cabeza, q/k/r con recorte L2, convoluciones cortas de 4 taps, controlador de bucle de rango 64 y residuales de atención de profundidad sobre bloques de 6 capas |
| Parametros totales | 26,2B |
| Parametros activos | 3,4B por pasada de capa; 5,4B por token (las 12 capas centrales se ejecutan tres veces) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos derivados de GGUF UD-Q8_K_XL: expertos de capas 0-19 en NVFP4, capas 20-23 en BF16, bloques GGML Q8_0/Q8_K conservados; KV cache en INT8; sin recuantización en la conversión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario del motor NInfer); no es Safetensors ni GGUF |

Otras especificaciones relevantes: tamaño oculto 2304, vocabulario de 200.058 tokens, 128 expertos enrutados con top-8 y softcap de logits de 30. El repositorio ocupa 23,9 GB e incluye tres componentes: `text` (pesos del modelo), `dspark` (borrador especulativo de 3 capas, tamaño de bloque 8, cabezas de proyección en Q8_0 y cabeza de Markov en BF16, que reutiliza embeddings y LM head del modelo objetivo) y `vision` (torre multimodal derivada de `mmproj-BF16.gguf`).

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con reciclaje de capas: de las 24 capas decodificadoras, las capas 6 a 17 se ejecutan tres veces por token, lo que produce 48 visitas de capa con estado KV y de convolución independiente en cada visita. Un controlador de bucle de rango 64 modula la entrada de cada repetición, y los residuales de atención de profundidad se aplican sobre bloques de 6 capas. El modelo prescinde de RoPE y en su lugar emplea un sesgo posicional relativo aprendido con extensión 1024, combinado con attention sinks por cabeza y normalización por recorte L2 de las proyecciones q, k y r. Cada capa incorpora además convoluciones cortas de 4 taps, un patrón híbrido que aporta mezcla local de secuencia sin coste cuadrático.

El enrutamiento usa 128 expertos con top-8 y activación sigmoide, con SwiGLU softcapped. La conversión conserva la distribución de precisión del GGUF de origen: los expertos de las capas 0-19 permanecen en NVFP4 y los de las capas 20-23 en BF16. El borrador DSpark es un block drafter de 3 capas entrenado junto al modelo, con tamaño de bloque 8, que acelera la decodificación sin alterar la salida: según la model card, la decodificación greedy con DSpark es idéntica a la greedy simple, y las peticiones con muestreo extraen los mismos tokens que el muestreo simple con la misma semilla. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO aplicadas por Thinking Machines.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Entrada de imágenes (pipeline image-text-to-text) mediante torre de visión integrada; no admite vídeo.
- Razonamiento y matemáticas, con rendimiento medido en el benchmark interno de matemáticas citado en la model card.
- Decodificación especulativa con el borrador DSpark, con garantía de equivalencia en la salida respecto a la decodificación simple.
- Ejecución de las 12 capas centrales tres veces por token, lo que incrementa la profundidad efectiva de cómputo sin aumentar los parámetros activos por pasada.
- Soporte de APIs compatibles con OpenAI y Anthropic a través de NInfer, lo que permite conectar herramientas como Claude Code, Codex, Cursor o Cline.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Procesamiento de documentos largos con imágenes intercaladas: la ventana de 262.144 tokens permite introducir contratos, informes o expedientes completos junto con sus figuras y tablas en una sola pasada, sin troceado ni recuperación externa. El KV cache en INT8 mantiene el coste de memoria dentro de los 32 GB de la V100.
- Asistente de código autoalojado: NInfer expone APIs compatibles con OpenAI y Anthropic, de modo que un equipo puede apuntar Cursor, Cline o Claude Code a su propia V100 o RTX 3090 y mantener el código fuente fuera de servicios de terceros.
- Análisis de capturas de pantalla y diagramas: la torre de visión permite extraer texto y estructura de interfaces, planos o gráficos de monitorización, un caso habitual en soporte técnico y en auditoría de sistemas.
- Atención al cliente con contexto de conversación extenso: el modelo sostiene diálogos multi-turno sobre historiales largos y adjuntos visuales, con throughput de 112,5 tok/s con DSpark en V100 a 200 W, suficiente para varias sesiones concurrentes.
- Evaluación de modelos y reproducibilidad: al conservar los bloques GGML originales sin recuantizar, el artefacto sirve como referencia para comparar la fidelidad de distintos motores de inferencia frente al GGUF de Unsloth.
- Inferencia en hardware heredado: organizaciones con parques de Tesla V100 (sm_70) pueden servir un MoE multimodal de 26B con contexto de 256K sin migrar a Ampere o Hopper, con 2.727 tok/s de prefill a 8K usando `--prefill-chunk 8192`.
- Prototipado de pipelines multimodales en una sola GPU: al empaquetar pesos, borrador especulativo y torre de visión en un único fichero de 23,9 GB, se simplifica el despliegue en estaciones de trabajo con una sola RTX 3090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos son medidas de rendimiento del motor NInfer sobre Tesla V100 32 GB:

| Metrica | Valor |
|---|---|
| Decodificacion con DSpark (200 W, 12 chats, contexto 262.144, imagenes, KV INT8) | 112,5 tok/s |
| Decodificacion sin DSpark (mismas condiciones) | 79,8 tok/s |
| Decodificacion en matematicas con DSpark (250 W) | 120,7 tok/s |
| Prefill a 8K con `--prefill-chunk 8192` | 2.727 tok/s |
| Prefill a 8K con chunk por defecto | 2.170 tok/s |
| Prefill con DSpark e imagenes a contexto completo 262.144 | 2.125 tok/s |
| Puerto V100 de referencia (Csavoldi, motor Lapilli, sin drafter) | 69 tok/s decodificacion, 850 tok/s de lectura de prompt |

La comparación con el puerto de Lapilli procede de una máquina y unos prompts distintos, por lo que no es una comparación controlada.

## Requisitos de hardware

- VRAM: el artefacto completo ocupa 23,9 GB en disco; en ejecución cabe en una Tesla V100 de 32 GB o una RTX 3090 de 24 GB, con KV cache en INT8 para sostener el contexto de 262.144 tokens.
- GPU soportadas explícitamente: Tesla V100 32 GB (sm_70, Linux, compilación desde fuente) y RTX 3090 (24 GB, sm_86, con binarios precompilados para Windows y Linux en las releases de NInfer).
- GPU de consumo: sí, en RTX 3090. No se documenta soporte para otras tarjetas de consumo (RTX 4090, 4080, etc.) ni para A100 u H100; el motor está ajustado únicamente para las dos tarjetas citadas.
- Despliegue: exclusivamente mediante NInfer-3090 (C++/CUDA). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` no es un GGUF estándar.
- Latencia y throughput: 112,5 tok/s de decodificación con DSpark y 79,8 tok/s sin él en V100 a 200 W; 2.727 tok/s de prefill a 8K con chunk de 8192.
- Requisito de compilación: en V100 es necesario compilar el motor desde fuente siguiendo la guía `docs/tesla-v100.md` del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Activos por token | Contexto | Licencia | Formato y motores | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-NInfer-V100 (este artefacto) | 26,2B | 5,4B | 262.144 | Apache 2.0 | `.ninfer`, solo NInfer | Hugging Face, 4.457 descargas |
| Inkling-2-Mini (original, Thinking Machines) | 26,2B | 5,4B | 262.144 | Apache 2.0 | Checkpoint original; motores no disponibles en la informacion | Hugging Face / web del autor |
| Inkling-2-Mini UD-Q8_K_XL (Unsloth) | 26,2B | 5,4B | 262.144 | Apache 2.0 | GGUF, llama.cpp y derivados | Hugging Face |
| Puerto V100 de Csavoldi (motor Lapilli) | 26,2B | 5,4B | 262.144 | Apache 2.0 | Formato de Lapilli | GitHub (reporte de comunidad) |

La comparación relevante no es de calidad —no hay benchmarks publicados— sino de empaquetado y motor: el artefacto de Unsloth ofrece portabilidad a través del ecosistema GGUF, el de Lapilli es otra implementación para V100, y este se ata a NInfer a cambio de un rendimiento medido superior en la misma tarjeta.

## Limitaciones y advertencias

- Dependencia total del motor NInfer: el fichero `.ninfer` no se puede cargar en Transformers, llama.cpp, vLLM ni Ollama. Migrar de motor exige volver al GGUF o al checkpoint original.
- Soporte de hardware muy restringido: solo Tesla V100 32 GB y RTX 3090. No hay soporte documentado para A100, H100 ni GPUs de consumo posteriores.
- En V100 es obligatorio compilar desde fuente; no hay binarios precompilados para sm_70.
- El artefacto lo publica un tercero (WarlaxZ) a partir de una cuantización de Unsloth y del modelo de Thinking Machines; no es una release oficial del desarrollador del modelo. La reproducibilidad depende de la cadena de conversión documentada en NInfer.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingüe homogéneo sin evaluación propia.
- No hay datos publicados de MMLU, HumanEval, GSM8K ni de sesgos o tasas de alucinación para este modelo en la información disponible.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar la licencia del motor NInfer y de los binarios distribuidos, que es independiente y se rige por el LICENSE del repositorio ashalliants/ninfer-3090.
- El contexto de 262.144 tokens solo es viable con KV cache en INT8; con precisiones mayores el consumo de memoria puede exceder los 32 GB de la V100.
- El modelo no acepta vídeo como entrada.
- Las cifras de rendimiento proceden de medidas del propio autor del artefacto y de una comparación con el puerto de Lapilli realizada en máquinas y prompts distintos, por lo que no constituyen una evaluación independiente.

## Enlaces

- [Modelo en Hugging Face: WarlaxZ/Inkling-2-Mini-NInfer-V100](https://huggingface.co/WarlaxZ/Inkling-2-Mini-NInfer-V100)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Model card oficial de Inkling-2-Mini (Thinking Machines)](https://thinkingmachines.ai/model-card/inkling-2-mini/)
- [GGUF de Unsloth: unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- [Motor NInfer-3090 (GitHub)](https://github.com/ashalliants/ninfer-3090)
- [Guía de compilación para Tesla V100](https://github.com/ashalliants/ninfer-3090/blob/master/docs/tesla-v100.md)
- [Releases de NInfer](https://github.com/ashalliants/ninfer-3090/releases/latest)
- [Issues de NInfer](https://github.com/ashalliants/ninfer-3090/issues)
- [Licencia de NInfer](https://github.com/ashalliants/ninfer-3090/blob/master/LICENSE)
- [Reporte del puerto V100 alternativo sobre Lapilli](https://github.com/chris83-dev/lapilli-v100/blob/f9b7dd093a9ff018bc68f177f81a1d27d3ffec91/docs/community/inkling2-mini.md)
