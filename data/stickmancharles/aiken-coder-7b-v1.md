# StickmanCharles/Aiken-Coder-7B-v1

## Resumen

Aiken-Coder-7B-v1 es un ajuste fino del modelo Qwen2.5-Coder-7B-Instruct orientado a la generación de contratos inteligentes en Aiken, el lenguaje de contratos de la blockchain Cardano. Lo desarrolla Charles Tao (StickmanCharles) como proyecto de investigación personal, y se distribuye con licencia Apache 2.0. El modelo parte de una base de 7.615.616.512 parámetros y se ha entrenado mediante QLoRA (cuantización NF4, rango 16, alpha 32) sobre 10.319 ejemplos de preguntas y respuestas de Aiken, apuntando a Aiken v1.1 y a la biblioteca estándar v2.2.1.

El problema que aborda es la escasez de modelos abiertos competentes en un lenguaje de nicho: los modelos generalistas fallan sistemáticamente en Aiken porque desconocen su biblioteca estándar y sus convenciones de importación. El autor publica junto al modelo los números de entrenamiento y los resultados de un examen privado de 30 tareas con tests ocultos, incluidos los fallos, lo que lo convierte en una referencia útil para quien quiera evaluar la viabilidad de especializar modelos pequeños en lenguajes de dominio muy concreto.

Es relevante ahora porque demuestra que un ajuste QLoRA de una sola época sobre un corpus reducido puede llevar a un modelo de 7B de cero aciertos a 9 sobre 30 en un examen de compilación real, superando en ese examen concreto a modelos mucho mayores en modo agente cerrado. No obstante, sus cifras absolutas siguen siendo modestas y el propio autor lo marca como versión de investigación no apta para producción con fondos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | GGUF Q4_K_M (4,68 GB); adaptador LoRA en PEFT; pesos base en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 7B parámetros que hereda la arquitectura de Qwen2.5-Coder-7B-Instruct. El ajuste se realizó con QLoRA en cuantización NF4, rango 16 y alpha 32, aplicado a todas las proyecciones de atención y MLP. Se entrenó durante una sola época con la pérdida calculada únicamente sobre las respuestas (loss on answers only), lo que evita que el modelo aprenda a reproducir los enunciados de las preguntas. El corpus de entrenamiento es el dataset AmiBening/cardano-aiken-stdlib-v2-1 (licencia MIT), con 10.319 ejemplos de preguntas y respuestas, y el objetivo declarado es Aiken v1.1 con biblioteca estándar v2.2.1.

No se documentan en la información disponible detalles sobre el volumen total de tokens, la composición exacta del dataset más allá de su origen, ni si hubo etapas de RLHF o DPO posteriores al ajuste supervisado. Tampoco se especifican innovaciones técnicas de inferencia como decodificación especulativa o atención lineal; el modelo se apoya en las capacidades del base Qwen2.5-Coder. El repositorio incluye la curva de pérdida (loss_curve.png) como parte de la documentación del entrenamiento.

## Capacidades

- Generación de código en Aiken para contratos inteligentes de Cardano, incluyendo funciones simples, validadores y validadores con múltiples comprobaciones (firmas, tiempo, tokens, salidas).
- Conocimiento de la biblioteca estándar de Aiken v2.2.1 y de las rutas de importación correctas (por ejemplo, `aiken/crypto` para `VerificationKeyHash` y `ScriptHash`).
- Generación de texto y código general heredada del base Qwen2.5-Coder-7B-Instruct.
- Soporte conversacional (pipeline text-generation con formato de chat del modelo base).
- Capacidad de razonamiento multi-paso limitada: el examen se resolvió en modo de prompt único, sin acceso al compilador ni a documentación.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistencia a desarrolladores de Cardano: el modelo puede generar borradores de validadores Aiken a partir de una descripción en lenguaje natural, que el desarrollador revisa y compila localmente para corregir errores con el compilador real.
- Generación de funciones auxiliares y utilidades: tareas de nivel 1 del examen (funciones planas) son donde el modelo rinde mejor (8 de 10), por lo que encaja en la producción de helpers y fragmentos de lógica acotada.
- Prototipado rápido de contratos: permite pasar de una idea a un esqueleto de validador compilable en segundos en una GPU de consumo, acelerando la exploración inicial antes de una revisión manual.
- Formación y material didáctico: al estar entrenado sobre la biblioteca estándar v2.2.1, puede servir para explicar convenciones de importación y estructuras típicas de Aiken en entornos de aprendizaje.
- Automatización de revisiones preliminares: integrado en un pipeline que compile y ejecute tests, puede generar propuestas de corrección ante errores del compilador, siempre con validación humana posterior.
- Investigación sobre especialización de modelos pequeños: sirve como caso de estudio reproducible de ajuste QLoRA en un lenguaje de dominio, con dataset, hiperparámetros y resultados publicados.
- Generación de tests y ejemplos de uso: puede producir casos de prueba en Aiken que el desarrollador adapte, aprovechando su conocimiento del estilo del lenguaje.

## Benchmarks y rendimiento

