# Omega-Factory/Granite-4.2-30B-Turbo-GGUF

## Resumen

Granite-4.2-30B-Turbo-GGUF es una compilación cuantizada y estructuralmente podada del modelo denso ibm-granite/granite-4.2-30b, publicada por Omega-Factory bajo licencia Apache 2.0. El modelo base es un transformer denso de IBM con 25.451.565.056 parámetros y una longitud de contexto declarada de 131.072 tokens, orientado a generación de texto y razonamiento. Esta versión Turbo reduce el peso en disco de 58,56 GB (BF16) a 16,25 GB en la variante recomendada Q4_K_M, un 72,3 % menos, mediante poda de las capas feed-forward y cuantización posterior.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~25 000 millones de parámetros en hardware de gama alta de consumo o en una única GPU profesional, manteniendo métricas de razonamiento cercanas al original. Omega-Factory publica una matriz de precisión con comparativas pareadas (ARC-MC, GSM8K y MATH-500) y pruebas de McNemar para documentar el impacto de la compresión, algo poco habitual en repositorios GGUF.

El repositorio incluye tres cuantizaciones (Q8_0, Q4_K_M e IQ2_M), todas con hashes SHA-256 verificables, y está pensado para su uso con llama.cpp, llama-server y Ollama. La model card advierte explícitamente de que los tamaños indicados son de disco y no de VRAM, por lo que el consumo real en inferencia depende del backend, del batch y de la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (dense), 64 capas, FFN 32768 → 27904 |
| Parametros totales | 25.451.565.056 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (según la model card) |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), IQ2_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM con 64 capas y una anchura de FFN reducida de 32.768 a 27.904 en esta compilación Turbo. La derivación declarada por Omega-Factory consiste en una poda estructural de las capas feed-forward del modelo denso original, seguida de cuantización a GGUF. Esta poda explica la reducción de tamaño más allá de la propia cuantización: el artefacto Q4_K_M ocupa 16.247.354.304 bytes exactos (16,25 GB), frente a los 58,56 GB del BF16 de referencia.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card tampoco describe innovaciones de decodificación especulativa ni mecanismos de atención lineal. El proceso de compresión sí incorpora una validación pareada con intervalos de confianza al 95 % y recuento de flips de McNemar (aciertos que se rompen y se arreglan respecto al BF16), lo que permite acotar el ruido de evaluación en muestras de 200 preguntas.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Razonamiento matemático: GSM8K y MATH-500 evaluados en la model card.
- Razonamiento de sentido común y conocimiento general (ARC-MC).
- Formato GGUF compatible con llama.cpp, llama-server y Ollama.
- Compatible con endpoints (tag `endpoints_compatible` del Hub).
- Capacidad de ejecución con offload completo a GPU (`-ngl 99`) y Flash Attention (`-fa on`).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Despliegue de razonamiento matemático en local: con Q4_K_M (16,25 GB) y 93,50 % en GSM8K, el modelo es adecuado para asistentes de resolución de problemas paso a paso en una estación de trabajo con una sola GPU de 24 GB, sin depender de APIs externas.
- Evaluación comparativa de cuantizaciones: la matriz de precisión y los hashes SHA-256 permiten reproducir las pruebas pareadas y medir el impacto real de cada nivel de compresión antes de fijar una variante en producción.
- Servicio de generación de texto con llama-server: el comando `llama-server -hf ... -ngl 99 --port 8080` expone una API HTTP compatible con clientes OpenAI, útil para prototipos internos de chat o resumen documental.
- Ejecución en Ollama para equipos de desarrollo: la variante `ollama run hf.co/Omega-Factory/Granite-4.2-30B-Turbo-GGUF` facilita pruebas rápidas en portátiles con GPU de gama alta sin configurar llama.cpp manualmente.
- Escenarios de borde con IQ2_M: la variante de 10,56 GB permite desplegar el modelo en GPUs de 12-16 GB asumiendo una caída de 4-5,5 puntos porcentuales en ARC-MC y GSM8K, aceptable cuando prima la disponibilidad sobre la precisión.
- Investigación sobre poda de capas FFN: el repositorio documenta la derivación (poda + cuantización) y los flips de McNemar, lo que lo convierte en un punto de partida para estudiar la robustez de modelos densos frente a compresión agresiva.
- Generación de texto en inglés con contexto largo: los 131.072 tokens declarados permiten tareas de resumen o análisis de documentos extensos, siempre que la VRAM y el KV cache lo permitan.

