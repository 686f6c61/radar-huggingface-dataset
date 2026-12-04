# Wolkyen/Pluto-Decide

## Resumen

Pluto Decide es un modelo de clasificación y decisión desarrollado por Wolkyen, afinado a partir de LiquidAI/LFM3-1.7B. Su propósito es resolver tareas de selección estructurada entre 2 y 5 opciones, decisiones booleanas y puntuaciones ordenadas, devolviendo la respuesta en una sola pasada forward mediante la lectura calibrada de los logits correspondientes a los códigos A–E. Está pensado como un componente de bajo coste para pipelines de enrutamiento, clasificación y agentes que necesitan una decisión rápida y determinista.

El modelo conserva la arquitectura del LFM3 de Liquid AI (1.728 millones de parámetros) y se distribuye como checkpoint BF16 en safetensors con la clase Lfm3ForCausalLM, junto con una configuración de decisión embebida (decision_config.json), plantilla ChatML y prompt de sistema integrado. Soporta el protocolo pplx-decider con prompts estructurados de tipo State/Question/Options y permite leer probabilidades calibradas directamente de los logits o generar una única letra de respuesta de forma greedy.

Su relevancia práctica radica en el binomio tamaño-rendimiento: con menos de 4 GB de VRAM en BF16 y menos de 1,2 GB en sus variantes GGUF más pequeñas, alcanza una precisión global del 87,65% en decisiones de 2 a 5 opciones y una invariancia al orden de opciones del 94,80%, lo que lo hace desplegable en GPU de consumo y en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LFM3, clase Lfm3ForCausalLM) |
| Parámetros totales | 1.728.801.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, F16, NVFP4, Q8_0, Q4_K_M, Q4_0, IQ3_M, IQ3_XS, IQ2_XS, IQ1_M |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | safetensors (BF16); GGUF en repositorios complementarios |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer decoder-only de 1.728 millones de parámetros, y se ha afinado como clasificador de decisiones. La model card no detalla el volumen de tokens ni la composición exacta del dataset de ajuste; sí describe el formato de interacción: prompts estructurados con secciones State, Question y Options (etiquetas A–E), una plantilla ChatML embebida con etiquetas think desactivadas por defecto y un prompt de sistema de decisión integrado.

La innovación principal es el mecanismo de lectura en una sola pasada: los códigos de respuesta A–E se mapean a los token IDs 41–45 y las probabilidades se extraen de los logits del siguiente token sobre ese subconjunto, con una temperatura de calibración de 2,27 especificada en decision_config.json. Esto permite obtener una distribución de probabilidad calibrada sin generación autoregresiva, o bien una respuesta determinista con max_new_tokens=1 y do_sample=False. El modelo soporta tareas de tipo choice (2–5 opciones), noul (probabilidad booleana) y score (2–5 niveles ordenados). No se documenta en la información disponible si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Clasificación y decisión estructurada entre 2 y 5 opciones mediante el protocolo pplx-decider.
- Tareas booleanas (noul) con salida de probabilidad calibrada.
- Puntuación ordenada (score) en 2 a 5 niveles.
- Lectura de probabilidades calibradas en una sola pasada forward sobre los logits de los códigos A–E.
- Generación determinista de una única letra de respuesta (greedy, max_new_tokens=1).
- Cumplimiento de formato del vocabulario completo del 100% en modo greedy sin enmascaramiento de logits.
- Invariancia al orden de las opciones (simetría del 94,80%).
- Soporte de plantilla ChatML con prompt de sistema de decisión embebido.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo recibe la consulta del usuario y un conjunto de 2 a 5 categorías o departamentos, y devuelve la etiqueta más probable con su probabilidad calibrada, lo que permite derivar al equipo adecuado o escalar a un humano cuando la confianza es baja.
- Clasificación de tickets de soporte: con la tarea score puede asignar niveles de prioridad (por ejemplo, baja, media, alta, crítica) de forma consistente y determinista, integrándose en un sistema de gestión de incidencias.
- Moderación y filtrado binario: usando la tarea noul, el modelo estima la probabilidad de que un contenido cumpla o no una política concreta, sirviendo como primera capa de filtrado antes de revisiones más costosas.
- Enrutamiento en pipelines de agentes: actúa como "decider" que elige la siguiente herramienta o acción entre un conjunto acotado de opciones, aprovechando la lectura en una sola pasada para minimizar latencia en bucles de decisión.
- Clasificación temática de documentos: con precisión del 100% en la categoría de clasificación de temas del benchmark de 120 preguntas (dbpedia_14), es adecuado para etiquetar artículos, correos o registros en categorías predefinidas.
- Evaluación de respuestas en QA: dado un enunciado y varias respuestas candidatas, selecciona la correcta, con un rendimiento medido del 80–85% en conjuntos de sentido común y ciencia (CommonsenseQA y ARC-Challenge) según la variante.
- Despliegue en dispositivos con recursos limitados: las variantes Flash GGUF (0,49–0,76 GB) permiten ejecutar el modelo en CPU o GPU de gama baja para decisiones locales de baja latencia.

## Benchmarks y rendimiento

Evaluación de decisión en BF16 safetensors (2–5 opciones):

| Métrica | Resultado |
|---|---|
| Precisión global 2–5 opciones | 87,65% |
| Invariancia al orden de opciones (simetría) | 94,80% |
| Desviación absoluta media en empates a 2 opciones (\|P(A) − 0,50\|) | 0,0069 (máximo 0,0412) |
| Cumplimiento de formato con vocabulario completo (greedy) | 100,00% |

Benchmark multi-tema de 120 preguntas (3 temas × 4 recuentos de opciones × 10 preguntas; seed=42):

