# netprojects/Qwen3.8-27B-super-adapter-GGUF

## Resumen

Qwen3.8-27B-super-adapter GGUF es una cuantización en formato GGUF del modelo harness-hub/Qwen3.8-27B-super-adapter, que a su vez es el modelo Qwen/Qwen3.8-27B con un super-adapter LoRA fusionado en sus pesos. El autor de esta conversión es netprojects, y el resultado son ficheros listos para ejecutar en llama.cpp sin necesidad de cargar el adaptador por separado con `--lora`. El modelo está pensado específicamente para tareas de agentes de código.

El super-adapter original combina tres especialistas de reinforcement learning orientados a tres harness de agentes de programación (pi, Hermes Agent y OpenCode), fusionados a peso ½ cada uno sin entrenamiento adicional. Según los resultados publicados por harness-hub, esto mejora el rendimiento en SWE-bench Pro y Terminal-Bench 2.1 respecto al modelo base, con un uso más eficiente de llamadas a herramientas.

Con 27.320.697.856 parámetros totales (unos 27,3 mil millones), licencia Apache 2.0 y capacidad de entrada imagen-texto, esta build GGUF incluye la capa de multi-token-prediction (MTP) de Qwen en todos los ficheros y un proyector multimodal separado (`mmproj`) para entrada de imágenes. El repositorio ocupa 191 GB e incluye múltiples niveles de cuantización, desde Q2_K_XL (9,9 GB) hasta Q8_0 (29,0 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B) con capa MTP y super-adapter LoRA fusionado; proyector multimodal para imagen |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K_XL, Q3_K_XL, Q3_K_M, IQ3_XXS, IQ4_XS, Q4_K_XL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; además builds MLX de 2.5, 3, 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); MLX en repos separados |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer de unos 27,3 mil millones de parámetros. Sobre él se fusiona el super-adapter de harness-hub, que agrega tres especialistas de reinforcement learning entrenados para tres harness de agentes de código distintos: pi y Hermes Agent (checkpoint en el paso 160) y OpenCode (paso 150). La fusión se realiza a peso ½ por especialista, sin entrenamiento posterior tras la mezcla. Esta build GGUF conserva la capa de multi-token-prediction (MTP) de Qwen en todos los ficheros, lo que permite a llama-server acelerar la decodificación. El soporte de imagen se añade mediante un proyector multimodal independiente (`mmproj-Qwen3.8-27B-super-adapter-F16.gguf`, 0,9 GB).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO más allá del RL de los especialistas. La innovación destacable es precisamente la fusión de especialistas por harness en un único conjunto de pesos, junto con la preservación de MTP para decodificación acelerada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Agentes de código: optimizado para tareas de ingeniería de software agéntica (edición de repositorios, ejecución de comandos, resolución de issues).
- Soporte de tool calling / function calling, implícito en su uso como agente (los benchmarks miden llamadas a herramientas por tarea).
- Integración con harness de agentes: pi, Hermes Agent y OpenCode.
- Modo thinking (razonamiento extendido) activable y desactivable; harness-hub recomienda thinking activado para el super-adapter.
- Entrada de imagen (image-text-to-text) mediante el proyector `mmproj`.
- Decodificación acelerada mediante la capa MTP en llama-server.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir un issue, explorar el código, aplicar parches y ejecutar tests dentro de un harness como OpenCode; los resultados publicados muestran 66,7% en SWE-bench Pro bajo OpenCode con thinking activado.
- Agente de terminal para tareas de DevOps: con Terminal-Bench 2.1 como referencia, encaja en flujos donde el agente ejecuta comandos, inspecciona salidas y corrige errores de forma iterativa.
- Asistente de programación en local: al caber en GPUs de consumo en cuantizaciones Q4 (17,7 GB) o Q3 (13,1 GB), permite desplegar un agente de código sin depender de APIs externas.
- Automatización de refactorizaciones guiadas por herramientas: su soporte de tool calling y su entrenamiento para reducir llamadas por tarea (19–48% menos con thinking activo) lo hacen adecuado para pipelines donde el coste por paso importa.
- Análisis de capturas o diagramas junto a código: gracias al proyector multimodal, puede recibir imágenes (por ejemplo, errores en pantalla o diagramas de arquitectura) y razonar sobre ellas junto al contexto textual.
- Integración en IDE o CLI de desarrollo: los harness pi, Hermes Agent y OpenCode tienen builds GGUF dedicadas, lo que facilita montar un entorno de agente local sobre llama.cpp, LM Studio u Ollama.
- Evaluación comparativa de harness: al ser una fusión de tres especialistas, sirve para probar un mismo modelo bajo distintos harness sin cambiar de pesos.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el super-adapter (media pass@1 sobre seis pares harness–benchmark, SWE-bench Pro hard 51 y Terminal-Bench 2.1):

