# Zapdev-Labs/Auren-BF16

## Resumen

Auren-BF16 es un modelo de revision de seguridad y codigo desarrollado por Zapdev-Labs, obtenido mediante ajuste fino supervisado y entrenamiento por preferencias sobre el modelo base thinkingmachines/Inkling-2-Mini-Base. El autor lo presenta explicitamente como un modelo especializado en revisiones autorizadas de codigo y seguridad, y no como un asistente de proposito general. Su relevancia radica en que aplica una arquitectura MoE de tipo bucle (`inkling2_loop`) con 26.388.641.280 parametros totales y una ventana de contexto de 524.288 tokens, una combinacion poco habitual en modelos de revision de codigo de tamano medio.

La arquitectura es un transformador con mezcla de expertos: 24 capas, de las cuales las capas 6 a 17 se ejecutan en bucle tres veces por token, con 128 expertos enrutados y 8 activos por token (sin experto compartido), tamano oculto de 2304, 24 cabezas de consulta y 8 de clave/valor, ventana deslizante de 1024 en 20 de las 24 capas y vocabulario de 201.024 tokens con tokenizador tiktoken.

El checkpoint publicado es el maestro en BF16 con el adaptador final ya fusionado (25 fragmentos safetensors e indice de pesos) y cuenta con una version GGUF publicada en el mismo espacio. El modelo arrastra varias advertencias relevantes: sus benchmarks de tarea se midieron sobre la cuantizacion UD-Q4_K_XL, no sobre este BF16, y en clasificacion de incidentes obtiene resultados bajos que el propio autor recomienda revisar manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Inkling2LoopForConditionalGeneration` (`inkling2_loop`), transformer MoE con capas en bucle; 24 capas (6-17 repetidas 3 veces por token) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | 8 de 128 expertos enrutados por token (sin experto compartido); total de parametros activos no disponible |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | BF16 (este checkpoint) y GGUF (repositorio Auren-GGUF, incluida UD-Q4_K_XL) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (25 fragmentos + indice del modelo), GGUF en repositorio separado |
| Tamano oculto | 2304 |
| Atencion | 24 cabezas de consulta, 8 de KV; ventana deslizante de 1024 en 20 de 24 capas |
| Vocabulario | 201.024 (tiktoken) |
| Token EOS | `<|content_model_end_sampling|>` (id 200006) |
| Tamano del repositorio | 52,8 GB |
| Plantilla de chat | Incluida; acepta `reasoning_effort` (none, minimal, low, medium, high, xhigh, max o flotante en [0, 0.99], por defecto 0.9) |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini-Base y mantiene su arquitectura `inkling2_loop`: un transformer de mezcla de expertos de 24 capas en el que las capas 6 a 17 se ejecutan tres veces por token, con 128 expertos enrutados y 8 activos, tamano oculto 2304, atencion con 24 cabezas de consulta y 8 de clave/valor, y ventana deslizante de 1024 en 20 de las 24 capas. El vocabulario es de 201.024 tokens con tokenizador tiktoken y el token de fin de secuencia se actualizo a `<|content_model_end_sampling|>` (id 200006) para terminar los turnos de forma limpia.

El entrenamiento se realizo en tres etapas: ajuste fino supervisado (etapas 1 y 1b), entrenamiento por preferencias con SimPO (etapa 2) y una ronda final de auto-juego sobre respuestas generadas por el propio modelo (etapa 3). El adaptador de la etapa 3 se fusiono en los pesos y se guardo en BF16, por lo que no debe volver a aplicarse. Los conjuntos de datos de post-entrenamiento no son publicos, y no se informa del numero de tokens ni de la composicion del dataset. Las cifras de perplexidad que publica el autor (5,729 en la etapa 1 reanudada, 5,503 en la etapa 1b, 6,044 en la etapa 2 y 5,970 en la etapa 3 final) proceden de 7.128 tokens de validacion reservados en los registros internos de entrenamiento; en este BF16, con `llama-perplexity` en CPU y contexto 2048, se miden 2,420 en un conjunto de seguridad/codigo y 4,947 en WikiText-2.

## Capacidades

- Generacion de texto y conversacion multiturno con plantilla de chat incluida y token de fin de secuencia configurado.
- Revision de codigo y seguridad: el proposito declarado es la revision autorizada de codigo y vulnerabilidades.
- Control de esfuerzo de razonamiento mediante el parametro `reasoning_effort` de la plantilla de chat (none, minimal, low, medium, high, xhigh, max o flotante en [0, 0.99]).
- Clasificacion de incidentes de seguridad entre etiquetas discretas (siete etiquetas de incidente en el conjunto OpenSec Triage).
- Respuesta entre opciones de eleccion multiple (cuatro letras en el subconjunto de MMLU evaluado).
- Capacidades de razonamiento conceptual en fisica y logica formal, segun el subconjunto de MMLU evaluado.
- Etiqueta `image-text-to-text` que aparece en los metadatos del Hub, aunque la model card no detalla capacidades multimodales; el `pipeline_tag` es `text-generation`.
- Soporte de tool calling / function calling: no disponible (la evaluacion publicada indica que no se invocaron herramientas).
- Soporte de agentes y razonamiento multi-paso: no documentado; la evaluacion no uso herramientas ni ejecucion de codigo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Revision de codigo de preproduccion: el modelo recibe fragmentos de codigo y devuelve hallazgos de seguridad y sugerencias de parche, con una ventana de 524.288 tokens que permite incluir archivos completos, dependencias y contexto de repositorio en un mismo prompt.
- Analisis de pull requests en CI: el alto contexto permite copiar el diff junto con los archivos afectados y la configuracion relevante, de modo que la revision cubra el impacto real del cambio y no solo las lineas modificadas.
- Clasificacion triage de alertas de seguridad: asignar cada incidente a una de las etiquetas del flujo (por ejemplo, siete categorias) como primera pasada, siempre con revision humana dado que la precision medida por el autor es del 34,3% en OpenSec Triage y del 27,0% en SOC Triage Golden.
- Auditoria de configuraciones de infraestructura: analizar ficheros IaC, politicas y variables de entorno en busca de permisos excesivos o secretos expuestos, aprovechando el contexto largo para leer varios ficheros relacionados a la vez.
- Generacion de documentacion de seguridad a partir de evidencia: resumir hallazgos, escribir entradas de informe y justificar severidades a partir del codigo y de las notas de revision que se le proporcionan.
- Evaluacion preliminar de dependencias y referencias: contrastar documentacion, listas de cambios y avisos de vulnerabilidad suministrados al modelo para resumir riesgos y proponer comprobaciones, sin ejecutar codigo ni invocar herramientas.
- Procesamiento de registros y evidencia de larga extension: con 524.288 tokens de contexto, resumir y correlacionar trazas, listados de ficheros o registros extensos en una sola pasada.

## Benchmarks y rendimiento

Los resultados de tarea publicados se obtuvieron sobre la cuantizacion `UD-Q4_K_XL` del repositorio GGUF, no sobre este checkpoint BF16. La evaluacion cubre 1.174 registros, de los cuales 716 tenian un conjunto fijo de respuestas posibles, con llama.cpp en el commit `5917b39`, plantilla nativa, esfuerzo de razonamiento bajo y contexto nuevo por registro; la respuesta se determino por el mayor puntaje del primer token entre las opciones permitidas, sobre 47.664 tokens objetivo puntuados. No se generaron explicaciones, no se invocaron herramientas y no se ejecuto codigo.

| Evaluacion | Aciertos | Precision | Macro F1 |
|---|---:|---:|---:|
| OpenSec Triage | 144 / 420 | 34,3% | 0,266 |
| SOC Triage Golden | 54 / 200 | 27,0% | 0,169 |
| Subconjunto MMLU (6 materias) | 67 / 96 | 69,8% | no disponible |

Detalles adicionales informados por el autor: el modelo eligio "unknown" en 58 de los 60 casos sospechosos de OpenSec Triage; en MMLU acerto 15 de 16 preguntas de fisica conceptual y 7 de 16 de logica formal (16 preguntas por materia). Otros 458 registros cubren material de referencia, preguntas defensivas y tareas de codigo, con metricas de perdida por grupo y matrices de confusion publicadas en el JSON del repositorio GGUF. La exposicion previa a los ejemplos es desconocida.

Perplexidad de este checkpoint BF16, medida con `llama-perplexity` en CPU a contexto 2048:

| Conjunto | Perplexidad (menor es mejor) |
|---|---:|
| Seguridad/codigo (12 × 2048 tokens reservados, plantilla de chat de Auren) | 2,420 |
| WikiText-2 test (8 × 2048 tokens) | 4,947 |

Perplexidad interna de validacion durante el entrenamiento, sobre 7.128 tokens reservados por checkpoint:

| Checkpoint | Perplexidad |
|---|---:|
| Etapa 1 (reanudada) | 5,729 |
| Etapa 1b (SFT) | 5,503 |
| Etapa 2 (preferencias) | 6,044 |
| Etapa 3 (final, este modelo) | 5,970 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52,8 GB solo de pesos, mas estado de KV cache y activaciones; en la practica exige GPU de 80 GB (A100 o H100) para cargar el checkpoint completo.
- Para GPUs de consumo, es necesario usar las cuantizaciones GGUF publicadas en Zapdev-Labs/Auren-GGUF; la cuantizacion de referencia de la evaluacion es UD-Q4_K_XL, que se situa muy cerca del maestro en calidad (KLD de codigo 0,0105 y mismo token principal el 97,4% de las veces).
- GPU recomendadas: A100 80 GB o H100 para el BF16; tarjetas con 24 GB (por ejemplo RTX 4090) requieren cuantizacion GGUF de 4 bits o inferior y no se ha publicado una verificacion especifica de esta configuracion.
- Opciones de despliegue: transformers con `transformers` (pipeline `text-generation`) para el BF16; llama.cpp (probado en el commit `5917b39`) y ficheros GGUF para cuantizacion. El repositorio indica compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles. La perplexidad publicada se midio en CPU a contexto 2048, sin datos de velocidad.
- Consideracion de contexto: la ventana es de 524.288 tokens, pero 20 de las 24 capas usan ventana deslizante de 1024, por lo que el coste de KV cache no crece igual que en atencion completa; aun asi, contextos muy largos requieren memoria adicional no cuantificada en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Auren-BF16 (Zapdev-Labs) | 26,39 mil millones; MoE 128 expertos / 8 activos | 524.288 tokens | MMLU parcial 69,8% (3 de 6 materias evaluadas); triage 34,3% y 27,0%, medido sobre GGUF UD-Q4_K_XL | Apache 2.0 | Hugging Face, BF16 y GGUF |
| Inkling-2-Mini-Base (Thinking Machines) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Auren-GGUF (Zapdev-Labs) | mismos pesos cuantizados | 524.288 tokens | incluye la cuantizacion evaluada UD-Q4_K_XL y escalera de perplexidad | Apache 2.0 | Hugging Face |
| Modelos de revision de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se ha proporcionado informacion sobre otros modelos comparables del mismo tamano o de la misma tarea fuera del linaje Inkling-2 y del propio repositorio GGUF.

## Limitaciones y advertencias

- No es un asistente de proposito general: el autor lo declara explicitamente y lo limita a revisiones autorizadas de codigo y seguridad.
- Las puntuaciones de clasificacion de incidentes son bajas (34,3% y 27,0%) y el modelo responde "unknown" en 58 de los 60 casos sospechosos de OpenSec Triage; la clasificacion de incidentes requiere revision humana.
- Las cifras de benchmarks provienen de la cuantizacion UD-Q4_K_XL y no del checkpoint BF16; los resultados BF16 no se midieron por separado.
- Las metricas de perplexidad publicadas no miden la capacidad real de encontrar vulnerabilidades; el autor lo advierte de forma explicita.
- Riesgo de alucinacion y de hallazgos incorrectos: se recomienda verificar cada conclusion contra el codigo fuente y revisar los parches sugeridos antes de aplicarlos.
- En una comprobacion separada de 10 prompts en la etapa 3, 6 de 10 respuestas alcanzaron el limite de generacion en lugar de detenerse; conviene fijar limites de longitud y usar el token EOS correcto.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible, por lo que no se garantiza un comportamiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio debe mantener atribucion y los terminos del modelo base no estan detallados en la informacion disponible.
- Los conjuntos de datos post-entrenamiento y los ejemplos de evaluacion no son publicos, lo que impide auditoria independiente del ajuste.
- La exposicion previa de los ejemplos de evaluacion al modelo es desconocida.
- La compatibilidad con despliegues en produccion no esta verificada: no consta soporte documentado de tool calling ni de ejecucion de codigo, y no hay datos de latencia o throughput.
- Este checkpoint es el maestro en BF16 con el adaptador de la etapa 3 ya fusionado: no debe aplicarse de nuevo ningun adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zapdev-Labs/Auren-BF16
- Version GGUF: https://huggingface.co/Zapdev-Labs/Auren-GGUF
- Resultados agregados de benchmarks (UD-Q4_K_XL): https://huggingface.co/Zapdev-Labs/Auren-GGUF/blob/main/benchmarks/UD-Q4_K_XL.json
- Cuantizacion UD-Q4_K_XL: https://huggingface.co/Zapdev-Labs/Auren-GGUF/blob/main/UD-Q4_K_XL/Auren-UD-Q4_K_XL.gguf
- Grafico de benchmarks: https://huggingface.co/Zapdev-Labs/Auren-GGUF/resolve/main/ASSETS/auren-task-benchmarks.png
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- llama.cpp (commit usado en la evaluacion): https://github.com/ggml-org/llama.cpp/commit/5917b39ff7b58a808eced9d5c3d63b06f57d6972
- Conjunto OpenSec Triage: https://huggingface.co/datasets/tegridydev/opensec-triage
- Conjunto SOC Triage Golden: https://huggingface.co/datasets/infosecn1nja/soc-triage-golden
- Conjunto MMLU: https://huggingface.co/datasets/cais/mmlu
