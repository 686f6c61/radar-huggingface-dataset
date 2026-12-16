# patrickbdevaney/GLM-5.3-Flash-REAP50-NVFP4-v2

## Resumen

GLM-5.3-Flash-REAP50-NVFP4-v2 es una versión podada y cuantizada del modelo multimodal `zai-org/GLM-5.3-Flash`, publicada por el usuario patrickbdevaney. El trabajo consiste en una reducción del 50 % de los expertos enrutados (de 288 a 144 por capa MoE) mediante la técnica REAP, combinada con cuantización NVFP4 de solo pesos para los expertos enrutados y compartidos. El resultado ocupa 98,2 GiB en disco, un tamaño pensado para caber en un único dispositivo de 128 GB, y fue construido y probado sobre una NVIDIA Jetson AGX Thor.

El modelo base es un transformer híbrido de 45 capas con mezcla de atención lineal KDA (34 capas) y atención MLA con DSA sparse attention (11 capas), más una torre de visión de 24 bloques y una ventana de contexto de 1.048.576 tokens. Tras la poda conserva 165.500 millones de parámetros y mantiene una arquitectura MoE con enrutamiento top-8 y un experto compartido. La licencia es MIT, heredada del modelo base.

Su relevancia es doble: por un lado, demuestra una receta reproducible para llevar un modelo MoE de más de 300.000 millones de parámetros a un dispositivo de borde de 128 GB; por otro, la evaluación publicada por el propio autor es honesta sobre sus límites: mantiene el 94,8 % de la puntuación en HumanEval+, pero falla en tareas de conocimiento general por agotamiento del límite de tokens, con un MMLU-Pro de 44 frente a 84 del modelo sin podar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Glm5NextForConditionalGeneration` (`glm5_next`), híbrida: 34 capas de atención lineal KDA y 11 capas MLA con DSA sparse attention; capas 0-2 MLP densas, capas 3-44 MoE; torre de visión de 24 bloques; hidden size 4096 |
| Parametros totales | 165.500 millones tras la poda (recuento de elementos del hermano FP8); el recuento del Hub cuenta bytes empaquetados, no pesos |
| Parametros activos | no disponible (no calculados por el autor) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`, sin cambios); la calibración usó secuencias de 2.048 tokens |
| Tipos de cuantizacion | NVFP4 de solo pesos (grupo de 16, escalas de grupo FP8 E4M3 y escala global F32) en expertos enrutados y compartidos, incluido el bloque MTP; BF16 en atención KDA y MLA, indexador DSA, capas densas 0-2, routers, embeddings, `lm_head`, torre de visión y pesos de hyper-connection; tensores de estado pequeños en F32; sin escalas de activación ni tensores `input_scale` |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | `compressed-tensors`, `nvfp4-pack-quantized`; 62 shards safetensors; 98,2 GiB (105.393.931.276 bytes) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina dos mecanismos de atención: 34 capas de KDA (atención lineal) y 11 capas de MLA con DSA sparse attention, distribuidas en 45 capas de decodificador. Las tres primeras capas usan MLP denso y las 42 restantes son MoE. Cada capa MoE conserva 144 de los 288 expertos enrutados originales, con enrutamiento top-8 y un experto compartido sin modificar. El bloque MTP (multi-token prediction) está presente como capa 45 y también fue podado a 144 expertos (`num_nextn_predict_layers: 1`). El modelo incorpora además una torre de visión de 24 bloques, coherente con su pipeline `image-text-to-text`.

La poda se realizó con REAP en una segunda pasada (pass-2), con curación posterior mediante escalares por capa medidos. El autor documenta tres pasadas de selección de expertos (v1, v2 y v3); la v2, que es la del directorio raíz de este repositorio, es la única evaluada y corregida tras la evaluación. La v3, en la subcarpeta `pass3-hope/`, usa selección HOPE con `protect_frac` 0.04 y un estimador de respaldo para la curación, y el propio autor advierte de dos defectos de construcción que impiden considerarla una mejora. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con etiquetas think según la nomenclatura del modelo base.
- Generación de código: mantiene el 94,8 % de la puntuación de HumanEval+ del modelo sin podar en generación emparejada.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante la torre de visión de 24 bloques.
- Contexto largo de hasta 1.048.576 tokens, útil para documentos extensos y conversaciones con historial amplio.
- Soporte de decodificación con predicción multi-token (bloque MTP presente como capa 45).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del repositorio).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en dispositivo local: el checkpoint conserva el 94,8 % de HumanEval+ respecto al modelo sin podar, por lo que es adecuado para autocompletado y generación de funciones en un equipo de 128 GB sin depender de la nube.
- Despliegue en borde con Jetson AGX Thor: fue construido y probado específicamente en esa plataforma, lo que lo convierte en una opción para inferencia local en robótica o estaciones de trabajo embebidas.
- Análisis de documentos largos: la ventana de 1.048.576 tokens permite procesar contratos, informes o bases de código completas en una sola pasada, aunque la calibración se hizo con secuencias de 2.048 tokens.
- Procesamiento de imagen y texto: la torre de visión de 24 bloques habilita tareas de descripción de imágenes, extracción de información de capturas y preguntas sobre documentos escaneados.
- Prototipado de investigación sobre poda de MoE: el repositorio documenta tres pasadas de selección de expertos con métricas de acuerdo top-1, lo que lo hace útil como referencia reproducible para estudiar REAP y HOPE.
- Evaluación comparativa de cuantización: al existir variantes FP8, NVFP4 y GGUF del mismo modelo podado, sirve para medir el impacto de NVFP4 frente a FP8 en un mismo conjunto de pesos.
- No se recomienda para atención al cliente generalista ni para tareas de conocimiento amplio: el autor reporta que el modelo agota el límite de tokens en el 44-72 % de las peticiones de conocimiento general e instrucciones.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Acuerdo top-1 con el modelo sin podar | 0,8386 (241.516 tokens retenidos, teacher-forced) | 1,0 en el modelo sin podar |
| HumanEval+ (generación emparejada) | 94,8 % de la puntuación del modelo sin podar | 100 % |
| MMLU-Pro | 44 sobre 100 | 84 sobre 100 en el modelo sin podar |
| Agotamiento del límite de tokens | 44-72 % de las peticiones de conocimiento general e instrucciones | no aplica |

