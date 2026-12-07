# sjoe1244/gemma-4-31b-it-heretic-ara-exl3-4.0bpw-h4-vb4

## Resumen

Esta ficha describe `sjoe1244/gemma-4-31b-it-heretic-ara-exl3-4.0bpw-h4-vb4`, una cuantizacion EXL3 de 4 bits del modelo `trohrbaugh/gemma-4-31b-it-heretic-ara`, que a su vez es una version "decensored" (abliterada) de `google/gemma-4-31b-it`. La cadena de linaje es, por tanto, Google → trohrbaugh (abliteracion con Heretic) → sjoe1244 (cuantizacion ExLlamaV3). El modelo resultante mantiene capacidad conversacional, vision (image-text-to-text) y una ventana de contexto configurable de hasta 32768 tokens segun la configuracion de referencia.

El interes practico de esta publicacion es el empaquetado: se trata de una cuantizacion de 4.0 bpw (decoder, `lm_head` y encoder de vision a 4 bits) pensada para ejecutarse en una unica GPU de consumo, concretamente una RTX 3090 de 24 GB mediante TabbyAPI con exllamav3 1.6.9 o superior, segun indica el autor. El repo ocupa 37.1 GB, aunque el tensor safetensors principal declara 9.256.091.884 parametros, una discrepancia que conviene verificar antes de desplegar.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso realista de cuantizacion EXL3 para servir un modelo multimodal de gran tamano en hardware asequible; por otro, advierte de que el modelo base ha sido sometido a abliteracion con Heretic y ARA (Arbitrary-Rank Ablation) sobre las capas 2 a 60, lo que elimina buena parte del filtrado de seguridad y traslada al operador toda la responsabilidad sobre el contenido generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con encoder de vision (Gemma 4); cuantizacion EXL3 |
| Parametros totales | 9.256.091.884 (segun safetensors del repo); el nombre del modelo sugiere 31B, dato no confirmado en la informacion disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens en la configuracion de referencia (`max_seq_len: 32768`) |
| Tipos de cuantizacion | EXL3 4.0 bpw (decoder), 4 bpw (`lm_head`), 4 bpw (vision); codebook `mul1` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con `license_link` a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (formato EXL3, requiere exllamav3) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-31b-it`, un transformer decoder de la familia Gemma 4 con capacidad multimodal de entrada de imagen y salida de texto (`image-text-to-text`). Sobre esa base, `trohrbaugh` aplico Heretic v1.2.0+custom con el metodo Arbitrary-Rank Ablation (ARA) sobre las capas 2 a 60, una tecnica de abliteracion que proyecta fuera del espacio de activaciones las direcciones asociadas a rechazos. El autor reporta una divergencia KL de 0.0120 frente al original y una reduccion de rechazos de 98/100 a 5/100, lo que cuantifica el grado de "decensurado" introducido.

La capa que anade este repo es puramente de cuantizacion: `sjoe1244` convirtio el modelo BF16 a EXL3 con exllamav3 1.6.9, usando 4.0 bpw para el decoder, 4 bits para el `lm_head` y 4 bits para las capas de vision, con codebook `mul1`, escalas de salida en modo `auto` y calibracion de 250 filas × 2048 columnas con la mezcla de calibracion incluida en exllamav3. No se dispone de informacion sobre el dataset de entrenamiento original de Gemma 4 ni sobre el proceso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y otros idiomas (composicion no detallada).
- Entrada de imagen (vision): el encoder se carga opcionalmente con `vision: true` en TabbyAPI; con `vision: false` el modelo opera solo texto y libera VRAM.
- Razonamiento y respuesta a instrucciones heredados de `gemma-4-31b-it`.
- Capacidad de codigo y matematicas heredada del modelo base (sin datos de benchmarks en la informacion disponible).
- Soporte de tool calling / function calling: no confirmado explicitamente en la model card; debe validarse en despliegue.
- Soporte de agentes y razonamiento multi-paso: el autor lo describe como "agent station" en su uso diario, pero no se documentan capacidades especificas de planificacion.
- Modo "uncensored": el filtrado de seguridad esta mayoritariamente eliminado, lo que cambia el perfil de respuestas ante peticiones sensibles.
- Sin cabecera MTP (multi-token prediction) integrada, segun la model card, por lo que no hay decodificacion especulativa nativa.

## Casos de uso

- Asistente conversacional local en una RTX 3090: el modelo cabe en 24 GB con la configuracion EXL3 4.0 bpw y `cache_mode: "8,6"`, lo que permite mantener conversaciones multi-turno con contexto de hasta 32768 tokens sin salir del hardware de consumo.
- Estacion de agentes en local: el autor lo emplea como "agent station" con TabbyAPI; su ventana de contexto y su capacidad de seguir instrucciones lo hacen util para orquestar tareas encadenadas con herramientas externas, siempre que se valide el soporte real de function calling.
- Procesamiento de documentos con imagen: al conservar el encoder de vision a 4 bits, puede recibir capturas, diagramas o formularios escaneados y devolver texto descriptivo o extraido, con la ventaja de no requerir un segundo modelo multimodal.
- Generacion de codigo en pipelines internos: integrable via la API compatible con OpenAI de TabbyAPI para autocompletado, refactorizacion o generacion de tests en entornos donde no se quiere enviar codigo a la nube.
- Investigacion sobre alineacion y abliteracion: util como sujeto de estudio para medir el efecto de ARA sobre rechazos y divergencia KL en un modelo de gran tamano, comparando con el original `google/gemma-4-31b-it`.
- Prototipado de aplicaciones que requieren contenido sin filtros (ficcion adulta, roleplay, redaccion creativa sin restricciones): el modelo esta disenado para no rechazar este tipo de peticiones, lo que lo hace adecuado para entornos controlados y con supervision humana.
- Evaluacion de cuantizacion EXL3: sirve como referencia para medir la perdida de calidad de 4.0 bpw frente a BF16 en un modelo multimodal, con la ventaja de que el repo incluye los parametros exactos de conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la divergencia KL de la abliteracion (0.0120 frente al original) y el conteo de rechazos (5/100 frente a 98/100 del original), que miden el efecto del decensurado, no la calidad del modelo en tareas estandar.

## Requisitos de hardware

- VRAM estimada: el autor lo ejecuta en una RTX 3090 de 24 GB con la configuracion EXL3 4.0 bpw, `max_seq_len: 32768` y `cache_mode: "8,6"`. El repo ocupa 37.1 GB en disco, por lo que el modelo completo no cabe en 24 GB si se cargan todos los tensores; el `cache_mode` y la carga selectiva del encoder de vision permiten ajustarlo.
- GPU recomendadas: RTX 3090 (24 GB) como minimo validado por el autor; RTX 4090 (24 GB) equivalente en VRAM; A100/H100 para mayor margen de contexto o concurrencia.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con 24 GB, siempre que se gestione el `cache_mode` y se desactive `vision` si no se necesita.
- Opciones de despliegue: TabbyAPI con exllamav3 1.6.9 o superior (unica via documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato EXL3 no es compatible con ellos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Este modelo (EXL3 4.0 bpw) | 9.256.091.884 declarados | 32768 | Si (encoder 4 bpw) | apache-2.0 | EXL3 / TabbyAPI |
| `trohrbaugh/gemma-4-31b-it-heretic-ara` (BF16) | no disponible | no disponible | Si | apache-2.0 | safetensors BF16 |
| `google/gemma-4-31b-it` (original) | no disponible | no disponible | Si | licencia Gemma 4 | safetensors |

La comparativa con modelos de la misma categoria (por ejemplo, otras cuantizaciones EXL3 de Gemma 4 o de familias equivalentes) no esta disponible en la informacion proporcionada. La diferencia clave frente al BF16 y al original es el perfil de seguridad (abliterado) y el formato de pesos (EXL3 frente a safetensors BF16), no la arquitectura.

## Limitaciones y advertencias

- El filtrado de seguridad esta mayoritariamente eliminado: el autor reporta 5 rechazos de 100 frente a 98 del original. El modelo puede producir contenido sensible o inapropiado y la responsabilidad recae en el operador.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser una cuantizacion de 4 bits, puede amplificar errores respecto al BF16.
- Discrepancia de parametros: el nombre del modelo sugiere 31B pero el safetensors declara 9.256.091.884 parametros. Conviene verificar el conteo real antes de dimensionar hardware.
- Dependencia estricta de exllamav3 1.6.9 o superior y de TabbyAPI; no es portable a vLLM, llama.cpp ni Ollama.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta garantizado.
- Restricciones de licencia: aunque el repo declara apache-2.0, el `license_link` apunta a la licencia de Gemma 4 de Google, que impone terminos de uso adicionales; revisar antes de uso comercial.
- Contexto maximo de 32768 tokens en la configuracion de referencia; superarlo requiere ajustar `max_seq_len` y puede exceder la VRAM de 24 GB.
- Sin cabecera MTP, por lo que no hay decodificacion especulativa nativa y el throughput depende del hardware y del `cache_mode`.
- El autor no documenta evaluaciones de sesgo; al ser una abliteracion, los sesgos del modelo base pueden quedar mas expuestos al no haber rechazos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sjoe1244/gemma-4-31b-it-heretic-ara-exl3-4.0bpw-h4-vb4
- Modelo base (BF16): https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Modelo original de Google: https://huggingface.co/google/gemma-4-31b-it
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- PR de Arbitrary-Rank Ablation (ARA): https://github.com/p-e-w/heretic/pull/211
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