## Benchmarks y rendimiento

Resultados publicados por Omega-Factory sobre 200 preguntas por tarea (evaluación pareada, decodificación greedy con `temperature = 0.0`, `seed = 42`):

| Variante | Tamano disco | ARC-MC | GSM8K | MATH-500 |
|---|---:|---:|---:|---:|
| Base-BF16 | 58,56 GB | 95,50 % | 92,00 % | 40,50 % |
| Q8_0 | 27,05 GB | 92,50 % (-3,00 pp) | 91,50 % (-0,50 pp) | 41,00 % (+0,50 pp) |
| Q4_K_M (recomendada) | 16,25 GB | 94,50 % (-1,00 pp) | 93,50 % (+1,50 pp) | 40,00 % (-0,50 pp) |
| IQ2_M | 10,56 GB | 91,50 % (-4,00 pp) | 86,50 % (-5,50 pp) | 38,50 % (-2,00 pp) |

Intervalos de confianza al 95 % para Q4_K_M: ARC-MC [-3,78, 1,78], GSM8K [-2,30, 5,30], MATH-500 [-5,79, 4,79]. Al cruzar cero, la model card concluye que la variante Q4_K_M no se separa estadísticamente del BF16 en esta muestra. Los flips de McNemar para Q4_K_M son: ARC-MC 5 rotos / 3 arreglados; GSM8K 6 rotos / 9 arreglados; MATH-500 15 rotos / 14 arreglados.

## Requisitos de hardware

- VRAM estimada: no hay medición oficial de VRAM; los tamaños indicados son de disco. Como referencia, Q4_K_M ocupa 16,25 GB de pesos, a los que hay que sumar el KV cache según contexto y batch.
- GPU recomendadas: NVIDIA H200 (host de evaluación declarado por el autor) para la variante Q4_K_M con offload completo; GPU profesionales tipo A100 o H100 para contexto largo.
- GPU de consumo: Q4_K_M (16,25 GB) puede caber en RTX 4090 (24 GB) y en GPUs de 24 GB en general, dejando margen para KV cache moderado. IQ2_M (10,56 GB) es la opción para GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier backend compatible con GGUF; el tag `endpoints_compatible` sugiere integración con endpoints del Hub.
- Parámetros de ejecución recomendados: `-ngl 99 -fa on` para offload total con Flash Attention; `temperature = 0.6-0.7` y `min_p = 0.01` para chat interactivo; `temperature = 0.0` y `seed = 42` para evaluación determinista.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Granite-4.2-30B-Turbo (Q4_K_M) | 25,45 B (podado) | 131.072 | Apache 2.0 | GGUF | Poda FFN + cuantización; validación pareada publicada |
| ibm-granite/granite-4.2-30b (base BF16) | 25,45 B | 131.072 | Apache 2.0 | safetensors | Referencia sin comprimir; 58,56 GB |
| Alternativas de ~30B densos cuantizados | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados en la información proporcionada |

La comparativa con otras familias de modelos del mismo tamaño no puede completarse con datos verificados a partir de la información disponible; se indica como no disponible para no introducir cifras sin respaldo.

## Limitaciones y advertencias

- La poda de capas FFN altera el modelo respecto al base; aunque las métricas agregadas se mantienen dentro del error de medición, pueden existir diferencias a nivel de prompt no capturadas por la muestra de 200 ítems.
- Los benchmarks publicados usan 200 preguntas por tarea, un tamaño muestral pequeño; los intervalos de confianza cruzan cero en las tres métricas para Q4_K_M, lo que impide afirmar equivalencia exacta con BF16.
- Los tamaños de artefacto son de disco, no de VRAM; el consumo real depende del backend, batch y longitud de contexto y debe perfilarse antes de desplegar.
- El modelo está etiquetado únicamente en inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación inherente a modelos generativos de este tamaño; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la model card proporcionada.
- El campo `base_model_relation` del Hub figura como `quantized` por limitación del esquema, aunque la derivación real incluye poda; conviene revisar la procedencia antes de asumir equivalencia con el base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base de IBM y las condiciones de la model card original para el despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Omega-Factory/Granite-4.2-30B-Turbo-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Página de release con benchmarks y recibos: https://omega-factory.ai/models/granite-4-2-30b-turbo-gguf-v1
- Model card verificada: https://omega-factory.ai/models/granite-4-2-30b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