| Variante | Global (120) | Commonsense (40) | Science QA (40) | Topic Class. (40) | 2/3/4/5 opciones (%) | pp512 RTX 3060 (tok/s) | tg128 RTX 3060 (tok/s) |
|---|---|---|---|---|---|---|---|
| BF16 Safetensors | 85,00% | 80,00% | 80,00% | 95,00% | 80,0 / 86,7 / 83,3 / 90,0 | — | — |
| BF16 GGUF | 83,33% | 75,00% | 80,00% | 95,00% | 76,7 / 86,7 / 83,3 / 86,7 | 5858,30 | 89,49 |
| F16 GGUF | 82,50% | 75,00% | 80,00% | 92,50% | 73,3 / 86,7 / 83,3 / 86,7 | 8159,21 | 90,06 |
| Q8_0 GGUF | 87,50% | 77,50% | 85,00% | 100,00% | 93,3 / 90,0 / 80,0 / 86,7 | 9070,97 | 153,96 |
| Q4_K_M GGUF | 87,50% | 77,50% | 85,00% | 100,00% | 93,3 / 93,3 / 80,0 / 83,3 | 8271,76 | 222,59 |
| Q4_0 GGUF | 87,50% | 80,00% | 82,50% | 100,00% | 96,7 / 90,0 / 80,0 / 83,3 | 8518,36 | 241,67 |
| NVFP4 GGUF | 80,00% | 75,00% | 72,50% | 92,50% | 73,3 / 83,3 / 80,0 / 83,3 | 6425,91 | 157,81 |
| IQ3_M GGUF | 87,50% | 85,00% | 77,50% | 100,00% | 93,3 / 93,3 / 86,7 / 76,7 | 7959,34 | 202,70 |
| IQ3_XS GGUF | 89,17% | 87,50% | 80,00% | 100,00% | 96,7 / 93,3 / 86,7 / 80,0 | 8093,95 | 204,35 |
| Flash_IQ3_XS GGUF | 87,50% | 87,50% | 75,00% | 100,00% | 96,7 / 93,3 / 86,7 / 73,3 | 8181,23 | 212,72 |
| Flash_IQ2_XS GGUF | 76,67% | 67,50% | 62,50% | 100,00% | 83,3 / 76,7 / 83,3 / 63,3 | 6961,58 | 200,67 |
| Flash_IQ1_M GGUF | 59,17% | 55,00% | 37,50% | 85,00% | 66,7 / 66,7 / 56,7 / 46,7 | 6902,32 | 237,75 |

Las velocidades se midieron con llama-bench en una NVIDIA GeForce RTX 3060 (12 GB) con -ngl 99, -fa on, caché KV q8_0 y 3 repeticiones.

## Requisitos de hardware

- VRAM mínima en BF16 safetensors: aproximadamente 4,0 GB (pesos de 3,46 GB más unos 0,5 GB de caché KV y buffers).
- VRAM mínima en GGUF (BF16, F16, NVFP4, Q8_0–IQ3_XS): entre 1,2 GB y 4,0 GB según la cuantización.
- VRAM mínima en Flash GGUF (IQ3_XS–IQ1_M): entre 0,9 GB y 1,1 GB.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más para BF16; las variantes Flash caben en GPUs de 1 GB o incluso en CPU.
- GPUs recomendadas: RTX 3060 12 GB (medida de referencia), RTX 4090, A100 o H100 para despliegues de mayor concurrencia; en consumer basta una RTX 3060, RTX 4060 o superior.
- Opciones de despliegue: transformers (Lfm3ForCausalLM con custom_code), llama.cpp y Ollama para GGUF, y servidores compatibles con endpoints.
- Rendimiento medido en RTX 3060: prefill pp512 de 5.858–9.071 tok/s y generación tg128 de 89–242 tok/s según la variante GGUF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pluto Decide (Wolkyen) | 1,73 B | no disponible | Clasificación/decisión estructurada (2–5 opciones) | lfm1.0 | Hugging Face (safetensors + GGUF) |
| LiquidAI/LFM3-1.7B | 1,73 B | no disponible | Modelo base de propósito general | lfm1.0 | Hugging Face |
| Modelos de clasificación tipo BERT-base | ~110 M | 512 tokens | Clasificación de texto clásica | variable | Hugging Face |

La comparación con clasificadores BERT no es directa: Pluto Decide opera sobre prompts conversacionales con múltiples opciones y devuelve distribuciones calibradas, mientras que un BERT-base requiere cabezas específicas por tarea. No se dispone de datos de benchmarks de terceros para una comparación homogénea.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; su uso en castellano u otros idiomas no está validado.
- Solo admite entre 2 y 5 opciones (códigos A–E); fuera de ese rango el comportamiento no está garantizado.
- La licencia lfm1.0 impone restricciones que deben revisarse antes de un uso comercial; la model card la etiqueta como "other".
- Riesgo de alucinación y de calibración deficiente en dominios alejados de los datos de evaluación (sentido común, ciencia y clasificación temática).
- La cuantización agresiva degrada la precisión: Flash_IQ1_M cae al 59,17% global y al 37,50% en Science QA.
- La invariancia al orden de opciones es alta pero no perfecta (94,80%), por lo que el orden de presentación puede afectar ligeramente al resultado.
- No se documentan la longitud de contexto, la composición del dataset de entrenamiento ni las etapas de alineamiento, lo que limita la evaluación de riesgos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Wolkyen/Pluto-Decide
- GGUF principales: https://huggingface.co/Wolkyen/Pluto-Decide-GGUF
- Flash GGUF: https://huggingface.co/Wolkyen/Pluto-Decide-Flash-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Sitio del autor: https://wolkyen.grok.me
