# OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF

## Resumen

OpenInline Java FIM 7B GGUF es la distribucion cuantizada en formato GGUF de un modelo de lenguaje especializado en autocompletado de codigo Java mediante la tecnica fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto centrado en completado de codigo en local para editores como VS Code, y deriva de Qwen2.5-Coder-7B afinado con el dataset propio OpenInline-FIM. El modelo resuelve un problema muy concreto: dado un fichero Java con el cursor situado en una posicion, generar la insercion de codigo correcta (o decidir no insertar nada) sin depender de servicios en la nube.

La version publicada corresponde a v0.2.0 y se ofrece en dos cuantizaciones: Q4_K_M (4,68 GB) y Q8_0 (8,10 GB), ambas utilizables con llama.cpp y compatibles con llama-server. El modelo base tiene 7.615.616.512 parametros (~7,6B) y hereda la arquitectura transformer decoder-only de Qwen2.5-Coder, con soporte nativo de tokens FIM (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`). Su relevancia actual reside en que permite completado de codigo de calidad en maquinas locales, sin GPU de datacenter ni suscripciones, integrandose en el flujo de trabajo del editor mediante la extension OpenInline.

La ficha se centra en el checkpoint GGUF; el proyecto publica tambien variantes LoRA, BF16 y MLX (8-bit y 4-bit) del mismo afinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | no disponible (orientado a codigo Java; el modelo base Qwen2.5-Coder es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: Q4_K_M 4,68 GB y Q8_0 8,10 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only de ~7,6B parametros, y ha sido afinado por OpenInline sobre el dataset OpenInline/OpenInline-FIM para la tarea especifica de fill-in-the-middle en Java. El entrenamiento produce un modelo que recibe codigo antes y despues del cursor mediante los tokens especiales `fim_prefix`, `fim_suffix` y `fim_middle`, y devuelve unicamente la insercion correspondiente. No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es el enfoque de "decision de editor": el modelo no solo genera codigo, sino que debe decidir cuando ofrecer una insercion y cuando abstenerse (por ejemplo, cuando falta informacion decisiva o el codigo ya esta completo). La model card reporta evaluaciones especificas de esta capacidad (decisiones correctas, paradas en huecos naturales, paradas con codigo intacto, paradas ante informacion ausente y comprobacion de tipos sobre 36 fixtures Java). Las cuantizaciones Q4_K_M y Q8_0 se generan a partir del checkpoint BF16 OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16.

## Capacidades

- Generacion de codigo Java en modo fill-in-the-middle: completa expresiones, sentencias y bloques a partir del contexto anterior y posterior al cursor.
- Decision de insercion: puede devolver una insercion vacia o detenerse cuando no procede completar.
- Continuacion de codigo en huecos naturales (natural gaps) y respeto de codigo ya completo (intact stops).
- Razonamiento limitado sobre el contexto del fichero Java, orientado a la tarea de autocompletado.
- Compatibilidad con llama.cpp y llama-server mediante la API `/v1`, con plantilla `qwen`.
- Integracion con la extension OpenInline para VS Code como proveedor de completado inline.
- Soporte de generacion determinista con temperatura 0 y limite de tokens (la evaluacion uso generacion greedy serial con limite de 128 tokens).
- Capacidades multilingues del modelo base: no verificadas especificamente para este afinado; la informacion disponible no las detalla.
- Tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado inline en VS Code: el modelo se conecta a llama-server local y la extension OpenInline lo invoca para sugerir inserciones en ficheros Java; el desarrollador acepta con Tab. Es adecuado porque el modelo esta afinado especificamente para la tarea FIM y la decision de ofrecer o no sugerencia.
- Completado de metodos y expresiones en proyectos Java existentes: dado el codigo antes y despues del cursor, el modelo rellena la expresion o sentencia; su entrenamiento en huecos naturales y comprobacion de tipos lo hace util en refactorizaciones locales.
- Asistente de codigo sin conexion en entornos con requisitos de privacidad: al ejecutarse con llama.cpp sobre GPU consumer o CPU, el codigo no sale de la maquina; adecuado para entornos con datos sensibles o air-gapped.
- Generacion de fixtures y fragmentos de pruebas unitarias: el modelo puede completar cuerpos de metodos y expresiones en ficheros de test Java, reduciendo el trabajo repetitivo en suites de pruebas.
- Integracion en pipelines de revision o pre-commit: mediante llama-server se puede invocar el modelo para proponer inserciones o completar plantillas Java antes de ejecutar el build y los tests; el modelo esta pensado para que el codigo generado pase el type checker.
- Prototipado rapido en notebooks o scripts Java: el modelo completa expresiones matematicas y llamadas a API a partir de contexto parcial, util para explorar APIs sin salir del editor.
- Soporte a herramientas de ensenanza de Java: el modelo puede sugerir la siguiente parte de un metodo a partir de un esqueleto, con la advertencia de revisar las suposiciones que introduce.

## Benchmarks y rendimiento

La model card reporta evaluaciones propias de decision de editor sobre 1.099 casos historicos Java (generacion greedy serial, limite de 128 tokens) para v0.1.0 y v0.2.0, y una comparativa de desarrollo con el modelo MLX 8-bit sobre 2.256 casos puntuados. No se reportan benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Resultados de decision por cuantizacion (v0.1.0 -> v0.2.0):

| Check | Q8_0 v0.1.0 | Q8_0 v0.2.0 | Cambio | Q4_K_M v0.1.0 | Q4_K_M v0.2.0 | Cambio |
|---|---:|---:|---:|---:|---:|---:|
| Decisiones correctas | 708 / 1.099 | 736 / 1.099 | +28 | 704 / 1.099 | 744 / 1.099 | +40 |
| Huecos naturales | 90 / 210 | 90 / 210 | 0 | 90 / 210 | 92 / 210 | +2 |
| Hechos soportados | 76 / 144 | 99 / 144 | +23 | 68 / 144 | 100 / 144 | +32 |
| Paradas con codigo intacto | 64 / 68 | 66 / 68 | +2 | 64 / 68 | 67 / 68 | +3 |
| Paradas con informacion ausente | 2 / 72 | 3 / 72 | +1 | 6 / 72 | 3 / 72 | -3 |
| Comprobaciones de tipo | 36 / 36 | 36 / 36 | 0 | 36 / 36 | 36 / 36 | 0 |

Una decision correcta exige una insercion visible exacta o una decision valida de insercion vacia cuando no se desea sugerencia. El total incluye identificadores cortos, continuaciones, fixtures independientes y fronteras de expresion. Las comprobaciones de tipo cuentan los fixtures aceptados por el type checker de Java.

En la comparativa de desarrollo (7B MLX 8-bit, 2.256 casos Java) se menciona la metrica OpenInline Quality Score v0.1 (OQS, escala 0-100) y OQS-250 (decision correcta dentro de 250 ms), pero la tabla comparativa no aparece completa en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~4,7 GB de pesos; Q8_0 ~8,1 GB de pesos. Con overhead de contexto y KV cache, el total es algo mayor; no se proporcionan cifras exactas de VRAM en la model card.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, Q4_K_M cabe en GPUs consumer de 8 GB o mas; Q8_0 requiere entorno de 12 GB o mas.
- Cabe en GPU consumer: si; Q4_K_M en GPUs de 8 GB (por ejemplo, RTX 3060 8 GB, RTX 4060) y Q8_0 en GPUs de 12 GB o mas (RTX 4070, RTX 3060 12 GB).
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-server`), extension OpenInline para VS Code conectada al endpoint `/v1` de llama-server. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no se publican cifras concretas. La metrica OQS-250 sugiere que el proyecto evalua decisiones dentro de 250 ms, pero no se detalla el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF | ~7,6B | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q8_0) | Afinado FIM para Java; decision de editor evaluada |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16 | ~7,6B | no disponible | Apache 2.0 | BF16 | Checkpoint base del afinado |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit | ~7,6B | no disponible | Apache 2.0 | MLX 8-bit | Variante para Apple Silicon |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit | ~7,6B | no disponible | Apache 2.0 | MLX 4-bit | Variante para Apple Silicon |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA | ~7,6B | no disponible | Apache 2.0 | LoRA | Adaptador sobre el base |

