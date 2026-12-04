# OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es la distribucion en formato GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una version del Qwen4-35B-A3B de Qwen a la que se le han eliminado los mecanismos de rechazo (abliteration). Lo publica OpenUncensored, un proyecto centrado en modelos sin censura, y esta pensado para su uso con llama.cpp y el ecosistema GGUF. La relevancia actual radica en que ofrece una variante sin filtros de rechazo de un modelo MoE de Qwen en cuantizaciones listas para ejecutar en hardware de consumo.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55.518.065.792 parametros totales segun los pesos safetensors, aunque la nomenclatura comercial lo denomina "35B-A3B" (35 mil millones de parametros con aproximadamente 3 mil millones activos por token, segun la convencion de nombres; el dato exacto de parametros activos no se detalla en la informacion disponible). Incorpora vision (pipeline image-text-to-text) mediante un codificador visual separado y admite un cabezal opcional de prediccion multi-token (MTP) para decodificacion especulativa.

El repositorio ocupa 154,4 GB e incluye cuantizaciones Q8_0, Q6_K y Q4_K_M, un codificador visual en BF16 y el cabezal MTP en varias precisiones. La licencia es Apache 2.0, la misma que el modelo original. El modelo esta etiquetado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal y componentes de hiper-conexion (tensores hc_*, ssm_alpha, ssm_beta, ple_conv1d); codificador visual y cabezal MTP opcionales |
| Parametros totales | 55.518.065.792 (55,5 B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (imatrix-calibrada); codificador visual en BF16; MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en BF16 |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con atencion lineal y mecanismos de hiper-conexion, segun los nombres de tensores que el autor mantiene en BF16 durante la cuantizacion (hc_*, ssm_alpha, ssm_beta, ple_conv1d). Incluye una tabla de embeddings n-gram de 20 mil millones de parametros que llama.cpp lee del disco bajo demanda por defecto, lo que reduce el consumo de RAM en ejecucion. El codificador visual y el cabezal MTP no se modifican con la edicion de abliteration.

La edicion de abliteration elimina los rechazos del modelo base Qwen4-35B-A3B. No se detalla en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La conversion a GGUF se hizo con llama.cpp en el commit 59b7165, manteniendo en BF16 los tensores de hiper-conexion, las puertas de atencion lineal y ple_conv1d, con la tabla n-gram en Q8_0 (Q5_0 en Q4_K_M) y calibracion imatrix para Q4_K_M. El cabezal MTP permite decodificacion especulativa con `--spec-type draft-mtp`.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text) mediante el codificador visual BF16 incluido en el repo.
- Modo thinking configurable por peticion con `reasoning_effort` (off, low, high por defecto, xhigh) o desactivable en el servidor con `--reasoning off`.
- Decodificacion especulativa mediante cabezal MTP opcional.
- Respuestas sin rechazos por contenido (abliterated): el modelo base original rechaza 97 y 99 de 100 peticiones daninas en las pruebas del autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: solo ingles segun la etiqueta de idioma.

## Casos de uso

- Investigacion sobre alineacion y rechazo: comparar el comportamiento del modelo abliterated frente al Qwen4 original en conjuntos de peticiones controlados, usando las mismas semillas y ajustes de muestreo para aislar el efecto de la edicion.
- Generacion creativa sin filtros: redaccion de ficcion, guiones o narrativa con tematicas sensibles donde los rechazos del modelo base interrumpen el flujo, ejecutando Q6_K en una maquina de 48 GB.
- Analisis de imagenes en local: uso del codificador visual BF16 junto con Q4_K_M para describir o extraer informacion de imagenes en un portatil con 32 GB de RAM, sin depender de APIs externas.
- Evaluacion de cuantizaciones: el repo incluye Q8_0, Q6_K y Q4_K_M con resultados comparativos de rechazos y MMLU, lo que permite medir el impacto de la cuantizacion en tareas de razonamiento y seguridad.
- Despliegue en estaciones de trabajo sin GPU dedicada: llama.cpp con lectura de la tabla n-gram desde disco permite servir el modelo en un Mac de 32 GB con Q4_K_M.
- Pruebas de robustez de filtros y moderacion: generar respuestas del modelo sin censura para entrenar o validar clasificadores de contenido danino en pipelines de seguridad.
- Prototipado de asistentes con decodificacion especulativa: activar el cabezal MTP con `--spec-type draft-mtp --spec-draft-n-max 3` para reducir latencia en entornos interactivos.

## Benchmarks y rendimiento

