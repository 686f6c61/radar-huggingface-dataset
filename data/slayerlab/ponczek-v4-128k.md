# SlayerLab/pOnczek-v4-128k

## Resumen

pOnczek-v4-128k es un tokenizador de tipo BPE (byte-level) desarrollado por SlayerLab (Aleksander Ogrodzki) que emplea una arquitectura de dos etapas basada en SuperBPE. No es un modelo de lenguaje generativo, sino el componente de tokenizacion que se situaria en la base de un modelo de lenguaje: convierte texto UTF-8 en secuencias de identificadores y viceversa. Su vocabulario consta de 131.072 entradas, repartidas en 98.048 tokens BPE de nivel de palabra (etapa 1), 32.768 tokens multi-palabra SuperBPE (etapa 2) y 256 tokens especiales reservados.

El objetivo del tokenizador es reducir el coste de inferencia y entrenamiento mediante una mayor compresion (bytes por token, BPT) sobre texto en polaco, ingles, lenguas europeas (DE/FR/ES), codigo, matematicas y texto de tool-calling. Segun la model card, es lossless: `decode(encode(text)) == text` para cualquier entrada UTF-8. Emplea reglas de pre-tokenizacion personalizadas (`nlindent`, `tab-first`, agrupacion de digitos RTL de 3) y no aplica normalizacion Unicode.

Es relevante ahora porque los tokenizadores eficientes con soporte nativo de idiomas minoritarios (especialmente polaco) y de formatos estructurados (JSON-RPC, YAML, TOML, XML) reducen directamente la longitud de secuencia y, con ello, el coste por token en produccion. El repositorio no incluye pesos de modelo, solo el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE byte-level de dos etapas (SuperBPE) |
| Parametros totales | No aplica (no es un modelo de lenguaje) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el sufijo 128k se refiere al tamano del vocabulario, no a contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | pl, en, de, fr, es (con cobertura adicional de codigo, matematicas y formatos estructurados) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (formato Hugging Face Transformers); SHA-256 `357d2ea394c9d94b481e610dd793fcb56a43a3aa7c786e3782a3024ed7fcd264` |

## Arquitectura y entrenamiento

El tokenizador sigue un esquema SuperBPE en dos etapas. La etapa 1 aprende 98.048 tokens BPE a nivel de palabra con `max_token_length = 32`. La etapa 2 anade 32.768 tokens multi-palabra que nunca cruzan saltos de linea ni secuencias de indentacion, y descarta tokens inalcanzables para que cada entrada del vocabulario sea valida. El corpus de entrenamiento comprende 800 MB muestreados con la siguiente composicion: polaco 41 % (FineWeb-2 `pol_Latn` 34 % + Wikipedia polaca 7 %), ingles 20 % (FineWeb-Edu), codigo 19 %, dialogos de tool-calling y agentes 9 %, matematicas 7 % (FineMath-4+), lenguas europeas 2 % (DE/FR/ES de FineWeb-2) y formatos estructurados 2 % (JSON-RPC, YAML, TOML, XML, logs). Un 20 % de los documentos polacos muestreados se incluyeron tambien en forma Unicode NFD.

Las reglas de pre-tokenizacion son un elemento tecnico destacable: la indentacion con tabulador tras salto de linea (`\n\t{1,16}`) forma una sola pieza; la indentacion con espacios (`\n {1,15}(?= \S)`) deja el ultimo espacio pegado a la palabra siguiente para reducir el numero de tokens en codigo indentado sin afectar a la morfologia polaca; los saltos de linea consecutivos y espacios finales se agrupan; los numeros se dividen en grupos de hasta 3 digitos desde la derecha; y no se aplica normalizacion Unicode. El tokenizador no anade BOS ni EOS automaticamente y expone 256 tokens especiales reservados, entre ellos etiquetas de chat (`<|im_start|>`, `<|im_end|>`), etiquetas think, marcadores de tool-calling (`<|tool_call_start|>`, `<|tool_call_end|>`, `<|tool_result_start|>`, `<|tool_result_end|>`), marcadores FIM (`<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|fim_pad|>`) y delimitadores de contenido no confiable (`<|untrusted_start|>`, `<|untrusted_end|>`).

