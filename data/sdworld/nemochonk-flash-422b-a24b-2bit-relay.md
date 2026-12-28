# sdworld/NemoChonk-Flash-422B-A24B-2bit-Relay

## Resumen
NemoChonk-Flash-422B-A24B-2bit-Relay es una cuantización a 2 bits del modelo Mistral NemoChonk Flash 422B-A24B-Preview, publicado por el usuario sdworld. Se trata de un modelo de mezcla de expertos (MoE) de gran escala que, tras la cuantización, ocupa unos 88 GiB (94,8 GB) y puede servirse en una única unidad NVIDIA DGX Spark de 128 GB con hasta 256K tokens de contexto. La versión incluida es solo de texto: el componente de visión del modelo original no se ha conservado.

La relevancia técnica reside en que, según el autor, este archivo no se puede cargar con los motores habituales (vLLM, SGLang, llama.cpp ni Transformers). Está empaquetado para el motor Relay Engine, un runtime propio basado en Rust que permite ejecutar el modelo en un único altavoz (SPU) o DGX Spark con memoria muy ajustada: unos 99 GiB durante el servicio con contexto de 256K. El repositorio ocupa 94,8 GB y su licencia es la Mistral 5 Ecosystem Open-Weight License.

No hay información sobre el número de idiomas soportados, ni sobre los datos exactos de entrenamiento o la arquitectura interna del modelo base, ya que la model card publicada se centra exclusivamente en la cuantización y el despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Mistral NemoChonk Flash 422B-A24B-Preview) |
| Parámetros totales | 422B (según el identificador del modelo base) |
| Parámetros activos | 24B (según el identificador del modelo base) |
| Longitud de contexto | Hasta 262.144 tokens (256K) |
| Tipos de cuantización | 2 bits (media de 1,8 bits por peso sobre todo el modelo) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Pesos adaptados a Relay Engine (no compatible con safetensors convencionales, GGUF, vLLM, SGLang, llama.cpp ni Transformers) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos de Mistral, de 422B parámetros totales y 24B activos por inferencia, cuyo identificador apunta a la variante "Flash". La model card no detalla el número de expertos, la configuración de capas ni las innovaciones concretas del modelo original. La versión publicada por sdworld es una cuantización a 2 bits (1,8 bits por peso de media sobre el conjunto del modelo) que reduce el peso total a 88 GiB, lo que permite desplegarlo en una única DGX Spark de 128 GB.

No se proporcionan datos sobre el corpus de entrenamiento del modelo base, el proceso de alineación (RLHF, DPO, etc.) ni posibles técnicas de decodificación especulativa o atención lineal. El empaquetado utiliza el motor Relay Engine, un runtime en Rust del usuario deathbyorderfill, con parámetros de servicio como `FLASH_ROUTE_MASS=0.80` y `FLASH_MMAX=4096` que sugieren un mecanismo de enrutamiento de expertos con masa de enrutamiento limitada y un tope de memoria. Tampoco se detallan innovaciones propias de la cuantización más allá de la referencia a la herramienta FITQ de Morrowmake (Apache-2.0 / CC-BY-4.0), de la que el autor indica que el modelo deriva parcialmente.

## Capacidades
- Generación de texto en tareas de prosa, código, matemáticas y edición, con velocidades medidas entre 35 y 58,7 tokens/s según tarea y temperatura.
- Razonamiento de múltiples pasos con modo de "esfuerzo de razonamiento" ajustable (`reasoning_effort`, por ejemplo `low`).
- Soporte de llamadas a herramientas (tool calling): el autor reporta 80/80 en su prueba.
- Tareas de agente de pequeño tamaño: 6/6 en la prueba del autor.
- Localización de números en prompts largos (8K, 33K y 90K tokens): 9/9.
- Contexto de hasta 256K tokens, con lectura de prompts a velocidades de entre 775 y 1.289 tokens/s.
- Solo texto: la parte de visión del modelo original no está incluida.
- Capacidades multilingües no especificadas en la model card.

## Casos de uso
- **Despliegue en un único DGX Spark**: el modelo está optimizado para servirse en una única unidad de 128 GB con hasta 256K de contexto, lo que permite ejecutar un MoE de 422B en hardware de pequeña escala sin clúster.
- **Razonamiento y matemáticas de un solo paso**: la prueba GSM8K da 195/200, por lo que resulta adecuado para resolver problemas aritméticos y de sentido común con razonamiento corto o `reasoning_effort: low`.
- **Generación y edición de código**: HumanEval 161/164 y velocidades de 42,7 tokens/s en código (greedy) lo hacen útil para autocompletado y edición de código en entornos con API compatible con OpenAI.
- **Orquestación de llamadas a herramientas**: el resultado 80/80 en tool calling permite integrarlo en flujos con función externa, aunque el autor advierte que en una prueba con una herramienta que devolvía información inútil el modelo repitió la llamada en 1 de 100 intentos.
- **Agentes con pasos pequeños**: la prueba de tareas de agente da 6/6, pero el autor recomienda descomponer trabajos grandes en pasos pequeños, ya que en tareas abiertas el modelo puede planificar decenas de miles de tokens antes de responder.
- **Procesamiento de documentos largos**: con contexto de 256K y lecturas de prompts de hasta 90.044 tokens a 1.188 tokens/s, sirve para búsqueda de información numérica y preguntas sobre documentos extensos.
- **API compatible con OpenAI**: Relay Engine expone el modelo en `http://127.0.0.1:30000/v1`, lo que facilita integrarlo en aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento
Los datos proceden de las pruebas del propio autor (sdworld), con scripts propios y sin comparación directa con el modelo original en los mismos scripts, por lo que no indican cuánta calidad se pierde por la cuantización.

