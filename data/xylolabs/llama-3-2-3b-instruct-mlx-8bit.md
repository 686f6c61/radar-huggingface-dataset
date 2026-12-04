# Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit

## Resumen

Llama-3.2-3B-Instruct-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs. El modelo original es un transformer decoder-only de Meta con 3.212.749.824 parámetros, ajustado por instrucciones, diseñado para generación de texto y conversación. Esta versión concreta no añade capacidades nuevas: su propósito es reducir el peso del modelo a 3,41 GB manteniendo una fidelidad muy alta respecto al modelo de referencia en BF16, de modo que pueda ejecutarse en Apple Silicon con memoria unificada modesta.

La relevancia de esta ficha es práctica: permite desplegar un modelo de 3B en MacBook Air o Mac mini de 16 GB con una ventana de contexto de 32K, algo imposible con los pesos originales en BF16. La cuantización emplea affine de 8 bits con grupo de 64 y mantiene normas, escalas y sesgos en BF16, lo que explica la baja divergencia KL reportada (0,000925 en WikiText-2 y 0,001348 en prosa reservada) y una coincidencia top-1 del 98,02% y 97,90% respectivamente frente a la referencia.

El repo tiene 3 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-03. Se distribuye bajo licencia llama3.2, heredada del modelo base, con las restricciones que ello implica para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado en MLX |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantización | 8-bit affine con grupo de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible (la model card no los detalla; el modelo base de Meta declara soporte multilingüe, pero no se especifica aquí) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only con atención por grupos (GQA) y las innovaciones habituales de la familia Llama 3, ajustado mediante instrucciones. Esta publicación no reentrena el modelo: aplica cuantización post-entrenamiento en el ecosistema MLX de Apple. La model card indica que la calibración de la variante de 4 bits usa OBS basado en Hessiano; para la variante de 8 bits solo se explicita el esquema affine de 8 bits con grupo de 64 y la preservación de normas, escalas y sesgos en BF16.

No se proporcionan en la información disponible datos sobre composición del dataset de entrenamiento original, número de tokens, ni detalles de RLHF/DPO del modelo base. La evaluación de fidelidad se realizó calculando divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y un conjunto de prosa reservada, con los resultados recogidos en la sección de benchmarks.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del ajuste por instrucciones del modelo base.
- Razonamiento y respuesta a instrucciones en formato chat.
- Generación de código y resolución de tareas matemáticas básicas, en la medida en que lo soporta el modelo base de 3B.
- Capacidades multilingües del modelo base (no detalladas en esta model card).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en esta publicación.
- No incluye visión ni audio: es un modelo puramente de texto.
- Ejecución nativa en Apple Silicon mediante MLX.

## Casos de uso

- Asistente local en portátiles Apple: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air de 16 GB permite tener un asistente conversacional offline con contexto de 32K, sin depender de servicios en la nube.
- Prototipado rápido en macOS: investigadores que quieran iterar sobre prompts y flujos conversacionales pueden usar esta cuantización para validar ideas antes de pasar a pesos completos o a GPUs dedicadas.
- Generación de texto en aplicaciones de escritorio: integrar el modelo en apps nativas de macOS mediante MLX para resúmenes, redacción asistida o respuestas contextuales dentro de la propia máquina.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer información de contratos, informes o hilos de correo de extensión media en un equipo de consumo.
- Evaluación de cuantizaciones: sirve como referencia de 8 bits para comparar calidad frente a la variante de 4 bits del mismo autor (KL de 0,000925 frente a 0,034749 en WikiText-2), útil en estudios de compresión de modelos.
- Educación y demostraciones: al caber en hardware asequible y con una fidelidad casi idéntica al BF16, es adecuado para talleres y cursos sobre LLM en Apple Silicon.
- Chatbot de soporte interno con datos sensibles: al ejecutarse localmente, evita enviar información a terceros, lo que encaja en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de cuantización frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16 en normas/escalas/sesgos) | 3,41 GB | 0,000925 | 98,02% | 0,001348 | 97,90% |
| MLX 4-bit OBS (mixta 4/6/8 bits, affine g=64) | 1,85 GB | 0,034749 | 90,04% | 0,042642 | 89,80% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 3,41 GB de pesos; con overhead de ejecución y KV cache para 32K de contexto, la model card confirma encaje en equipos de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series). La model card enumera MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todos con contexto de 32K.
- GPU de consumo: no está pensado para GPUs NVIDIA/AMD; el formato MLX es específico de Apple Silicon. Para GPUs convencionales habría que recurrir a otras cuantizaciones del modelo base (GGUF, AWQ, etc.), no incluidas en esta publicación.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate` documentado en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit | 3,21B | 32K | 8-bit MLX (3,41 GB) | llama3.2 | Hugging Face (3 descargas) |
| Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit | 3,21B | 32K | 4-bit OBS MLX (1,85 GB) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 32K (modelo base) | BF16 sin cuantizar | llama3.2 | Hugging Face (oficial) |

La comparación con otras familias (Qwen2.5-3B, Phi-3.5-mini, Gemma-2-2B) no está disponible en la información proporcionada, por lo que no se incluyen datos de rendimiento frente a ellas.

## Limitaciones y advertencias

- Al ser una cuantización de 8 bits, introduce una divergencia mínima pero no nula respecto al BF16 (KL de 0,000925 en WikiText-2); para aplicaciones con requisitos estrictos de fidelidad conviene validar contra el modelo original.
- Hereda los sesgos y el riesgo de alucinación del Llama-3.2-3B-Instruct de Meta; un modelo de 3B tiene menor capacidad de razonamiento y mayor propensión a errores factuales que modelos mayores.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar sus términos antes de desplegar en producción.
- El formato MLX limita el uso a Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 convencionales sin reconvertir los pesos.
- La model card no detalla los idiomas soportados ni el comportamiento multilingüe de esta cuantización concreta.
- No se documentan capacidades de tool calling ni de agentes; no deben asumirse sin evaluación previa.
- El repo tiene un volumen de descargas muy bajo (3) y ninguna validación comunitaria (0 likes), por lo que conviene verificar la integridad de los pesos y reproducir las métricas de fidelidad antes de usarlo en entornos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Variante de 4 bits del mismo autor: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
