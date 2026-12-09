# sahenjp/Sav-4B

## Resumen

Sav-4B es un modelo de decisión calibrado desarrollado por sahenjp y ajustado a partir de `Qwen/Qwen3.5-4B`. En lugar de generar texto token a token, responde preguntas estructuradas en un único pase hacia delante: preguntas de sí/no (etiqueta `Noul`), de elección múltiple (etiqueta `Choice`) y numéricas (etiqueta `Score`), devolviendo probabilidades calibradas. Está pensado como un clasificador-decisor de alta precisión, no como un modelo conversacional general.

El modelo resuelve el problema de obtener decisiones binarias o categóricas fiables y bien calibradas a partir de un LLM sin el coste y la varianza de la decodificación autoregresiva. Con 4.326.350.848 parámetros totales (aproximadamente 4,3 mil millones) y un peso de repositorio de 14,2 GB, se distribuye principalmente en formato GGUF para su uso con llama.cpp, con cuantizaciones desde Q4_K_M (2,6 GiB) hasta Q8_0 (4,3 GiB).

Es relevante ahora porque ofrece una alternativa determinista y de baja latencia (unos 148 ms de mediana en GPU local) a los pipelines de clasificación basados en prompting, y porque puede combinarse con el modelo compañero `sahenjp/Sav-0.8B` en una cascada automática para abaratar costes en producción. Su licencia Apache-2.0, heredada del modelo base, facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-4B); cabecera de decisión calibrada sobre un único pase |
| Parametros totales | 4.326.350.848 (~4,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y directorio `merged/` con tokenizer, chat template y parámetros de calibración |

## Arquitectura y entrenamiento

Sav-4B parte de `Qwen/Qwen3.5-4B`, un transformer de aproximadamente 4,3 mil millones de parámetros, y se ajusta como modelo de decisión de un único pase. En lugar de generar una secuencia de tokens, el modelo produce directamente una distribución sobre las opciones de respuesta (sí/no, elección múltiple o valor numérico), lo que elimina la decodificación token a token y reduce la latencia y la varianza. El repositorio incluye un directorio `merged/` de unos 16 MiB con el tokenizer, la plantilla de chat y los parámetros de calibración, lo que indica que la calibración de probabilidades forma parte explícita del artefacto distribuido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona una "cascada automática" junto con `Sav-0.8B`, en la que el modelo pequeño resuelve los casos fáciles y Sav-4B se invoca para los casos de mayor dificultad, una innovación de despliegue más que de arquitectura. Tampoco se detalla si se aplicaron técnicas de atención lineal u otras modificaciones internas respecto al modelo base.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas de sí/no (etiqueta `Noul`), de elección múltiple (etiqueta `Choice`) y numéricas (etiqueta `Score`) en un solo pase.
- Calibración de probabilidades: devuelve probabilidades calibradas (ECE de 0,057 en JevBench-231), aptas para umbrales de decisión en producción.
- Clasificación de texto: el pipeline declarado es `text-classification`.
- Multilingüe limitado: inglés y japonés.
- Integración vía API: compatible con endpoints y con un servidor llama.cpp, además de un cliente Python (`SavClient`).
- Cascada con modelo compañero: puede combinarse con `sahenjp/Sav-0.8B` para enrutar decisiones por dificultad.
- No se documentan capacidades de generación libre de texto, razonamiento multi-paso, tool calling, visión ni audio.

## Casos de uso

- Moderación y filtrado de contenido: clasificar mensajes como aptos o no aptos con umbrales calibrados, usando la salida de sí/no y su probabilidad para ajustar la tasa de falsos positivos (la suite Safety-JA reporta un 0,0 % de falsos positivos).
- Enrutamiento de consultas en atención al cliente: decidir en un único pase a qué categoría o equipo corresponde una consulta, con latencia de unos 148 ms que permite hacerlo en línea.
- Control de calidad en pipelines de datos: responder preguntas numéricas o de elección múltiple sobre registros para etiquetar, puntuar o descartar muestras de forma determinista.
- Verificación de salidas de otros modelos: usar Sav-4B como juez binario calibrado para aceptar o rechazar respuestas generadas por un LLM mayor, aprovechando la calibración para fijar umbrales.
- Detección de inyección de prompts en japonés e inglés: la suite Safety-JA sugiere su uso como filtro de seguridad previo a un modelo generativo.
- Clasificación por lotes en CPU o GPU modesta: con la cuantización Q4_K_M (2,6 GiB) cabe en GPUs de 4 GB, lo que permite desplegarlo en entornos de bajo coste para etiquetado masivo.
- Cascada de bajo coste: enviar primero las consultas a `Sav-0.8B` y derivar solo los casos difíciles a Sav-4B para reducir el coste medio por decisión.

## Benchmarks y rendimiento

| Benchmark | Sav-4B (Q8_0) |
|---|---|
| JevBench-231 (suite de decisiones estructuradas de 231 ítems) | 84,0 % (ECE 0,057) |
| Safety-JA (suite de seguridad e inyección en japonés de 60 ítems) | 98,3 % (0,0 % de falsos positivos) |
| Latencia (P50, GPU local) | ~148 ms |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada según cuantización: Q8_0 requiere 8 GB o más; Q6_K, 6 GB o más; Q5_K_M, 6 GB (equilibrado); Q4_K_M, 4 GB o más.
- GPU recomendadas: no se especifican modelos concretos; la model card solo indica "GPU local" para la latencia de referencia. Por tamaño, una RTX 4090 (24 GB) o una A100/H100 sobran para cualquier cuantización.
- GPU de consumo: sí cabe; Q4_K_M (2,6 GiB) entra en GPUs de 4 GB y Q8_0 (4,3 GiB) en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp mediante `llama-server` (scripts `setup_llama_server.sh` y `serve_cascade.sh` del repositorio), cliente Python `SavClient` y API HTTP. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: latencia P50 de aproximadamente 148 ms en GPU local con Q8_0; el throughput no está disponible.
- Requisitos de entorno: Python 3.12 o 3.13.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sav-4B | ~4,3 B | no disponible | Decisión calibrada de un pase (sí/no, elección, numérico) | Apache-2.0 | Hugging Face (GGUF) y GitHub |
| sahenjp/Sav-0.8B | no disponible | no disponible | Mismo enfoque, modelo compañero rápido para cascada | no disponible en la información | Hugging Face |
| Qwen/Qwen3.5-4B | ~4,3 B | no disponible | LLM generativo generalista | Apache-2.0 | Hugging Face |

La comparación con otros clasificadores-decisores de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Alcance restringido: está diseñado para preguntas estructuradas de sí/no, elección múltiple y numéricas; no es un modelo generativo de propósito general.
- Idiomas limitados a inglés y japonés; el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada, lo que dificulta planificar entradas largas.
- Riesgo de alucinación en el sentido de decisiones erróneas confiadas: aunque las probabilidades están calibradas (ECE 0,057), un umbral mal elegido puede degradar la precisión en dominios alejados de los datos de ajuste.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen3.5-4B puede heredar los sesgos del modelo base.
- Dependencia de la calibración incluida en `merged/`: usar los pesos sin esos parámetros puede invalidar las probabilidades reportadas.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B.
- Ecosistema de despliegue acotado a llama.cpp y al servidor propio del autor; no hay soporte documentado para otros motores de inferencia.
- Métricas reportadas por el propio autor en suites propietarias (JevBench-231 y Safety-JA); no hay validación independiente disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahenjp/Sav-4B
- Modelo compañero: https://huggingface.co/sahenjp/Sav-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Código y servidor API: https://github.com/sahenjp/sav
