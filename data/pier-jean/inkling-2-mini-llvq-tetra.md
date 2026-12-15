# Pier-Jean/Inkling-2-Mini-LLVQ-Tetra

## Resumen

Inkling-2-Mini-LLVQ-Tetra es una cuantización de 2 bits del modelo Inkling 2 Mini de Thinking Machines, un mixture of experts (MoE) de 26.400 millones de parámetros totales. El autor, Pier-Jean, aplica una técnica propia denominada LLVQ (Leech-lattice vector quantization) que almacena los expertos como códigos de retículo de Leech de 48 bits por bloque de 24 pesos, logrando 2,47 bits por parámetro y un peso de 8,15 GB (8,78 GB con la cabeza de borrador del bucle especulativo). Los pesos permanecen comprimidos en la GPU: un kernel CUDA los decodifica y multiplica al vuelo sin materializarlos en memoria.

El modelo se sirve con un runtime propio en Rust con soporte CUDA (llvq-tetra), que expone una API compatible con OpenAI y con Ollama, incluyendo tool calling. La decodificación especulativa, activa desde la release v0.1.6 sobre LLVQ_S, alcanza entre 45,85 y 85,03 tokens por segundo en modo greedy sobre una NVIDIA L4, frente a 36,05-40,47 del bucle simple. Es relevante porque demuestra que un MoE de 26B puede ejecutarse en tarjetas consumer de la generación RTX 40 o superior con una huella de menos de 9 GB, algo fuera del alcance de las cuantizaciones convencionales de 4 bits.

Se trata de una preview solo de texto (la torre de visión no está incluida), con licencia Apache 2.0 y soporte únicamente de inglés. No hubo entrenamiento: los códigos de cuantización provienen de una búsqueda ponderada por Hessiano sobre texto de calibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), transformer, cuantizado con LLVQ (Leech-lattice vector quantization) |
| Parametros totales | 26.400 millones (26,4B); 683 millones fuera de los expertos en 16 bits |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se probó una prompt de 8.791 tokens) |
| Tipos de cuantizacion | 2 bits (2,47 bits por parámetro, bloques de 24 pesos en 48 bits); variantes LLVQ_XXS, XS, S (y M a XXL en preparación) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors para parámetros no-expertos) más ficheros propios en `layers/` y `tables/` que el Hub no lee; runtime llvq |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts de 26,4B parámetros con 3.072 expertos. La cuantización LLVQ codifica cada bloque de 24 pesos en un código de retículo de Leech de 48 bits, lo que da 2 bits por peso efectivos (2,47 bits por parámetro contando tablas y parámetros no-expertos). Los 683 millones de parámetros fuera de los expertos (tablas de entrada/salida, capas de atención, etc.) se conservan en 16 bits en `model.safetensors`. Los expertos se almacenan en ficheros separados que el motor lee directamente, y un kernel CUDA decodifica y multiplica sin escribir nunca los pesos en formato completo.

No se realizó entrenamiento adicional: los códigos de cuantización se obtuvieron mediante una búsqueda ponderada por Hessiano sobre texto de calibración. El repositorio incluye además una cabeza de borrador (`mtp.safetensors`, 0,64 GB) para decodificación especulativa, que no forma parte del modelo. La arquitectura concreta del base (número de capas, dimensión, mecanismo de atención, si hay attention lineal u otras innovaciones) no está detallada en la información disponible. El modelo base es `thinkingmachines/Inkling-2-Mini`, y la model card menciona que el modelo escribe un bloque de razonamiento antes de responder (etiquetas think) incluso con el esfuerzo de razonamiento mínimo.

## Capacidades

- Generación de texto en inglés con modo de razonamiento previo a la respuesta (etiquetas think).
- Tool calling / function calling mediante la API compatible con OpenAI y la ruta compatible con Ollama de `llvq serve`.
- Razonamiento multi-paso y uso como agente, según los tags del modelo (tool-calling, agentes).
- Cuantización de 2 bits con decodificación en kernel CUDA, sin materializar los pesos en memoria.
- Decodificación especulativa con cabeza de borrador (LLVQ_S, release v0.1.6), con respuestas idénticas al bucle simple en modo greedy.
- Solo texto: la torre de visión del modelo base no está incluida en este repositorio.
- Multilingüe: no, únicamente inglés.

## Casos de uso

