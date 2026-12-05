# roskosmos19/Rhea-4B-fast-0409

## Resumen

Rhea-4B-fast-0409 es un ajuste fino de tipo instructivo publicado por el usuario roskosmos19 sobre el modelo Aquiles-ai/Athenea-4B-Coding, que a su vez deriva de la familia Qwen3-4B. Con 4.022.468.096 parámetros y una arquitectura Qwen3ForCausalLM, el modelo está orientado a generación de texto con énfasis en código, razonamiento con etiquetas think y flujos agénticos con tool calling. Su ventana de contexto declarada es de 32.768 tokens.

La propuesta del autor es un modelo "más rápido y barato" que su predecesor Rhea-4B-Coding: elimina el razonamiento forzado en tres pasadas (implementar, revisar, finalizar), reduce el contexto de 262k a 32.768 tokens y limpia la plantilla de chat para dejar solo las etiquetas de herramientas y de razonamiento. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors a través de Transformers.

Es relevante ahora por dos motivos. Primero, porque ocupa el nicho de modelos pequeños (4B) con capacidades agénticas y de código, donde el coste de inferencia y la huella de VRAM importan más que el rendimiento bruto. Segundo, porque la propia model card incluye una corrección fechada el 2026-11-23 que advierte de que los pesos son byte a byte idénticos al modelo base Athenea-4B-Coding: solo cambian configuración, plantilla de chat y documentación. Esa advertencia es esencial para evaluar el modelo con rigor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M (recomendadas por el autor), AWQ |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards), compatible con Transformers |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only de 4B parámetros. La model card no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados. Se declara el uso del dataset roskosmos19/Rhea-Coding, pero no se especifica su tamaño ni su proceso de curación. Tampoco se documenta si hubo fases de RLHF, DPO o ajuste supervisado más allá del ajuste fino sobre el modelo base.

La innovación técnica declarada no está en los pesos sino en la configuración: se elimina el razonamiento forzado en tres pasadas del predecesor, se reduce el contexto de 262k a 32.768 tokens, se limpian los tokens especiales (dejando las etiquetas de herramientas y de razonamiento) y se ajustan los valores por defecto de generación a temperatura 0.4 y top_p 0.9. La corrección del 2026-11-23 aclara que los pesos son idénticos a Aquiles-ai/Athenea-4B-Coding, por lo que cualquier mejora atribuida al entrenamiento adicional no está respaldada por diferencias en los tensores. El autor también documenta una corrección previa del índice de safetensors para que Transformers pueda cargar los 398 tensores repartidos en dos shards.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Generación de código y asistencia en tareas de programación.
- Razonamiento con cadena de pensamiento opcional mediante etiquetas think.
- Tool calling y function calling con una plantilla de chat específica para herramientas.
- Flujos agénticos de varios pasos, orientados a tareas de coding y automatización.
- Razonamiento matemático básico y resolución de problemas estructurados.
- Sin capacidades de visión, audio ni multimodalidad declaradas.

## Casos de uso

- Asistencia de código en el editor: el modelo puede completar funciones, explicar fragmentos y proponer refactorizaciones con una ventana de 32.768 tokens que cubre archivos y contextos de repositorio medianos.
- Agentes de automatización de tareas de desarrollo: la plantilla de tool calling permite conectar el modelo a herramientas de ejecución de tests, linters o APIs internas en pipelines de integración continua.
- Generación de tests unitarios: dado un módulo y su documentación, el modelo puede producir casos de prueba y explicar la cobertura esperada, aprovechando su especialización en código.
- Chatbot técnico de soporte interno: con 4B parámetros y cuantización Q4_K_M puede desplegarse en una GPU de consumo para responder consultas sobre APIs y errores frecuentes.
- Prototipado rápido de agentes de razonamiento: las etiquetas think permiten activar o desactivar la cadena de pensamiento según la latencia tolerada, útil para experimentar con arquitecturas agénticas.
- Validación de expresiones y revisión de seguridad en código: el prompt de sistema recomendado por el autor orienta al modelo hacia soluciones precisas y seguras, adecuado para revisiones preliminares de fragmentos como validación de JWT.
- Extracción y transformación de datos estructurados: tareas de parsing y generación de JSON o SQL a partir de descripciones en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ejecutaron evaluaciones propias para este repositorio y remite a la tarjeta del modelo base para valores medidos. Dado que los pesos son idénticos a Athenea-4B-Coding, los resultados que correspondan al modelo base serían los aplicables, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica 10-12 GB para contexto moderado.
- VRAM estimada en Q4_K_M: alrededor de 2,5-3 GB de pesos; viable en GPUs de 6-8 GB con contexto limitado.
- VRAM estimada en Q5_K_M: alrededor de 3-3,5 GB de pesos.
- GPU recomendadas: A100 o H100 para despliegue concurrente con contexto completo; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en FP16.
- GPU de consumo: cabe en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB y en tarjetas de 8 GB con cuantización Q4_K_M.
- Despliegue: vLLM y SGLang con `--max-model-len 32768`; llama.cpp con Q4_K_M o Q5_K_M; Transformers con `device_map="auto"`; compatible con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles. El autor recomienda mantener el contexto en 16k-24k en producción para optimizar velocidad y VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Rhea-4B-fast-0409 | 4,02B | 32.768 | Apache 2.0 | Pesos idénticos a Athenea-4B-Coding; solo cambia configuración y plantilla |
| Aquiles-ai/Athenea-4B-Coding | 4,02B | no disponible | no disponible | Modelo base directo; mismas capacidades de código |
| Qwen3-4B | 4B | 32.768 (variante instruct) | Apache 2.0 | Modelo original de la familia; referencia de rendimiento bruto |
| Rhea-4B-Coding (predecesor) | 4B | 262.144 | no disponible | Razonamiento forzado en tres pasadas; mayor coste de inferencia |

La comparación con alternativas de la misma categoría (modelos de 4B orientados a código y agentes) no puede completarse con datos de rendimiento porque no se han publicado benchmarks en la información disponible.

## Limitaciones y advertencias

- Los pesos son byte a byte idénticos a Aquiles-ai/Athenea-4B-Coding según la corrección del autor; las afirmaciones de entrenamiento adicional o mejores benchmarks no están respaldadas por los tensores.
- Riesgo de alucinación en respuestas y código; el autor recomienda verificar las salidas antes de usarlas.
- No se ejecutaron evaluaciones de benchmark propias para este repositorio.
- Hereda los sesgos y limitaciones del modelo base y de sus datos de entrenamiento.
- Ventana de contexto limitada a 32.768 tokens, inferior a los 262k del predecesor.
- Idioma declarado únicamente inglés; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de ajuste.
- El repositorio ha requerido correcciones de índice y de duplicados; verificar la integridad de los shards antes de desplegar.
- La model card mezcla títulos y referencias a versiones anteriores (Orca-2-4B-hight, Orca-4B-Agentic), lo que puede generar confusión sobre la identidad exacta del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/roskosmos19/Rhea-4B-fast-0409
- Modelo base: https://huggingface.co/Aquiles-ai/Athenea-4B-Coding
- Nueva versión declarada: https://huggingface.co/roskosmos19/Rhea-4B-Coding-max
- Dataset declarado: https://huggingface.co/datasets/roskosmos19/Rhea-Coding
