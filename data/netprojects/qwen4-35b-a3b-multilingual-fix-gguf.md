# netprojects/Qwen4-35B-A3B-Multilingual-Fix-GGUF

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-GGUF es una conversión a formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario netprojects. Se trata de un artefacto de cuantización que incorpora un adaptador LoRA de corrección multilingüe (el "Multilingual Fix" de LPFchan, de rango 37) fusionado en la cabeza de salida del modelo antes de la cuantización, de modo que no se requiere cargar un LoRA separado en tiempo de inferencia. El resultado es un único fichero GGUF autónomo listo para usarse con llama.cpp.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 56.380 millones de parámetros totales según los pesos en safetensors, del que se activan unos 3.000 millones por token (de ahí la denominación A3B). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que el artefacto está pensado para ejecución local en hardware de consumo mediante llama.cpp, con dos cuantizaciones disponibles (Q4_K_M y Q3_K_M). El propio autor advierte que solo se ha verificado la integridad estructural de los tensores, no la calidad de inferencia ni el comportamiento multilingüe en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token (designacion A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M y Q3_K_M (GGUF); cabeza de salida adaptada en BF16 |
| Idiomas soportados | No disponibles (el adaptador se denomina "Multilingual Fix" y se documenta una prueba manual en griego) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, commit de conversion 72a780e6a6b5e64aee96379f67765760003d7948) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) en el que solo una fraccion de los parametros totales (unos 3.000 millones de 56.380 millones) se activa por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de parametros elevada. El checkpoint base corresponde a la revision 1207 de Qwen, que incluye pesos MTP (multi-token prediction) actualizados; estos tensores de borrador se exportan en Q3_K dentro de la cuantizacion Q3_K_M y en Q4_K dentro de la Q4_K_M, con sus tensores de normalizacion en F32.

Sobre ese modelo base se aplica el adaptador LoRA "Multilingual Fix" de LPFchan (rango 37), que se fusiona en la cabeza de salida antes de la cuantizacion. La cabeza adaptada se mantiene en BF16 mientras el resto de pesos sigue el esquema mixto Q4_K_M del conversor de llama.cpp. El autor declara que los 912 tensores estan contabilizados y que la cabeza de salida BF16 es identica byte a byte a la del maestro fusionado. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento del modelo base ni sobre el proceso de alineacion (RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en multiples idiomas, con enfasis declarado en la correccion multilingue gracias al adaptador fusionado.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B.
- Soporte de modo de razonamiento controlable mediante el flag `--reasoning off` en llama.cpp (etiquetas think en la model card del base, no verificadas en este artefacto).
- Capacidad de decodificacion especulativa mediante los tensores MTP incluidos, aunque el autor indica que la especulacion esta desactivada en el quickstart y que la tasa de aceptacion y la ganancia de velocidad no estan verificadas.
- Soporte de plantillas Jinja (`--jinja`) para formateo de conversaciones.
- Capacidad de busqueda n-gram bajo demanda en disco mediante `--lazy-mode on`.
- No incluye proyector de vision: el artefacto es solo de texto.

## Casos de uso

- Inferencia local multilingue en estaciones de trabajo: el fichero GGUF Q4_K_M permite ejecutar un MoE de 56.000 millones de parametros en hardware de consumo con llama.cpp, manteniendo la cabeza de salida en BF16 para preservar la correccion del adaptador.
- Correccion de respuestas en idiomas minoritarios: el adaptador Multilingual Fix busca mitigar degradaciones de calidad en lenguas distintas del ingles; util en generacion de contenido en griego, castellano u otras lenguas europeas.
- Asistentes conversacionales autoalojados: al ser Apache 2.0 y ejecutable en local, encaja en despliegues con requisitos de privacidad donde no se puede enviar datos a APIs externas.
- Prototipado rapido de aplicaciones de texto: la disponibilidad de dos cuantizaciones (Q3_K_M y Q4_K_M) permite ajustar el equilibrio entre calidad y huella en disco segun el hardware disponible.
- Evaluacion comparativa de adaptadores: util para investigadores que quieran medir el efecto del LoRA Multilingual Fix frente al modelo base sin gestionar un LoRA separado.
- Pruebas de decodificacion especulativa con MTP: los tensores de borrador incluidos permiten experimentar con especulacion multi-token en llama.cpp, aunque el autor no valida su rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la inferencia en tiempo de ejecucion y la calidad multilingue no se han probado para este artefacto, y que la evaluacion del adaptador upstream se documenta por separado en el repositorio de LPFchan.

## Requisitos de hardware

- VRAM estimada: no disponible de forma medida; el tamano del repositorio es de 66,2 GB, pero el autor advierte que el tamano en disco no equivale a un requisito de RAM medido.
- Cuantizacion Q4_K_M: adecuada para GPU con 24 GB o mas (RTX 4090, A100 40 GB, H100) si se descargan expertos a RAM; en configuraciones con poca VRAM, llama.cpp puede hacer offload parcial.
- Cuantizacion Q3_K_M: opcion mas ligera para equipos con menos VRAM, a costa de mayor perdida de calidad.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con offload parcial de expertos a RAM del sistema; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) es el soporte documentado; compatibilidad con vLLM, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles; la especulacion MTP esta desactivada en el quickstart y su ganancia no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Multilingual-Fix-GGUF (este) | 56,38 mil millones | ~3 mil millones | No disponible | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 56,38 mil millones | ~3 mil millones | No disponible | Apache 2.0 | Safetensors |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | 56,38 mil millones (base + LoRA) | ~3 mil millones | No disponible | No disponible | LoRA (adaptador) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La inferencia en tiempo de ejecucion no ha sido probada por el autor; solo se verifico la integridad estructural de los 912 tensores y la identidad byte a byte de la cabeza de salida BF16.
- La calidad multilingue del adaptador no esta validada en este artefacto; la prueba en griego se describe como comprobacion manual, no como benchmark.
- La decodificacion especulativa MTP no esta validada: la tasa de aceptacion, la paridad de salida y la ganancia de velocidad son desconocidas.
- No incluye proyector de vision, por lo que no admite entradas de imagen.
- Los sesgos conocidos del modelo base no se documentan en la informacion disponible; al ser un derivado de Qwen4, hereda los sesgos de su dataset de entrenamiento, no detallado aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- El flag `--lazy-mode on` solicita busqueda n-gram bajo demanda en disco; el tamano del repositorio (66,2 GB) no debe interpretarse como requisito de RAM medido.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el artefacto cuantizado.
- La fecha de creacion del repositorio (2026-12-08) y el bajo numero de likes (0) sugieren un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-Multilingual-Fix-GGUF
- Guia de ejecucion local: https://huggingface.co/netprojects/Qwen4-35B-A3B-Multilingual-Fix-GGUF/blob/main/RUN-QWEN4-LOCALLY.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Adaptador LoRA upstream: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/tree/b34eb577a3a488f593a992c8f7a2f82cbf940a67
- Commit del checkpoint base con pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
