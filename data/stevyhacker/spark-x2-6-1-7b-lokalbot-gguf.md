# stevyhacker/Spark-X2.6-1.7B-LokalBot-GGUF

## Resumen

Spark-X2.6-1.7B-LokalBot-GGUF (v4) es un ajuste fino cuantizado en formato GGUF del modelo base XHToken/Spark-X2.6-1.7B, desarrollado por Stevan Bogosavljević (usuario stevyhacker) para su proyecto LokalBot. El modelo está especializado en tareas concretas de productividad local: extracción de notas de reunión, decisiones y acciones, retención de memoria de contexto personal y extracción de foco para resúmenes diarios, en inglés y serbio (tanto en alfabeto latino como cirílico).

El modelo cuenta con 1.707.657.216 parámetros en pesos completos y se distribuye como un único fichero Q4_K_M de 1,107 GB calibrado con imatrix. Su relevancia radica en que el modelo base presentaba fallos sistemáticos (0/6 en Golden6, 0/28 en Private28, 0/21 en Blind21) por emitir `"hasMore": true` en todas las reuniones y generar serbio en latino sobre transcripciones en cirílico; el ajuste fino corrige ambos bloqueos por completo y ofrece un rendimiento competitivo frente a Qwen3.5-2B-LokalBot-v4 con un tamaño ligeramente menor.

La ficha se basa en la información disponible en Hugging Face y la model card; no se dispone de documentación adicional sobre el modelo base más allá de la referenciada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | spark2_5 (según metadatos GGUF `general.architecture`); transformer no especificado en detalle |
| Parametros totales | 1.707.657.216 (1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de uso con `-c 16384`; validado en el suite `SparkX26` con 16K) |
| Tipos de cuantizacion | Q4_K_M (calibrado con imatrix); el repo solo contiene el fichero Q4_K_M |
| Idiomas soportados | en, sr (serbio en latino y cirílico) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16 convertido vía llama.cpp b13548 y cuantizado a Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.6-1.7B se ajusta mediante LoRA en BF16 con rango 32, alpha 64, dropout 0.10, weight decay 0.05 y tasa de aprendizaje 8.0e-5 con schedule coseno. El entrenamiento se prolonga 2.0 épocas (498 pasos de optimizador, batch efectivo 16) sobre las 168 capas lineales (33,5M parámetros entrenables), y la fusión se realiza en FP32 con `scale=0.85`. Posteriormente se convierte a F16 GGUF con llama.cpp b13548, se calibra con un imatrix de 64 fragmentos bilingües (EN/SR-Latino/SR-Cirílico/JSON) y se cuantiza a Q4_K_M.

Los datos de entrenamiento son 4.117 filas sintéticas verificadas con Swift, con licencias Apache-2.0 y ODC-By, sin reuniones privadas en el conjunto de entrenamiento. El entrenamiento se comparte con Qwen3.5-2B-LokalBot-v4, lo que permite comparar ambos modelos sobre las mismas suites de evaluación. No se detalla si hubo fases de RLHF o DPO, ni la composición exacta del dataset más allá de la naturaleza sintética y bilingüe.

## Capacidades

- Generación de texto en inglés y serbio (latino y cirílico).
- Extracción estructurada de notas de reunión: decisiones, acciones y propietarios.
- Retención de memoria de contexto personal (suite Memory120: 105/120).
- Extracción de foco para resúmenes diarios (DayDigest: 96,9% recall, 81,5% own-line, 0 ruido).
- Soporte de tool calling nativo (6/6 en `SparkX26`).
- Salida estructurada en JSON validada mediante validador (76 rechazos en Blind21, 93 en Private28).
- Razonamiento de un solo turno en preguntas y respuestas (Ask single-turn: 12/20).
- No dispone de capacidades multimodales (sin codificador de visión ni `mmproj`).
- El modo agente multi-turno no funciona correctamente (0/4 en Ask multi-turn Agent).

## Casos de uso

- Extracción automática de notas de reunión en local: el modelo procesa transcripciones de hasta 16K tokens y devuelve decisiones, acciones y propietarios en JSON estructurado, con tasas de recall de acciones del 35,3% en Blind21 y 38,8% en Private28, y resolución de propietarios del 51,6% y 52,8% respectivamente. Es adecuado porque el ajuste corrige el fallo del modelo base que emitía `"hasMore": true` en todas las reuniones.
- Resúmenes diarios de foco personal: con DayDigest (96,9% recall, 81,5% own-line, 0 ruido), el modelo extrae las líneas relevantes del día sin introducir ruido, lo que lo hace apto para un digest local de productividad.
- Memoria de contexto personal: con 105/120 en Memory120, el modelo retiene y recupera información de contexto personal en inglés y serbio, útil para asistentes personales locales que no envían datos a la nube.
- Tool calling en pipelines ligeros: con 6/6 en `SparkX26` native tools, puede integrarse en flujos que requieran invocar funciones locales (calendario, ficheros, notas) con salida JSON validada.
- Procesamiento bilingüe serbio (latino y cirílico): el ajuste resuelve el problema del modelo base que generaba serbio en latino sobre transcripciones en cirílico, por lo que es adecuado para entornos de trabajo en Serbia con mezcla de alfabetos.
- Despliegue en dispositivos con recursos limitados: con 1,107 GB en Q4_K_M y 16K de contexto, cabe en GPUs de consumo y en servidores ligeros, permitiendo ejecutar el modelo con llama.cpp en local sin dependencia de la nube.
- Evaluación y validación de salidas estructuradas: el modelo está pensado para pasar por un validador (76 rechazos en Blind21, 93 en Private28), lo que encaja en pipelines que requieran verificación estricta de JSON antes de persistir datos.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan Spark-v4 (1,107 GB) con el modelo base stock Spark-1.7B y con Qwen3.5-2B-v4 (1,285 GB), en modo Thinking: Off con llama.cpp b13548:

| Suite / Metrica | Stock Spark-1.7B | Spark-v4 (1,107 GB) | Qwen3.5-2B-v4 (1,285 GB) |
|---|---:|---:|---:|
| Blind21 completado | 0/21 | 21/21 | 21/21 |
| Blind21 recall de acciones (2-word estricto) | 0,0% | 35,3% (28,2%) | 27,1% (18,8%) |
| Blind21 aciertos limpios / precision | 0 / 0,0% | 27 / 20,8% | 15 / 10,9% |
| Blind21 propietarios resueltos | 0,0% | 51,6% | 26,5% |
| Blind21 rechazos del validador | - | 76 | 97 |
| Blind21 latencia mediana / reunion | - | 12,75 s | 14,41 s |
| Private28 recall de acciones (2-word estricto) | 0,0% | 38,8% (36,1%) | 39,5% (26,5%) |
| Private28 propietarios resueltos / rechazos | 0,0% / 310 | 52,8% / 93 | 38,3% / 122 |
| DayDigest recall / own-line / ruido | 95,4% / 70,8% / 0 | 96,9% / 81,5% / 0 | 90,8% / 63,1% / 0 |
| Memory120 global | 65/120 | 105/120 | 107/120 |
| Golden6 completado / trampas / acciones usuario | 0/6 · 12/12 · 0/13 | 6/6 · 12/12 · 12/13 | 6/6 · 11/12 · 7/13 |
| SparkX26 contexto 16K / tools nativos | 5/6 · 5/6 | 6/6 · 6/6 | 6/6 · 6/6 |
| Ask single-turn | 15/20 | 12/20 | 13/20 |
| Ask multi-turn Agent | 1/4 | 0/4 | 3/4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores corresponden a suites específicas del proyecto LokalBot.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para los pesos Q4_K_M, más overhead de contexto KV; con 16K de contexto el consumo total depende de la arquitectura y de la implementación (no se proporciona cifra exacta).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño (1,7B en Q4_K_M), el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y superiores, así como para GPUs de datacenter (A100, H100) si se requiere mayor concurrencia.
- Cabe en GPU de consumo: sí, con 1,107 GB de pesos es viable en cualquier GPU con al menos 2-4 GB de VRAM libre, dependiendo de la longitud de contexto.
- Opciones de despliegue: llama.cpp (>= b13548) con `llama-server`, `-c 16384 -ngl 99 --jinja`; compatible con endpoints (tag `endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: latencia mediana de 12,75 s por reunión en Blind21 (frente a 14,41 s de Qwen3.5-2B-v4) en el entorno de evaluación del autor con llama.cpp b13548. No se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Blind21 completado | Memory120 | Ask multi-turn | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Spark-X2.6-1.7B-LokalBot-GGUF (v4) | 1,7B | 16K | 21/21 | 105/120 | 0/4 | Apache-2.0 | Hugging Face (GGUF Q4_K_M, 1,107 GB) |
| Qwen3.5-2B-LokalBot-v4 | ~2B | 16K (validado en SparkX26) | 21/21 | 107/120 | 3/4 | Apache-2.0 (según model card) | Hugging Face (1,285 GB) |
| Spark-X2.6-1.7B (stock) | 1,7B | no disponible | 0/21 | 65/120 | 1/4 | Apache-2.0 | Hugging Face (modelo base) |

Spark-v4 supera a Qwen3.5-2B-v4 en Blind21 (recall de acciones 35,3% frente a 27,1%; propietarios resueltos 51,6% frente a 26,5%; latencia 12,75 s frente a 14,41 s) y en Golden6 (acciones de usuario 12/13 frente a 7/13), pero queda por detrás en Memory120 (105 frente a 107), Ask multi-turn (0/4 frente a 3/4) y Ask single-turn (12/20 frente a 13/20). Frente al modelo base stock, la mejora es sustancial en todas las suites.

## Limitaciones y advertencias

- Multi-turn Ask Agent: 0/4; el razonamiento multi-paso con herramientas no funciona correctamente. El autor planea un reentrenamiento v5 con trayectorias multi-turn y Shadow.
- Solo texto: no dispone de codificador de visión ni `mmproj`; para entrada multimodal hay que usar Qwen3.5-2B-LokalBot-GGUF o Qwen3.5-4B-LokalBot-GGUF.
- Riesgo de alucinación: no se documenta explícitamente, pero el modelo está diseñado para pasar por un validador (76 rechazos en Blind21, 93 en Private28), lo que indica que parte de sus salidas no superan la validación estricta de JSON.
- Sesgos conocidos: no se documentan en la información disponible.
- Limitaciones de idioma: solo inglés y serbio (latino y cirílico); no se garantiza rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial; tanto los pesos base como los datos de entrenamiento son Apache-2.0 / ODC-By.
- Caveat de producción: el modelo está especializado en tareas LokalBot (notas de reunión, memoria personal, digest diario); su uso fuera de ese dominio no está evaluado. El contexto validado es de 16K tokens; no se documenta comportamiento más allá.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo recién publicado y sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/stevyhacker/Spark-X2.6-1.7B-LokalBot-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Proyecto LokalBot: https://github.com/stevyhacker/LokalBot
- Modelo comparable (Qwen3.5-2B-LokalBot-GGUF): https://huggingface.co/stevyhacker/Qwen3.5-2B-LokalBot-GGUF
- Perfil del autor: https://stevan.bogosavljevic.me/
- X del autor: https://x.com/stevyhacker
- LinkedIn del autor: https://www.linkedin.com/in/stevan-bogosavljevic/