## Capacidades

- Tokenizacion lossless de texto UTF-8: `decode(encode(text)) == text` para cualquier entrada.
- Cobertura multilingue nativa para polaco, ingles, aleman, frances y espanol.
- Compresion optimizada para codigo (Python de produccion, indentacion con tabulador y espacios) y para formatos estructurados (JSON-RPC, YAML, TOML, XML, logs).
- Soporte de tokens especiales para dialogos de agente y tool-calling.
- Soporte de tokens especiales para modo de razonamiento (etiquetas think).
- Soporte de tokens FIM para tareas de infill en generacion de codigo.
- Delimitadores para marcar contenido no confiable en prompts.
- Proteccion frente a inyeccion de tokens especiales en texto de usuario mediante `split_special_tokens=True`.
- Tokenizacion de matematicas y numeros con agrupacion de digitos de 3 en 3.
- No es un modelo generativo: no produce texto, no razona ni ejecuta tool calling por si mismo; solo prepara el texto para un modelo.

## Casos de uso

- Preprocesado de corpus polacos para entrenamiento de modelos: el tokenizador alcanza 5,749 BPT en polaco (el mejor de la comparativa), lo que reduce la longitud de secuencia y el coste de computo por documento en pretraining.
- Tokenizacion de codigo en pipelines de entrenamiento o inferencia: con 4,273 BPT en codigo, reduce el numero de tokens en repositorios Python y en lenguajes con indentacion por tabulador (Go, C, Makefiles) gracias a la regla `nlindent`.
- Modelos orientados a agentes y tool-calling: los tokens especiales dedicados (`<|tool_call_start|>`, `<|tool_result_start|>`, etc.) permiten estructurar dialogos de agente de forma explicita y sin colisiones con texto de usuario.
- Generacion de codigo asistida con infill (FIM): los marcadores `<|fim_prefix|>`, `<|fim_middle|>` y `<|fim_suffix|>` habilitan tareas de completado en el punto medio del contexto.
- Serializacion y analisis de logs y formatos estructurados: la compresion de 3,534 BPT en formatos estructurados reduce el coste de procesar JSON-RPC, YAML, TOML y XML en pipelines de observabilidad.
- Modelos multilingues europeos: la cobertura de DE/FR/ES junto con PL e EN permite entrenar un unico modelo con vocabulario compartido para cinco lenguas sin sacrificar compresion en polaco.
- Aislamiento de contenido no confiable: los delimitadores `<|untrusted_start|>` y `<|untrusted_end|>` permiten marcar entradas de usuario en sistemas con LLM para que el modelo las trate como datos y no como instrucciones.

## Benchmarks y rendimiento

Resultados de compresion del 7-Axis OOD Benchmark (bytes UTF-8 por token; mayor es mejor). Medido sobre shards OOD retenidos con `add_special_tokens=False`:

| Tokenizador | PL | EN | Code | PRIMARY | EU | Math | Chat/Agent | Struct | SCORE7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pOnczek-v4-128k | 5,749 | 5,934 | 4,273 | 5,319 | 3,527 | 4,878 | 5,282 | 3,534 | 4,740 |
| pOnczek-v3-128k | 5,556 | 6,027 | 4,060 | 5,215 | 3,734 | 4,898 | 5,393 | 3,407 | 4,725 |
| slayer-tokenizer-v10-128k-pathpiece | 5,831 | 6,021 | 3,919 | 5,257 | 4,759 | 4,875 | 5,086 | 3,326 | 4,831 |
| indor-tokenizer-128k-v2.4c | 5,832 | 6,492 | 4,389 | 5,571 | 3,384 | 5,203 | 4,740 | 3,716 | 4,822 |
| slayer-tokenizer-v9.1-128k | 5,688 | 6,009 | 3,915 | 5,204 | 3,192 | 4,892 | 4,993 | 3,155 | 4,549 |

