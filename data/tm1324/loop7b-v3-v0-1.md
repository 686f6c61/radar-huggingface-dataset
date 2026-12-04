# tm1324/Loop7B-v3-v0.1

## Resumen

Loop7B v3 v0.1 es un modelo de lenguaje experimental de 6.845.923.328 parámetros físicos desarrollado por el usuario tm1324, entrenado íntegramente desde cero sobre una única GPU (Google Colab Pro+ con A100 de 80 GB y G4 Blackwell). Se trata de un transformer con arquitectura de bucles (looped transformer) de 32 capas núcleo que puede reutilizarse dinámicamente en tiempo de inferencia para alcanzar hasta 128 capas efectivas, ofreciendo un mecanismo de cómputo adaptativo en test-time. Incorpora predicción multi-token (MTP) durante el preentrenamiento, reinvención de entrada (input re-injection) y un modo de razonamiento con etiquetas think, además de tool calling estructurado.

El modelo está pensado para investigación y experimentación en torno al cómputo dinámico en inferencia: el usuario puede seleccionar la profundidad de bucle (low=1, medium=2, high=3, xhigh=4) según la complejidad de la tarea, intercambiando latencia por capacidad de razonamiento. Soporta turco e inglés, y se distribuye bajo licencia Apache 2.0.

Esta versión v0.1 es una research preview: el preentrenamiento de la etapa 1 se limita a 1.000 millones de tokens, seguido de una adaptación de bucle (etapa 2A, 1.500 pasos) y un SFT con ChatML (etapa 2B, 1.200 pasos). El autor prevé escalar el preentrenamiento a miles de millones de tokens en versiones posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con reutilización dinámica de capas núcleo) |
| Parametros totales | 6.845.923.328 (6,85B) |
| Parametros activos | No aplica (no es MoE); capas efectivas variables: 32/64/96/128 según bucle |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

Detalles arquitectónicos adicionales: dim=4096, core_layers=32, n_heads=32, n_kv_heads=8 (GQA), ffn_dim=12288 con SwiGLU, RoPE con theta=500000, embeddings atados (tied embeddings).

## Arquitectura y entrenamiento

Loop7B v3 emplea un transformer de 32 capas núcleo con atención GQA (32 cabezas de consulta, 8 de clave/valor), FFN SwiGLU de dimensión 12288, RoPE con theta de 500.000 y embeddings atados. Su rasgo distintivo es el bucle dinámico: las mismas capas núcleo se aplican repetidamente en tiempo de inferencia, de modo que el número de capas efectivas varía entre 32 (un bucle), 64 (dos), 96 (tres) y 128 (cuatro). Esto permite ajustar el cómputo al vuelo sin cambiar los pesos físicos.

El entrenamiento se estructuró en tres etapas: la etapa 1 de preentrenamiento con predicción multi-token (MTP) sobre 1.000 millones de tokens; la etapa 2A, de adaptación al bucle con un currículo de 2 a 3 y 4 bucles durante 1.500 pasos; y la etapa 2B, un SFT con formato ChatML de 1.200 pasos. La MTP como objetivo de preentrenamiento y la reinvención de entrada son las innovaciones técnicas principales documentadas, junto con el modo de razonamiento mediante etiquetas think y el tool calling estructurado.

## Capacidades

- Generación de texto en turco e inglés.
- Razonamiento explícito mediante etiquetas think (modo de pensamiento).
- Tool calling estructurado con etiquetas tool_call.
- Cómputo dinámico en inferencia: profundidad de bucle seleccionable (1, 2, 3 o 4) para ajustar latencia y capacidad.
- Predicción multi-token (MTP) integrada en el entrenamiento.
- Soporte de conversación multi-turno en formato ChatML.
- Capacidad de razonamiento multi-paso orientada a agentes (según los tags y la model card).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre cómputo adaptativo en inferencia: permite comparar el rendimiento del mismo modelo con 32, 64, 96 y 128 capas efectivas sobre una misma tarea para estudiar la relación entre profundidad efectiva y calidad de razonamiento.
- Razonamiento matemático y lógico por etapas: usar el modo xhigh (4 bucles) para problemas que requieren cadenas de razonamiento largas, aprovechando las etiquetas think para separar el proceso del resultado final.
- Agentes con tool calling: integrar el modelo en un orquestador que parsee las etiquetas tool_call y ejecute funciones externas (APIs, calculadoras, bases de datos) en flujos multi-paso.
- Asistentes en turco e inglés: desplegar un chatbot bilingüe con formato ChatML para atención al usuario en entornos donde se requieran ambos idiomas.
- Prototipado de bajo presupuesto: al haberse entrenado en una sola GPU, sirve como banco de pruebas para experimentos de arquitecturas looped sin infraestructura de gran escala.
- Evaluación comparativa de arquitecturas: usar el checkpoint como línea base frente a transformers estándar de tamaño similar para medir el impacto del bucle y de la MTP.
- Generación de texto controlada por latencia: seleccionar el modo low (1 bucle) en tareas simples de generación para reducir el coste computacional por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 13,7 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para comodidad.
- GPU recomendadas: A100 80 GB (la usada en el entrenamiento), H100, y GPUs consumer de gama alta como RTX 4090 (24 GB) para fp16.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB requeriría cuantización, no documentada oficialmente.
- Opciones de despliegue: el repositorio incluye un módulo `inference.py` con la función `load_loop7b`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste por token escala con el número de bucles seleccionado (1 a 4), por lo que el modo xhigh cuadruplica aproximadamente el cómputo por capa respecto al modo low.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop7B v3 v0.1 | 6,85B | No disponible | Looped transformer | Apache 2.0 | Hugging Face |
| Mistral 7B | 7,2B | 32K | Transformer denso | Apache 2.0 | Hugging Face |
| Llama 3.1 8B | 8B | 128K | Transformer denso | Llama 3.1 Community | Hugging Face |
| Qwen2.5 7B | 7,6B | 128K | Transformer denso | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para Loop7B v3 v0.1, por lo que la comparación se limita a parámetros, licencia y disponibilidad. Los modelos alternativos citados cuentan con contextos documentados de 32K a 128K, frente al contexto no especificado de Loop7B.

## Limitaciones y advertencias

- Research preview: el preentrenamiento de la etapa 1 cubre solo 1.000 millones de tokens, muy por debajo de los volúmenes habituales en modelos de producción, lo que probablemente limita la calidad y la robustez general.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que dificulta planificar su uso en tareas de contexto largo.
- Idiomas limitados a turco e inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo elevado de alucinación y de errores factuales dada la escala reducida del preentrenamiento.
- Sesgos desconocidos: no se documenta ninguna evaluación de sesgos ni de seguridad.
- Sin benchmarks publicados: no es posible verificar afirmaciones de rendimiento frente a alternativas establecidas.
- Tool calling y razonamiento dependen de etiquetas específicas (think, tool_call) cuyo parseo debe implementar el usuario; no hay garantía de formato consistente.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del checkpoint desaconseja su uso en producción sin evaluación previa.
- Despliegue limitado al script de inferencia propio; no hay integración con motores de serving estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tm1324/Loop7B-v3-v0.1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
