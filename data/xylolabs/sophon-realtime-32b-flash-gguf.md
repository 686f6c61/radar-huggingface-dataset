# Xylolabs/Sophon-Realtime-32B-Flash-GGUF

## Resumen

Sophon-Realtime-32B-Flash-GGUF es la versión cuantizada en formato GGUF del modelo de texto (denominado "the thinker" en la model card) de adventists-ai/Sophon-Realtime-32B-Flash, publicada por Xylolabs para su uso con llama.cpp. El modelo original es un sistema multimodal en tiempo real que combina un modelo de lenguaje de 32.762 millones de parámetros con un codificador de audio, un componente "talker" y voces; esta conversión incluye únicamente los pesos del modelo de texto, no el pipeline de audio.

La relevancia de esta publicación radica en que permite ejecutar localmente un modelo de 32B con cuantizaciones que van desde Q8_0 (34,82 GB) hasta Q3_K_M (15,97 GB), con métricas de degradación medibles frente a la referencia BF16. Xylolabs documenta la divergencia KL y el acuerdo top-1 por cuantización, lo que facilita elegir el compromiso entre tamaño y fidelidad.

El modelo soporta chino e inglés, se distribuye bajo licencia Apache 2.0 (declarada por adventists-ai para el modelo original) y está pensado para despliegue conversacional. La model card no detalla arquitectura interna, datos de entrenamiento ni benchmarks de tareas estándar, por lo que buena parte de las especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto tipo transformer, segun el formato GGUF; detalles no publicados) |
| Parametros totales | 32.762.123.264 (32,76B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion de llama.cpp (`-c 32768`); contexto maximo nativo no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (con imatrix) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |
| Tamano del repo | 157,1 GB |
| Cache KV (f16) | 262.144 bytes por token; 8,59 GB a 32K de contexto |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base. Se sabe que el modelo original adventists-ai/Sophon-Realtime-32B-Flash es un sistema multimodal orientado a interacción en tiempo real, del que esta conversión extrae solo el componente de texto ("the thinker"), excluyendo el codificador de audio, el talker y las voces. Los pesos se convierten de BF16 a GGUF y se cuantizan con llama.cpp (commit `cd959bae` o posterior), empleando un fichero imatrix de 30,60 MB para las cuantizaciones de menor precisión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas como decodificación especulativa o atención lineal. La única información técnica verificable es la metodología de evaluación de las cuantizaciones: divergencia KL media y acuerdo top-1 frente a BF16 sobre fragmentos de 512 tokens (40 de WikiText-2, 20 de chat y 20 reservados).

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento y respuesta multi-turno (etiquetado como "conversational" en los tags).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con APIs de inferencia.
- Ejecución local mediante llama.cpp con soporte de plantillas Jinja (`--jinja`).
- Cuantizaciones con imatrix que preservan la fidelidad del modelo hasta Q4_K_M con acuerdo top-1 superior al 95%.
- No incluye capacidades de audio: el codificador de audio, el talker y las voces del modelo original no forman parte de esta conversión.
- Soporte de tool calling, agentes, visión o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en chino e inglés: el modelo puede mantener diálogos multi-turno con una ventana de 32K tokens, adecuado para despliegues en hardware propio sin dependencia de la nube.
- Inferencia en estaciones de trabajo con GPU consumer: la cuantización Q4_K_M (19,76 GB) permite ejecutar un modelo de 32B en GPUs con 24 GB de VRAM, manteniendo un acuerdo top-1 del 95,73% frente a BF16.
- Prototipado de aplicaciones de chat sobre llama.cpp: el servidor `llama-server` con plantillas Jinja facilita exponer el modelo como API compatible con endpoints.
- Evaluación de degradación por cuantización: el fichero imatrix y las métricas KL publicadas permiten a investigadores comparar el impacto de cada nivel de cuantización en su propio dominio.
- Despliegue en entornos con restricciones de memoria: la variante Q3_K_M (15,97 GB) reduce requisitos, aunque con un acuerdo top-1 del 91,61%, aceptable para tareas de baja exigencia.
- Investigación sobre modelos conversacionales bilingües zh/en: sirve como base para experimentos de ajuste fino o evaluación en ambos idiomas.
- Sustitución del componente de texto en pipelines del sistema original: si se dispone por separado del codificador de audio y del talker, esta conversión puede emplearse como "thinker" en una arquitectura de voz en tiempo real.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 34,82 GB | 0,000685 | 98,81% | 0,000573 | 99,02% | 0,000611 | 98,41% |
| Q6_K | 26,88 GB | 0,002299 | 98,08% | 0,001711 | 98,31% | 0,001823 | 97,84% |
| Q5_K_M | 23,21 GB | 0,004594 | 97,50% | 0,003465 | 97,96% | 0,003409 | 97,31% |
| Q4_K_M | 19,76 GB | 0,013806 | 95,73% | 0,011394 | 96,18% | 0,009583 | 95,72% |
| Q4_K_S | 18,77 GB | 0,016686 | 95,29% | 0,012971 | 96,10% | 0,011656 | 95,14% |
| IQ4_XS | 17,69 GB | 0,020251 | 94,75% | 0,013146 | 96,16% | 0,014480 | 95,06% |
| Q3_K_M | 15,97 GB | 0,050523 | 91,61% | 0,033689 | 93,35% | 0,038118 | 91,82% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para los pesos: 34,82 GB (Q8_0), 26,88 GB (Q6_K), 23,21 GB (Q5_K_M), 19,76 GB (Q4_K_M), 18,77 GB (Q4_K_S), 17,69 GB (IQ4_XS), 15,97 GB (Q3_K_M).
- Cache KV en f16: 262.144 bytes por token, es decir, 8,59 GB a 32K de contexto. Debe sumarse a la VRAM de los pesos.
- GPU recomendadas: para Q8_0 y Q6_K se necesita una GPU de 48 GB o más (A6000, A100 80GB, H100); Q5_K_M y Q4_K_M caben en GPUs de 24 GB (RTX 3090, RTX 4090) si se limita el contexto o se cuantiza el cache KV; Q3_K_M puede caber en GPUs de 16-24 GB.
- GPU consumer: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o inferiores y contexto moderado; en GPUs de 16 GB solo con Q3_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp (requiere commit `cd959bae` o posterior), `llama-server` con `--jinja`; otras herramientas compatibles con GGUF no están confirmadas en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas del modelo base ni de alternativas directas en la información proporcionada, por lo que la comparación se limita a características estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash (GGUF) | 32,76B | 32K (ejemplo) | Apache 2.0 | GGUF | Solo componente de texto; bilingüe zh/en |
| Modelo base BF16 (adventists-ai) | 32,76B (thinker) | no disponible | Apache 2.0 | safetensors/BF16 | Sistema completo con audio, talker y voces |
| Alternativas de 32B de propósito general | ~32B | variable | variable | safetensors, GGUF | No se dispone de comparación de rendimiento en la información |

No disponible para una comparación cuantitativa con modelos equivalentes.

## Limitaciones y advertencias

- Esta conversión no incluye el codificador de audio, el talker ni las voces: no puede usarse como sistema de voz en tiempo real por sí sola.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado.
- No se publican benchmarks de tareas, por lo que el rendimiento real en razonamiento, código o matemáticas es desconocido.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación publicada al respecto.
- Sesgos conocidos: no documentados en la model card.
- La licencia Apache 2.0 la declara adventists-ai para el modelo original; Xylolabs solo realizó la conversión y cuantización. Conviene verificar los términos del modelo base antes de uso comercial.
- Las cuantizaciones bajas (Q3_K_M, IQ4_XS) muestran una degradación notable: Q3_K_M baja al 91,61% de acuerdo top-1 en WikiText-2, lo que puede afectar a tareas sensibles.
- El tamaño del repo (157,1 GB) implica requisitos de almacenamiento considerables si se descargan todas las cuantizaciones.
- Requiere una versión específica de llama.cpp (`cd959bae` o posterior); versiones anteriores pueden no cargar los pesos correctamente.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-GGUF
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash
- Model card del modelo base (commit referenciado): https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash/blob/c1707df90481566d21bf99afef5fbc2a39da0fc6/README.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp (commit requerido): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks completos: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-GGUF/blob/main/BENCHMARKS.md
