# Xylolabs/Mistral-7B-Instruct-v0.3-GGUF

## Resumen

Xylolabs/Mistral-7B-Instruct-v0.3-GGUF es una familia de cuantizaciones en formato GGUF del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer denso de 7.248.023.552 parámetros (aproximadamente 7,25 mil millones) con 32.768 tokens de longitud de contexto nativa, entrenado para generación de texto conversacional y con soporte de tool calling.

El repositorio ofrece cuatro variantes cuantizadas (Q5_K_M, Q4_K_M, IQ4_XS e IQ4_XS-imat) con métricas de fidelidad frente a la pasada BF16 de referencia en transformers, medidas sobre 16.288 posiciones de texto en inglés y coreano. La cuantización IQ4_XS-imat aplica importance matrix (imatrix) para mejorar la calidad a igual tamaño. Es relevante para desarrolladores que necesitan desplegar Mistral 7B Instruct en hardware modesto (GPU de 24 GB o Apple Silicon) manteniendo una degradación controlada de la precisión.

Licencia Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral 7B) |
| Parametros totales | 7.248.023.552 (~7,25 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (nativa del modelo base; la model card menciona hasta 32K) |
| Tipos de cuantizacion | Q5_K_M (5,14 GB), Q4_K_M (4,37 GB), IQ4_XS (3,95 GB), IQ4_XS-imat (3,91 GB) |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Mistral 7B Instruct v0.3, un transformer denso de ~7,25 B de parámetros con atención por ventanas deslizantes y contexto de 32.768 tokens, afinado para instrucciones y conversación. Xylolabs no ha reentrenado los pesos: ha convertido los pesos originales a GGUF y los ha cuantizado con llama.cpp, generando variantes K-quant y I-quant.

La model card reporta métricas de fidelidad de las cuantizaciones frente a la pasada BF16 de referencia en transformers, evaluadas sobre 16.288 posiciones de texto en inglés y coreano. La variante IQ4_XS-imat incorpora una importance matrix (imatrix) que reduce el error de cuantización (KL medio 0,0226 frente a 0,0291 de IQ4_XS sin imat, con un tamaño ligeramente menor). No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni la composición de su dataset.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones.
- Razonamiento de múltiples pasos y seguimiento de instrucciones complejas.
- Generación de código y matemáticas (capacidades heredadas de Mistral 7B Instruct).
- Soporte de tool calling / function calling (heredado del modelo base v0.3).
- Capacidades multilingües limitadas a inglés y coreano según la metadata del repositorio.
- Compatible con endpoints (tag `endpoints_compatible`) y con `llama-server` mediante el flag `--jinja` para plantillas de chat.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para hilos largos con historial e información de cuenta, desplegado en llama.cpp sobre una GPU de 24 GB.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD como asistente de revisión o generación de parches, ejecutándose en local sin dependencia de API externa.
- Asistente de documentación técnica: con Q5_K_M (5,14 GB) cabe en Apple Silicon y en GPUs de 24 GB, permitiendo resumir y responder preguntas sobre manuales extensos en inglés o coreano.
- Prototipado rápido en estaciones de trabajo: las variantes IQ4_XS (3,91–3,95 GB) permiten ejecutar el modelo en CPU o en GPUs consumer con 8–12 GB de VRAM para pruebas de concepto.
- Procesamiento de texto en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse en local con llama.cpp, es apto para datos que no pueden salir de la infraestructura.
- Evaluación comparativa de cuantizaciones: el repositorio publica KL y top-1 frente a BF16, útil para equipos que necesitan elegir el compromiso tamaño/calidad en despliegues con restricciones de memoria.
- Chatbot multilingüe inglés-coreano: la metadata declara ambos idiomas y las métricas de cuantización se midieron sobre texto en esos dos idiomas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización frente a la pasada BF16 de referencia en transformers (16.288 posiciones de texto en inglés y coreano):

| Cuantizacion | Tamano | KL medio vs BF16 | Same top-1 vs BF16 |
|---|---|---|---|
| Xylolabs Q5_K_M | 5,14 GB | 0,0079 | 95,84% |
| Xylolabs Q4_K_M | 4,37 GB | 0,0224 | 93,39% |
| Xylolabs IQ4_XS | 3,95 GB | 0,0291 | 92,14% |
| Xylolabs IQ4_XS-imat | 3,91 GB | 0,0226 | 93,22% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~4 GB (IQ4_XS-imat, 3,91 GB de pesos) y ~5,2 GB (Q5_K_M, 5,14 GB), más overhead de contexto KV. La model card indica que Q5_K_M cabe en GPUs de 24 GB o más y en Apple Silicon con hasta 32K de contexto.
- GPU recomendadas: A100, H100, RTX 4090, RTX 3090 (24 GB) para contexto completo; GPUs consumer de 8–12 GB para las variantes IQ4_XS con contexto reducido.
- Cabe en GPU consumer: sí, las variantes IQ4_XS (3,91–3,95 GB) y Q4_K_M (4,37 GB) caben en GPUs de 8 GB o más; Q5_K_M requiere ~6 GB o más de VRAM libre.
- Opciones de despliegue: llama.cpp (requiere commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), `llama-cli`, `llama-server` con `--jinja`, y entornos compatibles con endpoints GGUF (Ollama, LM Studio y similares).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-GGUF | ~7,25 B | 32.768 | Apache 2.0 | GGUF | Cuantizaciones con métricas KL/top-1 publicadas |
| mistralai/Mistral-7B-Instruct-v0.3 | ~7,25 B | 32.768 | Apache 2.0 | safetensors | Modelo base original en BF16 |
| Otras cuantizaciones GGUF de Mistral 7B Instruct v0.3 (p. ej. TheBloke) | ~7,25 B | 32.768 | Apache 2.0 | GGUF | Mismo modelo base; no se dispone de métricas comparativas en la información proporcionada |

No se dispone en la información proporcionada de datos de rendimiento de tareas para comparar frente a modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al heredar el modelo base, arrastra los sesgos de su dataset de entrenamiento.
- Riesgo de alucinación: presente como en cualquier modelo de 7 B; no se han publicado evaluaciones específicas de factualidad.
- Limitaciones de contexto o idioma: la metadata declara solo inglés y coreano; el rendimiento en otros idiomas (incluido el español) no está garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveat de producción: las métricas de calidad publicadas son de fidelidad de cuantización, no de rendimiento en tareas; se recomienda validar la variante elegida en el caso de uso concreto. La ejecución requiere una versión concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior) para el soporte de `--jinja`.
- El repositorio tiene 0 likes y 3.842 descargas en el momento de la consulta; es una cuantización de terceros, no oficial de Mistral AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Benchmarks de cuantización: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/blob/main/BENCHMARKS.md
- Tabla de precisión por tamaño: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/blob/main/accuracy-by-size.csv
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
