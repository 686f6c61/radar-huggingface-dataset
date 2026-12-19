# the-dev-kumar/slab-coder-4.5b-32k

## Resumen

slab-coder-4.5b-32k es un modelo de generacion de texto orientado a codigo desarrollado por TheOrionic (publicado en Hugging Face por el usuario the-dev-kumar) como fine-tune del modelo base theorionic/slab-coder-4.5b. Su caracteristica principal es una arquitectura hibrida poco convencional: un backbone transformer compacto de 0,93B parametros combinado con una "memoria entrenada" de 3,62B parametros distribuida en dos capas, donde un router selecciona slabs (tablas de filas clave-valor entrenadas) sobre las que el token atiende. El modelo amplia el contexto a 32.768 tokens mediante YaRN con factor 8 y anade un primer supervised fine-tune sobre 3,06B tokens de datos de agente y chat.

Es un modelo de investigacion, no un modelo de produccion: no es compatible con Transformers y requiere el motor propio mpengine (Rust) para su ejecucion. Los pesos publicados no han sido evaluados; el checkpoint 77 pasos anterior obtuvo HumanEval 33,5 y MBPP 36,8 en el harness propio del autor, y el propio autor lo describe como debil como agente. Su relevancia es fundamentalmente arquitectonica: explora un mecanismo de memoria parametrizada como alternativa al bloque feed-forward clasico en modelos de codigo pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de memoria (slabs con router top-4) |
| Parametros totales | 4,55B (0,93B backbone + 3,62B memoria) |
| Parametros activos | No es MoE; el router selecciona 4 slabs por token sobre 3.072 slabs totales |
| Longitud de contexto | 32.768 tokens (YaRN, factor 8) |
| Tipos de cuantizacion | q8 en mpengine; no se documentan otras |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Flax msgpack (model.msgpack, 11 GB), model.config.json, tokenizer.json |

Datos adicionales de arquitectura: 24 capas x ancho 1792, 14 cabezas, 8 capas de memoria y 16 slabs en total por capa de memoria (3.072 slabs), cada slab con 4.096 filas entrenadas de clave y valor. Tokenizador BPE byte-level de 65.536 tokens.

## Arquitectura y entrenamiento

El modelo sustituye el bloque feed-forward de dos capas por una memoria entrenada: un router elige 4 slabs por token y el token atiende sobre las filas de esos slabs. Las filas son parametros, no texto almacenado. El backbone tiene 0,93B parametros y la memoria 3,62B, con 24 capas de ancho 1792 y 14 cabezas de atencion. La extension de contexto a 32.768 tokens se realiza con YaRN factor 8.

El entrenamiento consta de tres fases: (1) el modelo de 4k seguido de 13B tokens a 32k; (2) un supervised fine-tune sobre 3,06B tokens de datos de agente y chat con la perdida calculada solo en los turnos del asistente; (3) 77 pasos adicionales sobre un pequeno conjunto de shell-agent para ajustar el formato de comandos. Los datos fueron filtrados por licencia, con redaccion de secretos y direcciones de correo, y se eliminaron filas que reclamaban identidad de modelo. Incluyen AgentLogs de RISEN Lab (CC BY 4.0), trayectorias de SWE-agent (MIT), conjuntos de tool calling (Apache-2.0, CC BY 4.0, MIT) y tareas de shell resueltas por openbmb/MiniCPM5-2B (Apache-2.0). No se menciona RLHF ni DPO. El entrenamiento se apoyo en Cloud TPUs de Google TPU Research Cloud.

## Capacidades

- Generacion de texto y codigo en ingles.
- Razonamiento basico y resolucion de problemas de programacion (HumanEval 33,5 y MBPP 36,8 en el checkpoint previo, harness propio, greedy).
- Soporte de tool calling y function calling, segun los conjuntos de datos de entrenamiento.
- Formato de agente de shell: tokens especiales `<|system|>`, `<|user|>`, `<|assistant|>`, `<|shell|>`, `<|/shell|>` y `<|end|>`.
- Capacidad de agente multi-paso limitada: el autor indica que resolvio pocas tareas en sus pruebas de shell.
- Contexto largo de 32.768 tokens para conversaciones o ficheros extensos.
- Sin capacidades de vision, audio ni modo thinking documentadas.

