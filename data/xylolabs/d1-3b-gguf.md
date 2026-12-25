# Xylolabs/d1-3B-GGUF

## Resumen

d1-3B-GGUF es la versión cuantizada en formato GGUF del modelo LiquidAI/d1-3B, una cuantización con calibración imatrix publicada por Xylolabs. El modelo original es un "decision model" de 3,12 mil millones de parámetros desarrollado por Liquid AI sobre la base de LFM2.5-VL-3B, un modelo visión-lenguaje de propósito general. Su función no es generar texto conversacional, sino recibir un estado (texto, JSON, imágenes o una combinación) junto a un conjunto de preguntas y devolver respuestas tipadas y calibradas en un único paso hacia delante, sin emitir tokens de salida.

La relevancia de esta ficha reside en dos factores. En primer lugar, la cuantización GGUF permite ejecutar un modelo multimodal de 3B en hardware de consumo mediante llama.cpp, con tamaños de archivo desde 1,37 GB (Q3_K_M) hasta 2,87 GB (Q8_0), más un proyector de visión de 0,58 GB. En segundo lugar, el modelo está especializado en tareas de decisión (enrutamiento, moderación, clasificación, reranking) a latencias muy bajas: la model card reporta 8 ms por decisión en una NVIDIA RTX 4090 y 30 ms en un Apple M5 Pro.

La cuantización incluye una tabla de fidelidad medida frente a BF16 (divergencia KL y acuerdo Top-1), lo que permite elegir el compromiso entre tamaño y precisión de forma informada. La licencia es LFM Open License v1.0, de tipo "other", por lo que las condiciones de uso comercial deben consultarse en el archivo LICENSE del repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo multimodal basado en LFM2.5-VL-3B con codificador de visión SigLIP2 NaFlex (400M) |
| Parametros totales | 3,12B (2.697.198.592 según metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M; proyector de visión mmproj Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licencia "other") |
| Formato de pesos | GGUF (quantizado con imatrix) |
| Tamano del repositorio | 17,3 GB |
| Vocabulario | 128.000 tokens |
| Modelo base | LiquidAI/d1-3B (relación: quantized) |

## Arquitectura y entrenamiento

El modelo base d1-3B es un modelo de decisión multimodal construido sobre LFM2.5-VL-3B (3,1B parámetros), un modelo visión-lenguaje de propósito general. d1-3B se ha post-entrenado específicamente para producir decisiones calibradas en una sola pasada: en lugar de generar texto token a token, devuelve respuestas tipadas (sí/no, elección entre opciones nombradas, valoraciones numéricas) con cero tokens de salida. Incorpora un codificador de visión SigLIP2 NaFlex de 400M de parámetros, lo que le permite procesar imágenes y texto dentro del mismo "estado" de entrada.

La cuantización ha sido realizada por Xylolabs con calibración imatrix y evaluada frente al modelo BF16 en WikiText-2, conversación y texto reservado. Los detalles del conjunto de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card referencia el paper arXiv:2511.23404, que presumiblemente documenta el método, pero su contenido no se incluye en los datos disponibles.

## Capacidades

- Decisión en una sola pasada: recibe un estado (texto, JSON, imágenes o mezcla) y un conjunto de preguntas, y devuelve respuestas calibradas y tipadas sin generar tokens de salida.
- Preguntas de tipo sí/no, elección entre opciones nombradas y valoraciones numéricas.
- Procesamiento multimodal: imágenes y texto combinados en la misma entrada mediante el codificador SigLIP2 NaFlex.
- Puntuación en 11 benchmarks públicos de imagen con un resultado de 74,1 (frente a 73,9 de LFM2.5-VL-3B).
- Latencias bajas: 8 ms por decisión en NVIDIA RTX 4090, 9 ms en AMD MI325X y 30 ms en Apple M5 Pro.
- No es un modelo conversacional: no escribe texto ni mantiene diálogos multi-turno.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible como capacidades declaradas; el modelo está orientado a decisiones puntuales dentro de pipelines.

## Casos de uso

- Enrutamiento y triaje de peticiones: dado un mensaje de usuario y una lista de categorías o destinos, el modelo elige la opción correcta en una sola pasada, lo que permite construir routers de bajo coste con latencias de milisegundos.
- Moderación de contenido: clasificación sí/no o por categorías de riesgo sobre texto e imágenes, adecuada como primera capa de filtrado antes de un modelo generativo más costoso.
- Clasificación de intención y tema: con 32.768 tokens de contexto, puede clasificar documentos largos o conversaciones completas sin trocear la entrada.
- Verificación de extracciones: comprobar si los campos extraídos por un pipeline de parsing (JSON) coinciden con el contenido de la fuente, usando el estado combinado de datos estructurados y texto original.
- Reranking de resultados de búsqueda: puntuar pares consulta-documento con valoraciones calibradas para reordenar candidatos en un pipeline RAG.
- LLM-as-a-judge para evaluación: puntuar respuestas de otros modelos según criterios predefinidos, aprovechando la calibración de las salidas y el bajo coste por evaluación.
- Guardrails de agentes: validar en cada paso si una acción propuesta por un agente es aceptable (sí/no) antes de ejecutarla, con la latencia necesaria para no penalizar el bucle del agente.
- Inspección visual: evaluar imágenes (cumplimiento de requisitos, presencia de objetos, calidad) combinando el codificador SigLIP2 con preguntas tipadas.

