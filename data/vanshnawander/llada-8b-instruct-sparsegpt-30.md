# vanshnawander/LLaDA-8B-Instruct-SparseGPT-30

## Resumen

LLaDA-8B-Instruct-SparseGPT-30 es un checkpoint podado del modelo de difusion para lenguaje LLaDA-8B-Instruct, publicado por el usuario vanshnawander a partir de los pesos originales de GSAI-ML (GAIR/Shanghai Jiao Tong University). Se trata de un modelo de difusion basado en máscaras (masked diffusion) de 8.015 millones de parámetros, no de un transformer autorregresivo convencional, lo que lo sitúa en una categoría arquitectónicamente distinta de los LLM habituales.

El aporte concreto de esta versión es la aplicación de una poda estructurada del 30 % con el algoritmo SparseGPT y un patrón de dispersión 3:10: de cada grupo de 10 pesos, tres se conservan y siete se anulan. Esto reduce el número de operaciones densas y el tamaño efectivo del modelo, manteniendo los pesos en formato safetensors con código personalizado (`trust_remote_code=True`).

Su relevancia práctica es limitada pero útil como referencia experimental: demuestra que el algoritmo SparseGPT, diseñado para transformers autorregresivos, puede aplicarse a un modelo de difusión y que el checkpoint resultante sigue ejecutando una pasada forward tras recargarlo. No obstante, el autor reconoce que no se ha ejecutado una evaluación completa de benchmarks frente a los pesos base, no hay licencia declarada y las descargas son muy escasas (17), lo que lo convierte en un artefacto de investigación más que en un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión basado en máscaras (LLaDA), no autorregresivo |
| Parámetros totales | 8.015.581.184 (≈8,02 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos guardados en BF16 según la evaluación) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors con código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GSAI-ML/LLaDA-8B-Instruct: un diffusion language model que genera texto mediante un proceso iterativo de eliminación de ruido sobre tokens enmascarados, en lugar de predecir el siguiente token de forma autorregresiva. La model card describe la evaluación con BF16, semilla 42, MC=128 y tamaño de lote 32, con 512 pasos de eliminación de ruido para generar 512 tokens en un único bloque.

Sobre esa base, este checkpoint añade una poda estructurada del 30 % con patrón 3:10, aplicada mediante SparseGPT. Los pesos resultantes son un *finetune* del modelo base fijado en el commit `08b83a6feb34df1a6011b80c3c00c7563e963b07`. Las estadísticas medidas del recorte se almacenan en el archivo `pruning_statistics.json`. No se han publicado detalles sobre los datos de entrenamiento ( número de tokens, composición del dataset) ni sobre etapas de RLHF o DPO; la información proviene exclusivamente de la model card del autor del podado, que no especifica el proceso de ajuste de instrucciones original de LLaDA.

## Capacidades

- Generación de texto mediante difusión de máscaras, con miles de millones de parámetros y un flujo iterativo de limpieza de tokens.
- Razonamiento de sentido común y conocimiento factual evaluado en tareas como ARC, PIQA, BoolQ, OpenBookQA y Winogrande.
- Resolución de problemas aritméticos de varios pasos evaluada con tinyGSM8k (modo 5-shot integrado).
- Modelado de lenguaje en varios dominios, medido mediante perplejidad en C4 y Wikitext2.
- Capacidad multilingüe: no disponible (los idiomas no se especifican en la información del Hub).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Modo de pensamiento (etiquetas think): no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- **Investigación sobre poda en modelos de difusión**: el checkpoint sirve para contrastar empíricamente si el patrón 3:10 de SparseGPT degrada de forma controlada la perplejidad y el rendimiento en tareas de sentido común cuando se aplica a un diffusion LM, usando las métricas de `pruning_statistics.json` y los JSON de evaluación publicados.
- **Prototipado de pipelines de generación no autorregresiva**: permite experimentar con decodificación por pasos de eliminación de ruido (512 pasos para 512 tokens) en entornos de investigación, sin depender de un decodificador autoregresivo clásico.
- **Evaluación comparativa de robustez ante cuantización y poda**: al coexistir pesos BF16 con dispersión 3:10, sirve como baseline para medir el impacto de combinar poda estructurada y cuantización en el mismo checkpoint.
- **Docencia y formación sobre arquitecturas de difusión para texto**: el modelo, con su forward verificado tras recarga, es un caso práctico para explicar cómo funciona el muestreo por difusión en espacio de tokens.
- **Reproducción de experimentos de poda**: el autor fija revisiones de pesos (`c75776ff0a1e`) y guarda los JSON de cada benchmark, lo que facilita reproducir exactamente las cifras publicadas.
- **Análisis de eficiencia de formatos dispersos**: el patrón 3:10 permite estudiar si librerías de inferencia o kernels compatibles con dispersión estructurada ofrecen ventajas de throughput respecto al modelo denso original.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la evaluación incluida en la model card del checkpoint podado, con BF16, semilla 42, MC=128 y lote 32, zero-shot salvo tinyGSM8k en 5-shot:

