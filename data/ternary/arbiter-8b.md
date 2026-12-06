# ternary/Arbiter-8B

## Resumen

Arbiter-8B es un modelo de decisión especializado en finanzas y gestión de patrimonios, desarrollado por ternary sobre la base de Qwen3-8B de Alibaba. A diferencia de un modelo generativo convencional, Arbiter recibe un texto financiero (titulares de noticias, pasajes de formularios 10-K de la SEC, comunicados de bancos centrales) junto con una pregunta tipada y un conjunto de opciones con definiciones breves, y devuelve en un único pase hacia delante una probabilidad calibrada para cada opción, sin generar texto libre.

El modelo resuelve el problema de la clasificación financiera fiable y calibrada en entornos on-premise de bajo coste. Su diseño prioriza la estabilidad frente al orden de las opciones (solo un 4,8% de respuestas cambian al reordenarlas en FOMC) y una calibración estricta (ECE de 0,012 en EDT y 0,067 en FOMC), lo que lo hace adecuado para pipelines de decisión donde la probabilidad importa tanto como la etiqueta.

Esta versión v0.5 sustituye a v0.4 con mejoras notables en detección de eventos corporativos (94,2% de exactitud en EDT) y en lectura de lenguaje de bancos centrales (67,5% en FOMC). Se distribuye con licencia Apache 2.0, pesos en fp16 con el ajuste LoRA fusionado y una variante GGUF para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) con cabeza de decisión y ajuste LoRA (rango 32) fusionado |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16 (pesos principales); adaptador LoRA en 4-bit (bitsandbytes); variante GGUF publicada en ternary/Arbiter-8B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

Arbiter-8B parte de Qwen3-8B, un transformer decoder-only denso de 8.190 millones de parámetros. Sobre esa base se aplica un ajuste fino con LoRA de rango 32 y una cabeza de decisión que puntúa simultáneamente todas las opciones de una pregunta en un solo pase. El resultado se calibra por tipo de pregunta mediante temperaturas almacenadas en `calibration.json`. El método sigue el trabajo "Releasing the Inner Jev" (Geuter et al., 2026), que inspira el enfoque de modelo de decisión con opciones tipadas.

El entrenamiento se orientó a tres objetivos declarados por el autor: que el modelo siga las definiciones de opción que recibe, que distinga eventos corporativos genuinos de imitadores y que interprete el lenguaje de bancos centrales. Los datos concretos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada. La precisión de distribución es fp16 con el ajuste LoRA ya fusionado en los pesos, y existe además un adaptador LoRA en 4-bit para ejecución sobre Qwen3-8B con peft y bitsandbytes.

## Capacidades

- Clasificación financiera tipada: detección de eventos corporativos (EDT), postura de política monetaria (FOMC), sentimiento de entidad (SEntFiN) y perspectiva implícita o declarada sobre una compañía.
- Salida de probabilidad calibrada por opción en un único forward pass, sin generación de texto libre.
- Soporte de tres tipos de respuesta: elección entre opciones (`choice`), sí/no con probabilidad de verdadero (`noul`) y escalas ordenadas (`score`).
- Manejo de truncado controlado: si el texto de entrada excede la ventana, se recorta por el final (nunca las opciones) y la respuesta lo señala con `state_truncated: true`.
- Contador de fallbacks (`arbiter.fallback_counts`) para auditar decisiones degradadas en producción.
- Procesamiento de noticias, titulares, pasajes de formularios 10-K de la SEC y comunicados de bancos centrales.
- Sin soporte declarado de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Clasificación de eventos corporativos en tiempo real: integrado en un pipeline de noticias, Arbiter etiqueta cada artículo con el tipo de evento (nuevo contrato, resultados, fusiones, etc.) con un 94,2% de exactitud en EDT, lo que permite enrutar alertas a analistas según la categoría detectada.
- Análisis de comunicados de bancos centrales: procesa frases de declaraciones del FOMC y devuelve la postura (hawkish, dovish, neutral) con probabilidad calibrada, útil para mesas de renta fija que necesitan cuantificar el tono de forma sistemática.
- Extracción de sentimiento sobre titulares financieros: con una sensibilidad del 92,0% para señales positivas y negativas en SEntFiN, sirve para construir índices de sentimiento diarios sobre universos de acciones, aceptando algo más de falsos positivos a cambio de no perder señales.
- Lectura automatizada de formularios 10-K: el modelo responde preguntas sobre pasajes de informes anuales (por ejemplo, la perspectiva implícita de un segmento de negocio), lo que acelera la revisión de filings en procesos de research fundamental.
- Despliegue on-premise en gestoras de activos: al ser un modelo de 8B con licencia Apache 2.0 y variante GGUF, puede ejecutarse en infraestructura propia sin enviar datos sensibles a APIs externas, cumpliendo requisitos de confidencialidad.
- Señalización para modelos de riesgo y asignación: las probabilidades calibradas por pregunta permiten alimentar modelos posteriores (scoring de crédito, ajustes de cartera) con entradas numéricas estables, evitando el ruido de etiquetas duras generadas por LLM.
- Control de calidad de clasificaciones existentes: dado un etiquetado previo, Arbiter puede re-evaluar cada ítem con sus definiciones de opción y detectar discrepancias mediante la comparación de probabilidades.