## Benchmarks y rendimiento

La model card del repositorio GGUF publica una tabla de fidelidad de la cuantización frente a BF16, medida en GPU NVIDIA con llama.cpp (b13270, `-ngl 99`). No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 2,87 GB | 0,00159 | 0,00054 | 0,00140 | 0,00118 | 98,31% |
| Q6_K | 2,22 GB | 0,00565 | 0,00218 | 0,00636 | 0,00473 | 96,52% |
| Q5_K_M | 1,94 GB | 0,01561 | 0,00537 | 0,01271 | 0,01123 | 94,74% |
| Q5_K_S | 1,90 GB | 0,01729 | 0,00584 | 0,01324 | 0,01212 | 94,44% |
| Q4_K_M | 1,67 GB | 0,05071 | 0,01779 | 0,04180 | 0,03676 | 90,38% |
| Q4_K_S | 1,60 GB | 0,05154 | 0,01921 | 0,04227 | 0,03767 | 90,17% |
| IQ4_NL | 1,59 GB | 0,06502 | 0,02402 | 0,05290 | 0,04731 | 89,26% |
| IQ4_XS | 1,52 GB | 0,06747 | 0,02492 | 0,05421 | 0,04887 | 89,25% |
| Q3_K_M | 1,37 GB | 0,14985 | 0,05906 | 0,12217 | 0,11036 | 83,75% |

Datos del modelo base declarados en la model card: Decision Index 0.2.1 de 48,57 (el mejor modelo de decisión por debajo de 10B según el autor, por delante de Decider 35B-A3B con 47,11) y 74,1 en 11 benchmarks públicos de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 2 GB para Q3_K_M (1,37 GB de pesos + 0,58 GB de proyector + caché KV) hasta unos 3,5-4 GB para Q8_0 (2,87 GB + 0,58 GB + contexto). Los tamaños de archivo son datos publicados; la VRAM total es una estimación a partir de ellos.
- GPU recomendadas: el autor reporta 8 ms por decisión en NVIDIA RTX 4090 y 9 ms en AMD MI325X. Cualquier GPU consumer con 4 GB o más de VRAM puede ejecutar las cuantizaciones Q4 y superiores.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, y también en Apple Silicon (30 ms por decisión en M5 Pro según el autor).
- Opciones de despliegue: llama.cpp, en concreto `llama-mtmd-cli` con el archivo `mmproj-d1-3B-Q8_0.gguf` para entrada de imagen; compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`). Otras opciones como vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: 8 ms por decisión en RTX 4090, 9 ms en MI325X, 30 ms en Apple M5 Pro (datos del autor para el modelo base). El rendimiento en la versión cuantizada no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| d1-3B (GGUF, este) | 3,12B | 32.768 | Texto + imagen | LFM Open License v1.0 | Decision Index 48,57 según el autor |
| Decider 35B-A3B | 35B totales (A3B) | No disponible | No disponible | No disponible | Decision Index 47,11 según la model card de d1-3B |
| LFM2.5-VL-3B | 3,1B | No disponible | Texto + imagen | No disponible | Modelo base; 73,9 en benchmarks de imagen frente a 74,1 de d1-3B |

No hay más datos de comparativas en la información proporcionada; los valores de Decider y LFM2.5-VL-3B proceden de la propia model card de d1-3B.

## Limitaciones y advertencias

- El modelo no es conversacional y no genera texto: no debe usarse para chat, redacción ni generación abierta.
- Riesgo de alucinación en las respuestas tipadas: la calibración declarada no elimina errores de clasificación; en Q4_K_M el acuerdo Top-1 con BF16 baja al 90,38% y en Q3_K_M al 83,75%.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M) están indicadas por el autor para entornos con memoria limitada, con pérdida de precisión apreciable (KL media de 0,0489 y 0,1104 respectivamente).
- Idiomas soportados: no disponibles en la información; no se puede asumir cobertura multilingüe fiable.
- Licencia LFM Open License v1.0 de tipo "other": las restricciones para uso comercial no están detalladas en la información disponible y deben consultarse en LICENSE y NOTICE del repositorio.
- El repositorio tiene un tamaño de 17,3 GB por incluir todas las variantes de cuantización; el despliegue solo requiere descargar el archivo elegido y el proyector de visión.
- La model card del modelo base incluye etiquetas think y requiere `trust_remote_code=True` en transformers para cargar el modelo original; la versión GGUF se ejecuta con llama.cpp.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/d1-3B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Modelo base de partida: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Paper referenciado (arXiv:2511.23404): https://arxiv.org/abs/2511.23404
- Blog de Liquid AI sobre d1: https://www.liquid.ai/blog/open-d1
- Demos (Open d1 Arcade): https://huggingface.co/spaces/LiquidAI/system-one-arcade
- Playground: https://playground.liquid.ai/
- Documentación: https://docs.liquid.ai/lfm/getting-started/welcome
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Tabla de benchmarks del repo: https://huggingface.co/Xylolabs/d1-3B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