pOnczek-v4-128k obtiene el mejor resultado en PL, Code, PRIMARY, Chat/Agent y Struct, y el segundo mejor en EN y Math. En SCORE7 agregado (4,740) queda por detras de `slayer-tokenizer-v10-128k-pathpiece` (4,831) e `indor-tokenizer-128k-v2.4c` (4,822), y por delante de pOnczek-v3 (4,725) y v9.1 (4,549). No hay benchmarks de calidad de modelo downstream porque el repositorio no contiene pesos.

## Requisitos de hardware

- VRAM: no aplica, es un tokenizador. El coste de memoria es despreciable (unos pocos MB para el vocabulario y las tablas de merge).
- GPU: no requiere GPU; se ejecuta en CPU. Cualquier maquina capaz de ejecutar Transformers puede cargarlo.
- GPU de consumo: irrelevante, cabe en cualquier equipo.
- Despliegue: compatible con la libreria `transformers` (`AutoTokenizer`). Para motores como `llama.cpp` se requiere soporte de la regex de pre-tokenizacion personalizada para garantizar paridad token a token, segun advierte la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un tokenizador BPE puro, el coste dominante es el numero de tokens generados, no el modelo.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Enfoque | SCORE7 | PL (BPT) | Code (BPT) | Licencia |
|---|---|---:|---:|---:|---:|---|
| pOnczek-v4-128k | 131.072 | SuperBPE 2 etapas | 4,740 | 5,749 | 4,273 | Apache-2.0 |
| pOnczek-v3-128k | 131.072 | SuperBPE 2 etapas | 4,725 | 5,556 | 4,060 | No disponible |
| slayer-tokenizer-v10-128k-pathpiece | 131.072 | PathPiece | 4,831 | 5,831 | 3,919 | No disponible |
| indor-tokenizer-128k-v2.4c | 131.072 | No disponible | 4,822 | 5,832 | 4,389 | No disponible |

La comparativa se limita a los tokenizadores incluidos en el benchmark de la model card. No se dispone de datos de otros tokenizadores de referencia (p. ej. GPT-4o, Llama 3, Qwen) en la informacion proporcionada.

## Limitaciones y advertencias

- La compresion no equivale a calidad de modelo: un mayor BPT reduce la longitud de secuencia y el coste de inferencia, pero la calidad downstream debe validarse en pretraining y post-training.
- La regex de pre-tokenizacion es personalizada; motores como `llama.cpp` necesitan soporte equivalente para garantizar paridad exacta token a token. Sin ello, los resultados pueden diferir.
- La decodificacion JSON con gramatica restringida puede fallar: los tokens multi-palabra de la etapa 2 incluyen patrones frecuentes de puntuacion JSON/codigo, por lo que se recomienda token healing o muestreo sin restricciones.
- No aplica normalizacion Unicode; un 20 % de los documentos polacos se entrenaron en forma NFD, lo que puede producir diferencias de tokenizacion entre formas NFC y NFD del mismo texto.
- El tokenizador no anade BOS ni EOS automaticamente; el codigo que lo integre debe gestionarlos de forma explicita.
- La tabla de embeddings debe dimensionarse con `len(tok)` (131.072); un dimensionado incorrecto provoca errores de indice.
- Riesgo de inyeccion de tokens especiales si se tokeniza texto de usuario sin `split_special_tokens=True`.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio solo contiene el tokenizador: no hay pesos de modelo que usar en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/pOnczek-v4-128k
- Repositorio de codigo y scripts: https://github.com/slayerlabs/tokenizer
- Paper de SuperBPE: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