| Configuración | Modelo base | Super-adapter | Cambio en llamadas a herramientas |
|---|---|---|---|
| Thinking activado (recomendado) | 55,5% | 63,5% | 19–48% menos por tarea |
| Thinking desactivado | 39,5% | 49,0% | 53–73% menos por tarea |

Resultados por harness con thinking activado:

| Harness | Benchmark | Modelo base | Super-adapter |
|---|---|---|---|
| OpenCode | SWE-bench Pro | 47,1% | 66,7% |
| Hermes Agent | SWE-bench Pro | 45,1% | 60,8% |

Calidad de las cuantizaciones (similitud con el original):

| Fichero | Tamaño | Mismo siguiente token | Divergencia KL |
|---|---|---|---|
| Q8_0 | 29,0 GB | 99,7% | 0,0003 |
| Q6_K | 22,4 GB | 98,9% | 0,0032 |
| Q5_K_M | 19,5 GB | 97,3% | 0,0049 |
| Q4_K_XL | 17,7 GB | 96,8% | 0,0075 |
| Q4_K_M | 16,8 GB | 94,6% | 0,0800 |
| IQ4_XS | 15,3 GB | 94,2% | 0,0197 |
| Q3_K_XL | 13,1 GB | 91,5% | 0,0396 |
| Q3_K_M | 13,5 GB | 90,6% | 0,0628 |

## Requisitos de hardware

- VRAM/memoria recomendada según el fichero: 16 GB para Q2_K_XL (9,9 GB), 24 GB para Q3_K_XL (13,1 GB), 32 GB para Q4_K_XL (17,7 GB), 48 GB para Q6_K (22,4 GB, recomendado) y 64 GB o más para Q8_0 (29,0 GB).
- Entrada de imagen: añadir 0,9 GB del proyector `mmproj` F16.
- GPUs de consumo: cabe en tarjetas de 16–24 GB (por ejemplo, RTX 4090 de 24 GB con Q3_K_XL o Q4_K_XL) y en Macs con memoria unificada de 16 GB en adelante.
- En Macs de 16 GB: cerrar otras aplicaciones, limitar el prompt a unos miles de tokens y, opcionalmente, ampliar el límite de memoria de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800`.
- GPUs de datacenter (A100, H100): sin datos específicos de throughput; el modelo cabe holgadamente y permite usar Q8_0 o el original.
- Opciones de despliegue: llama.cpp (llama-server, con soporte MTP), LM Studio y Ollama; builds MLX separadas para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-super-adapter (esta build) | 27,3 B | no disponible | Agentes de código multi-harness (pi, Hermes Agent, OpenCode) | Apache 2.0 | GGUF y MLX en NetProjects |
| Qwen3.8-27B (base) | 27,3 B | no disponible | Modelo generalista con MTP y visión | Apache 2.0 (según base) | Hugging Face (Qwen) |
| Qwen3.8-27B-pi-adapted | 27,3 B | no disponible | Especialista para harness pi, thinking desactivado | Apache 2.0 | GGUF en NetProjects |
| Qwen3.8-27B-hermes-adapted | 27,3 B | no disponible | Especialista para Hermes Agent, thinking desactivado | Apache 2.0 | GGUF en NetProjects |
| Qwen3.8-27B-opencode-adapted | 27,3 B | no disponible | Especialista para OpenCode, thinking desactivado | Apache 2.0 | GGUF en NetProjects |

No se dispone de datos de benchmarks de los especialistas individuales en la información proporcionada; harness-hub recomienda usar el especialista correspondiente cuando se trabaja con un único harness y thinking desactivado.

## Limitaciones y advertencias

- El super-adapter está entrenado y evaluado específicamente para tres harness (pi, Hermes Agent, OpenCode); su ventaja puede no trasladarse a otros entornos de agente.
- Las mejoras publicadas se miden en SWE-bench Pro y Terminal-Bench 2.1; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas de código donde puede proponer APIs o ficheros inexistentes.
- Las cuantizaciones bajas (Q3_K_XL, Q3_K_M, IQ3_XXS) degradan la fidelidad: Q3_K_XL retiene el 91,5% de coincidencia en el siguiente token y Q3_K_M el 90,6%, con divergencias KL mayores.
- En equipos de 16 GB hay que limitar la longitud del prompt y cerrar aplicaciones; el contexto efectivo puede verse reducido.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del inglés.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del super-adapter original.
- La información sobre sesgos conocidos y longitud de contexto no está disponible en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build GGUF para pi: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Build GGUF para Hermes Agent: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- Build GGUF para OpenCode: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Builds MLX (2.5, 3, 4, 6 y 8 bits): https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-2.5bit · https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-3bit · https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-4bit · https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit · https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Harness pi: https://github.com/earendil-works/pi
- Harness Hermes Agent: https://github.com/NousResearch/hermes-agent
- Harness OpenCode: https://opencode.ai