- Asistente de código en local: el modelo cabe en 8,78 GB y se sirve con API compatible con OpenAI, por lo que puede integrarse en editores o pipelines de CI/CD que ya consuman esa interfaz, con tool calling para ejecutar comandos o consultar repositorios.
- Agentes autónomos con tool calling: `llvq serve` expone rutas OpenAI y Ollama con soporte de llamadas a funciones, adecuado para orquestadores que necesiten un modelo local de 26B con razonamiento previo.
- Despliegue en tarjetas consumer: al requerir una RTX 40 o superior y menos de 9 GB de descarga, permite ejecutar un MoE de 26,4B en estaciones de trabajo con una sola GPU consumer, sin depender de la nube.
- Evaluación de cuantización de bajo bit: útil para investigadores que quieran medir el impacto de 2,47 bits por parámetro frente al modelo nativo (5,92 bits por parámetro, 19,53 GB) en tareas de razonamiento y generación.
- Servicio de chat con streaming: el runtime soporta streaming y una prompt de 8.791 tokens fue validada, lo que permite conversaciones multi-turno con contexto largo en local.
- Prototipado de decodificación especulativa: la cabeza de borrador incluida y el bucle especulativo permiten estudiar el rendimiento de la decodificación especulativa en GPUs de gama media (45,85-85,03 tok/s en L4).
- Generación de texto en entornos sin CUDA toolkit ni compilador: el instalador descarga un binario precompilado, lo que simplifica el despliegue en máquinas limpias con driver 550 o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de velocidad de decodificación propias, medidas el 2026-12-14 en una NVIDIA L4, batch 1:

| Metrica | Valor |
|---|---|
| Decodificacion greedy, bucle especulativo (v0.1.6) | 45,85 - 85,03 tokens/s |
| Decodificacion greedy, bucle simple | 36,05 - 40,47 tokens/s |
| Prompt validada | 8.791 tokens |
| Equivalencia de respuestas | 6 respuestas greedy identicas entre bucle especulativo y simple |

No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 8,15 GB (8,78 GB con la cabeza de borrador de 0,64 GB); hay que sumar el espacio de activaciones y KV cache, no cuantificado en la información disponible.
- GPU recomendadas: NVIDIA RTX 40 o superior con driver 550 o superior; las mediciones se hicieron en una NVIDIA L4.
- Cabe en GPU consumer: sí, en tarjetas RTX 40 o posteriores con al menos ~9 GB libres para los pesos; la model card no detalla modelos concretos (p. ej. RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: runtime propio `llvq-tetra` (Rust + CUDA) con `llvq run inkling2:mini` y `llvq serve` (API compatible con OpenAI y con Ollama). No se mencionan vLLM, llama.cpp, Ollama nativo ni TGI.
- Latencia y throughput: 45,85-85,03 tok/s con decodificación especulativa y 36,05-40,47 tok/s con bucle simple en NVIDIA L4, batch 1, greedy.
- Requisitos de sistema: Linux, sin CUDA toolkit ni compilador (instalador con binario precompilado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LLVQ-Tetra (LLVQ_S) | 26,4B MoE, 2,47 bits/param | no disponible | 45,85-85,03 tok/s en L4 (especulativo) | Apache 2.0 | Hugging Face + runtime llvq |
| Inkling-2-Mini (nativo) | 26,4B MoE, 5,92 bits/param (19,53 GB) | no disponible | no disponible | no disponible en la informacion | Hugging Face (thinkingmachines) |
| Qwen3 4B / 8B / 14B LLVQ Tetra | 4B, 8B, 14B | no disponible | no disponible | no disponible en la informacion | Coleccion LLVQ Tetra - Qwen en Hugging Face |

No hay datos de benchmarks que permitan comparar calidad entre estas variantes; la comparación disponible es de tamaño, formato y velocidad de decodificación.

## Limitaciones y advertencias

- Es una preview: solo texto, sin torre de visión, y los ficheros están en el formato que lee el motor llvq actual, no en formatos estándar como GGUF.
- Solo inglés; no hay soporte multilingüe declarado.
- El modelo genera un bloque de razonamiento antes de responder incluso con el esfuerzo mínimo, por lo que respuestas con un límite de tokens bajo pueden quedar consumidas por el razonamiento.
- La cuantización de 2 bits introduce degradación respecto al modelo nativo (5,92 bits/param); las variantes XS y XXS están "un poco más lejos del nativo" según el autor. No hay benchmarks publicados que cuantifiquen esa pérdida.
- Las variantes LLVQ_M a LLVQ_XXL (9-17 GB) están anunciadas como "coming soon" y el runtime las rechaza por nombre desde la release v0.1.5.
- Requiere Linux y GPU NVIDIA RTX 40 o superior con driver 550+; no hay soporte para otras plataformas.
- Las cifras del badge del Hub (0,7B parámetros en F32/BF16) solo cuentan `model.safetensors`; el resto de parámetros está en formatos que el Hub no lee.
- Riesgo de alucinación y sesgos: no hay información específica publicada en la model card.
- Licencia Apache 2.0: permite uso comercial, pero el runtime y el formato propietario condicionan el despliegue.
- El repositorio se llamaba `Pier-Jean/Inkling-2-Mini-LLVQ-Tetra` hasta el 2026-12-07; la redirección antigua sigue activa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante LLVQ_XS: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XS
- Variante LLVQ_XXS: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XXS
- Coleccion LLVQ Tetra - Qwen: https://huggingface.co/collections/Pier-Jean/llvq-tetra-qwen
- Runtime llvq-tetra: https://github.com/pjmalandrino/llvq-tetra
- Instalador: https://github.com/pjmalandrino/llvq-tetra/releases/latest/download/install.sh
- Articulos referenciados en los tags: arxiv:2603.11021 y arxiv:2609.35465
