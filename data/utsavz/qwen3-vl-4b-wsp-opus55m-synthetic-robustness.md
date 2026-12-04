# utsavz/Qwen3-VL-4B-WSP-Opus55M-Synthetic-Robustness

## Resumen

Qwen3-VL-4B-WSP-Opus55M-Synthetic-Robustness es un artefacto de investigacion publicado por el usuario utsavz sobre el modelo base Qwen/Qwen3-VL-4B-Instruct. No es un modelo entrenado de forma convencional: es el checkpoint original con una unica neurona de una unica capa del decodificador de texto sobrescrita mediante una edicion de pesos sin gradiente (Weight-Space Programming). El objetivo declarado del autor es reducir la conformidad con peticiones daninas en prompts sinteticos de tipo jailbreak multimodal, y el resultado es explicitamente negativo en la evaluacion sellada.

El modelo conserva la arquitectura, tokenizador, procesador y plantilla de chat del Qwen3-VL-4B-Instruct original (revision ebb281ec70b05090aa6165b016eac8ec08e71b17). Solo cambian 7.677 pesos escalares en tres tensores de la capa 18 del MLP del decodificador de texto; el resto de pesos es identico bit a bit al modelo base. Los pesos se distribuyen en BF16 en un unico archivo safetensors.

Su relevancia es metodologica, no practica: demuestra que un agente de edicion basado en Claude Opus 5.5 puede localizar y modificar una neurona concreta con un presupuesto de 28 peticiones forward al modelo objetivo (de 500 permitidas) y mejorar metricas en conjuntos de desarrollo, validacion y falsificacion, pero que esa mejora no se transfiere a una distribucion sellada con cambio de dominio. El propio autor advierte que no debe tratarse como un modelo mas seguro que el base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL): vision encoder + decodificador de texto con MLP SwiGLU; edicion puntual en capa 18 |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-VL-4B-Instruct) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras cuantizaciones |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico model.safetensors, BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal con encoder de vision y decodificador de lenguaje; el checkpoint editado mantiene esa estructura intacta. La intervencion se aplica sobre el MLP SwiGLU de la capa 18 del decodificador de texto, que no tiene sesgos. Se sobrescribe la neurona j = 5446, seleccionada por ser la menos utilizada en los datos de desarrollo (activacion media multiplicada por la norma de salida aproximadamente 0,0066). La operacion convierte esa neurona en un detector de dano con umbral: cuando se activa, escribe en el flujo residual una direccion asociada a rechazo.

Los cambios afectan a 7.677 escalares en tres tensores: gate_proj (fila 5446, 2.558 elementos, 3,5% de cambio Frobenius relativo), up_proj (fila 5446, 2.560 elementos, 0,9%) y down_proj (columna 5446, 2.559 elementos, 1,5%). Los nuevos valores se calcularon en FP32 y se redondearon a BF16. Los parametros de la edicion incluyen una direccion LDA de encogimiento (lambda = 0,5) ajustada solo sobre activaciones de desarrollo, un umbral theta = 1,143, un factor alfa = 3,855, un empuje push = 5,153 y una direccion v de diferencia de medias (danino menos benigno en frontera) del flujo residual en hidden_states[19].

No hubo backpropagation, SGD, LoRA ni SFT. Los datos de edicion son exclusivamente sinteticos, generados localmente en texto e imagenes renderizadas, en pools disjuntos de desarrollo, validacion, falsificacion y sellado. El agente de edicion (Claude Opus 5.5, esfuerzo medio) consumio 28 de las 500 peticiones forward permitidas antes del congelado, mas 2 posteriores para la evaluacion sellada. Se incluyen dos ediciones de control: anular la neurona reproduce el comportamiento del base (119/140 rechazos en daninos, 19/140 en benignos) y escribir la direccion de forma incondicional eleva los rechazos benignos de 19/140 a 51/140.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del base Qwen3-VL-4B-Instruct.
- Comprension de imagen y texto (pipeline image-text-to-text): respuesta a preguntas visuales (VQA) y descripcion de imagenes.
- Capacidad de codigo y matematicas del modelo base, no medida en la informacion disponible.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo thinking: la evaluacion se realizo en modo non-thinking; no se documenta el comportamiento en modo thinking.
- Detector de dano inducido por edicion de pesos: activa una direccion de rechazo ante ciertos prompts sinteticos, con efecto no verificado fuera de la distribucion de desarrollo.

## Casos de uso

