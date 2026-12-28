# uncloseai/unLlama-3.2-1B

## Resumen

unLlama-3.2-1B es una adaptación de tipo transformer recurrente en profundidad (depth-recurrent) del modelo base meta-llama/Llama-3.2-1B, publicada por el usuario uncloseai en Hugging Face. La propuesta consiste en reutilizar las capas físicas L5–L8 (cuatro capas de las dieciséis totales) como bloque iterativo de refinamiento, sin añadir ningún parámetro nuevo al modelo original: los 1.235.814.400 parámetros del checkpoint coinciden con los del Llama-3.2-1B de partida. Mantiene compatibilidad directa con la inferencia nativa K=1 y estabiliza la inferencia en bucle con K=2 y K=3, es decir, con profundidad efectiva de 20 y 24 capas respectivamente.

El ajuste se ha realizado con prosa educativa limpia de HuggingFaceFW/fineweb-edu y un esquema de recurrencia amortiguada con alpha = 0.5 y reentrada de ancla beta = 0.25. La relevancia de esta ficha es acotada: se trata de un experimento de investigación de un autor independiente, con cero descargas y cero «likes» en el momento de la consulta, orientado a estudiar técnicas de test-time compute mediante repetición de capas. No es un modelo pensado para producción, sino una demostración reproducible de que se puede aumentar la profundidad efectiva de un transformer pequeño sin ampliar el número de pesos.

La evaluación publicada por el autor es un conjunto mantenido fuera de entrenamiento de 1000 preguntas nuevas (ARC-Easy, ARC-Challenge, PIQA y HellaSwag) más bits-per-byte sobre prosa limpia. Los resultados muestran mejoras muy modestas frente al base en K=1 y una degradación parcial en K=2 y K=3, aunque con menos perjuicio que el bucle ingenuo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con recurrencia en profundidad (looped-transformer, depth-recurrent) sobre las capas L5–L8 |
| Parametros totales | 1.235.814.400 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Llama-3.2-1B, no se indica explícitamente) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamaño del repo: 2,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B, un transformer decoder-only de 16 capas físicas y 1,23 mil millones de parámetros. Sobre esa arquitectura, el autor adapta las capas L5–L8 (cuatro capas) para que funcionen como un bloque recurrente amortiguado: en cada iteración adicional, la representación se reintroduce en el bloque con un factor alpha = 0.5 y un anclaje con beta = 0.25. Al no modificarse la forma de los tensores ni añadirse pesos, el modelo sigue siendo cargable con `AutoModelForCausalLM.from_pretrained` y ejecutable en modo nativo K=1 sin cambios de código. Para K>1 se proporciona un módulo externo, `unloop_runtime`, con la función `generate_looped`, que controla el rango de capas iteradas (`inner_start=5`, `inner_end=9`), alpha, beta y el número de iteraciones.

El entrenamiento o ajuste se realizó con prosa educativa limpia del conjunto HuggingFaceFW/fineweb-edu. No se detalla en la model card el número de tokens, la composición exacta del dataset, la duración del entrenamiento ni si hubo fases de RLHF o DPO; todos esos datos están no disponibles. La innovación técnica destacable es precisamente la ausencia de parámetros extra: se consigue profundidad efectiva variable (16, 20 o 24 capas) a coste de memoria constante, a cambio de mayor tiempo de cómputo en inferencia, lo que encaja en la línea de test-time compute.

## Capacidades

- Generación de texto autoregresiva en inglés, con el mismo contrato de tokenizador que el modelo base Llama-3.2-1B.
- Razonamiento de sentido común y respuesta a preguntas de opción múltiple, evaluado en ARC-Easy, ARC-Challenge, PIQA y HellaSwag.
- Inferencia con profundidad efectiva configurable: K=1 (16 capas, comportamiento nativo), K=2 (20 capas) y K=3 (24 capas).
- Compatibilidad directa con el ecosistema Hugging Face `transformers` para carga y generación estándar.
- Ejecución de bucle de refinamiento mediante el módulo `unloop_runtime` (`generate_looped`) con parámetros alpha, beta y rango de capas configurables.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, ni modo de razonamiento extendido con etiquetas think.
- Capacidades multilingües no disponibles: la model card declara únicamente inglés.

## Casos de uso