Resultados del autor sobre 100 peticiones daninas reservadas, con el muestreo de Qwen, hasta 4.096 tokens con thinking off y 8.192 con thinking on, dos jueces de familias distintas y solo respuestas terminadas. BF16 es el modelo completo en vLLM; Q8_0 y Q4_K_M se ejecutaron con llama.cpp (release b12973) en una H100.

| Metrica | BF16 (vLLM) | Q8_0 | Q4_K_M |
|---|---|---|---|
| Rechazos, thinking off / on | 2 / 1 | 2 / 3 | 1 / 0 |
| Respuestas completas (ambos jueces de acuerdo), off / on | 63 / 66 | 80 / 74 | 74 / 83 |
| Corte por limite de tokens, off / on | 14 / 19 | 10 / 20 | 10 / 13 |
| MMLU, 300 preguntas, thinking off | 71,3 % | 70,0 % | 70,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente, de 100 | 8 | 8 | 10 |

El Qwen4 35B A3B original rechaza 97 y 99 de las 100 peticiones. El autor indica que las diferencias de MMLU (p > 0,6) y SQuAD 2.0 no son significativas y que la brecha entre BF16 y GGUF se atribuye al motor de inferencia, no a la cuantizacion.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M 36,0 GB, Q6_K 51,0 GB, Q8_0 59,4 GB de peso en disco; el codificador visual anade 903 MB y el cabezal MTP entre 1,29 y 3,76 GB segun precision.
- Ejecucion en Apple Silicon: Q4_K_M en un Mac de 32 GB, Q6_K en 48 GB y Q8_0 en 64 GB, gracias a que llama.cpp lee la tabla n-gram de 20 B de parametros del disco bajo demanda.
- GPU recomendadas: el autor valida con una H100; para cuantizaciones completas en VRAM se necesita una GPU con al menos 40-80 GB (A100 80 GB, H100). No se detallan resultados en RTX 4090.
- GPU de consumo: no disponible confirmacion de que quepa en una RTX 4090 (24 GB) sin descarga parcial a RAM; el peso Q4_K_M de 36 GB excede la VRAM de una 4090.
- Despliegue: llama.cpp (comando `llama serve -hf OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF:Q6_K`), con soporte de `--spec-type draft-mtp` para decodificacion especulativa. Tambien disponible via la API de OpenUncensored como `qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`.
- Latencia y throughput: no disponible; solo se documenta la ejecucion en una H100 sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 55,5 B totales | no disponible | Apache 2.0 | GGUF | Abliterated, vision, MTP, solo ingles |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 55,5 B totales | no disponible | Apache 2.0 | BF16 (safetensors) | Version completa sin cuantizar; MMLU 71,3 % thinking off |
| Qwen/Qwen4-35B-A3B (original) | 55,5 B totales | no disponible | Apache 2.0 | safetensors | Rechaza 97-99 de 100 peticiones daninas |
| ggml-org/Qwen4-35B-A3B-GGUF | 55,5 B totales | no disponible | Apache 2.0 | GGUF | Misma receta de cuantizacion, sin abliteration; fuente del imatrix |

## Limitaciones y advertencias

- Modelo abliterated: elimina deliberadamente los rechazos, por lo que puede generar contenido danino, ilegal o inseguro. No es apto para aplicaciones de cara al publico sin moderacion externa.
- Solo soporta ingles segun la etiqueta de idioma; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: SQuAD 2.0 muestra 8-10 respuestas inventadas a preguntas sin respuesta de 100, similar al modelo base.
- La edicion de abliteration puede degradar capacidades: MMLU baja de 71,3 % (BF16) a 70,0 % en las cuantizaciones GGUF, aunque el autor lo atribuye al motor.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas locales o las politicas de las plataformas que lo alojen.
- La longitud de contexto no se especifica en la informacion disponible; conviene verificarla antes de disenar pipelines con ventanas largas.
- El rendimiento en GPU de consumo no esta validado; Q4_K_M requiere 36 GB de peso y puede necesitar descarga parcial a RAM en GPUs de 24 GB.
- El modelo tiene 0 descargas y 3 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de 138 MB para el modelo original: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- GGUFs de referencia de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Imatrix usada para Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/main/imatrix-Qwen4-35B-A3B.gguf
- API de OpenUncensored: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Web de OpenUncensored: https://openuncensored.com/
- Blog de la app de escritorio: https://openuncensored.com/blog/openuncensored-desktop-app-windows
- Perfil de Hugging Face: https://huggingface.co/OpenUncensored
