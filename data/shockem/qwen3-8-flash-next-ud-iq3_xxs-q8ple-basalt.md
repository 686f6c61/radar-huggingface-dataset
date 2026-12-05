# Shockem/Qwen3.8-Flash-Next-UD-IQ3_XXS-Q8PLE-Basalt

## Resumen

Qwen3.8-Flash-Next-UD-IQ3_XXS-Q8PLE-Basalt es un empaquetado en formato Basalt (version 2) del modelo Qwen3.8-Flash-Next, una arquitectura MoE de Qwen, cuantizado a UD-IQ3_XXS por Unsloth y convertido al contenedor Basalt por el usuario Shockem. El pack incorpora ademas las proyecciones de hiper-conexion en Q8_0, la tabla n-gram por capa en Q8_0, el drafter MTP y el proyector de vision copiados byte a byte de la linea oficial de packs Basalt. El resultado ocupa 105,4 GiB en disco y esta pensado para inferencia con el motor Basalt 0.2.0 o superior.

El modelo subyacente es un transformer de tipo mixture-of-experts con atencion y componentes densos, orientado a generacion de texto, codigo y razonamiento, con soporte de vision y decodificacion especulativa mediante un drafter MTP. La cuantizacion agresiva (expertos en IQ2_S, IQ3_XXS, IQ4_XS, IQ4_NL y Q2_0) permite ejecutarlo en configuraciones de consumo multi-GPU con RAM generosa, a costa de una perdida de calidad frente a los pesos originales.

Su relevancia practica es que demuestra un pipeline de conversion reproducible desde GGUF de Unsloth a Basalt, con velocidades de decodificacion medidas de 105-118 tok/s en prosa y 159-202 tok/s en codigo sobre 3x RTX 5060 Ti 16 GB. Es un artefacto tecnico para quien quiera ejecutar Qwen3.8-Flash-Next en hardware modesto sin recurrir a SSD spill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con componentes densos, hiper-conexiones, drafter MTP y proyector de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido prefills de hasta ~168k tokens) |
| Tipos de cuantizacion | UD-IQ3_XXS (expertos: gate/up IQ2_S, IQ3_XXS, IQ4_XS; down IQ4_NL y Q2_0); hiper-conexiones Q8_0; tabla n-gram Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Basalt (.basalt, version 2, requiere Basalt 0.2.0+) |
| Tamano en disco | 105,4 GiB (46,8 GiB de expertos, 54,9 GiB en la seccion gguf, mayoritariamente tabla n-gram) |
| Tamano del repo | 113,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con componentes densos, hiper-conexiones (hyper-connection projections) y un drafter MTP (multi-token prediction) para decodificacion especulativa. Incorpora tambien un proyector de vision, lo que habilita entrada multimodal. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este artefacto concreto es el formato Basalt y su proceso de conversion: los shards 1-3 del GGUF UD-IQ3_XXS de Unsloth se copian byte a byte, las proyecciones de hiper-conexion se convierten a BF16 con `convert.py --compat-bf16` porque el motor lee BF16, y la tabla n-gram por capa (`per_layer_token_embd.weight`) se sustituye por una version Q8_0 copiada de un pack Basalt Q8_0 existente. El drafter MTP y el proyector de vision se importan con `--sections-from` desde la linea oficial. La conversion se realizo con Basalt `1b3f6964` (0.2.1). El autor indica explicitamente que es el modelo stock, no abliterated.

## Capacidades

- Generacion de texto en prosa con velocidades medidas de 105-118 tok/s.
- Generacion de codigo con velocidades de 159-202 tok/s, gracias en parte al drafter MTP.
- Razonamiento de multiples pasos y uso en agentes: un harness de 15 pruebas de agente paso 15/15 en tres ejecuciones consecutivas.
- Procesamiento de contexto largo: se han medido prefills de ~3,5k, ~27k y ~168k tokens.
- Capacidades de vision por la presencia del proyector de vision copiado de la linea oficial.
- Decodificacion especulativa mediante drafter MTP, con parametros `--spec 8` y `relaxed-drafting 0.2`.
- Modo thinking desactivable (las mediciones se hicieron con thinking off).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, aunque el harness de agentes sugiere compatibilidad con flujos de herramientas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en local: con 159-202 tok/s en decodificacion de codigo y soporte de contexto largo, es adecuado para autocompletado, generacion de funciones y refactorizacion en un entorno de desarrollo con 3x RTX 5060 Ti, sin depender de APIs externas.
- Agente autonomo de multiples pasos: el harness de 15 pruebas superado 15/15 en tres ejecuciones indica estabilidad en bucles de razonamiento y llamadas a herramientas, util para tareas de automatizacion con verificacion.
- Analisis de documentos largos: los prefills de ~168k tokens a 2.255 tok/s permiten procesar informes extensos, expedientes o bases de codigo completas en una sola pasada.
- Generacion de prosa y redaccion asistida: con 105-118 tok/s en decodificacion de prosa, es viable para borradores, resumenes y reescritura en flujos interactivos.
- Procesamiento multimodal de imagenes: el proyector de vision permite describir, clasificar o extraer informacion de imagenes en pipelines de documentacion tecnica.
- Evaluacion y experimentation de cuantizaciones: al ser un pack reproducible desde GGUF de Unsloth, sirve para comparar calidad y velocidad frente a cuantizaciones mayores en el mismo motor Basalt.
- Despliegue en hardware de consumo multi-GPU: con 44 GiB de presupuesto de RAM y todos los expertos residentes, evita el SSD spill y permite servir el modelo en estaciones de trabajo con 3 GPUs de 16 GB y 62 GiB de RAM.