| Prueba | Resultado |
|---|---|
| GSM8K (200 preguntas) | 195 / 200 |
| HumanEval | 161 / 164 |
| Tool calls | 80 / 80 |
| Tareas de agente pequeñas | 6 / 6 |
| Localización de números en prompts de 8K, 33K y 90K | 9 / 9 |

Velocidad de escritura en una DGX Spark, una petición a la vez, 256K de contexto reservado:

| Tarea | Greedy (tok/s) | Temperatura 1 (tok/s) |
|---|---:|---:|
| Prosa | 39,4 | 35,0 |
| Código | 42,7 | 40,8 |
| Matemáticas | 58,7 | 56,6 |
| Edición | 50,4 | 50,1 |
| **Todas las tareas** | **46,4** | **43,7** |

Velocidad de lectura de prompts:

| Tokens de prompt | tok/s |
|---|---:|
| 767 | 775 |
| 3.317 | 1.282 |
| 6.399 | 1.289 |
| 27.617 | 1.278 |
| 90.044 | 1.188 |

No hay resultados MMLU ni de la comparativa con el modelo original en la información disponible.

## Requisitos de hardware
- **Memoria estimada en servicio**: unos 99 GiB con contexto de 256K; el autor recomienda dejar unos 104 GiB libres antes de arrancar.
- **Almacenamiento**: 94,8 GB de repositorio (88 GiB de pesos).
- **GPU/unidad recomendada**: una única NVIDIA DGX Spark de 128 GB, que es el objetivo declarado del modelo.
- **Consumer GPU**: no cabe en GPUs de consumo habituales (24 GB o similares) por el tamaño de los pesos y la memoria de servicio.
- **Motor de despliegue**: exclusivamente Relay Engine (compilado con `cargo build --release`). No funciona con vLLM, SGLang, llama.cpp ni Transformers.
- **Latencia y throughput**: 43,7–46,4 tokens/s en escritura (media de todas las tareas), entre 34 y 40 tokens/s en razonamiento libre largo, y 775–1.289 tokens/s leyendo prompts de hasta 90K tokens. Se sirve una sola petición a la vez.
- **API**: compatible con OpenAI en `http://127.0.0.1:30000/v1`.

## Comparativa con modelos similares
No se dispone de comparativas con modelos equivalentes en la información proporcionada. Como referencia del propio modelo base, la model card cita `mistralai/NemoChonk-Flash-422B-A24B-Preview`, del que esta versión es una cuantización a 2 bits con el componente de visión eliminado. No se han publicado datos que comparen la pérdida de calidad frente al modelo original, ni frente a otros MoE de tamaño similar.

## Limitaciones y advertencias
- **Compatibilidad de motores**: los archivos no funcionan con vLLM, SGLang, llama.cpp ni Transformers; solo con Relay Engine.
- **Un solo usuario**: el motor atiende una petición a la vez, lo que limita su uso en producción multiusuario.
- **Razonamiento excesivo**: en trabajos abiertos y grandes el modelo puede planificar decenas de miles de tokens antes de responder; el autor recomienda dividir en pasos pequeños.
- **Repetición de llamadas a herramientas**: en una prueba con una herramienta que devolvía información inútil, repitió la llamada en 1 de 100 intentos.
- **Solo texto**: no incluye la parte de visión del modelo original.
- **Calidad tras cuantización**: las pruebas son del autor, con scripts propios, y no hay comparación con el modelo original, por lo que no se cuantifica la pérdida.
- **Licencia**: Mistral 5 Ecosystem Open-Weight License. Los negocios de Model-as-a-Service y las empresas con más de 1.000 millones de dólares de ingresos anuales necesitan una licencia separada de Mistral. Los pesos están modificados respecto al original.
- **No es una versión oficial de Mistral**.
- **Sesgos e idiomas**: no hay información publicada sobre sesgos ni sobre idiomas soportados.
- **Riesgo de alucinación**: no hay datos específicos; las pruebas de matemáticas y HumanEval son altas, pero no eliminan el riesgo en otros dominios.
- **Atribución de terceros**: incluye o deriva de FITQ (Apache-2.0 / CC-BY-4.0), según el archivo NOTICE.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sdworld/NemoChonk-Flash-422B-A24B-2bit-Relay
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor Relay Engine: https://github.com/deathbyorderfill/Relay-Engine
- Herramienta FITQ de Morrowmake: https://github.com/Morrowmake/fitq
- Licencia Mistral 5 Ecosystem Open-Weight License: LICENSE.md (referenciado en el repositorio)
- Organización Mistral en Hugging Face: https://huggingface.co/mistralai