| Benchmark | Métrica | Valor |
|---|---|---:|
| ppl:c4 | Perplejidad | 20,878640 |
| ppl:wikitext2 | Perplejidad | 11,423785 |
| arc_challenge | acc | 0,518771 |
| arc_challenge | acc_norm | 0,551195 |
| arc_easy | acc | 0,787458 |
| arc_easy | acc_norm | 0,771044 |
| boolq | acc | 0,852294 |
| openbookqa | acc | 0,312000 |
| openbookqa | acc_norm | 0,446000 |
| piqa | acc | 0,747552 |
| piqa | acc_norm | 0,751904 |
| tinyGSM8k | exact_match (strict) | 0,232366 |
| tinyGSM8k | exact_match (flexible) | 0,302052 |
| winogrande | acc | 0,681926 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K completo en la información disponible. El autor indica explícitamente que no se ha ejecutado una evaluación de benchmarks de referencia adicional y que un benchmark ausente está pendiente, no es un cero.

## Requisitos de hardware

- **VRAM estimada en BF16**: alrededor de 16 GB de pesos (el repositorio ocupa 16,0 GB), más memoria para activaciones y el estado de máscaras del muestreo por difusión. Se recomienda un mínimo de 24 GB para inferencia cómoda en BF16.
- **GPU recomendadas**: A100 40/80 GB o H100 para despliegues de investigación; en consumer, RTX 3090/4090 de 24 GB pueden ejecutar el modelo en BF16 con margen ajustado.
- **Compatibilidad con GPU consumer**: sí, en tarjetas de 24 GB o superiores en BF16; en 16 GB sería necesario cuantizar o usar offload, extremo no verificado por el autor.
- **Opciones de despliegue**: la model card solo documenta la carga mediante `transformers.AutoModel.from_pretrained(..., trust_remote_code=True)`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y el patrón disperso 3:10 requiere kernels compatibles que no se especifican.
- **Latencia y throughput**: no disponibles. Debe tenerse en cuenta que la generación de 512 tokens requiere 512 pasos de eliminación de ruido en un único bloque, lo que implica un coste computacional sensiblemente mayor que la decodificación autorregresiva.
- **Cuantización**: no se han publicado cuantizaciones del checkpoint ni configuraciones verificadas para GGUF o AWQ.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LLaDA-8B-Instruct-SparseGPT-30 (este) | 8,02 B | Difusión por máscaras, poda 3:10 | No disponible | No disponible | 17 descargas, 1 like |
| GSAI-ML/LLaDA-8B-Instruct | ≈8 B | Difusión por máscaras | No disponible | No disponible en la información | Modelo base de referencia |
| Transformers autorregresivos de ≈8 B (p. ej. Llama-3-8B, Mistral-7B) | 7-8 B | Transformer denso | 8k-32k según versión | Según modelo | Amplia disponibilidad comercial |

La comparación directa de rendimiento no puede realizarse porque la model card del checkpoint podado no incluye las cifras del modelo base sin podar ni de alternativas. En términos de licencia y disponibilidad, este checkpoint presenta una incertidumbre mayor que los modelos comerciales maduros, ya que no declara licencia y su uso de `trust_remote_code=True` introduce dependencia de código externo.

## Limitaciones y advertencias

- **Licencia sin declarar**: el Hub no especifica licencia ni idiomas, por lo que no puede asumirse uso comercial permitido. Es imprescindible remitirse a la licencia del modelo base GSAI-ML/LLaDA-8B-Instruct antes de cualquier despliegue.
- **Evaluación incompleta**: el autor indica que no se ha ejecutado una evaluación de benchmarks de referencia frente al modelo original; las cifras publicadas corresponden únicamente al checkpoint podado en un subconjunto de tareas.
- **Poda no evaluada en tareas generativas**: no hay resultados de HumanEval ni de GSM8K completo, por lo que el impacto de la poda 3:10 en generación de código y matemáticas está sin medir.
- **Riesgo de alucinación**: los diffusion LM enmascarados no tienen la misma dinámica de decodificación autorregresiva y el patrón disperso puede degradar la coherencia en generaciones largas; no hay datos de evaluación de factualidad.
- **Dependencia de código personalizado**: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio y revisarlo antes de usarlo en entornos de producción.
- **Coste de inferencia elevado**: los 512 pasos de eliminación de ruido para 512 tokens hacen que la latencia sea mucho mayor que en un transformer autorregresivo equivalente.
- **Sesgos**: no hay información sobre sesgos, datos de entrenamiento ni composición del dataset, por lo que no pueden evaluarse sesgos conocidos.
- **Contexto no documentado**: no se indica la longitud máxima de contexto, dato crítico para tareas de conversación multi-turno o documentos largos.
- **Soporte multilingüe desconocido**: no se confirma el nivel de español ni otros idiomas.
- **Madurez del artefacto**: 17 descargas y 1 like indican uso experimental escaso; no hay usuarios que hayan validado el despliegue en producción.

## Enlaces

- Repositorio del checkpoint: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SparseGPT-30
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct (repositorio citado como base; no se aporta URL en la información del Hub, se construye a partir del ID)
- Revisiones y JSON de evaluación: rutas relativas citadas en la model card (`eval/c75776ff0a1e.../ppl_c4.json`, `ppl_wikitext2.json`, `task_arc_challenge.json`, `task_arc_easy.json`, `task_boolq.json`, `task_openbookqa.json`, `task_piqa.json`, `task_tinyGSM8k.json`, `task_winogrande.json`)
- Estadísticas de poda: `pruning_statistics.json` en el repositorio
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
