# summerMC/Qwen3.8-27B-Longbook27-v2

## Resumen

Qwen3.8-27B-Longbook27-v2 es un modelo de lenguaje de 27.072.285.696 parámetros (unos 27B) derivado de Qwen/Qwen3.8-27B, publicado por el usuario summerMC (organización summerAIO en el repo de pesos). Está especializado en comprensión y generación sobre documentos largos en inglés y japonés, con una longitud de contexto configurada de 262.144 tokens. Su rasgo más distintivo es que sustituye toda la atención del decoder por Gated DeltaNet: las 64 capas del checkpoint actual son de atención lineal, frente al layout original del modelo fuente (48 lineales + 16 de atención completa).

El modelo no es un lanzamiento oficial de Alibaba: es un fine-tune/recorte de capas que requiere `trust_remote_code=True` y una clase custom (`Qwen35GDN24ForCausalLM`) para cargarse. Es relevante para quien necesite procesar libros, informes o expedientes completos en una sola pasada con un coste de memoria subcuadrático respecto a la longitud, y para quien quiera experimentar con arquitecturas híbridas lineales en un tamaño manejable (≈54 GB en BF16, ≈17 GB en 4-bit NF4).

La model card es explícita sobre sus límites: no publica benchmarks, no verifica la calidad efectiva del contexto largo y advierte de que las estimaciones de memoria son heredadas de la versión anterior y no son garantías de VRAM pico medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Gated DeltaNet (atención lineal) en las 64 capas; clase `Qwen35GDN24ForCausalLM` (custom code) |
| Parametros totales | 27.072.285.696 (≈27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens configurados (valor de configuración, no verificado empíricamente) |
| Tipos de cuantizacion | BF16 nativo; 4-bit NF4 con bitsandbytes (doble cuantización, compute dtype BF16); otras cuantizaciones no documentadas en la card |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache-2.0 (según metadatos del repo; sujeto además a los términos del modelo fuente) |
| Formato de pesos | safetensors (BF16); repo de 54,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y conserva su tokenizer (vocabulario de 248.320 tokens) y su plantilla de chat, que acepta el parámetro `enable_thinking`. La dimensión oculta es 5.120 y la de la FFN 17.408, con 16 cabezas lineales de clave y 48 de valor, cada una de dimensión 128. La modificación estructural clave es la conversión de las 16 capas de atención completa del layout fuente a atención lineal, de modo que el checkpoint actual es 100 % Gated DeltaNet; la configuración registra 16 capas convertidas.

Gated DeltaNet es una variante de atención lineal con decaimiento (gating) que mantiene un estado recurrente de tamaño fijo en lugar de una caché KV que crece con la secuencia; de ahí que el modelo pueda declarar 256K de contexto con un coste de memoria mucho menor que un transformer denso equivalente. La card menciona kernels opcionales `flash-linear-attention` y `causal-conv1d` para acelerar la inferencia. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o una fase de ajuste supervisado específica para contexto largo.

## Capacidades

- Generación de texto y continuación de documentos largos en inglés y japonés.
- Resumen de libros, artículos y informes extensos dentro de una única ventana de contexto.
- Question answering anclado a un documento aportado en el prompt (lectura comprensiva con instrucción de ceñirse al contenido).
- Modo de razonamiento conmutable mediante `enable_thinking` en la plantilla de chat (el ejemplo de la card lo desactiva para respuestas directas).
- Conversación multi-turno mediante plantilla de chat estilo Qwen.
- Soporte de decodificación greedy y sampling estándar de `transformers`; `repetition_penalty` en el ejemplo.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Resumen de libros y manuales técnicos: cargar el documento completo (hasta 256K tokens configurados) en un solo prompt y pedir un resumen con instrucción de fidelidad; la atención lineal evita la caché KV gigante de un transformer denso.
- Análisis de contratos y expedientes legales en japonés o inglés: extracción de cláusulas y respuestas a preguntas concretas sobre el texto, con validación posterior contra el original.
- Generación de informes largos a partir de documentación interna: continuación y redacción de secciones manteniendo coherencia sobre un corpus extenso inyectado en contexto.
- Procesamiento de actas y transcripciones extensas: resumen estructurado por bloques temáticos en una sola pasada, útil en entornos con GPU de 24 GB usando 4-bit NF4.
- Asistente de investigación documental: pipeline RAG "largo", donde en lugar de trocear se pasa el documento entero y se hacen preguntas sucesivas en multi-turno.
- Localización y adaptación de contenido entre inglés y japonés: reescritura y síntesis bilingüe de documentación técnica.
- Prototipado de arquitecturas lineales: servir como banco de pruebas de Gated DeltaNet a escala 27B con kernels `flash-linear-attention` y `causal-conv1d`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no incluye comparación cuantitativa de calidad entre v1 y v2 ni benchmarks de contexto largo, y que el límite de 262.144 tokens no debe interpretarse como longitud de contexto efectiva verificada.

## Requisitos de hardware

- VRAM estimada (según la card, no medida): ≈54 GB en BF16 y ≈17 GB en 4-bit NF4. Son estimaciones de pesos; activaciones, buffers de runtime y la longitud de entrada añaden memoria adicional.
- GPU de referencia: 80 GB (A100/H100) para BF16; 24 GB para 4-bit NF4 (RTX 3090/4090, L4, A10G).
- Cabe en GPU de consumo con cuantización 4-bit; en BF16 no cabe en GPUs de 24 GB.
- La card indica mantener el modelo en una sola GPU: el setup de kernels custom documenta el offloading a CPU como no soportado. No se documenta despliegue multi-GPU.
- Opciones de despliegue documentadas: `transformers` con `accelerate` y `bitsandbytes` (y kernels opcionales `flash-linear-attention`, `causal-conv1d`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la arquitectura custom y la ausencia de GGUF hacen improbable su uso directo sin portar los kernels.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Longbook27-v2 | ≈27B | 262.144 config. | 64 capas Gated DeltaNet | Apache-2.0 | Requiere `trust_remote_code`; sin benchmarks publicados |
| Qwen/Qwen3.8-27B (fuente) | ≈27B | No disponible | Híbrida 48 lineales + 16 full attention | Según modelo fuente | Base del fine-tune; sin datos de rendimiento en esta información |
| Alternativas de 27B-32B de propósito general | ≈27-32B | No disponible | Transformer denso | Variables | No disponible en la información proporcionada |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas; la comparativa anterior es estructural, no de rendimiento.

## Limitaciones y advertencias

- No hay benchmarks publicados: la calidad real, especialmente en contexto largo, está sin verificar. El límite de 262.144 tokens es un valor de configuración.
- Riesgo de alucinación: la propia card advierte de que las respuestas pueden incluir detalles no soportados por el documento u omitir información relevante; exige validación contra el original.
- Idiomas limitados a inglés y japonés; el comportamiento en castellano no está documentado ni garantizado.
- Requiere `trust_remote_code=True` y ejecución de código del repositorio: hay que revisar el código y fijar una `revision` concreta para despliegues reproducibles.
- El offloading a CPU no está soportado según la documentación de los kernels; esto limita el despliegue en hardware con poca VRAM.
- Las estimaciones de memoria son heredadas de la versión anterior y no son garantías de VRAM pico.
- Licencia Apache-2.0 en los metadatos, pero sujeta además a los términos del modelo fuente (Qwen); conviene revisar ambas antes de uso comercial.
- Es un modelo de la comunidad, no oficial: sin garantías de mantenimiento, soporte ni actualizaciones.
- Las URLs de la model card apuntan a la organización `summerAIO`, mientras que el ID del repo es `summerMC`; verificar la ruta correcta antes de automatizar descargas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/summerMC/Qwen3.8-27B-Longbook27-v2
- Archivos del modelo (según la card): https://huggingface.co/summerAIO/Qwen3.8-27B-Longbook27-v2/tree/main
- Configuración (según la card): https://huggingface.co/summerAIO/Qwen3.8-27B-Longbook27-v2/blob/main/config.json
- Modelo fuente: https://huggingface.co/Qwen/Qwen3.8-27B
- Kernel flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Kernel causal-conv1d: https://github.com/Dao-AILab/causal-conv1d
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
