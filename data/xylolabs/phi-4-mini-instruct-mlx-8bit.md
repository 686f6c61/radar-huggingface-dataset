# Xylolabs/Phi-4-mini-instruct-MLX-8bit

## Resumen

Phi-4-mini-instruct-MLX-8bit es una cuantización de 8 bits del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecución nativa en Apple Silicon. El modelo base es un transformer denso de aproximadamente 3.836 millones de parámetros (3,8B) desarrollado por Microsoft, orientado a generación de texto, conversación, razonamiento y código en un rango de tamaño que cabe en equipos de consumo. Esta versión concreta no modifica la arquitectura: aplica cuantización afín de 8 bits con grupo de 64 y mantiene normas, escalas y sesgos en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Phi-4 en Macs con memoria unificada desde 16 GB, con una ventana de contexto declarada de 32K tokens según la model card del autor de la cuantización. El repo ocupa 4,1 GB y se distribuye bajo licencia MIT, lo que facilita su uso comercial sin las restricciones adicionales que arrastraban versiones anteriores de la familia Phi.

Al tratarse de una cuantización derivada, las capacidades reales del modelo son las del Phi-4-mini-instruct original; el valor añadido aquí es el formato MLX y la calibración reportada (divergencia KL y acuerdo top-1 frente a la referencia BF16). No se trata de un modelo nuevo ni de un fine-tune, sino de una conversión de pesos para el ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según model card del modelo base; tags: phi3) |
| Parametros totales | 3.836.021.760 (3,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (según tabla de hardware del autor de la cuantización) |
| Tipos de cuantizacion | 8 bits afín, grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), librería mlx |
| Tamano del repo | 4,1 GB |
| Modelo base | microsoft/Phi-4-mini-instruct (commit cfbefacb) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Phi-4-mini, con 3,8B parámetros y tags que lo asocian a la arquitectura phi3. Esta publicación es una cuantización, no un entrenamiento nuevo: Xylolabs parte de los pesos de microsoft/Phi-4-mini-instruct y aplica cuantización afín de 8 bits con tamaño de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar estabilidad numérica. El proceso de calibración emplea OBS basado en Hessiano (según la nota de actualización), y se evalúa la fidelidad frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 en WikiText-2 y en prosa reservada.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento del modelo base (número de tokens, composición, fases de RLHF/DPO o innovaciones como decodificación especulativa). Cualquier afirmación al respecto requeriría consultar la model card de microsoft/Phi-4-mini-instruct, que no forma parte de los datos facilitados.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base instruct.
- Razonamiento y matemáticas de nivel medio, coherente con la familia Phi-4-mini.
- Generación de código, aunque sin datos de benchmarks en esta ficha.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada para esta cuantización.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.
- Ejecución nativa en Apple Silicon mediante MLX, con contexto declarado de 32K.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air o Mac mini de 16 GB permite tener un asistente conversacional privado, sin llamadas a la nube, con contexto de 32K para conversaciones largas o documentos extensos.
- Procesamiento de documentos en local: con 32K de contexto se pueden resumir informes, extraer entidades o responder preguntas sobre contratos y actas sin enviar datos a terceros, algo crítico en sectores regulados.
- Prototipado rápido de aplicaciones LLM en macOS: al estar en formato MLX y ocupar 4,1 GB, se integra en flujos de desarrollo en Python con mlx-lm sin necesidad de GPU dedicada, acelerando iteraciones antes de pasar a producción en servidor.
- Generación de código asistida en el editor: el modelo base está orientado a instrucciones y código; en local puede completar funciones, explicar fragmentos y generar tests, con la ventaja de no exponer el código propietario a APIs externas.
- Educación y tutoría: conversaciones multi-turno con contexto largo para explicar conceptos, corregir ejercicios o mantener el hilo de una sesión de estudio, aprovechando la ventana de 32K.
- Automatización de atención al cliente en entornos de bajo volumen: desplegado en un Mac mini como servicio interno, puede gestionar conversaciones multi-turno con contexto suficiente para historiales de cliente, sin coste de GPU en cloud.
- Evaluación comparativa de cuantizaciones: el par 8-bit/4-bit publicado por Xylolabs permite medir en MLX el impacto de la cuantización (KL, top-1) antes de decidir qué variante desplegar en producción.

## Benchmarks y rendimiento

La model card del autor de la cuantización reporta métricas de fidelidad frente a la referencia BF16, no benchmarks de tarea:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afín g=64, BF16 normas/escalas/sesgos) | 4,08 GB | 0,077579 | 86,05% | 0,112911 | 83,14% |
| MLX 4-bit OBS (mixta 4/6/8 bits, g=64) | 2,55 GB | 0,106258 | 83,59% | 0,139254 | 81,32% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta cuantización.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 4,1 GB; la tabla del autor indica que la variante 8-bit cabe con contexto de 32K desde 16 GB de memoria unificada.
- Equipos soportados según el autor: MacBook Air / Mac mini (16 GB), MacBook Pro / Mac mini (24 GB, 36 GB, 48 GB), MacBook Pro / Mac Studio (64 GB), Mac Studio (128 GB) y Mac Studio Ultra (256 GB).
- GPU dedicadas (A100, H100, RTX 4090): no aplica de forma nativa, ya que el formato es MLX para Apple Silicon; para CUDA habría que usar los pesos originales de Microsoft u otra cuantización (GGUF, AWQ, etc.).
- Cabe en GPU de consumo: no directamente en el sentido CUDA; en Apple Silicon sí, desde 16 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm.generate` y la librería mlx-lm; para otros runtimes (llama.cpp, Ollama, vLLM, TGI) habría que emplear los pesos originales o conversiones distintas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-MLX-8bit (esta ficha) | 3,8B | 32K (según autor) | MLX safetensors 8-bit | MIT | Hugging Face (Xylolabs) |
| microsoft/Phi-4-mini-instruct (base) | 3,8B | No disponible en esta ficha | safetensors BF16 | MIT | Hugging Face (Microsoft) |
| Xylolabs/Phi-4-mini-instruct-MLX-4bit | 3,8B | 32K (según autor) | MLX safetensors 4-bit mixto | MIT | Hugging Face (Xylolabs) |

La comparación con modelos de otros fabricantes (por ejemplo, Llama 3.2 3B o Qwen2.5 3B) no se incluye porque no hay datos de rendimiento en la información proporcionada que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es una cuantización: introduce pérdida de fidelidad respecto a BF16 (KL de 0,0776 en WikiText-2 y acuerdo top-1 del 86,05%), por lo que tareas sensibles a tokens exactos pueden degradarse.
- El rendimiento en benchmarks de tarea del modelo base no se verifica en esta ficha; no se debe asumir que iguala al original sin medirlo.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe más allá de lo que declare el modelo base.
- Riesgo de alucinación inherente a los LLM de 3,8B; en dominios especializados conviene validación humana o RAG.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base de Microsoft y de cualquier dependencia (mlx-lm).
- Dependencia de Apple Silicon: el formato MLX no es portable a CUDA sin conversión; limita el despliegue en servidores x86.
- Contexto de 32K declarado por el autor de la cuantización; no se aportan mediciones de degradación a contexto largo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria todavía.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
