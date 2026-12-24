# paulmonday/Qwen4-35B-A3B-Twain-LoRA

## Resumen

Twain-LoRA es un adaptador LoRA de estilo desarrollado por el usuario paulmonday sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. El adaptador esta disenado especificamente para escribir pasajes cortos de ficcion (250-450 palabras) imitando la prosa de Mark Twain, a partir de un brief estructurado con cinco etiquetas fijas.

Su relevancia radica en que no pretende ser un modelo autonomo, sino la pieza central (paso 2) de un pipeline de tres fases: un LLM general fuerte (Claude, GPT, Gemini) genera el guion detallado de la historia, el adaptador redacta cada escena con la voz estilizada, y el LLM general revisa y cose el texto final. Segun el autor, el 89% de las palabras de los textos finales proviene de los borradores del adaptador.

Se distribuye bajo licencia Apache 2.0 en formato safetensors, con soporte para vLLM mediante flags especificos de LoRA sobre MoE (incluye adaptadores en expertos compartidos y en la capa de salida). El repositorio ocupa 2,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B (base) + adaptador LoRA (tamano del adaptador no disponible) |
| Parametros activos | 3B (base, segun el nombre del modelo) |
| Longitud de contexto | 8192 tokens (configuracion de ejemplo en vLLM) |
| Tipos de cuantizacion | No disponible (no se han probado versiones cuantizadas segun el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la arquitectura MoE del modelo base Qwen4-35B-A3B. Segun los flags de despliegue documentados, el adaptador cubre no solo atencion estandar sino tambien expertos compartidos y la capa de salida (`--enable-moe-shared-loras`, `--enable-lora-embedding-modules`), con rango LoRA 32 y rango de expertos 32.

Datos y metodo de entrenamiento: 3.215 pasajes extraidos de 16 libros de Project Gutenberg (40 pasajes reservados para validacion). Para cada pasaje, un LLM genero un brief estructurado, y el adaptador aprendio a reconstruir el pasaje a partir de ese brief. Entrenamiento: una epoca, learning rate 1,9e-4, batch size 16, plataforma Tinker. La estrategia convierte el adaptador en un modelo fundamentalmente de estilo condicionado a estructura, no de planificacion narrativa.

## Capacidades

- Generacion de prosa de ficcion breve (250-450 palabras por pasaje) con estilo imitativo de Mark Twain.
- Traduccion de briefs estructurados (Setting, Characters, Narration, Context, Events) a pasajes narrativos coherentes en estilo.
- Consistencia de voz narrativa en primera y tercera persona, segun se indique en el campo Narration.
- Iteracion de escena: el pipeline permite generar dos borradores por escena y fusionarlos en la fase de refinado.
- Integracion via API compatible con OpenAI a traves de vLLM (`--enable-lora`).
- No soporta por si solo: generacion de vision, audio, tool calling, razonamiento multi-paso ni planificacion de tramas (el autor lo desaconseja explicitamente).

## Casos de uso

- Generacion de relatos cortos de estilo clasico estadounidense: el modelo recibe un brief detallado y produce un borrador con voz estilizada; un LLM de mayor capacidad completa la fase de estructura y la de revision para obtener el texto final.
- Pipelines de escritura asistida en tres fases: integracion de `pipeline.py` con APIs OpenAI-compatibles para automatizar outline → draft → refine en produccion editorial.
- Prototipado de estilo literario para proyectos de ficcion historica: el adaptador captura vocabulario y sintonia de epoca a partir de sus datos de entrenamiento (autores de los siglos XIX-XX).
- Experimentos academicos de style transfer: permite comparar LoRAs de autores distintos sobre la misma base Qwen4-35B-A3B con la misma plantilla de brief.
- Aumento de datos sinteticos para entrenamiento de clasificadores de estilo literario: generar pasajes etiquetados por autor/estilo.
- Demostraciones de despliegue LoRA en vLLM con MoE: el repositorio sirve de ejemplo funcional de los flags `--enable-moe-shared-loras` y `--max-expert-lora-rank`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado por el autor es que, en las historias de prueba, el 89% de las palabras del texto final proviene de los borradores del adaptador (medido como secuencias compartidas de cuatro palabras).

## Requisitos de hardware

- GPU probada: una RTX PRO 6000 con 96 GB de VRAM, con un consumo aproximado de 87 GB usando la configuracion recomendada (incluye offload de la tabla n-gram del modelo base, unos 41 GB, a RAM convencional via `--engram-config '{"cpu_offload":true}'`).
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GB), H100 (80 GB, no probada segun el autor), A100 (80 GB, no probada).
- Consumer GPU: no descrito ni probado por el autor; el propio README advierte que tarjetas mas pequenas y versiones cuantizadas no se han probado.
- Despliegue: vLLM nightly build (`0.36.0rc1.dev304+g11fe12931`) con transformers 5.27.1; vLLM 0.35.0 no soporta este modelo base segun el autor.
- Flags vLLM requeridos: `--trust-remote-code`, `--language-model-only`, `--max-model-len 8192`, `--max-num-seqs 32`, `--gpu-memory-utilization 0.92`, `--enable-lora`, `--max-lora-rank 128`, `--max-expert-lora-rank 32`, `--enable-moe-shared-loras`, `--enable-lora-embedding-modules`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Twain-LoRA (Qwen4-35B-A3B) | LoRA de estilo sobre MoE | 35B base (3B activos) + adaptador | 8192 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | MoE generalista | 35B (3B activos) | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Modelos generales frontera (Claude, GPT, Gemini) | LLM de proposito general | no disponible | no disponible | propietaria | API |

La comparativa cuantitativa con otros adaptadores LoRA de estilo literario no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para uso autonomo: el autor advierte que el adaptador tiene buen oido para la prosa pero mal criterio para la trama, pierde el hilo de quien sabe que y produce historias incoherentes sin la fase de outline y refine.
- Formato de entrada estricto: solo funciona con la plantilla de cinco etiquetas (Setting, Characters, Narration, Context, Events) en ese orden; cualquier desviacion degrada la calidad.
- Idioma: entrenado y etiquetado solo para ingles.
- Los briefs detallados son imprescindibles: el adaptador no inventa una trama coherente por si mismo.
- Compatibilidad de despliegue: vLLM 0.35.0 no soporta el modelo base; requiere nightly builds. Los flags de LoRA para MoE son obligatorios porque el adaptador cubre expertos compartidos y capa de salida.
- Riesgo de alucinacion narrativa: al carecer de modelado de estado de personajes, puede introducir inconsistencias entre escenas que deben detectarse en la fase de refinado.
- Sin benchmarks publicados: el rendimiento no esta validado frente a alternativas.
- Sin datos sobre sesgos; al entrenarse con libros de Project Gutenberg (dominio publico, siglos XIX-XX) es esperable que herede vocabulario, estereotipos y sensibilidades de la epoca, aunque no se documenta explicitamente.
- Advertencia de seguridad: `--trust-remote-code` ejecuta codigo Python del repositorio del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y su propia licencia deben cumplirse en cascada (no se detalla en la informacion proporcionada).

## Enlaces

- Hugging Face: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Twain-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ejemplo completo (historia y borradores): repositorio del autor, carpeta `examples/elephant`
- Pipeline: `pipeline.py` en el repositorio del adaptador
- Prompts de outline y refine: `prompts/outline.md`, `prompts/refine.md` en el repositorio del adaptador
- Indice de wheels nightly de vLLM: https://wheels.vllm.ai/nightly/cu132