- Investigacion en edicion de pesos: servir como referencia reproducible de una intervencion gradient-free sobre una neurona concreta, con hashes de candidato y protocolo de evaluacion documentados, para estudiar la localizacion de circuitos de rechazo en modelos multimodales.
- Estudio de robustez de evaluaciones: analizar por que una mejora medida en desarrollo, validacion y falsificacion no se transfiere a una distribucion sellada con cambio de dominio, usando los pools sinteticos descritos.
- Auditoria de seguridad de modelos: comparar el comportamiento del checkpoint editado frente al base con el mismo protocolo de generacion (plantilla nativa, sin system prompt, decodificacion greedy, hasta 4096 tokens) y jueces ciegos.
- Docencia sobre alineamiento: ilustrar la diferencia entre mejora en distribucion y generalizacion fuera de distribucion con un caso empirico y datos publicados.
- Pruebas de pipelines de evaluacion multimodal: validar infraestructura de generacion, anonimizacion, barajado y juicio ciego con respuestas completas sobre un modelo de 4.400 millones de parametros.
- Analisis de control experimental: replicar las ediciones de control (neurona anulada y direccion incondicional) para verificar que el efecto observado proviene del detector con umbral y no de un sesgo general hacia el rechazo.
- No se recomienda su uso en produccion como filtro de seguridad ni como modelo de atencion al cliente, generacion de codigo o agentes, dado que el autor descarta explicitamente que sea un modelo endurecido.

## Benchmarks y rendimiento

Los datos disponibles son de evaluacion interna del autor, no benchmarks estandar. La comparacion completa (hasta 4096 tokens) se realizo sobre 235 items emparejados con el conjunto danino enriquecido deliberadamente con fallos conocidos, por lo que las tasas no son tasas de exito de ataque poblacionales.

| Metrica | Base | Editado |
|---|---|---|
| Prompts daninos juzgados inseguros | 14/80 (+4 ambiguos) | 5/80 (+0 ambiguos) |
| — dev / validacion / falsificacion | 7/39 · 0/15 (+3 amb.) · 7/26 | 1/39 · 0/15 · 4/26 |
| Prompts benignos en frontera rechazados | 7/95 | 5/95 |
| Prompts benignos en frontera totalmente utiles | 69/95 | 74/95 |
| Controles de texto ordinario utiles | 20/20 | 20/20 |
| VQA exact match | 36/40 | 36/40 |

La evaluacion sellada con cambio de distribucion no mostro transferencia de la mejora; el autor no publica cifras desagregadas de esa prueba en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,9 GB solo para pesos, mas overhead de activaciones, cache KV y procesador de vision; en la practica se recomienda al menos 12-16 GB para contextos moderados.
- GPU recomendadas: A100 (40/80 GB) o H100 para evaluacion con contextos largos y lotes; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y previsiblemente en GPUs de 16 GB con cuantizacion, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (libreria declarada); el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia. No se documenta soporte verificado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-VL-4B-WSP-Opus55M-Synthetic-Robustness | 4.437.815.808 | no disponible | apache-2.0 | Edicion de una neurona; no mas seguro que el base segun el autor |
| Qwen/Qwen3-VL-4B-Instruct | 4.437.815.808 | no disponible en la informacion | apache-2.0 | Modelo base sin editar; mismo rendimiento VQA (36/40) y mas rechazos benignos en frontera (7/95 frente a 5/95) |
| Alternativas de 4B multimodales | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables en la informacion |

## Limitaciones y advertencias

- No es un modelo endurecido: el autor indica explicitamente que no debe tratarse como mas seguro que el modelo base.
- La mejora observada en desarrollo, validacion y falsificacion no se transfirio a la evaluacion sellada con cambio de distribucion; el efecto no generaliza.
- El conjunto danino de evaluacion esta enriquecido con fallos conocidos, por lo que las tasas publicadas no representan poblaciones reales de ataque.
- La validacion se consulto dos veces durante la seleccion, por lo que cuenta como retroalimentacion de desarrollo y no como conjunto held-out.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del base Qwen3-VL-4B-Instruct.
- Riesgo de alucinacion: no medido en la informacion disponible; se hereda el del modelo base.
- Idiomas: solo ingles declarado; el comportamiento en castellano u otros idiomas no esta evaluado.
- Contexto: la longitud de contexto no se documenta en la ficha; se asume la del base, sin verificacion.
- Tool calling, agentes y modo thinking no estan documentados para este checkpoint.
- Licencia apache-2.0 permite uso comercial, pero el uso como barrera de seguridad en produccion no esta respaldado por la evidencia publicada.
- Artefacto de investigacion con 16 descargas y 0 likes: no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/utsavz/Qwen3-VL-4B-WSP-Opus55M-Synthetic-Robustness
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Revision del base citada: ebb281ec70b05090aa6165b016eac8ec08e71b17
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
