# zenlm/zen6-nano-2b

## Resumen

Zen 6 Mini 2B (`zenlm/zen6-nano-2b`) es un modelo de lenguaje multimodal y orientado a agentes, publicado con licencia Apache-2.0 por Hanzo AI y Zen LM en colaboracion con Zoo Labs Foundation. Se distribuye principalmente como GGUF cuantizado en "tríada verdadera" (`PTQ1_0`, 1,75 bits por peso), lo que reduce el fichero a unos 429 MB frente a los 3,7 GB del repositorio completo con proyectores de vision.

El modelo parte de una arquitectura hibrida de atencion: bloques Gated-DeltaNet (atencion lineal) intercalados en proporcion 3:1 con bloques de atencion completa Grouped-Query, mas MLPs SwiGLU y un proyector multimodal (`mmproj`). Con 1.881.825.088 parametros (~1,88B), el objetivo es inferencia en dispositivo y en CPU, con soporte nativo de tool calling y de operaciones MCP para flujos agenticos de varios pasos.

Su relevancia actual radica en la combinacion de peso reducido, licencia permisiva y capacidades agenticas: permite levantar un servidor compatible con la API de OpenAI en runners de CI/CD sin coste por token ni claves de API, y ejecutar tareas de lectura de ficheros, ejecucion de comandos, git o tests mediante herramientas declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated-DeltaNet (atencion lineal) + Grouped-Query Attention completa en proporcion 3:1, MLPs SwiGLU y proyector de vision (`mmproj`) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `PTQ1_0` (tríada verdadera, 1,75 bpw, tipo GGML 143), `Q4_K_M`, `Q8_0`; proyector de vision en `Q8_0` y `BF16`; exportaciones MLX 4-bit mencionadas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de libreria `gguf`); maestros canonicos en BF16 |

## Arquitectura y entrenamiento

El backbone intercala tres bloques Gated-DeltaNet de atencion lineal por cada bloque de atencion completa Grouped-Query. Esta mezcla busca reducir el coste de atencion en contextos largos manteniendo la capacidad de recuperacion de la atencion completa puntual. Los MLPs son SwiGLU y el modelo incorpora un proyector multimodal que permite entrada de imagen y texto.

La cuantizacion `PTQ1_0` aplica una rotacion ortonormal de Hadamard (base Sylvester-Walsh-Hadamard) sobre los pesos lineales para eliminar valores atipicos en las activaciones, de modo que pesos ternarios agrupados de 128 en 128 con valores {-d, 0, +d} conserven capacidad. El empaquetado es en base 3 (5 trits por byte), lo que da 28 bytes por cada 128 pesos, es decir, 1,75 bpw. Segun la model card, el proceso parte de maestros BF16 alineados y aplica recuperacion QAT con profesor BF16 tras la cuantizacion. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Existe un modo de razonamiento opcional (etiquetas think) activable por el usuario.

## Capacidades

- Generacion de texto conversacional con multiples turnos.
- Razonamiento de multiples pasos y modo de pensamiento opcional mediante etiquetas think.
- Entrada multimodal de imagen y texto (`image-text-to-text`) a traves del proyector `mmproj`.
- Tool calling y function calling con ejecucion multi-paso: la model card cita `<tool_call>` y `<tool_response>`, recuperacion de errores y abstencion calibrada de herramientas.
- Integracion con herramientas MCP de Hanzo sobre los ambitos `fs`, `exec`, `code`, `git`, `test` y `hanzo`.
- Perfil agentico: lectura y listado de ficheros, ejecucion de comandos y sintesis de resultados de pruebas.
- Compatibilidad con la API de OpenAI (`/v1/chat/completions`) mediante `hanzo-engine`.
- Ejecucion nativa en CUDA, Metal, ROCm, Vulkan y CPU.

## Casos de uso