## Casos de uso

- Autocompletado de codigo en IDE: el modelo puede completar funciones y fragmentos en ingles con contexto de hasta 32.768 tokens, util para ficheros grandes, aunque su calidad de codigo es limitada (HumanEval 33,5).
- Investigacion sobre arquitecturas de memoria: replica y experimenta con el mecanismo de slabs y router top-4 usando mpengine, comparando con transformers equivalentes en parametros.
- Generacion de comandos de shell en formato estructurado: los 77 pasos finales ajustan la salida al formato de tokens `<|shell|>`, util para prototipos de agentes de terminal.
- Experimentos de cuantizacion y lectura parcial de slabs: el flag `--slab-rows 32` permite explorar inferencia con menos filas por slab (sin entrenamiento especifico para ello).
- Fine-tuning academico sobre datos de codigo: al ser Apache-2.0 y de tamano moderado, sirve como base para experimentos de investigacion con recursos limitados.
- Evaluacion de contextos largos: los 32.768 tokens con YaRN permiten probar tareas de recuperacion de informacion en documentos extensos, aunque sin benchmarks publicados que lo respalden.
- Prototipos de chat tecnico en ingles: el SFT sobre datos de chat permite conversaciones multi-turno basicas, no recomendado para produccion.

## Benchmarks y rendimiento

Los pesos publicados no fueron evaluados. El checkpoint 77 pasos anterior (fase 2) obtuvo los siguientes resultados en el harness propio del autor, con decodificacion greedy:

| Benchmark | slab-coder-4.5b-32k (checkpoint previo) |
|---|---|
| HumanEval | 33,5 |
| MBPP | 36,8 |

No se han publicado resultados de benchmarks para los pesos finales en la informacion disponible. No hay comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: los pesos en Flax msgpack ocupan 11 GB; con cuantizacion q8 en mpengine se reduce aproximadamente a la mitad (en torno a 5-6 GB), aunque no se publica la cifra exacta.
- GPU recomendadas: no disponibles en la documentacion; por tamano, una GPU con 16 GB o mas (RTX 4080/4090, A10, L4) deberia ser suficiente en q8.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) y tarjetas de 16 GB en q8; no confirmado por el autor.
- Opciones de despliegue: exclusivamente mpengine (Rust, compilado con cargo); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El flag `--slab-rows 32` reduce la lectura de filas por slab, pero los pesos no se entrenaron para ello y no se ha medido la perdida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| slab-coder-4.5b-32k | 4,55B (0,93B backbone + 3,62B memoria) | 32.768 | 33,5 (checkpoint previo) | Apache-2.0 | HF + mpengine |
| theorionic/slab-coder-4.5b (base) | 4,55B | 4.096 | no disponible | no disponible | HF |
| openbmb/MiniCPM5-2B | 2B | no disponible | no disponible | Apache-2.0 | HF |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento no es posible.

## Limitaciones y advertencias

- Una sola ejecucion de entrenamiento y una sola semilla; conjuntos de test pequenos.
- Sin entrenamiento ni evaluacion de seguridad: las salidas pueden ser erroneas, inseguras u ofensivas.
- Como agente es debil: el autor reporta que resolvio pocas tareas en sus pruebas de shell.
- Solo ingles; sin soporte multilingue documentado.
- No es compatible con Transformers: requiere mpengine y conversion previa con `mpe convert`.
- Los datos de entrenamiento provienen de datasets publicos; hay que verificar que sus terminos encajen con el uso previsto.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es de investigacion y no esta validado para produccion.
- Riesgo de alucinacion no cuantificado; sin evaluaciones independientes.
- El modo `--slab-rows 32` no fue entrenado y su perdida no se ha medido.

## Enlaces

- Hugging Face: https://huggingface.co/the-dev-kumar/slab-coder-4.5b-32k
- Modelo base: https://huggingface.co/theorionic/slab-coder-4.5b
- Motor mpengine: https://github.com/theorionic/mpengine
- Repositorio de pesos referenciado en la model card: https://huggingface.co/theorionic/slab-coder-4.5b-32k
