# prabanta-dev/Qwen4-35B-A3B-JNS

## Resumen

Qwen4-35B-A3B-JNS es una conversión al formato JNS del modelo Qwen4-35B-A3B de Alibaba Cloud, realizada por el desarrollador independiente prabanta-dev para su motor de inferencia Janas-LLM, escrito en C. El modelo original es un transformer de tipo mixture of experts (MoE) con 256 expertos, 35 mil millones de parámetros totales y 3 mil millones de parámetros activos por token, e incorpora un bloque de predicción multi-token (MTP). Esta conversión no modifica los pesos más allá de la cuantización: reordena los tensores del GGUF de ggml-org en las regiones del formato JNS y separa los tensores que llama.cpp fusiona.

La relevancia de esta ficha es doble. Por un lado, documenta una alternativa de inferencia en CPU para un modelo MoE grande, con cifras medidas por el autor: 92,7 tokens/s de preprocesado y 23,3 tokens/s de generación para un prompt de 512 tokens en un Intel Core Ultra 9 185H, y 75,9 y 20,2 tokens/s respectivamente con 4.096 tokens de contexto. Por otro, sirve como ejemplo de un ecosistema de formatos propietarios de motores de inferencia alternativos a llama.cpp, con validación cruzada de logits frente a este último.

El repositorio ocupa 70,8 GB e incluye dos cuantizaciones Q4_K_M (una de ellas con importance matrix, ya no publicada por ggml-org) y sus bloques MTP en Q8_0. La licencia de los pesos es Apache 2.0, heredada de Qwen, mientras que el motor Janas-LLM se distribuye bajo GPL-3.0-or-later. El modelo no tiene descargas ni likes en el momento de redactar esta ficha, y su model card no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture of experts (MoE) con 256 expertos y bloque de predicción multi-token (MTP); atención dispersa (sparse attention) según la model card |
| Parametros totales | 35 mil millones (aproximado, según el nombre del modelo) |
| Parametros activos | 3 mil millones por token |
| Longitud de contexto | no disponible (la model card menciona lecturas de atención dispersa más allá de 2.048 posiciones y pruebas con 4.096 tokens, pero no declara la ventana máxima) |
| Tipos de cuantizacion | Q4_K_M (con y sin importance matrix), MTP en Q8_0; formato propietario JNS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); motor Janas-LLM bajo GPL-3.0-or-later |
| Formato de pesos | JNS (formato del motor Janas-LLM); origen GGUF de ggml-org |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos con 256 expertos y 3 mil millones de parámetros activos por token, según la model card. Incorpora un bloque de predicción multi-token (MTP) que genera borradores del siguiente token, lo que permite decodificación especulativa interna: el autor reporta que, con el primer archivo del repositorio, el borrador del bloque MTP coincide con el siguiente token real del modelo en el 60,6% de las posiciones sobre 512 tokens de prosa en italiano. La model card menciona además atención dispersa, que en las pruebas lee posiciones más allá de 2.048 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card de esta conversión no los detalla y la del modelo base no se ha proporcionado. La conversión en sí no reentrena ni modifica los pesos: cada tensor del GGUF se escribe en su propio tipo dentro de las regiones del formato JNS, y los tensores que el conversor de llama.cpp fusiona (matrices down e inject de los streams, queries de atención con su gate, beta y alpha de las capas recurrentes) se separan tal como aparecen en el checkpoint original. El bloque MTP se copia tal cual del GGUF de ggml-org, omitiendo su embedding de tokens y su cabeza de salida porque se usan los del modelo principal.

## Capacidades

