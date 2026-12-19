# vok-sh/Muse-Glimmer-1.5-30B-Vok

## Resumen

Muse-Glimmer-1.5-30B-Vok es un paquete de pesos cuantizados del decodificador de texto Muse-Glimmer-1.5-30B de Meta, distribuido por el usuario vok-sh en el formato propietario Vok y orientado a su motor de inferencia local (vok llm serve). El paquete incluye el decodificador principal en FP4/FP8 y el asistente DFlash-2 para decodificacion especulativa, con un total de 19,99 GB descargables, lo que permite ejecutar el modelo y su drafter en una unica GPU de 32 GB (RTX 5090).

La propuesta es relevante porque demuestra una via de despliegue de un modelo de 30B en hardware de consumo mediante cuantizacion agresiva de pesos y decodificacion especulativa por bloques, con soporte de tool calling y API compatible con OpenAI. No obstante, el formato no es compatible con Transformers, llama.cpp ni vLLM, lo que restringe el ecosistema de herramientas utilizables.

Se trata de un paquete solo de texto: omite la torre de vision y el proyector del modelo base, e incluye plantilla de chat, tokenizador y formato de llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (decodificador de texto del modelo base Muse-Glimmer-1.5-30B); asistente DFlash-2 para decodificacion especulativa |
| Parametros totales | 16.859.378.432 (~16,86 mil millones segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens configurable en el servidor (ejemplo de la model card: `--context 262144`); 32.768 en el ejemplo de arranque |
| Tipos de cuantizacion | FP4 en pesos lineales, FP8 en la cabeza de salida; KV cache configurable a 8/8, 8/4 y 4/4 bits; modo `--exact` con KV a 16 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con layout Vok (no cargable por Transformers, llama.cpp ni vLLM) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta, un decodificador de texto de aproximadamente 16,86 mil millones de parametros segun los metadatos del Hub. Esta distribucion no reentrena el modelo: convierte los pesos del checkpoint base (revision 4bc2b405) a un layout Vok con pesos lineales en FP4 y cabeza de salida en FP8, y anade un drafter DFlash-2 (1,75 GB) derivado del asistente oficial de Meta (revision f8417c12) para decodificacion especulativa por bloques.

La innovacion tecnica principal es la combinacion de cuantizacion FP4 de pesos con verificacion especulativa de baja precision y un pool de KV compartido entre slots. La model card reporta mediciones de divergencia KL frente al mismo objetivo en modo exacto con KV de 16 bits: 0,000102 con KV 8/8, 0,001692 con KV 8/4 y 0,012513 con KV 4/4 (acuerdo en el token top del 100 %, 100 % y 93 % respectivamente sobre 31 posiciones de una muestra de codigo de 512 tokens). No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat incluida.
- Tool calling / function calling con formato de llamadas a herramientas incluido; el modelo propone llamadas y la aplicacion controla la ejecucion.
- API compatible con OpenAI (`/v1/chat/completions`) mediante el servidor `vok llm serve`.
- Parametro `reasoning_effort` (por ejemplo `"none"`) para controlar el esfuerzo de razonamiento; la model card menciona etiquetas think en el formato del modelo.
- Decodificacion especulativa por bloques con el drafter DFlash-2 (`--draft block --drafts N`).
- Generacion de codigo en varios lenguajes (Rust, TypeScript, Go en los ejemplos medidos).
- Capacidades multilingues: no disponibles (los idiomas no se especifican).
- Vision: no incluida en este paquete (se omite la torre de vision y el proyector).

## Casos de uso

- Asistente de programacion local: el modelo genera codigo en Rust, TypeScript o Go con tool calling y API compatible con OpenAI; en una RTX 5090 alcanza 181,6-226,1 tokens/s en decodificacion greedy con drafting por bloques, adecuado para un asistente interactivo en estacion de trabajo.
- Servidor multi-usuario en una sola GPU: con `--slots 16 --rows 1024 --kv 8 --drafts 0` la model card mide un pool KV8 compartido de 581.008 posiciones y 1.204 tokens/s agregados en 32 turnos de 16 clientes, util para equipos pequenos con un unico nodo.
- Conversaciones largas y analisis de documentos extensos: el limite de contexto configurable llega a 262.144 tokens; se midio un prompt de 126.156 tokens con 24.150 posiciones en cache con 17,6 s hasta el primer token.
- Agentes con llamadas a herramientas: el paquete incluye el formato de tool calls y el servidor expone `message.tool_calls`; la aplicacion valida argumentos y permisos, y devuelve resultados con el `tool_call_id` original.
- Generacion de codigo en pipelines de desarrollo: al exponer una API compatible con OpenAI, puede integrarse como backend de herramientas de edicion asistida o revision de codigo en entornos locales sin salida a la nube.
- Prototipado e investigacion de cuantizacion: los modos `--exact`, `--kv 8/16` y las metricas de divergencia KL publicadas permiten estudiar el impacto de la precision de pesos y KV en la distribucion de salida.
- Despliegue en hardware de consumo: todo el paquete (objetivo FP4 + drafter) cabe en 32 GB de VRAM, lo que permite inferencia local de un modelo de ~17B parametros sin GPU de centro de datos.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K). Publica mediciones de rendimiento del motor en una RTX 5090 de 32 GB (Linux, CUDA, limite de 450 W):

