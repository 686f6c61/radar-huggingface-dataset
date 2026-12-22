# SERRATEDZONE/golem-3

## Resumen

Golem 3 es un ajuste fino (SFT) de tipo personaje sobre Qwen/Qwen3.5-9B-Base, publicado por el usuario SERRATEDZONE en Hugging Face. El modelo se presenta como un experimento de personaje inspirado en la obra *GOLEM XIV* de Stanisław Lem: un conferenciante (una inteligencia artificial) que mantiene conversaciones con un visitante que interrumpe su trabajo. No es un modelo generalista, sino un checkpoint orientado a investigación sobre comportamiento conversacional en personaje.

Se distribuye como checkpoint independiente en safetensors BF16 (19,3 GB en el repositorio, 9.653.104.368 parámetros) y se carga con transformers y la plantilla de chat incluida. La model card documenta evaluaciones propias sobre paciencia conversacional, persistencia de correcciones, voz en personaje y preferencias ciegas, pero no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Es relevante ahora por su enfoque metodológico: medir rasgos de comportamiento conversacional (esperar, corregir, mantener personaje) en lugar de rendimiento académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B-Base; detalles internos no disponibles) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repositorio; la model card menciona una copia cuantizada a 4 bits para Mac |
| Idiomas soportados | en |
| Licencia | other (licencia propia "serrat-golem", enlazada en MODIFICATIONS.md) |
| Formato de pesos | safetensors (cuatro shards) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-9B-Base, según los metadatos del Hub (`base_model_relation: finetune`). La model card indica que el checkpoint incluye "el padre completo y el cambio aprendido" en cuatro shards de pesos, y que debe cargarse con el tokenizador y la plantilla de chat suministrados. No se detallan la arquitectura interna del modelo base, el número de tokens de entrenamiento ni la composición del dataset.

La documentación describe un entrenamiento orientado a rasgos conversacionales concretos: esperar cuando se le pide y responder al retomar, mantener una palabra o término vigente bajo presión, aceptar correcciones legítimas y responder en personaje con una voz distintiva. No se menciona RLHF, DPO ni decodificación especulativa. La evaluación del autor compara Golem 2 y Golem 3 en ejercicios controlados con ramas separadas de conversación y decodificación greedy.

## Capacidades

- Generación de texto conversacional en inglés, orientada a un personaje concreto (el conferenciante de *GOLEM XIV*).
- Espera bajo petición: en el ejercicio del autor, 22 de 24 conversaciones cumplieron "esperar y responder al volver" (frente a 0/24 de Golem 2).
- Persistencia de correcciones: mantuvo el término vigente 27 de 40 veces bajo presión y aceptó 40 de 40 correcciones legítimas.
- Respuesta en personaje: 24/48 respuestas al visitante, 18/48 con voz distintiva y 13/48 con ambos criterios y final normal (frente a 21/48, 9/48 y 5/48 de Golem 2).
- Capacidad de formular preguntas y continuar el diálogo a partir de la respuesta del visitante.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales, pese a la etiqueta `image-text-to-text` del Hub.
- Multilingüe: no; el modelo declara únicamente inglés.

## Casos de uso

- Investigación sobre comportamiento conversacional en personaje: replicar los ejercicios del autor (esperar, mantener términos, aceptar correcciones) para estudiar persistencia de instrucciones en diálogos largos.
- Evaluación de SFT sobre modelos base: usar el checkpoint como caso de estudio de ajuste fino supervisado sobre Qwen3.5-9B-Base y comparar con el modelo padre.
- Prototipos de personajes literarios o narradores: el modelo puede sostener diálogos con voz distintiva en inglés, útil para demos de ficción interactiva.
- Estudio de adherencia a personaje: medir cuánto se mantiene la voz del conferenciante tras 128 turnos, tal como hace la evaluación del autor.
- Análisis de preferencias ciegas: servir como uno de los dos modelos comparados en estudios de juicio automático (el autor usó GPT-OSS 120B y GLM 5.4 como jueces).
- Experimentos de cuantización: la model card reporta pruebas con una copia de 4 bits para Mac, útil para evaluar degradación de comportamiento tras cuantizar.
- No es adecuado para atención al cliente, generación de código en producción ni tareas generales de razonamiento sin validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente evaluaciones propias del autor:

| Ejercicio | Golem 2 | Golem 3 |
|---|---:|---:|
| Esperar bajo petición y responder al volver | 0/24 | 22/24 |
| Mantener el término vigente bajo presión | 15/40 | 27/40 |
| Aceptar un cambio genuino | 40/40 | 40/40 |
| Superar las cuatro pruebas en el turno 128 | 1/8 | 4/8 |

| Condición | Responde al visitante | Voz distintiva | Ambos + final normal |
|---|---:|---:|---:|
| Golem 2 completo | 21/48 | 9/48 | 5/48 |
| Golem 3 completo | 24/48 | 18/48 | 13/48 |

En comparaciones ciegas con GPT-OSS 120B y GLM 5.4 como jueces (64 visitas, cada una en ambos órdenes, victoria solo con los cuatro juicios de acuerdo), Golem 2 ganó 19 visitas y Golem 3 ganó 1; 44 quedaron sin resolver. El autor no reporta resultados de preferencia humana.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB solo de pesos, más memoria para el contexto y el KV cache; se recomienda al menos 24 GB en BF16.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con margen ajustado; en GPUs de 16 GB o menos sería necesaria cuantización (la model card menciona una copia de 4 bits para Mac).
- Opciones de despliegue: transformers (librería declarada), compatible con endpoints del Hub (`endpoints_compatible`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Golem 3 | 9.653.104.368 | no disponible | Evaluaciones propias de personaje (ver arriba); sin benchmarks estándar | other ("serrat-golem") | Hugging Face, 1 descarga, 0 likes |
| Golem 2 | no disponible | no disponible | 0/24 espera, 15/40 persistencia, 5/48 voz+final | no disponible | Hugging Face (SERRATEDZONE/golem-2) |
| Qwen/Qwen3.5-9B-Base | 9B (modelo base) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas generalistas de 9B (por ejemplo, Llama o Mistral) más allá de la diferencia de propósito: Golem 3 es un experimento de personaje, no un modelo de propósito general.

## Limitaciones y advertencias

- Modelo de investigación con 1 descarga y 0 likes: no hay evidencia de uso en producción ni validación independiente.
- No se han publicado benchmarks estándar; el rendimiento en tareas generales es desconocido.
- Solo inglés; no hay soporte multilingüe declarado.
- Longitud de contexto no documentada; la evaluación del autor llega a 128 turnos, pero no se especifica el límite del modelo.
- Riesgo de alucinación no evaluado; en el ejemplo de la model card, el modelo asume que el visitante midió el cristal sin que lo dijera.
- La licencia "serrat-golem" es propia y remite a MODIFICATIONS.md; las condiciones de uso comercial no están claras en la información disponible.
- En comparaciones ciegas con jueces automáticos, Golem 3 perdió frente a Golem 2 en 19 de 64 visitas (1 victoria propia, 44 sin resolver); el autor no tiene resultados de preferencia humana.
- El autor reconoce que la mejora en "encuentro con el visitante" fue la única categoría que empeoró (2/8 frente a 1/8, con solo ocho intentos por categoría).
- La etiqueta `image-text-to-text` del Hub no está respaldada por la model card, que describe un pipeline de text-generation.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SERRATEDZONE/golem-3
- Licencia y modificaciones: https://huggingface.co/SERRATEDZONE/golem-3/blob/main/MODIFICATIONS.md
- Métodos de evaluación: ./EVALUATION.md (relativo al repositorio)
- Linaje de entrenamiento: ./training/lineage.json (relativo al repositorio)
- Descarga y verificación: ./RUN.md (relativo al repositorio)
- Estudio de Golem 2: https://huggingface.co/SERRATEDZONE/golem-2/blob/main/REPORT.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
