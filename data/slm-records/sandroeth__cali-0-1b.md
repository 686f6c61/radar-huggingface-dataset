# SLM-Records/Sandroeth__cali-0.1B

## Resumen

CALI-0.1B es un modelo de lenguaje causal en inglés de 114,16 millones de parámetros, entrenado desde cero por el autor Sandroeth y distribuido bajo el identificador SLM-Records/Sandroeth__cali-0.1B. Utiliza la arquitectura CALI, una variante de transformer de tipo decoder-only con embeddings atados y atención con cabezas KV reducidas (GQA), pensada para entrenar y ejecutar modelos de escala reducida con costes de cómputo contenidos.

El repositorio publica dos ramas: `main`, con el modelo base preentrenado sobre 3.900 millones de tokens en inglés procedentes de FineWeb-Edu, FineMath, OpenThoughts3-1.2M y Cosmopedia-v2, y `instruct` (accesible mediante `revision="instruct"`), ajustada sobre 21.924 pares instrucción-respuesta en inglés. Con 1024 tokens de contexto y un vocabulario de 50.304 tokens GPT-2 BPE, está orientado a experimentación académica y a prototipos de generación de texto e instrucciones en inglés sobre hardware modesto.

Su relevancia es limitada pero clara: se trata de un modelo pequeño, de licencia Apache 2.0, que sirve como referencia reproducible para estudiar arquitecturas custom, escalado de datos a baja escala y los límites de rendimiento de un SLM de 114M parámetros, sin depender de modelos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, arquitectura CALI con código personalizado (`custom_code`) |
| Parametros totales | 114.157.222 (114,16M, embeddings atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (la model card solo documenta pesos en `safetensors` en float16/float32 vía PyTorch; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (`en`) únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (librería `transformers`, con `trust_remote_code=True`) |

Detalles arquitectónicos publicados: 12 capas, dimensión oculta 768, 12 cabezas de atención, 4 cabezas KV (GQA), dimensión FFN 2048 con activación SwiGLU y vocabulario de 50.304 tokens (GPT-2 BPE). Tamaño del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

CALI-0.1B sigue una arquitectura transformer causal estándar en cuanto a bloques (decoder-only con 12 capas de atención y FFN SwiGLU), pero con detalles propios de la familia CALI que el autor marca explícitamente como `custom-architecture` y `custom_code`, lo que obliga a cargar el modelo con `trust_remote_code=True`. Los 12 bloques combinan 12 cabezas de consulta con 4 cabezas KV (grouped-query attention), una decisión que reduce el coste de caché KV y de cómputo en decodificación, coherente con un objetivo de eficiencia para un modelo de 114M parámetros.

El entrenamiento del modelo base cubre 3.900 millones de tokens en inglés extraídos de cuatro fuentes: FineWeb-Edu, FineMath, OpenThoughts3-1.2M y Cosmopedia-v2. La variante `instruct` se obtiene por ajuste supervisado sobre 21.924 pares instrucción-respuesta de `no_robots`, `smoltalk`, `alpaca-cleaned` y `databricks-dolly-15k`. No se documentan en la model card fases de RLHF, DPO ni técnicas de decodificación especulativa; de hecho, el autor indica explícitamente que debe pasarse `use_cache=False` durante la generación, lo que sugiere que la implementación de caché KV presenta problemas o no está optimizada.

## Capacidades

- Generación de texto autoregresiva en inglés para tareas básicas de continuación y completado de prompt.
- Variante instruccional (`revision="instruct"`) capaz de seguir instrucciones conversacionales simples con formato tipo `User:` / `Assistant:`.
- Razonamiento elemental y aritmética de baja complejidad, evaluado con ArithMark-3.0 (38,80%, un 18,40% por encima del azar).
- Capacidades multilingües: no disponibles; el modelo solo ha sido entrenado en inglés.
- No se documenta soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso estructurado, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Experimentación académica con arquitecturas transformer personalizadas: permite reproducir una arquitectura CALI desde cero con 114M parámetros y estudiar su comportamiento en comparación con configuraciones clásicas (GPT-2 small tiene 124M y 12 capas con dimensión 768, por lo que es un control natural).
- Prototipos de generación de texto en CPU o GPU de gama baja: con pesos de ~0,23 GB en float16 y 1024 tokens de contexto, el modelo cabe en cualquier equipo y permite ciclos de iteración muy rápidos en entornos de desarrollo sin GPU dedicada.
- Evaluación de límites de escalado a bajo presupuesto: el autor publica la composición exacta del corpus (3.900M tokens de FineWeb-Edu, FineMath, OpenThoughts3-1.2M y Cosmopedia-v2), lo que permite analizar el efecto de cada fuente en benchmarks de razonamiento y sentido común.
- Ajuste fino ligero sobre dominios específicos en inglés: al ser un checkpoint base de 114M parámetros con licencia Apache 2.0 y embeddings atados, es un punto de partida económico para LoRA o fine-tuning completo en tareas de redacción, resúmenes o generación de código simple muy acotada.
- Generación de datos sintéticos preliminares y pruebas de curva de aprendizaje: sirve para generar continuaciones de texto controladas en experimentos de destilación o aumento de datos, siempre que se filtre la calidad posterior.
- Docencia y formación en Machine Learning: el tamaño compacto, la licencia permisiva y la documentación de la composición del dataset lo hacen adecuado para laboratorios donde los estudiantes entrenan, evalúan e interpretan modelos desde el checkpoint publicado.
- Análisis de eficiencia de atención con GQA: la combinación de 12 cabezas de consulta y 4 cabezas KV permite medir, en una escala manejable, el impacto de grouped-query attention sobre memoria y latencia frente a atención multicabeza completa.

## Benchmarks y rendimiento

| Benchmark | Muestras | Azar | CALI | Intelligence Index |
|---|---:|---:|---:|---:|
| HellaSwag | 10.042 | 25,00% | 28,34% | 4,45 |
| ARC-Easy | 2.376 | 25,00% | 48,65% | 31,53 |
| ARC-Challenge | 1.172 | 25,00% | 21,25% | -5,00 |
| PIQA | 1.838 | 50,00% | 61,86% | 23,72 |
| ArithMark-3.0 | 1.000 | 25,00% | 38,80% | 18,40 |
| Intelligence Index (total) | 16.428 | — | — | 14,62/100 |

Los resultados son consistentes con un modelo de ~114M parámetros entrenado con tan solo 3.900 millones de tokens: ARC-Challenge queda por debajo del azar (-5,00 en el índice), HellaSwag apenas supera el azar y ARC-Easy y PIQA son los únicos benchmarks con una señal clara (48,65% y 61,86%). No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,23 GB en float16 para los pesos y ~0,46 GB en float32, más memoria de activaciones y caché KV; en la práctica son necesarios menos de 1 GB de VRAM para prompts cortos con `use_cache=False`.
- GPU recomendadas: el modelo no requiere aceleración dedicada; funciona en CPU y en cualquier GPU NVIDIA con al menos 1 GB de VRAM (GTX 1050, GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100). En GPUs de gama alta el cuello de botella es la latencia del kernel personalizado, no la memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna, y también en Raspberry Pi / mini-PC con 2 GB de RAM libre para inferencia en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. La model card no aporta recetas para vLLM, llama.cpp, Ollama, TGI ni `safetensors` sin código personalizado; al tratarse de `custom_code`, la compatibilidad con esos motores no está garantizada y requiere portar la implementación.
- Latencia y throughput: no disponibles. La única indicación publicada es la de desactivar la caché KV (`use_cache=False`), lo que en la práctica aumenta el coste de decodificación respecto a una generación con caché cacheada y limita el throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas / dim. | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|---|
| CALI-0.1B | 114,16M (embeddings atados) | 12 / 768, GQA 12Q-4KV | 1024 | Inglés | Apache 2.0 | Intelligence Index 14,62/100; HellaSwag 28,34%; PIQA 61,86% |
| GPT-2 small (referencia de tamaño) | 124M | 12 / 768, MHA | 1024 | Inglés | MIT | No comparado en la model card |
| Modelos de 100-200M de la familia Pythia/TinyLlama-scale | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación cuantificable que se puede hacer con los datos disponibles es por configuración: CALI-0.1B iguala la profundidad y la dimensión oculta de GPT-2 small (12 capas, 768) con menos parámetros y con GQA en lugar de atención multicabeza, pero con una ventana de contexto idéntica (1024) y un vocabulario algo menor (50.304 frente a los 50.257 de GPT-2). No se dispone de puntuaciones propias de GPT-2 small en la información publicada para establecer una comparación numérica rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta ningún análisis de sesgos; el modelo ha sido entrenado sobre corpus web en inglés (FineWeb-Edu, Cosmopedia-v2, entre otros), por lo que cabe esperar sesgos propios de este tipo de datos, sin cuantificar.
- Riesgo de alucinación: alto para su escala; con 114M parámetros y 3.900M tokens de entrenamiento, el modelo tiene poca capacidad factual y tiende a generar continuaciones plausibles sin base verificable.
- Rendimiento real muy bajo: ARC-Challenge por debajo del azar y HellaSwag apenas por encima del azar; no es adecuado para tareas de razonamiento, matemáticas complejas ni generación de código en producción.
- Contexto reducido: 1024 tokens, insuficiente para documentos largos, conversaciones extensas o instrucciones con muchos ejemplos.
- Idioma: exclusivamente inglés; cualquier uso en castellano u otros idiomas producirá salidas de baja calidad por falta de datos de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y sin restricciones adicionales relevantes; no obstante, la licencia no cubre los riesgos de las salidas del modelo.
- Advertencia técnica para producción: la generación debe hacerse con `use_cache=False`, lo que penaliza la latencia; además, el repositorio se carga con `trust_remote_code=True`, por lo que es obligatorio revisar el código personalizado antes de ejecutarlo en entornos de confianza. El modelo también carece de variantes cuantizadas oficiales y de soporte documentado en motores de inferencia de alto rendimiento.
- Datos de adopción: 0 descargas y 0 likes en el momento de la consulta, sin señales de comunidad ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Sandroeth__cali-0.1B
- Repositorio referenciado en la model card: https://huggingface.co/Sandroeth/cali-0.1B
- Visor de arquitectura (hfviewer) enlazado por el autor: https://hfviewer.com/Sandroeth/cali-0.1B
