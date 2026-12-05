# q-project/Qwen4-35B-A3B-QVolta

## Resumen

Qwen4-35B-A3B-QVolta es una conversión de pesos del modelo Qwen/Qwen4-35B-A3B (un modelo MoE de 35 000 millones de parámetros totales con 3 000 millones activos, según la nomenclatura del ID) realizada por el usuario q-project para el runtime Q-Volta, un motor de inferencia con backend CUDA. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución de pesos en el formato propietario `.qv` del proyecto Q-Volta, con matrices de expertos cuantizadas a 3 bits y matrices densas a 4 bits, más una tabla n-gram a 4 bits.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de conversión de pesos orientada a hardware de gama alta pero con memoria limitada: el autor reporta ejecutar el modelo con una ventana de contexto de 131 072 tokens en una única Tesla V100 de 16 GB, algo que con pesos en bf16 sería imposible. Por otro, ilustra el ecosistema de runtimes alternativos (Q-Volta) que compiten con llama.cpp, vLLM o TGI mediante decodificación especulativa multi-token (MTP) y cuantización agresiva.

El modelo base Qwen4-35B-A3B no está documentado en la información proporcionada más allá de su identificador y revisión; por tanto, los detalles de arquitectura, entrenamiento y capacidades del modelo original se marcan como no disponibles cuando no pueden inferirse con rigor del ID o de la model card de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferido de la nomenclatura A3B del modelo base); detalles no disponibles |
| Parametros totales | 35 000 millones (según ID del modelo base) |
| Parametros activos | 3 000 millones (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 131 072 tokens (configuración de servidor reportada por el autor) |
| Tipos de cuantizacion | Expertos a 3 bits, matrices densas a 4 bits, tabla n-gram a 4 bits (formato Q-Volta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.qv` (formato propietario de Q-Volta); tres ficheros en el repositorio, 27,7 GB en total |
| Modelo base | Qwen/Qwen4-35B-A3B, revisión `849378c8db0d4537b7c6731738147378729d8920` |
| Runtime requerido | Q-Volta con CUDA, commit `90bf635` o posterior (rama `qwen4-native`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen4-35B-A3B más allá de lo que sugiere el identificador: un transformer con mezcla de expertos (MoE) de 35 000 millones de parámetros totales y 3 000 millones activos por token. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, fases de RLHF/DPO ni innovaciones de atención del modelo original.

Lo que sí está documentado es el proceso de conversión y el runtime. Q-Volta es un motor de inferencia que carga pesos en su formato `.qv` y ofrece un servidor (`qv_server`) con backend CUDA. La conversión aplica cuantización mixta: 3 bits para las matrices de expertos (la mayor parte del peso del modelo) y 4 bits para las matrices densas y la tabla n-gram. El servidor soporta decodificación especulativa multi-token (MTP) con profundidad configurable (`--mtp-depth 1` en la invocación de ejemplo), donde cada propuesta del cabezal MTP se verifica contra el modelo principal. Según el autor, en la compilación `90bf635` la decodificación greedy ordinaria supera en throughput a MTP en el benchmark de 4096 tokens, aunque MTP aceptó 315 de 315 propuestas en cinco ejecuciones.

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation`; el modelo es de tipo texto entrada/salida, sin indicios de multimodalidad en la información disponible.
- Razonamiento y respuesta a preguntas: el ejemplo del autor muestra una respuesta correcta ("Paris") a una petición de 131 040 tokens de entrada, lo que evidencia manejo de contexto muy largo.
- Decodificación especulativa MTP: el runtime permite activar un cabezal MTP con verificación greedy; con `temperature` a 0 se usa verificación MTP greedy.
- Contexto largo: ventana configurada de 131 072 tokens, validada en una V100 de 16 GB.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el autor no declara idiomas.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en una sola GPU de 16 GB: con 131 072 tokens de contexto y cuantización a 3-4 bits, el modelo puede resumir o extraer información de contratos, informes o expedientes completos en una Tesla V100, un hardware de segunda mano ampliamente disponible.
- Análisis de repositorios de código: la ventana larga permite introducir varios ficheros fuente y hacer preguntas cruzadas sobre dependencias o bugs, siempre que se valide la calidad del modelo base en código (no documentada aquí).
- Inferencia en entornos con restricciones de memoria: el formato `.qv` con expertos a 3 bits reduce el peso a 27,7 GB en disco y permite servir el modelo con 16 GB de VRAM, útil en laboratorios con GPUs antiguas.
- Evaluación de runtimes alternativos: sirve como banco de pruebas para comparar Q-Volta con llama.cpp o vLLM en términos de prefill y generación sobre el mismo modelo base.
- Investigación sobre decodificación especulativa: el soporte MTP con verificación contra el modelo principal permite medir tasas de aceptación y throughput en cargas greedy, como documenta el autor.
- Prototipado de asistentes conversacionales de contexto largo: con una sola ranura (`--parallel 1`) y 131 072 tokens, adecuado para demos o entornos de desarrollo más que para producción multiusuario.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones del autor en una Tesla V100 de 16 GB con Q-Volta. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

| Medición (V100 16 GB, contexto 131 072) | Resultado |
|---|---:|
| Procesamiento de entrada (131 040 tokens) | 36,26 tokens/s |
| Generación (12 tokens) | 36,15 tokens/s |
| Memoria GPU durante la petición | 16 009 MiB |
| Memoria host residente del servidor | 3,17 GiB |

| Compilación y modo (prompt 4096, 64 tokens generados, sin prefix caching) | Prefill (tokens/s) | Generación (tokens/s) |
|---|---:|---:|
| `296efc9`, MTP | 43,66 | 37,33 |
| `90bf635`, MTP | 45,84 | 40,17 |
| `90bf635`, greedy ordinario | 46,69 | 42,77 |

En la repetición larga con `90bf635`, el prefill alcanzó 41,09 tokens/s (+13,3 % sobre la ejecución anterior) y la generación greedy ordinaria 43,04 tokens/s. MTP aceptó 315 de 315 propuestas en cinco ejecuciones con `90bf635`.

## Requisitos de hardware

- VRAM: 16 GB son suficientes para una ranura con 131 072 tokens de contexto, según la medición del autor (16 009 MiB en uso).
- GPU validadas: Tesla V100 de 16 GB. No se han publicado pruebas en A100, H100, RTX 4090 ni otras GPU.
- GPU de consumo: no hay evidencia publicada de funcionamiento en RTX 3090/4090 u otras; el requisito es una GPU con soporte CUDA y al menos 16 GB de VRAM, pero la compatibilidad con arquitecturas consumer no está confirmada.
- Memoria host: aproximadamente 3,17 GiB residentes del servidor.
- Despliegue: exclusivamente mediante Q-Volta (`qv_server`) con backend CUDA, compilado desde la rama `qwen4-native` en el commit `90bf635` o posterior. No hay soporte declarado para vLLM, llama.cpp, Ollama o TGI con estos pesos.
- Almacenamiento: 27,7 GB para los tres ficheros `.qv`.
- Throughput observado: prefill 41-47 tokens/s y generación 36-43 tokens/s en V100, con una sola ranura (`--parallel 1`).

## Comparativa con modelos similares

No se dispone de información sobre otros modelos comparables en la documentación proporcionada. La comparación con el modelo base Qwen/Qwen4-35B-A3B es la única posible, y se limita al formato y la cuantización:

| Modelo | Parámetros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QVolta | 35B totales / 3B activos | 131 072 | `.qv` (3-4 bits) | Apache 2.0 | Q-Volta CUDA |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Dependencia de un runtime específico: los pesos `.qv` solo funcionan con Q-Volta compilado desde una rama concreta; no son compatibles con el ecosistema estándar (transformers, vLLM, llama.cpp).
- Cuantización agresiva: expertos a 3 bits y matrices densas a 4 bits pueden degradar la calidad respecto al modelo base; no se han publicado evaluaciones de calidad que cuantifiquen esa pérdida.
- Sin datos de benchmarks de calidad: no hay MMLU, HumanEval ni evaluaciones multilingües, por lo que no se puede afirmar el rendimiento en tareas reales.
- Idiomas no declarados: la model card no especifica idiomas soportados.
- Una sola ranura: la configuración de ejemplo usa `--parallel 1`, lo que limita el despliegue multiusuario.
- MTP no siempre es más rápido: el propio autor indica que la decodificación greedy ordinaria supera a MTP en throughput en el benchmark de 4096 tokens, aunque MTP mantiene la corrección.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación específica para este checkpoint.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el runtime Q-Volta deben revisarse por separado; la licencia del runtime no se detalla en la información proporcionada.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- [Hugging Face: q-project/Qwen4-35B-A3B-QVolta](https://huggingface.co/q-project/Qwen4-35B-A3B-QVolta)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repositorio Q-Volta (rama qwen4-native)](https://github.com/Q-Project-LM/q-volta/tree/qwen4-native)
