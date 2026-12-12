# taylonmcfly/Qwen3.5-9B-Existence-Code-GGUF

## Resumen
Qwen3.5-9B-Existence-Code-GGUF es un checkpoint cuantizado en formato GGUF (Q4_K_M) derivado de un ajuste fino QLoRA sobre el modelo base Qwen/Qwen3.5-9B-Base, desarrollado por el usuario taylonmcfly. El objetivo del ajuste es reforzar el seguimiento de instrucciones practicas, la generacion de codigo completo sin marcadores de posicion, los flujos de trabajo con RAG y la traduccion/localizacion con preservacion de tono. Se publica como pesos cuantizados para inferencia local, acompanados de un proyector multimodal en BF16 que habilita la entrada de imagenes.

El modelo conserva la arquitectura del base Qwen3.5-9B (aproximadamente 8.950 millones de parametros, segun los safetensors del repositorio) y una ventana de contexto de 4096 tokens durante el entrenamiento. La licencia es Apache-2.0 y los idiomas declarados son ingles y ruso. El autor advierte explicitamente de que la version no ha sido evaluada de forma independiente frente al modelo base ni en benchmarks como HumanEval, MBPP, SWE-bench o pruebas de regresion de capacidades generales.

Su relevancia actual es limitada pero concreta: ofrece un artefacto GGUF listo para desplegar en entornos con recursos modestos, con trazabilidad completa de hiperparametros, mezcla de datos y curva de perdida. Es un candidato razonable para experimentacion local en asistencia de codigo y localizacion, no para afirmaciones de superioridad sobre el base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B-Base); ajuste QLoRA SFT |
| Parametros totales | 8.953.803.264 (aprox. 8,95 B) |
| Parametros activos | no disponible (no es MoE segun los datos proporcionados) |
| Longitud de contexto | 4096 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | Q4_K_M (pesos); proyector multimodal en BF16 |
| Idiomas soportados | en, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Qwen3.5-9B-Q4_K_M_Diligent_LoRA.gguf) + mmproj-BF16.gguf |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-9B-Base, un transformer decoder-only de tipo causal LM. Sobre el se aplico un ajuste fino supervisado con QLoRA: cuantizacion 4-bit NF4 con doble cuantizacion y computo en bfloat16, rango LoRA r=16, alpha=32, dropout 0,05 y modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento uso 600 pasos maximos, longitud de secuencia 4096, batch efectivo de 8, learning rate 1,5e-4 con scheduler coseno, warmup del 3 %, optimizador paged_adamw_8bit y gradient checkpointing. La ejecucion duro 6914 segundos (epoch 4,444) y la perdida final de entrenamiento fue 0,4767.

La mezcla SFT consta de 1080 ejemplos y aproximadamente 3,899 millones de tokens: 500 de microsoft/orca-agentinstruct-1M-v1, 250 de HuggingFaceH4/ultrafeedback_binarized, 250 de nvidia/Nemotron-SFT-OpenCode-v1 y 80 ejemplos sinteticos de codigo completo. El pipeline de preparacion filtro respuestas con marcadores de posicion (TODO, "insert your code here", "left as an exercise", "placeholder", entre otros) para penalizar respuestas incompletas. No se documenta RLHF ni DPO; el ajuste es exclusivamente SFT. El repositorio incluye ademas un proyector multimodal BF16 que anade entrada de imagen sobre el pipeline image-text-to-text.

## Capacidades
- Generacion de texto y respuestas tecnicas completas, orientadas a evitar respuestas truncadas o con marcadores de posicion.
- Asistencia de codigo: generacion, completado, refactorizacion y depuracion, con enfasis en codigo ejecutable completo.
- Flujos RAG: el ajuste esta disenado para respuestas ancladas a contexto recuperado en asistentes de proyecto.
- Traduccion y localizacion contextual, incluyendo preservacion de tono, jerga, humor negro y lenguaje adulto en dialogos de videojuegos.
- Entrada de imagen via proyector multimodal BF16 (pipeline image-text-to-text).
- Seguimiento de instrucciones y planificacion de automatizacion.
- Soporte de tool calling / function calling: no disponible (no se documenta en la informacion proporcionada).
- Capacidades de agente multi-paso: no disponible de forma explicita; el autor menciona "automation planning" sin detallar soporte de agentes.
- Capacidades multilingues limitadas a ingles y ruso declarados.
- Modo de razonamiento extendido (thinking): no disponible en la documentacion.