Resultados en el examen privado de Aiken (30 tareas con tests ocultos, compilador Aiken v1.1.24, stdlib v2.2.1, evaluado el 2026-11-30). Un modelo aprueba una tarea solo si compila y supera todos los tests ocultos.

| Modelo | Modo | Aprobadas (de 30) | Nivel 1 / 2 / 3 |
|---|---|---|---|
| Claude Sonnet 5.5 | agente, Medium | 30 | 10 / 10 / 10 |
| Gemini 4 Hy | agente, Medium | 30 | 10 / 10 / 10 |
| Gemini 3.8 Flash | agente, Medium | 19 | 10 / 5 / 4 |
| Claude Haiku 5.5 | agente, Medium | 15 | 10 / 4 / 1 |
| GPT-5.6 Terra | agente, Medium | 12 | 7 / 4 / 1 |
| Aiken-Coder 7B v1 | prompt único | 9 | 8 / 1 / 0 |
| GPT-5.6 luna | agente, Medium | 8 | 6 / 2 / 0 |
| DeepSeek v4.1 Flash (high) | agente | 8 | 8 / 0 / 0 |
| DeepSeek v4.1 Flash (low) | agente | 8 | 8 / 0 / 0 |
| Aiken-Coder 7B v1-clean | prompt único | 4 | 4 / 0 / 0 |
| v0 (3B, marzo 2026) | prompt único | 2 entrenado, 0 publicado | no disponible |
| gpt-oss-120B | agente, Medium | 0 | 0 / 0 / 0 |
| Qwen2.5-Coder-7B-Instruct, Qwen3-8B, Qwen3.5-9B (sin ajuste) | prompt único | 0 | 0 / 0 / 0 |

El autor señala que la comparación no es un ranking general: los modelos externos operaron en modo agente cerrado (sin terminal ni navegador) y el modelo propio en prompt único con decodificación greedy. Un diagnóstico adicional mostró que corregir una sola importación (`aiken/crypto`) elevaría a Gemini 3.8 Flash de 19 a 29, a Claude Haiku 5.5 de 15 a 24 y a GPT-5.6 Terra de 12 a 22, lo que indica que buena parte del fallo en el nivel 2 y 3 se debe a errores de importación más que a la lógica del validador.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M (4,68 GB de pesos) cabe en GPUs de consumo con 8 GB de VRAM; en FP16 los 7,6B parámetros requieren aproximadamente 15-16 GB.
- GPU recomendadas: RTX 4090, RTX 3090 o superiores para FP16; RTX 4060 Ti 16 GB, RTX 4070 o RTX 3060 12 GB para la cuantización Q4_K_M; A100 y H100 para despliegues de mayor throughput o FP16 sin cuantizar.
- Cabe en GPU de consumo: sí, en Q4_K_M desde 8 GB de VRAM.
- Opciones de despliegue: llama.cpp y Ollama (se incluye Modelfile), vLLM y TGI para safetensors en FP16, y carga del adaptador LoRA con PEFT sobre el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Aiken (examen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aiken-Coder-7B-v1 | 7,6B | no disponible | 9/30 (prompt único) | Apache 2.0 | Hugging Face, GGUF y LoRA |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6B | no disponible | 0/30 (prompt único) | Apache 2.0 | Hugging Face |
| Aiken-Coder-7B-v1-clean | 7,6B | no disponible | 4/30 (prompt único) | Apache 2.0 | Hugging Face |
| Cardano-Aiken-by-Charles-Tao-v0 | 3B | no disponible | 2 entrenado, 0 publicado | no disponible | Hugging Face |

La comparativa directa con el base y con la variante clean muestra que el ajuste aporta una mejora medible en Aiken, aunque el resultado absoluto sigue siendo bajo frente a modelos frontera en modo agente. No se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo en la información proporcionada.

## Limitaciones y advertencias

- Versión de investigación: el propio autor advierte de que no debe desplegarse lo que genere en contratos que custodien fondos reales sin revisión y auditoría.
- Rendimiento débil en tareas complejas: 1 de 10 en nivel 2 y 0 de 10 en nivel 3 del examen, es decir, falla en validadores que comprueban varias condiciones a la vez.
- Errores de importación frecuentes en la biblioteca estándar v2, que impiden compilar módulos aunque la lógica sea correcta.
- Riesgo de alucinación en APIs, módulos y firmas de funciones de Aiken no presentes en el corpus de entrenamiento.
- Entrenado únicamente en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: no se confirma en la información disponible la longitud de contexto efectiva tras el ajuste.
- Sesgos: no se documentan análisis de sesgo en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct conserva su propia licencia, que debe verificarse por separado.
- Dataset de entrenamiento de 10.319 ejemplos y una sola época: cobertura limitada de patrones y posible sobreajuste al estilo del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1
- Variante clean: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1-clean
- Versión anterior v0 (3B): https://huggingface.co/StickmanCharles/Cardano-Aiken-by-Charles-Tao-v0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/AmiBening/cardano-aiken-stdlib-v2-1
- Lenguaje Aiken: https://aiken-lang.org
- Sitio del autor: https://stickmancharles.com
- Sitio del proyecto: https://echoforgeef.com