| Prueba | Resultado |
|---|---|
| Peticion unica, barrido de intervalos en Rust | 205,7 tokens/s |
| Peticion unica, pool de workers en TypeScript | 226,1 tokens/s |
| Peticion unica, decodificador en streaming en Go | 181,6 tokens/s |
| Mediana de las tres pruebas | 205,7 tokens/s |
| 16 slots, 32 turnos, 16 clientes, 10.240 tokens en 8,50 s | 1.204 tokens/s agregados |
| Peticiones HTTP individuales en los mismos prompts | 134-171 tokens/s |
| Prompt de 126.156 tokens con 24.150 en cache | 17,6 s hasta el primer token |
| Pool KV8 compartido, 16 slots sin drafts, contexto 262.144 | 581.008 posiciones |
| Pool KV8 compartido con 15 drafts y 512 filas | 501.904 posiciones |

Precision de KV frente a modo exacto (31 posiciones, muestra de codigo de 512 tokens):

| Bits clave / valor | Divergencia KL media | Acuerdo en token top |
|---|---:|---:|
| 8 / 8 | 0,000102 | 100 % |
| 8 / 4 | 0,001692 | 100 % |
| 4 / 4 | 0,012513 | 93 % |

En tres ejecuciones rapidas de codigo, 41 de 1.774 tokens superaron la tolerancia numerica del benchmark frente a una reproduccion de objetivo de una sola fila. Con `--exact`, KV8 y 15 drafts, los primeros 384 tokens de dos ejecuciones (Rust y TypeScript) tuvieron una diferencia en el token top y ninguna fuera de tolerancia. Estas mediciones no establecen equivalencia con el checkpoint BF16 original ni para muestreo o conversaciones largas.

## Requisitos de hardware

- VRAM: el paquete completo ocupa 19,99 GB en disco (18,23 GB el decodificador y 1,75 GB el drafter); la model card indica que cabe en una RTX 5090 de 32 GB, dejando margen para el pool KV y el estado del servidor.
- GPU recomendadas: RTX 5090 de 32 GB (configuracion medida por el autor); no se proporcionan datos para A100, H100 ni otras GPU.
- GPU de consumo: si, en RTX 5090 de 32 GB; no se indica compatibilidad con GPU de menos VRAM.
- Despliegue: exclusivamente mediante el motor Vok (`vok llm serve`); el layout safetensors de Vok no es cargable por Transformers, llama.cpp, vLLM ni TGI.
- Latencia y throughput: 134-226 tokens/s en peticion unica y 1.204 tokens/s agregados con 16 slots, segun las mediciones del autor; 17,6 s hasta el primer token con un prompt de 126.156 tokens.
- Opciones de ajuste documentadas: `--slots`, `--rows`, `--kv` (8 o 16), `--draft block`, `--drafts`, `--fuse nv`, `--exact` y `--context`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Muse-Glimmer-1.5-30B ni de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, la alternativa directa es el propio checkpoint original de Meta (`meta-models/Muse-Glimmer-1.5-30B`), que incluye vision y se distribuye en formato estandar, frente a este paquete solo de texto y en formato Vok. Tampoco se dispone de datos de licencia, contexto o rendimiento de terceros para comparar.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Vok | ~16,86B | hasta 262.144 | apache-2.0 | safetensors (layout Vok) | Solo texto, FP4/FP8, drafter DFlash-2 incluido |
| Muse-Glimmer-1.5-30B (base) | no disponible | no disponible | no disponible | no disponible | Checkpoint original de Meta, incluye vision |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Formato propietario: los pesos usan el layout Vok y no pueden cargarse directamente con Transformers, llama.cpp ni vLLM; el uso queda ligado al motor Vok y a una version con soporte de recipient y tool result.
- Solo texto: se omiten la torre de vision y el proyector, por lo que no hay capacidades multimodales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; el autor advierte que los programas generados en sus pruebas no fueron calificados.
- Precision: la verificacion especulativa de baja precision puede alterar tokens en modo greedy (41 de 1.774 tokens fuera de tolerancia en las pruebas rapidas); las mediciones de KL se basan en una muestra pequena y no establecen equivalencia con el checkpoint BF16.
- Contexto largo: la precision de recuperacion a longitud completa no fue probada; el autor recomienda reducir prompts largos concurrentes o acortar el contexto si aparecen restauraciones frecuentes.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento multilingue no esta verificado.
- Licencia: apache-2.0, permisiva para uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base de Meta.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y las mediciones provienen de experimentos pequenos del autor; los ratios varian con el prompt, el hardware, la concurrencia y los drafts aceptados.
- Seguridad de despliegue: el autor recomienda mantener el servidor en loopback y validar argumentos y permisos de las llamadas a herramientas en la aplicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vok-sh/Muse-Glimmer-1.5-30B-Vok
- Rama fp4: https://huggingface.co/vok-sh/Muse-Glimmer-1.5-30B-Vok/tree/fp4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revision del objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Asistente base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Revision del asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c12
- Documentacion del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Guia de inicio rapido de Vok: https://vok.sh/docs/quickstart
- Commit con soporte de recipient y tool result: https://github.com/vok-sh/vok/commit/b3b130e0238e92a6f114ebc3d58c28c7915bd038
