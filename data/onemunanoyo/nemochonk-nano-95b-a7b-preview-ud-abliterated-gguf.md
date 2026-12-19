# onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF es una coleccion de cuatro cuantizaciones GGUF en formato Unsloth Dynamic (UD) del modelo NemoChonk Nano 95B A7B Preview en su variante "abliterated", es decir, con las capas de atencion y proyeccion de los expertos editadas para eliminar comportamientos de rechazo. Lo publica el usuario onemunanoyo el 19 de diciembre de 2026 y deriva de dos repositorios base: la edicion BF16 abliterada del propio autor y las cuantizaciones dinamicas de Unsloth.

El modelo original procede de Mistral y tiene 95.192.439.439 parametros totales, con nomenclatura A7B que indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 7.000 millones de parametros activos por token. La ficha tecnica no documenta la longitud de contexto ni los idiomas soportados, aunque la model card muestra un ejemplo de ejecucion con `-c 4096`.

Su relevancia practica radica en que permite ejecutar un modelo MoE de 95B en hardware de consumo gracias a las cuantizaciones de 2 y 3 bits (entre 26,76 GB y 49,91 GB), a costa de asumir los riesgos de una edicion de pesos no evaluada en cuanto a seguridad, perplejidad y divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun nomenclatura A7B y edicion de matrices MoE latent up-projection; detalles de capas no disponibles |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7.000 millones (segun nomenclatura A7B; cifra exacta no disponible) |
| Longitud de contexto | No disponible (el ejemplo de la model card usa 4096 tokens) |
| Tipos de cuantizacion | GGUF Unsloth Dynamic: UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta Hub: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de 95.192.439.439 parametros totales y alrededor de 7.000 millones activos por token, segun la nomenclatura A7B. La edicion "abliterated" se aplico sobre 34 matrices de los bloques 16 a 37: 17 matrices de salida de atencion y 17 matrices de proyeccion ascendente latente de los expertos MoE. Las diferencias de pesos se calcularon en BF16 entre el checkpoint original de Mistral y el checkpoint editado, y las comparaciones byte a byte confirmaron que las cabeceras, las escalas fijas y los otros 1.014 tensores permanecieron sin cambios.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si hubo RLHF, DPO u otras fases de alineamiento. La cuantizacion emplea el esquema Unsloth Dynamic con calibracion imatrix (etiqueta `imatrix`), y en las cuatro variantes las 34 matrices editadas mantienen precisiones especificas: Q6_K/Q8_0 en los dos variantes Q2 y Q8_0/Q8_0 en los dos variantes Q3. El resto de tensores conserva su precision mixta original.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` y el ejemplo con `-cnv` indican soporte de modo chat.
- Razonamiento y codigo: capacidades esperables de un MoE de 95B, aunque no hay evaluaciones publicadas que las confirmen.
- Edicion abliterated: los pesos estan modificados para reducir rechazos, lo que altera el comportamiento conversacional en temas sensibles.
- Multilingue: no disponible; la model card no documenta idiomas.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision y audio: no disponibles; la model card describe "four standalone text GGUFs", es decir, solo texto.

## Casos de uso

- Inferencia local de un MoE de 95B en equipos de consumo: la variante UD-IQ2_XXS ocupa 26,76 GB en disco, lo que permite cargar el modelo en una GPU de 32 GB o en configuraciones con offloading parcial a RAM mediante llama.cpp, manteniendo alrededor de 7.000 millones de parametros activos por token.
- Experimentacion con modelos abliterated: util para investigacion sobre comportamiento de rechazo y alineamiento, comparando respuestas del checkpoint original de Mistral con esta edicion en los bloques 16 a 37.
- Servidores de chat autoalojados sin filtros de contenido: el modo conversacional (`-cnv`) y la edicion abliterated lo hacen adecuado para entornos controlados donde el operador asume la responsabilidad del filtrado.
- Evaluacion de cuantizaciones dinamicas: el repositorio permite comparar cuatro variantes (IQ2_XXS, Q2_K_XL, IQ3_XXS, Q3_K_XL) con matrices editadas a distinta precision, util para estudios de calidad frente a tamano.
- Pruebas de integracion con llama.cpp: la model card valida la carga en llama.cpp b13502 y una generacion greedy de 12 tokens, por lo que sirve como caso de prueba de builds con soporte NemoChonk.
- Prototipado de pipelines de generacion de texto en CPU: los cuatro ficheros cargan en llama.cpp sobre CPU, lo que permite desarrollo y pruebas funcionales sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es una prueba de generacion greedy de 12 tokens en llama.cpp b13502 sobre CPU, en la que cada fichero completo la frase "The capital of Japan is" con "Tokyo". La model card indica explicitamente que el comportamiento de rechazo, la perplejidad y la divergencia KL aun no se han evaluado para estos ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 27 GB para UD-IQ2_XXS (26,76 GB de fichero), 38 GB para UD-Q2_K_XL (38,33 GB), 41 GB para UD-IQ3_XXS (41,40 GB) y 50 GB para UD-Q3_K_XL (49,91 GB), mas el espacio de cache KV segun contexto y configuracion.
- GPU recomendadas: A100 80 GB, H100 o H200 para las variantes Q3 sin offloading; A100 40 GB o RTX 6000 Ada 48 GB para las variantes Q2; el modelo no cabe en GPUs de 24 GB sin offloading.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) de forma completa; la variante UD-IQ2_XXS requiere offloading parcial a RAM del sistema o ejecucion en CPU.
- Opciones de despliegue: llama.cpp con soporte NemoChonk (validado en b13502), llama-cli con `-m` y `-cnv`; el repositorio esta marcado como `endpoints_compatible`. Otros motores (vLLM, TGI, Ollama) no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF | 95B totales, ~7B activos | No disponible | GGUF (4 cuantizaciones) | mistral-5-ecosystem-open-weight-license | Hugging Face, repo de 156,4 GB, 0 descargas |
| NemoChonk-Nano-95B-A7B-Preview-Abliterated (BF16) | 95B totales, ~7B activos | No disponible | Safetensors (BF16, inferido) | mistral-5-ecosystem-open-weight-license | Hugging Face, repo base del autor |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (Unsloth) | 95B totales, ~7B activos | No disponible | GGUF (cuantizaciones dinamicas sin editar) | mistral-5-ecosystem-open-weight-license | Hugging Face, repo base de Unsloth |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, ~7B activos | No disponible | Checkpoint original | Licencia Mistral | Hugging Face, checkpoint original de Mistral |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- La edicion abliterated elimina o reduce el comportamiento de rechazo y puede degradar la calidad de respuesta y la seguridad; la model card advierte que "the edit may change safety behavior and response quality".
- No se han evaluado el comportamiento de rechazo, la perplejidad ni la divergencia KL de los ficheros GGUF; solo se ha comprobado la carga y una generacion de 12 tokens.
- Las cuantizaciones de 2 y 3 bits implican perdida de precision adicional frente al BF16 original, especialmente en un modelo MoE de este tamano.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial; es necesario revisar el fichero LICENSE antes de cualquier despliegue en produccion.
- No se documentan idiomas soportados ni longitud de contexto; el ejemplo de la model card usa `-c 4096`.
- El repositorio no tiene descargas ni likes registrados y es una publicacion de un usuario individual, no de Mistral ni de Unsloth.
- La edicion solo afecta a 34 matrices de los bloques 16 a 37; el resto del modelo conserva su comportamiento original, por lo que el efecto de la abliteracion puede ser parcial.
- Riesgo de alucinacion: no evaluado en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF
- Modelo base (BF16 abliterated): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Checkpoint original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fichero UD-IQ2_XXS: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/resolve/main/NemoChonk-Nano-95B-A7B-Preview-Abliterated-UD-IQ2_XXS.gguf
- Fichero UD-Q2_K_XL: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/resolve/main/NemoChonk-Nano-95B-A7B-Preview-Abliterated-UD-Q2_K_XL.gguf
- Fichero UD-IQ3_XXS: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/resolve/main/NemoChonk-Nano-95B-A7B-Preview-Abliterated-UD-IQ3_XXS.gguf
- Fichero UD-Q3_K_XL: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/resolve/main/NemoChonk-Nano-95B-A7B-Preview-Abliterated-UD-Q3_K_XL.gguf
- Sumas de verificacion: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-UD-Abliterated-GGUF/blob/main/SHA256SUMS.txt
