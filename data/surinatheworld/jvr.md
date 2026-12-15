# surinatheworld/JVR

## Resumen

JVR 7 es un paquete de traduccion especializado en manga y comic para los pares de idiomas japones e ingles hacia vietnamita, publicado por el usuario surinatheworld en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos originales de Google (`gemma-4-26B-A4B-it` y `gemma-4-E4B-it`) y de Unsloth (sus variantes GGUF y QAT) que el autor ha cuantizado y empaquetado en dos ficheros GGUF listos para ejecutarse localmente con `llama.cpp` o en el navegador mediante el proyecto Lilyzono.

El repositorio incluye dos variantes bajo la misma ficha: JVR 7 Lite, basada en Gemma 4 E4B con cuantizacion QAT UD-Q4_K_XL (~4,2 GB, recomendada para equipos con 8 GB de RAM o mas) y JVR 7, basada en Gemma 4 26B-A4B con cuantizacion UD-Q4_K_M (~15,8 GB, para equipos con 24 GB de RAM o mas). El autor reporta puntuaciones de 6,06/10 y 8,25/10 respectivamente sobre un conjunto de 160 globos de dialogo japones-vietnamita evaluados a ciegas por IA.

Es relevante ahora porque demuestra un patron de despliegue realista para tareas de traduccion especializada: reutilizar un modelo generalista multilingue de Google, cuantizarlo con tecnicas de imatrix y QAT, y ofrecer un flujo de inferencia offline o en navegador orientado a un caso de uso concreto (traduccion de manga) sin necesidad de reentrenamiento. El alcance del recuento de parametros figura como no verificado en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 (modelo base `google/gemma-4-26B-A4B-it` y `google/gemma-4-E4B-it`) |
| Parametros totales | No disponible (el recuento no esta verificado en la informacion proporcionada) |
| Parametros activos | No disponible (la variante 26B-A4B sugiere arquitectura MoE, pero no se detalla el numero de activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantizacion UD-Q4_K_XL (Lite) y UD-Q4_K_M (7); la variante Lite parte de un checkpoint QAT; se menciona uso de imatrix |
| Idiomas soportados | Japones (ja), ingles (en) y vietnamita (vi) |
| Licencia | Apache-2.0 (segun la model card); los metadatos embebidos en el GGUF conservan la etiqueta `gemma` |
| Formato de pesos | Safetensors (repositorio) y GGUF (ficheros de inferencia) |

## Arquitectura y entrenamiento

JVR 7 no es un modelo entrenado por el autor. Segun la model card, ambos ficheros GGUF son pesos originales de Google cuantizados a partir de `gemma-4-26B-A4B-it` y `gemma-4-E4B-it`, y de las versiones ya cuantizadas de Unsloth (`gemma-4-26B-A4B-it-GGUF` y `gemma-4-E4B-it-qat-GGUF`). El autor declara explicitamente que no se trata de pesos LoRA autoentrenados. Esto implica que la arquitectura subyacente, los datos de entrenamiento y cualquier etapa de RLHF o DPO corresponden a Gemma 4, cuyos detalles no se recogen en la informacion proporcionada.

Las innovaciones tecnicas destacables se limitan al proceso de cuantizacion y empaquetado: cuantizacion UD-Q4_K_XL para la variante Lite (partiendo de un checkpoint QAT de Unsloth) y UD-Q4_K_M con imatrix para la variante 7. La model card menciona tambien un modo `thinking` controlado por la bandera `enable_thinking` y niveles de ejecucion (`g4_fast`, `g4_think768`), lo que indica que el modelo base expone un modo de razonamiento configurable; no se detallan los mecanismos internos. No se especifican datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion japones a vietnamita y ingles a vietnamita de dialogos de manga y comic.
- Generacion de texto conversacional en japones, ingles y vietnamita.
- Modo de razonamiento configurable (`enable_thinking: false` para el modo rapido `g4_fast`; modo thinking con `g4_think768` en ejecucion offline).
- Ejecucion offline mediante `llama.cpp` (`llama-server` con soporte `gemma4`) y descarga automatizada con `download_model.py`.
- Ejecucion en navegador a traves del proyecto Lilyzono (tab JVR), pensada para la variante Lite.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- No se mencionan capacidades de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Traduccion de manga en navegador: la variante JVR 7 Lite (~4,2 GB) puede ejecutarse dentro de Lilyzono sin instalar nada en el equipo, lo que permite traducir paginas de manga japones-vietnamita en un portatil con 8 GB de RAM o mas.
- Traduccion offline en escritorio: con `llama-server` y el GGUF de JVR 7 (~15,8 GB), un equipo con 24 GB de RAM puede traducir lotes de dialogos sin conexion a internet ni envio de contenido a servicios externos.
- Pipeline editorial de localizacion: integrar el modelo en un flujo que extraiga globos de dialogo por OCR y los pase al modelo para obtener el texto en vietnamita, usando la variante 7 cuando se priorice calidad (8,25/10 reportado) y la Lite cuando se priorice velocidad o recursos.
- Evaluacion de calidad de traduccion: el autor documenta un protocolo de puntuacion ciega por IA sobre 160 globos japones-vietnamita, reutilizable como referencia para comparar configuraciones (`g4_fast` frente a `g4_think768`).
- Despliegue en entornos con recursos limitados: la variante Lite con QAT UD-Q4_K_XL reduce el peso a ~4,2 GB, adecuada para portatiles y equipos de gama media sin GPU dedicada.
- Traduccion ingles-vietnamita de comics: la model card indica que la direccion ingles-vietnamita se ha probado offline, aunque no con un benchmark a gran escala equivalente al japones-vietnamita.
- Autoalojamiento con control de datos: al ejecutarse con `llama.cpp` o en el navegador, el contenido de las obras no sale del equipo, lo que resulta relevante para material editorial con derechos.
- Compatibilidad con endpoints: los tags `endpoints_compatible` permiten exponer el modelo a traves de interfaces compatibles con la API de inferencia, facilitando su integracion en aplicaciones existentes.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las puntuaciones del autor sobre un conjunto de 160 globos de dialogo japones-vietnamita evaluados a ciegas por IA:

| Variante | Configuracion | Puntuacion (160 globos, ja-vi) | Notas |
|---|---|---|---|
| JVR 7 Lite (Gemma 4 E4B QAT, UD-Q4_K_XL) | `g4_fast` (`enable_thinking: false`) | 6,06 / 10 | Uso en navegador Lilyzono y equipos con 8 GB de RAM |
| JVR 7 (Gemma 4 26B-A4B, UD-Q4_K_M) | `g4_fast` (`enable_thinking: false`) | 7,41 / 10 | Modo rapido, sin thinking |
| JVR 7 (Gemma 4 26B-A4B, UD-Q4_K_M) | `g4_think768` (offline, thinking) | 8,25 / 10 | 8,75 / 10 sobre un conjunto nuevo de 40 globos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La direccion ingles-vietnamita se ha probado offline, pero sin benchmark a gran escala equivalente.

## Requisitos de hardware

- VRAM o RAM estimada: JVR 7 Lite ~4,2 GB (`3,93 GiB`), con 8 GB de RAM recomendados; JVR 7 ~15,8 GB (`15,78 GiB`), con 24 GB de RAM recomendados.
- GPU recomendadas: no se especifican modelos concretos; los requisitos se expresan en RAM del sistema, lo que sugiere que el despliegue objetivo es CPU o GPU con memoria unificada.
- Cabe en GPU de consumo: la variante Lite (~4,2 GB) cabe en GPUs de consumo con 8 GB o mas de VRAM; la variante 7 (~15,8 GB) requiere GPUs de 16-24 GB de VRAM o memoria unificada.
- Opciones de despliegue: `llama.cpp` (`llama-server` con soporte `gemma4`), descarga con `download_model.py` del repositorio `lilyzono-rs/JVR`, y ejecucion en navegador mediante Lilyzono.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JVR 7 (Gemma 4 26B-A4B, UD-Q4_K_M) | No disponible (base 26B-A4B) | No disponible | 8,25/10 en 160 globos ja-vi (thinking offline) | Apache-2.0 (metadatos GGUF: `gemma`) | GGUF en Hugging Face |
| JVR 7 Lite (Gemma 4 E4B QAT, UD-Q4_K_XL) | No disponible (base E4B) | No disponible | 6,06/10 en 160 globos ja-vi | Apache-2.0 (metadatos GGUF: `gemma`) | GGUF en Hugging Face |
| JVR v3 (Qwen3-4B Manga Ja-Vi) | No disponible | No disponible | No disponible | No disponible | GGUF antiguo conservado en el repo |

No se dispone de datos de modelos comparables externos en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; en tareas de traduccion, la evaluacion del autor es una puntuacion ciega por IA sobre 160 globos, no una validacion humana a gran escala.
- Limitaciones de contexto o idioma: el modelo esta orientado a japones, ingles y vietnamita; no se detalla la longitud de contexto soportada ni el comportamiento fuera de esos idiomas.
- Restricciones de licencia: la model card declara Apache-2.0, pero los metadatos embebidos en el GGUF conservan la etiqueta `gemma`, lo que puede implicar condiciones adicionales de la licencia original de Gemma; el autor remite a `LICENSE-JVR-7.txt`, `PROVENANCE.json` y `SHA256SUMS.txt` para el detalle.
- El modelo no es un entrenamiento propio: los pesos provienen de Google y Unsloth, por lo que las limitaciones de Gemma 4 aplican en su totalidad.
- El recuento de parametros figura como no verificado en la informacion proporcionada; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- La evaluacion de la direccion ingles-vietnamita no cuenta con un benchmark a gran escala equivalente al japones-vietnamita.
- El repositorio conserva artefactos antiguos (JVR v3, `role-v2-adapter/`) para evitar errores 404 en instalaciones previas; no deben confundirse con las variantes JVR 7.
- El tamano del repositorio es de 23,8 GB, aunque el autor indica que el navegador, `download_model.py` o `llama.cpp` descargan solo un fichero GGUF de los dos disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/surinatheworld/JVR
- Modelo base Gemma 4 26B-A4B IT: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base Gemma 4 E4B IT: https://huggingface.co/google/gemma-4-E4B-it
- GGUF de Unsloth para 26B-A4B: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- GGUF QAT de Unsloth para E4B: https://huggingface.co/unsloth/gemma-4-E4B-it-qat-GGUF
- Proyecto Lilyzono (navegador): https://github.com/lilyzono-rs/lilyzono
- Repositorio JVR para `llama.cpp`: https://github.com/lilyzono-rs/JVR