El autor indica que, para uso general en una máquina de 128 GB, el GGUF `UD-Q2_K_XL` sin podar (101 GiB) obtuvo mejores resultados medidos que este checkpoint. La variante v3 (`pass3-hope/`) no ha sido evaluada.

## Requisitos de hardware

- VRAM estimada para inferencia: 98,2 GiB de pesos en disco; el autor lo describe como construido para caber en un único dispositivo de 128 GB. No se proporcionan cifras de VRAM pico con caché KV para el contexto completo de 1.048.576 tokens.
- GPU recomendadas: NVIDIA Jetson AGX Thor (plataforma de construcción y prueba). El repositorio enlaza recetas investigadas pero no probadas para DGX Spark, RTX 50/40/30-series, configuraciones multi-GPU, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- Cabe en GPU de consumo: no en tarjetas de 24 GB; requiere un dispositivo de 128 GB o reparto entre varias GPU.
- Opciones de despliegue: `transformers` con `compressed-tensors` y formato `nvfp4-pack-quantized`; builds GGUF para llama.cpp en el repositorio `GLM-5.3-Flash-REAP50-GGUF`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Rendimiento relativo | Licencia |
|---|---|---|---|---|---|
| GLM-5.3-Flash-REAP50-NVFP4-v2 (este) | 165,5B tras poda | 1.048.576 | NVFP4, 98,2 GiB | Top-1 0,8386; HumanEval+ 94,8 %; MMLU-Pro 44 | MIT |
| GLM-5.3-Flash-REAP50-FP8-v2 | 165,5B tras poda | 1.048.576 | FP8, 160,6 GiB | Top-1 0,8425 | MIT |
| GLM-5.3-Flash-REAP50-GGUF (llama.cpp) | 165,5B tras poda | 1.048.576 | GGUF, derivado de FP8 v2 | no disponible | MIT |
| unsloth/GLM-5.3-Flash-GGUF `UD-Q2_K_XL` | 321,3B sin podar | 1.048.576 | GGUF, 101 GiB | Mejor que este checkpoint en uso general según el autor | MIT |
| zai-org/GLM-5.3-Flash (base) | 321,3B | 1.048.576 | FP8, 305,8 GiB | Referencia (MMLU-Pro 84) | MIT |

## Limitaciones y advertencias

- Degradación severa en conocimiento general: MMLU-Pro cae de 84 a 44 y el modelo agota el límite de tokens en el 44-72 % de las peticiones de conocimiento general e instrucciones. El uso previsto es principalmente código.
- La poda elimina el 50 % de los expertos enrutados; el acuerdo top-1 con el modelo sin podar es de 0,8386, lo que implica divergencias frecuentes en la distribución de salida.
- El recuento de parámetros del Hub no es fiable para este repositorio: cuenta bytes empaquetados, no pesos. Los parámetros activos no fueron calculados.
- La variante v3 en `pass3-hope/` no está evaluada y presenta dos defectos de construcción documentados por el autor; no debe tratarse como una actualización.
- La calibración de la cuantización se realizó con secuencias de 2.048 tokens, muy por debajo del contexto máximo declarado de 1.048.576 tokens; el comportamiento en contextos largos no está validado.
- No hay escalas de activación ni tensores `input_scale`, al ser una cuantización de solo pesos; el soporte depende de que el runtime interprete correctamente `compressed-tensors` con `nvfp4-pack-quantized`.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible, aunque el fallo por agotamiento de tokens sugiere respuestas incompletas o degeneradas en dominios fuera de código.
- Licencia MIT heredada del modelo base: permite uso comercial, pero conviene verificar las condiciones del modelo base `zai-org/GLM-5.3-Flash`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-NVFP4-v2
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante FP8 v2: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8-v2
- Variante FP8 v1: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8
- Variante NVFP4 v1: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-NVFP4
- Builds GGUF: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-GGUF
- GGUF sin podar de referencia: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Recetas de portabilidad: https://github.com/patrickbdevaney/glm-5.3-reap/tree/main/PORTING
- Paper referenciado en los tags: arxiv:2510.13999