- Generación de texto en el formato de chat del modelo, con soporte de los niveles de esfuerzo de razonamiento `low`, `high`, `xhigh` o desactivado, según la model card.
- Razonamiento multi-paso mediante los niveles de esfuerzo configurables y el bloque MTP de decodificación especulativa.
- Soporte de herramientas (tools) integrado en el motor Janas-LLM, según la model card.
- Procesamiento de imágenes no soportado todavía: la model card indica explícitamente que Janas aún no ejecuta las capacidades de visión del modelo.
- Inferencia en CPU y en GPU mediante Vulkan, con lectura desde disco de los expertos que no caben en memoria.
- Capacidades multilingües: la model card solo aporta evidencia empírica de C, italiano e inglés en las pruebas de validación de logits; no se declara una lista oficial de idiomas.

## Casos de uso

- Inferencia local en portátiles sin GPU dedicada: el modelo corre en la CPU de un Core Ultra 9 185H a 23,3 tokens/s con prompts de 512 tokens, lo que permite asistentes de texto interactivos en equipos de consumo con 32,9 GB de disco libre para los pesos.
- Despliegue en equipos con memoria limitada: al leer del disco los expertos que no caben en RAM, el modelo puede ejecutarse en máquinas con menos memoria que el tamaño total de los pesos, a costa de latencia adicional en la carga de expertos.
- Generación de código asistida en local: el formato de chat y el soporte de herramientas del motor permiten integrar el modelo en editores o terminales que invoquen funciones externas, sin depender de servicios en la nube.
- Razonamiento con esfuerzo configurable: los niveles `low`, `high` y `xhigh` permiten ajustar el coste computacional por consulta, útil en pipelines por lotes donde se prioriza el throughput frente a la profundidad del razonamiento.
- Experimentación con formatos de inferencia alternativos: investigadores que comparan motores pueden usar los archivos JNS y las cifras de coincidencia de logits frente a llama.cpp (97,4% en prosa inglesa de 4.096 tokens) como referencia de fidelidad de la cuantización.
- Procesamiento de prosa multilingüe en inglés, italiano y C: las pruebas del autor cubren estos idiomas con ventanas de hasta 4.096 tokens, adecuadas para resumen y análisis de documentos técnicos.
- Decodificación especulativa con MTP: el bloque MTP en Q8_0 (0,93 GB) permite acelerar la generación en el motor Janas aprovechando que el borrador coincide con el token real en más del 60% de las posiciones en las pruebas del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta métricas de fidelidad de la conversión y de velocidad medidas por el autor:

| Metrica | Resultado |
|---|---|
| Coincidencia del token más probable frente a llama.cpp, C (2 textos de 512 tokens) | 491 y 496 posiciones de 512; diferencia media de logits 0,268 y 0,216 |
| Coincidencia frente a llama.cpp, prosa italiana (2 textos de 512 tokens) | 457 y 462 posiciones de 512; diferencia media 0,248 y 0,278 |
| Coincidencia frente a llama.cpp, prosa inglesa (4.096 tokens) | 3.991 posiciones (97,4%); diferencia media 0,279 |
| Coincidencia en posiciones posteriores a 2.048 (atención dispersa) | 2.001 de 2.048 (97,7%) |
| Velocidad en CPU (Core Ultra 9 185H), prompt 512 tokens | 92,7 tokens/s de preprocesado; 23,3 tokens/s de generación |
| Velocidad en CPU, prompt 4.096 tokens | 75,9 tokens/s de preprocesado; 20,2 tokens/s de generación |
| Coincidencia del borrador MTP con el siguiente token real (512 tokens de prosa italiana) | 60,6% de las posiciones |
| Fidelidad del primer archivo frente a Q8_0 de llama.cpp (4 textos de 512 tokens) | token más probable en 480, 491, 438 y 439 posiciones; diferencia media 0,464, 0,325, 0,361 y 0,389 |

Las mediciones de velocidad se tomaron el 6 de diciembre de 2026 con `janas-bench`, prosa, 64 tokens de respuesta, decodificación greedy, solo CPU, sobre el archivo `qwen4-35b-a3b-q4km.jns`. Las de fidelidad, el 7 de diciembre de 2026 con llama.cpp compilado el 4 de diciembre de 2026.