La comparativa de desarrollo de la model card menciona un modelo MLX 8-bit frente a GGUF, pero la tabla de resultados no esta completa en la informacion proporcionada. No se dispone de comparativas publicadas frente a otros modelos FIM de terceros (por ejemplo, otros afinados de Qwen2.5-Coder o CodeLlama) en la informacion disponible.

## Limitaciones y advertencias

- El modelo a menudo especula cuando falta informacion: en la comparativa de desarrollo ofrecio texto en 422 de 432 prompts con informacion ausente. Hay que revisar suposiciones, literales, argumentos repetidos y cambios sobre codigo ya completo.
- Riesgo de inserciones incorrectas o incompletas: aunque los 36 fixtures independientes pasaron el type checker en ambas cuantizaciones, Q4_K_M inserto texto en un caso previamente intacto.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen2.5-Coder hereda los del modelo base.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto soportada ni idiomas cubiertos; la tarea objetivo es Java.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat de produccion: el modelo esta disenado para completado de codigo, no para generacion libre ni chat; la model card recomienda omitir plantillas de chat y usar los tokens FIM en crudo.
- La evaluacion se realizo con generacion greedy serial y limite de 128 tokens; el rendimiento en otros modos de muestreo no esta documentado.
- El repositorio ocupa 25,6 GB en total, aunque cada fichero GGUF individual es de 4,68 GB o 8,10 GB.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF
- Checkpoint BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA
- MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit
- MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Proveedor llama.cpp: https://docs.openinline.dev/providers/llama-cpp/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- GitHub: https://github.com/OpenInline/OpenInline
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Documentacion OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