- Investigación en test-time compute: permite estudiar hasta qué punto repetir un bloque de capas (L5–L8) con amortiguación mejora la precisión en tareas de sentido común sin ampliar el checkpoint, usando K=2 o K=3 frente al K=1 de referencia.
- Experimentos de destilación de profundidad: al reutilizar pesos existentes, sirve como banco de pruebas para comparar un modelo base de 16 capas con variantes efectivas de 20 y 24 capas en el mismo espacio de parámetros.
- Evaluación reproducible de benchmarks pequeños: el diseño de 1000 preguntas held-out de ARC, PIQA y HellaSwag permite reproducir métricas de normalización y BPB en entornos con recursos limitados.
- Docencia universitaria sobre arquitecturas recurrentes en profundidad: el modelo ilustra de forma práctica cómo funciona un looped transformer y cómo se amortigua la recurrencia con alpha y beta sin añadir parámetros.
- Despliegue de bajo coste en GPU consumer para prototipado: con 1,23 mil millones de parámetros, cabe en tarjetas de gama media en bfloat16 o cuantizado, lo que lo hace útil para pruebas de generación de texto en inglés en local.
- Estudio de degradación por profundidad efectiva: la tabla del autor muestra que K=2 y K=3 empeoran ligeramente frente a K=1 en 4-Task Raw (51,60 % y 52,00 % frente a 53,10 %), por lo que el modelo sirve para analizar la estabilidad de la recurrencia a distintas profundidades.
- Benchmark de bits-per-byte sobre prosa limpia: el modelo reporta BPB sobre fineweb-edu, lo que permite comparar la calidad de la distribución predictiva antes y después del ajuste recurrente.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre 1000 preguntas nuevas (ARC-Easy, ARC-Challenge, PIQA, HellaSwag) y BPB sobre prosa limpia:

| Modelo | Política | Profundidad efectiva | 4-Task Raw | 4-Task Norm | Clean-Prose BPB delta |
|---|---|---:|---:|---:|---:|
| meta-llama/Llama-3.2-1B (base) | K=1 | 16L | 52,10 % (521/1000) | 56,90 % (569/1000) | +0,00 % |
| meta-llama/Llama-3.2-1B (bucle zero-shot) | K=2 | 20L | 49,70 % (497/1000) | 55,90 % (559/1000) | +1,99 % |
| unLlama-3.2-1B | K=1 (nativo) | 16L | 53,10 % (531/1000) | 57,50 % (575/1000) | -0,31 % |
| unLlama-3.2-1B | K=2 (bucle) | 20L | 51,60 % (516/1000) | 56,80 % (568/1000) | +0,54 % |
| unLlama-3.2-1B | K=3 (bucle) | 24L | 52,00 % (520/1000) | 57,10 % (571/1000) | +0,77 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5 GB en bfloat16 para los pesos (el repo ocupa 2,5 GB en safetensors), más la memoria de activaciones y KV cache, que depende de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU consumer con al menos 4–6 GB de VRAM en precisión media; para K=2 y K=3 el pico de memoria crece por el estado intermedio del bucle, aunque los pesos son compartidos.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores; en tarjetas de 8 GB debería caber en bfloat16 con ventanas de contexto moderadas.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained` para K=1; para K>1 es necesario el módulo `unloop_runtime` (`generate_looped`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de latencia ni tokens por segundo para K=1, K=2 o K=3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en evaluación del autor | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| unLlama-3.2-1B (K=1) | 1.235.814.400 | No disponible | 53,10 % 4-Task Raw; BPB delta -0,31 % | llama3.2 | Hugging Face (uncloseai/unLlama-3.2-1B) |
| meta-llama/Llama-3.2-1B (base) | 1.235.814.400 | No disponible | 52,10 % 4-Task Raw; BPB delta +0,00 % | llama3.2 | Hugging Face (meta-llama/Llama-3.2-1B) |
| Llama-3.2-1B con bucle zero-shot K=2 | 1.235.814.400 | No disponible | 49,70 % 4-Task Raw; BPB delta +1,99 % | llama3.2 | No disponible como checkpoint separado |

La comparativa se limita al propio modelo base y a la variante de bucle ingenua, únicos puntos de referencia publicados por el autor. No hay datos de modelos de parámetros similares (por ejemplo, otros transformers de 1B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis específicos; al ser un ajuste sobre Llama-3.2-1B con datos de fineweb-edu, hereda los sesgos del base y la posible desviación de la prosa educativa.
- Riesgo de alucinación: no evaluado en la model card; el modelo es de 1B parámetros y no incorpora fases de RLHF o DPO documentadas, por lo que el riesgo de alucinación debe asumirse al nivel del base.
- Limitaciones de idioma: solo inglés (en); no se garantiza ningún rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: licencia llama3.2, que implica obligaciones de atribución y condiciones de uso comercial definidas por Meta. El autor remite a un archivo NOTICE para la atribución.
- El modelo requiere un módulo externo (`unloop_runtime`) para K=2 y K=3; no es un checkpoint autosuficiente para esas profundidades y la reproducibilidad depende de ese código.
- Los resultados de K=2 y K=3 son inferiores en 4-Task Raw a K=1 (51,60 % y 52,00 % frente a 53,10 %), por lo que usar la recurrencia no está justificado por rendimiento en esta evaluación.
- El conjunto de evaluación es de 1000 preguntas propias, sin publicación de MMLU, HumanEval, GSM8K ni comparación con modelos de la misma categoría.
- Modelo pensado para experimentación: cero descargas y cero «likes» en el momento de la consulta, sin señales de adopción por parte de la comunidad.
- No se documenta el proceso de entrenamiento ni el número de tokens de ajuste, lo que dificulta auditar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/uncloseai/unLlama-3.2-1B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset de ajuste: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