## Requisitos de hardware

- VRAM/RAM: los pesos Q4_K_M ocupan 32,90 GB (versión con importance matrix) o 36,01 GB (versión sin importance matrix), más 0,93 GB del bloque MTP. El motor puede leer del disco los expertos que no caben en memoria, por lo que el requisito estricto es de espacio en disco, no de RAM.
- GPU recomendadas: no disponible; la model card solo confirma soporte de GPU mediante Vulkan, sin modelos concretos ni cifras de VRAM.
- CPU: el autor reporta funcionamiento en un Intel Core Ultra 9 185H (portátil) con las velocidades indicadas arriba.
- ¿Cabe en GPU de consumo? No disponible; con 32,9-36 GB de pesos en Q4_K_M, no cabe en GPUs de consumo de 24 GB sin recurrir a la lectura desde disco o a cuantizaciones más agresivas no publicadas en este repositorio.
- Opciones de despliegue: Janas-LLM (Linux, Windows y macOS) mediante `janas-get` y `janas-chat`, o conversión desde el GGUF de ggml-org con `janas-get qwen4-35b-a3b --from-gguf`. Los archivos JNS solo los lee Janas-LLM; para llama.cpp, vLLM u Ollama habría que usar el GGUF original de ggml-org.
- Latencia y throughput: 92,7 tokens/s de preprocesado y 23,3 tokens/s de generación con 512 tokens de prompt; 75,9 y 20,2 tokens/s con 4.096 tokens, en CPU y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-JNS (esta ficha) | 35B / 3B | no disponible | Apache 2.0 | JNS, solo Janas-LLM |
| Qwen4-35B-A3B (original) | 35B / 3B | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen4-35B-A3B-GGUF (ggml-org) | 35B / 3B | no disponible | Apache 2.0 | GGUF Q4_K_M y MTP Q8_0, para llama.cpp y derivados |
| llama.cpp (referencia de motor) | — | — | MIT | Motor de inferencia; usado como referencia de logits en las pruebas del autor |

No se dispone de datos de benchmarks estándar para comparar el rendimiento del modelo frente a alternativas de la misma categoría; la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Los archivos JNS solo los lee el motor Janas-LLM; no son compatibles con llama.cpp, vLLM, Ollama ni TGI. Para esos motores hay que usar el GGUF original de ggml-org.
- El repositorio no tiene descargas ni likes y el autor es independiente; no está respaldado por Alibaba Cloud ni por ggml-org, según la propia model card.
- El archivo `qwen4-35b-a3b-q4km.jns` se convirtió a partir de un Q4_K_M con importance matrix que ggml-org ya no publica en ninguna revisión, por lo que no se puede reconstruir desde fuentes públicas; solo se puede verificar su SHA-256.
- La versión con importance matrix es la más fiel a Q8_0 según las pruebas del autor, pero la versión sin ella (`gq4km.jns`) es la que se descarga por defecto con `janas-get`.
- Las capacidades de visión del modelo base no están implementadas en Janas-LLM.
- No se declaran idiomas soportados oficialmente; la evidencia empírica se limita a C, italiano e inglés.
- No hay datos publicados de sesgos, tasa de alucinación ni evaluación de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el motor Janas-LLM está bajo GPL-3.0-or-later, lo que puede afectar a la distribución de productos que lo integren.
- Las cifras de velocidad y fidelidad son mediciones del autor en un hardware concreto y una fecha concreta; no se han replicado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabanta-dev/Qwen4-35B-A3B-JNS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio del motor Janas: https://github.com/prabanta-dev/janas
- README de Janas: https://github.com/prabanta-dev/janas#readme
- Documentación de funcionalidades: https://github.com/prabanta-dev/janas/blob/main/docs/features.md
- Releases de Janas: https://github.com/prabanta-dev/janas/releases/latest
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