## Benchmarks y rendimiento

| Benchmark | Arbiter v0.5 | Qwen3-8B (base) | Jev 1.14 | OpenAI Decisions API |
|---|---|---|---|---|
| EDT (detección de eventos corporativos, 1.933 artículos, exactitud) | 94,2% | 89,3% | 88,3% | 90,8% |
| FOMC (postura de política, 496 frases, exactitud) | 67,5% | 55,0% | 66,7% | 67,3% |
| SEntFiN (sentimiento de entidad, muestra de 1.000 titulares, exactitud) | 75,7% | 75,4% | 81,6% | 78,0% |
| SEntFiN (señales capturadas) | 92,0% | 82,8% | 91,0% | 91,7% |
| SEntFiN (precisión de señal) | 72,2% | 76,3% | 78,8% | 74,8% |

Comparativa interna v0.4 frente a v0.5:

| Métrica | v0.4 | v0.5 |
|---|---|---|
| Exactitud EDT | 83,5% | 94,2% |
| Exactitud FOMC | 60,1% | 67,5% |
| Exactitud SEntFiN (14.329 titulares, zero-shot) | 76,0% | 76,4% |
| Precisión EDT `new_contract` | 38,3% | 86,7% |
| Recall EDT `none` | 81,2% | 95,2% |
| Respuestas que cambian al reordenar opciones (FOMC) | 15,5% | 4,8% |
| Error de calibración (ECE), EDT / FOMC | 0,099 / 0,127 | 0,012 / 0,067 |
| Conjunto de desarrollo etiquetado por humanos (151, noticias + 10-K) | 85,4% | 84,1% |
| Conjunto de test etiquetado por humanos (56, 10-K) | 83,9% | 82,1% |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 16-17 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 24 GB para comodidad.
- Cuantización 4-bit del adaptador LoRA sobre Qwen3-8B: aproximadamente 5-6 GB de VRAM, apta para GPUs de consumo.
- Variante GGUF: permite cuantizaciones Q4_K_M, Q5_K_M y Q8_0 con requisitos desde unos 5 GB hasta unos 9 GB según la cuantización elegida.
- GPUs recomendadas: A100 40/80 GB o H100 para servicio de alto throughput; RTX 4090 (24 GB) para fp16 en una sola tarjeta; RTX 3090, 4080 o 4070 Ti para cuantizaciones 4-bit y GGUF.
- Cabe en GPU de consumo: sí, mediante la variante GGUF o el adaptador 4-bit.
- Opciones de despliegue: transformers con accelerate y safetensors (fp16), peft con bitsandbytes (4-bit), llama.cpp, Ollama y LM Studio mediante ternary/Arbiter-8B-GGUF; también aparece etiquetado como compatible con text-embeddings-inference y endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arbiter-8B v0.5 | 8,19 B | No disponible | Modelo de decisión financiero con probabilidades calibradas | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-8B (base) | 8,19 B | No disponible | LLM generativo generalista | Apache 2.0 | Hugging Face |
| Jev 1.14 | No disponible | No disponible | Modelo de decisión financiero (referencia del método) | No disponible | No disponible |
| OpenAI Decisions API | No aplica (servicio) | No disponible | API de decisión con opciones tipadas | Propietaria | API de pago |

Arbiter supera a Qwen3-8B base en EDT (94,2% frente a 89,3%) y FOMC (67,5% frente a 55,0%), y queda por delante de Jev 1.14 y de OpenAI Decisions API en EDT. En SEntFiN, Jev 1.14 mantiene la mejor exactitud (81,6%) y la mejor precisión de señal, mientras que Arbiter maximiza la sensibilidad. Frente a la API propietaria, Arbiter ofrece ejecución local y licencia permisiva a cambio de requerir infraestructura propia.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El modelo está especializado en dominios financieros (noticias, 10-K, bancos centrales) y no está pensado como LLM generativo generalista.
- Regresión conocida en v0.5: el recall de ensayos clínicos en EDT cae del 87,1% al 54,8% (la precisión se mantiene en 79,1%); los ensayos no detectados se clasifican mayoritariamente como `none`.
- En SEntFiN etiqueta demasiados pocos titulares como neutrales, lo que reduce la precisión de señal (72,2%) frente a Jev 1.14 (78,8%) y OpenAI (74,8%).
- Riesgo de alucinación reducido por diseño al no generar texto libre, pero persiste el riesgo de calibración incorrecta fuera de las distribuciones de entrenamiento.
- Los conjuntos etiquetados por humanos muestran una ligera caída de v0.4 a v0.5 (85,4% a 84,1% en desarrollo; 83,9% a 82,1% en test), atribuida por el autor a ruido estadístico.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera de los benchmarks financieros citados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B y de las dependencias (peft, bitsandbytes).
- Para producción, es recomendable monitorizar `arbiter.fallback_counts` y `state_truncated`, ya que indican decisiones tomadas con entradas recortadas o rutas degradadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ternary/Arbiter-8B
- Variante GGUF: https://huggingface.co/ternary/Arbiter-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper de referencia del método ("Releasing the Inner Jev", Geuter et al., 2026): no disponible en la información proporcionada
- Repositorio del código (`arbiter`, `questions`): no disponible en la información proporcionada
- Demo o espacio interactivo: no disponible en la información proporcionada
