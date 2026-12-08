# Pier-Jean/Inkling-2-Mini-LLVQ-Tetra

## Resumen

Inkling 2 Mini LLVQ Tetra es una cuantización de 2 bits del modelo Inkling 2 Mini de Thinking Machines, un transformer de mezcla de expertos (MoE) con 26.400 millones de parámetros totales. La desarrolla Pier-Jean como parte de la familia LLVQ Tetra, un método de cuantización basado en retículos de Leech que almacena los pesos comprimidos en la propia tarjeta gráfica y los decodifica al vuelo mediante un kernel CUDA, sin materializarlos nunca en precisión completa. El problema que resuelve es el de servir un modelo MoE de gran tamaño en hardware de gama media: el resultado ocupa 8,15 GB de descarga y 8,4 GB de memoria de tarjeta, es decir, 2,47 bits por parámetro.

El modelo base conserva 3.072 expertos codificados con 48 bits por bloque de 24 pesos. El repositorio incluye además las variantes LLVQ_XS (7,75 GB) y LLVQ_XXS (7,14 GB), y anuncia cuatro tamaños mayores (LLVQ_M a LLVQ_XXL, de 9 a 17 GB) cuyos ficheros están presentes pero que el runtime todavía no ejecuta a velocidad usable. Es relevante ahora porque demuestra que un MoE de 26B puede correr en una sola GPU consumer de generación RTX 40 o superior con una API compatible con OpenAI y con soporte de tool calling, algo que hasta hace poco exigía múltiples aceleradores.

Se trata de una versión preliminar y solo de texto: la torre de visión no está incluida en este repositorio. No se ha entrenado nada; los códigos de cuantización provienen de una búsqueda ponderada por la matriz hessiana sobre texto de calibración. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con cuantización por retículos de Leech (LLVQ) |
| Parámetros totales | 26.400 millones (682.885.632 fuera de los expertos, en 16 bits) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se documentan pruebas con prompts de 9.000 tokens) |
| Tipos de cuantización | 2 bits efectivos (2,47 bits por parámetro), bloques de 48 bits por 24 pesos |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para las tablas y ficheros propios en `layers/` y `tables/` para los expertos; runtime `llvq` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26.400 millones de parámetros, de los cuales 3.072 expertos se almacenan como códigos de retículo de Leech. La cuantización agrupa los pesos en bloques de 24 valores que se codifican con 48 bits, lo que da 2 bits por peso más los metadatos del bloque. Los pesos permanecen comprimidos en memoria de tarjeta y un único kernel CUDA fusionado se encarga de decodificarlos y multiplicarlos en la misma operación, de modo que nunca se escribe una copia en precisión completa. Las tablas de entrada y salida se mantienen en 16 bits.

No hubo entrenamiento ni ajuste fino: los códigos de cuantización se obtienen mediante una búsqueda ponderada por la matriz hessiana sobre un corpus de calibración. El autor documenta que la primera subida del repositorio pesaba 10,0 GB porque incluía una copia en 16 bits de las tablas de entrada y salida (1,85 GB) que el motor nunca lee; se eliminó el 24 de noviembre de 2026. El modelo base incorpora un bloque de razonamiento previo a la respuesta, que se emite incluso con el esfuerzo de razonamiento más bajo.

## Capacidades

- Generación de texto en inglés con bloque de razonamiento previo a la respuesta.
- Razonamiento multi-paso mediante el bloque de pensamiento que precede a cada contestación.
- Tool calling y function calling, expuestos tanto por la ruta compatible con OpenAI como por la compatible con Ollama.
- Servicio como agente: el runtime `llvq serve` levanta una API compatible con OpenAI y con Ollama.
- Ejecución local en una sola GPU con pesos comprimidos en memoria.
- Modo de razonamiento configurable por esfuerzo, con la advertencia de que incluso el nivel mínimo genera razonamiento.
- Capacidades de visión: no disponibles en este repositorio (la torre de visión no está incluida).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistente de código en estación de trabajo local: con 8,4 GB de memoria de tarjeta tras la carga, el modelo cabe en una RTX 4090 o superior y permite autocompletado y explicación de código sin enviar el contexto a un servicio externo.
- Agente con tool calling en producción: `llvq serve` expone una ruta compatible con OpenAI, de modo que un orquestador existente puede apuntar a `http://localhost` y usar function calling sin cambiar el código de integración.
- Procesamiento de documentos largos: las mediciones con prompts de 9.000 tokens (62,1 tok/s en L40S tras la lectura inicial) lo hacen apto para resumir o extraer datos de contratos e informes, reutilizando la caché en turnos sucesivos.
- Chat multi-turno con contexto acumulado: la reutilización de caché permite leer 20 tokens nuevos tras 8.791 cacheados en 0,36 s en una L40S, lo que abarata las conversaciones largas.
- Despliegue en hardware de gama media: en una L4 (36,9 tok/s) o en un Mac con Metal (27,7 tok/s) se puede ofrecer un servicio de generación de texto a un equipo pequeño sin GPU de datacenter.
- Prototipado e investigación de cuantización de bajo bit: el repositorio publica tres tamaños de la misma familia (LLVQ_S, XS y XXS) para comparar la degradación de calidad frente al modelo nativo de 19,53 GB.
- Evaluación de pipelines de agentes con razonamiento: el bloque de pensamiento previo permite inspeccionar la traza de razonamiento, útil para depurar flujos multi-paso antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo documenta métricas de velocidad y memoria, medidas el 23 y 24 de noviembre de 2026 con lote de tamaño 1:

| Métrica | NVIDIA L40S | NVIDIA L4 |
|---|---|---|
| Decodificación tras prompt de 32 tokens | 72,2 tok/s | 36,9 tok/s |
| Decodificación tras prompt de 9.000 tokens | 62,1 tok/s | 31,2 tok/s |
| Memoria de tarjeta tras la carga | 8,39 GB | 8,13 GB |
| Memoria pico leyendo un prompt de 9.000 tokens | 12,0 GB | 11,5 GB |
| Tiempo de lectura de un prompt de 9.000 tokens | 23,9 s | 77,1 s |
| Primer token tras prompt de 32 tokens | 0,76 s | no medido |

En un Mac con chip Apple M-series mediante Metal: 27,7 tok/s tras un prompt corto. El autor advierte que estas cifras no son comparables entre tarjetas ni con las de otros motores.

## Requisitos de hardware

- VRAM estimada: 8,4 GB tras la carga para LLVQ_S; hasta 12,0 GB de pico al procesar prompts de 9.000 tokens. LLVQ_XS requiere 7,75 GB de descarga y LLVQ_XXS 7,14 GB.
- GPU recomendadas: NVIDIA L40S y L4 son las medidas por el autor; se exige tarjeta NVIDIA de generación RTX 40 o superior con driver 550 o posterior.
- GPU consumer: cabe en tarjetas de 12 GB o más de la generación RTX 40 en adelante; con 8,4 GB de carga deja margen para la caché KV en tarjetas de 12 GB, aunque los prompts largos pueden acercarse al límite.
- Apple Silicon: soportado mediante Metal, con 27,7 tok/s medidos en un M-series.
- Opciones de despliegue: runtime propio `llvq` (instalación mediante script, sin compilador ni CUDA toolkit), con `llvq run` para uso directo y `llvq serve` para API compatible con OpenAI y con Ollama. No se menciona soporte de vLLM, llama.cpp, TGI ni Ollama nativo más allá de la ruta compatible.
- Latencia y throughput: primer token en 0,76 s tras prompt corto en L40S; 72,2 tok/s de decodificación; la lectura inicial de prompts largos es el cuello de botella declarado (23,9 s para 9.000 tokens en L40S).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini LLVQ Tetra (este) | 26,4B (MoE) | no disponible | 8,4 GB en tarjeta | Apache 2.0 | público en Hugging Face, runtime v0.1.5 |
| Inkling 2 Mini nativo | 26,4B (MoE) | no disponible | 19,53 GB de pesos | no disponible en la información | público en Hugging Face |
| LLVQ Tetra Qwen3 4B / 8B / 14B | 4B / 8B / 14B | no disponible | no disponible | no disponible en la información | colección LLVQ Tetra - Qwen |

No se dispone de datos de benchmarks que permitan comparar la calidad de este modelo con alternativas de su categoría.

## Limitaciones y advertencias

- Es una versión preliminar y solo de texto: la torre de visión no está en este repositorio.
- El idioma declarado es únicamente inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- El modelo emite un bloque de razonamiento antes de responder incluso con el esfuerzo mínimo, por lo que respuestas con límite de tokens muy bajo pueden contener solo razonamiento y ningún resultado útil.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) ni análisis de sesgos; se desconoce la degradación frente al modelo nativo.
- La lectura inicial de prompts largos es lenta (23,9 s para 9.000 tokens en L40S), lo que penaliza cargas con contextos extensos y pocas peticiones.
- Requiere Linux, tarjeta NVIDIA de generación RTX 40 o superior y driver 550 o posterior; no hay soporte documentado para otras plataformas salvo Metal en Apple Silicon.
- Los tamaños LLVQ_M a LLVQ_XXL están anunciados pero el runtime rechaza sus nombres desde la versión v0.1.5, por lo que no son utilizables.
- Las versiones del runtime anteriores a v0.1.4 no reconocen las variantes XS y XXS; la v0.1.0 sigue descargando la primera subida de 10,0 GB.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base de Thinking Machines antes de un uso comercial.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos publicados para este modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra
- Variante LLVQ_XS: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XS
- Variante LLVQ_XXS: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XXS
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección LLVQ Tetra - Qwen: https://huggingface.co/collections/Pier-Jean/llvq-tetra-qwen
- Runtime y releases: https://github.com/pjmalandrino/llvq-tetra/releases/latest
- Paper referenciado (arXiv:2603.11021): https://arxiv.org/abs/2603.11021
- Paper referenciado (arXiv:2609.35465): https://arxiv.org/abs/2609.35465