- CI/CD sin coste por token: levantar `zen6-nano-2b-PTQ1_0.gguf` (429 MB) en runners de CPU con `hanzo-engine serve` y ejecutar pruebas de integracion de LLM y de tool calling sin claves de API ni facturacion por token.
- Agente local de desarrollo: exponer las herramientas `fs`, `git`, `exec` y `test` a traves de la API compatible con OpenAI para que el modelo inspeccione un repositorio, ejecute la bateria de tests y sintetice los fallos.
- Automatizacion de tareas de mantenimiento: una aplicacion local que invoque al modelo para listar ficheros, leer configuracion y proponer cambios, aprovechando la abstencion calibrada de herramientas para evitar acciones no deseadas.
- Asistente de escritorio con entrada de imagen: servir el modelo con el proyector `mmproj-Q8_0.gguf` (365 MB) para describir capturas o diagramas junto a una pregunta textual.
- Prototipado agentico en portatil: desarrollo y depuracion de flujos MCP en un portatil sin GPU dedicada, usando el soporte de CPU y Vulkan de `hanzo-engine`.
- Evaluacion comparativa de cuantizaciones: ejecutar el mismo prompt contra `PTQ1_0`, `Q4_K_M` y `Q8_0` para medir la perdida de capacidad en tool calling con 1,75 bpw frente a cuantizaciones mas convencionales.
- Despliegue en entornos sin red externa: al ser un fichero unico de 429 MB y licencia Apache-2.0, puede empaquetarse en una imagen de contenedor para entornos aislados con herramientas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo se encuentra en estado de pre-lanzamiento a la espera de la certificacion completa 12/12 de `hanzo-gate`, y que los `eval_receipts/*.json` y las sumas SHA256 se publicaran al certificarse.

## Requisitos de hardware

- VRAM/tamano en disco de los artefactos: `zen6-nano-2b-PTQ1_0.gguf` 429 MB; proyector de vision `Q8_0` 365 MB; proyector `BF16` 671 MB. Con los tres ficheros se queda por debajo de 1,5 GB.
- Cabe en cualquier GPU consumer con 2 GB o mas de VRAM en la variante `PTQ1_0`, y corre en CPU sin acelerador dedicado segun la model card.
- Sintetizador oficial: `hanzo-engine`, con soporte para CUDA, Metal, ROCm, Vulkan y CPU. Tambien se distribuyen `Q4_K_M` y `Q8_0` para runtimes GGUF genericos (llama.cpp, Ollama y similares).
- Servidor: `hanzo model serve -m zenlm/zen6-nano-2b --port 36900` expone un endpoint compatible con OpenAI en `http://127.0.0.1:36900/v1`.
- Latencia y throughput: no disponible. La model card solo indica que la variante `PTQ1_0` esta pensada para ejecucion en CPU en CI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 6 Mini 2B (`zenlm/zen6-nano-2b`) | 1,88B | No disponible | Apache-2.0 | GGUF (`PTQ1_0`, `Q4_K_M`, `Q8_0`) en Hugging Face |
| Alternativas de ~2B de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada (ni especificaciones, ni benchmarks, ni nombres de alternativas verificadas), por lo que no es posible establecer una comparativa numerica.

## Limitaciones y advertencias

- Estado de pre-lanzamiento: la model card indica explicitamente "Pre-release staging — pending full 12/12 `hanzo-gate` certification"; no hay `eval_receipts` ni sumas SHA256 publicados todavia, por lo que la calidad y la integridad de los artefactos no estan certificadas.
- No hay benchmarks publicados, de modo que no existe evidencia cuantitativa de rendimiento en razonamiento, codigo o tool calling.
- Al tratarse de un modelo cuantizado a 1,75 bpw se espera perdida de capacidad frente a los maestros BF16; la model card no publica la magnitud de esa perdida.
- La longitud de contexto no esta documentada: no es posible dimensionar tareas que dependan de ventanas amplias.
- Los idiomas soportados no se detallan, por lo que no hay garantia de calidad en castellano.
- Riesgo de alucinacion y sesgos: no hay informacion en la model card. En tareas agenticas con acceso a `fs`, `exec` o `git`, el riesgo de acciones erroneas es relevante; conviene aislar el entorno de ejecucion y usar las herramientas en modo de solo lectura para tareas de diagnostico.
- El soporte de tool calling y de MCP se documenta sobre `hanzo-engine` y la nomenclatura de herramientas de Hanzo; el comportamiento fuera de ese stack no esta verificado.
- Licencia Apache-2.0: permite uso comercial y modificacion sin restricciones relevantes, siempre que se conserven los avisos de licencia y atribuciones recogidas en `NOTICE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen6-nano-2b
- Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Articulos tecnicos (papers): https://papers.zenlm.io
- Coleccion Zen 6 Nano: https://huggingface.co/collections/zenlm/zen-6-nano-on-device-inference
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Motor de inferencia `hanzo-engine`: https://github.com/hanzoai/engine