## Benchmarks y rendimiento

Rendimiento medido por el autor en 3x RTX 5060 Ti 16 GB, 62 GiB RAM, Basalt 0.2.1, `--spec 8`, `relaxed-drafting 0.2`, presupuesto de 44 GiB RAM, thinking off y prompts nuevos:

| Carga de trabajo | tok/s |
|---|---:|
| Prefill de ~3,5k tokens | 1.742 |
| Prefill de ~27k tokens | 2.410 |
| Prefill de ~168k tokens | 2.255 |
| Decodificacion de prosa | 105-118 |
| Decodificacion de codigo | 159-202 |

El harness de agentes de 15 pruebas paso 15/15 en las tres ejecuciones. El autor aclara que es una comprobacion de no regresion, no un benchmark de precision. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; para cifras de calidad del cuantizado subyacente remite a la comparativa publicada por Unsloth.

## Requisitos de hardware

- VRAM: el pack ocupa 105,4 GiB en disco; con todos los expertos residentes en RAM y el motor Basalt, se midio en 3x RTX 5060 Ti 16 GB (48 GB de VRAM total) con 62 GiB de RAM y un presupuesto de 44 GiB para expertos.
- GPU recomendadas: el autor valida 3x RTX 5060 Ti 16 GB. Configuraciones con mayor VRAM (A100, H100, RTX 4090) permitirian mantener mas secciones en VRAM y reducir la presion sobre RAM, aunque no se han publicado mediciones para esas GPUs.
- GPU de consumo: si, en configuracion multi-GPU de 3 tarjetas de 16 GB; no cabe en una sola GPU de consumo.
- RAM: 62 GiB medidos; el autor usa 44 GiB de presupuesto para expertos sin SSD spill.
- Opciones de despliegue: motor Basalt 0.2.0 o superior (formato version 2). No es compatible con llama.cpp, Ollama, vLLM ni TGI, que no leen el formato `.basalt`.
- Latencia y throughput: prefills de 1.742-2.410 tok/s y decodificacion de 105-202 tok/s segun carga, con decodificacion especulativa activada (`--spec 8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-UD-IQ3_XXS-Q8PLE-Basalt (este) | no disponible | no disponible (prefill medido hasta ~168k) | Basalt v2 | qwen-community-license-1.0 | Hugging Face, 3.364 descargas |
| unsloth/Qwen3.8-Flash-Next-GGUF (UD-IQ3_XXS) | no disponible | no disponible | GGUF | qwen-community-license-1.0 | Hugging Face, motor llama.cpp |
| jesdga/Qwen3.8-Flash-Next-Basalt (pack oficial) | no disponible | no disponible | Basalt | qwen-community-license-1.0 | Hugging Face, linea oficial de packs |

La comparativa se limita a los artefactos de la misma familia porque la informacion proporcionada no incluye especificaciones de parametros, contexto ni benchmarks de modelos alternativos de otros autores. La diferencia principal entre las tres entradas es el formato y el motor de inferencia: GGUF para llama.cpp, Basalt oficial para el motor Basalt y este pack como conversion reproducible con tabla n-gram Q8_0 e hiper-conexiones en BF16.

## Limitaciones y advertencias

- Es el modelo stock, no abliterated: conserva los filtros y comportamientos del modelo original de Qwen.
- La cuantizacion UD-IQ3_XXS es agresiva (expertos en IQ2_S, IQ3_XXS, IQ4_XS, IQ4_NL y Q2_0); cabe esperar perdida de calidad frente a pesos BF16 o cuantizaciones mayores, aunque el autor no publica cifras de degradacion.
- El autor advierte que un pack convertido por uno mismo no es el archivo oficial; la calidad y velocidad dependen de la linea oficial del drafter y del proyector de vision.
- Requiere el motor Basalt 0.2.0 o superior; no es desplegable en llama.cpp, Ollama, vLLM ni TGI.
- La licencia qwen-community-license-1.0 impone restricciones de uso comercial que deben revisarse antes de produccion; la model card remite a `LICENSE`.
- No se dispone de datos sobre sesgos conocidos, tasas de alucinacion ni cobertura idiomatica.
- El harness de agentes 15/15 es una comprobacion de no regresion, no una medida de precision; no debe interpretarse como benchmark de calidad.
- Las mediciones de rendimiento se realizaron con thinking off y prompts nuevos; el rendimiento con thinking activado o contextos ya cacheados puede diferir.
- El repositorio ocupa 113,2 GB, lo que exige almacenamiento considerable y tiempos de descarga largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shockem/Qwen3.8-Flash-Next-UD-IQ3_XXS-Q8PLE-Basalt
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Pack Basalt oficial: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Basalt (formato y motor): https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