## Casos de uso
- Asistencia de codigo en local: el checkpoint Q4_K_M permite generar funciones y parches completos en equipos sin GPU de datacenter; el filtrado de marcadores de posicion del dataset reduce respuestas del tipo "rellena aqui".
- Refactorizacion y depuracion en IDE: integrable mediante llama.cpp u Ollama para sugerencias de correccion y reescritura de fragmentos con contexto de 4096 tokens.
- Asistentes RAG de proyecto: adecuado para responder sobre documentacion tecnica interna cuando el prompt incluye los fragmentos recuperados, gracias al entrenamiento con orca-agentinstruct.
- Localizacion de videojuegos: traduccion EN-RU de dialogos preservando tono, jerga y registro, con la advertencia de que el usuario debe tener derechos sobre el contenido procesado.
- Documentacion tecnica: generacion de guias y comentarios de API a partir de codigo o especificaciones, apoyandose en la mezcla de Nemotron OpenCode.
- Experimentacion multimodal ligera: con el proyector BF16 se pueden probar tareas image-text-to-text en local, aunque sin benchmarks publicados que garanticen calidad.
- Prototipado de automatizacion: planificacion de pasos y borradores de scripts para pipelines internos antes de pasar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no ha sido evaluado en HumanEval, MBPP, LiveCodeBench, SWE-bench ni pruebas de traduccion o regresion de capacidades, y que no debe afirmarse que supera a Qwen/Qwen3.5-9B-Base sin un informe de evaluacion separado. El unico dato de rendimiento interno es la perdida de entrenamiento final (0,4767) y una precision media de token en torno a 0,90 en los ultimos pasos registrados.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q4_K_M de un modelo de ~9 B ocupa del orden de 5-6 GB; con cache KV para 4096 tokens, se recomienda reservar 8-10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput; el modelo cabe en GPUs de consumo con 8-12 GB.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB usando Q4_K_M; con 12 GB hay margen para contexto completo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla.
- Latencia y throughput: no disponible. El autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Existence-Code-GGUF | ~8,95 B | 4096 (entrenamiento) | Apache-2.0 | GGUF Q4_K_M | Ajuste QLoRA SFT, sin benchmarks publicados |
| Qwen/Qwen3.5-9B-Base | ~8,95 B | no disponible | Apache-2.0 (segun modelo base) | safetensors | Modelo base sin ajuste; referencia de regresion |
| Modelos de ~7-9 B en GGUF (familia Llama/Mistral/Qwen) | 7-9 B | variable | variable | GGUF | Alternativas genericas de misma categoria; datos concretos no disponibles en la informacion |

La comparacion cuantitativa con alternativas no es posible con los datos proporcionados: no hay benchmarks del ajuste ni mediciones frente al base.

## Limitaciones y advertencias
- Ausencia total de evaluacion independiente: no hay HumanEval, MBPP, SWE-bench, benchmarks de traduccion ni pruebas de regresion frente al base.
- Riesgo de sobreajuste al conjunto SFT: solo 1080 ejemplos y 600 pasos con perdida final baja (0,4767); la perdida de entrenamiento no demuestra calidad en produccion.
- Ventana de contexto efectiva de 4096 tokens en entrenamiento; usos con contextos mayores no estan validados.
- Cobertura linguistica limitada a ingles y ruso declarados; el castellano no figura como idioma soportado.
- Riesgo de alucinacion inherente al modelo base, no mitigado por un ajuste SFT de este tamano.
- Sesgos del modelo base y de los datasets de origen (orca-agentinstruct, ultrafeedback, Nemotron OpenCode) no analizados por el autor.
- La localizacion de contenido adulto o con lenguaje soez requiere que el usuario tenga derechos sobre el material; el autor lo condiciona explicitamente.
- Licencia Apache-2.0 permite uso comercial, pero sin garantias de calidad ni soporte; conviene validar en el dominio propio antes de desplegar.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/taylonmcfly/Qwen3.5-9B-Existence-Code-GGUF
- Repositorio del adaptador fuente: https://huggingface.co/taylonmcfly/Qwen3.5-9B-Existence-Code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Dataset orca-agentinstruct: https://huggingface.co/datasets/microsoft/orca-agentinstruct-1M-v1
- Dataset ultrafeedback binarized: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Nemotron SFT OpenCode: https://huggingface.co/datasets/nvidia/Nemotron-SFT-OpenCode-v1
