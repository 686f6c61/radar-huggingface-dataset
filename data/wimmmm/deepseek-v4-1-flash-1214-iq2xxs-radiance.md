# wimmmm/deepseek-v4.1-flash-1214-iq2xxs-radiance

## Resumen

DeepSeek-V4.1-Flash-1214 (IQ2_XXS para Radiance) es una conversión cuantizada a formato Radiance del checkpoint oficial de mezcla de expertos `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `wimmmm` el 15 de diciembre de 2026. El modelo conserva la arquitectura MoE original (40 capas con expertos enrutados) y está empaquetado como un único fichero `.rad` de 250,42 GiB (268.882.924.548 bytes), dividido en 126 partes verificables mediante `SHA256SUMS`.

La particularidad de esta ficha es que no se trata de un modelo nuevo, sino de una redistribución cuantizada pensada exclusivamente para el runtime Radiance 2.9.0 sobre GPU AMD RDNA4 (`gfx1201`). No se aplicó abliteración ni edición de comportamiento: solo cuantización con `rad-convert`. El contexto configurado es de 1.048.576 tokens (1M), lo que sitúa al modelo en la categoría de contexto largo, aunque el propio autor advierte que se trata de un límite de capacidad, no de una longitud de recuperación verificada.

Su relevancia es acotada pero clara: permite ejecutar un checkpoint MoE de gran tamaño en hardware AMD de consumo y gama profesional (Radeon AI PRO R9700 de 32 GiB) mediante TP4, algo históricamente reservado a llama.cpp/GGUF y a GPUs NVIDIA. Es, por tanto, un artefacto de infraestructura más que un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 40 capas; conversión de tronco FP8 oficial y expertos MXFP4 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (el nombre IQ2_XXS describe a los expertos enrutados, no al fichero completo) |
| Longitud de contexto | 1.048.576 tokens configurados (límite de capacidad, no recuperación verificada) |
| Tipos de cuantización | IQ2_XXS (expertos enrutados gate/up y down), Q6_K / Q5_K / Q8_0 (atención y expertos compartidos), Q6_K (embeddings y cabeza de salida), IQ4_NL (Engram), tensores pequeños seleccionados en coma flotante |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Radiance (`.rad`, fichero único de 250,42 GiB en 126 partes); no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El checkpoint base es una mezcla de expertos de DeepSeek con 40 capas. De la model card se deduce que los expertos enrutados se almacenan en MXFP4 en el original y el resto del tronco en FP8; esta conversión cuantiza los expertos a IQ2_XXS uniforme (gate, up y down) en las 40 capas, mientras que la atención y los expertos compartidos quedan en una mezcla de Q6_K, Q5_K y Q8_0, con algunos tensores pequeños mantenidos en coma flotante. Los embeddings de tokens y la cabeza de salida pasan a Q6_K, y el módulo Engram a IQ4_NL, con tablas hash derivadas del tokenizador y la configuración correspondientes.

La cuantización se realizó con `rad-convert` de Radiance 2.9.0 usando una matriz de importancia específica de la release (la del repo GGUF de Xylolabs). Las estadísticas de gate y up se fusionaron y las entradas por capa se difundieron a nombres por experto. Se omitieron los módulos de visión y DSpark y se desactivó la decodificación especulativa; el resultado es un modelo estrictamente de texto. No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset ni fases de ajuste (RLHF/DPO) del modelo original en la información proporcionada.

## Capacidades

- Generación de texto en modo chat y completions con marcadores de DeepSeek.
- Modo de razonamiento activado por defecto en la plantilla Jinja proporcionada; se puede desactivar pasando `"chat_template_kwargs": {"enable_thinking": false}` en la petición.
- Razonamiento en múltiples pasos y contexto largo de hasta 1.048.576 tokens configurados.
- Aritmética básica y tareas de respuesta corta (la prueba de humo espera `42` para `17 + 25`).
- Capacidad de razonamiento en varios idiomas: no disponible en la información proporcionada.
- Tool calling / function calling: **no soportado** según el autor (la plantilla de chat no lo implementa).
- Visión: no disponible (los módulos de visión se omitieron en la conversión).
- Decodificación especulativa: desactivada.

## Casos de uso

- **Inferencia en infraestructura AMD RDNA4:** despliegue de un MoE de gran tamaño en 4 × Radeon AI PRO R9700 (32 GiB cada una) con TP4 y kv-cache FP8, usando el pool de host de 200.000 MiB y el tier de disco para los pesos. Es el escenario para el que se publicó el artefacto.
- **Procesamiento de documentos largos en local:** el contexto configurado de 1M tokens permite alimentar libros técnicos, actas o repositorios completos en una sola petición, siempre que el SLO no exija recuperación precisa en los extremos del contexto (el autor no la ha verificado).
- **Prototipado de pipelines de razonamiento largo:** el modo thinking por defecto resulta adecuado para tareas de análisis en varios pasos que no requieran llamadas a herramientas, con la advertencia de reservar presupuesto de tokens para razonamiento y respuesta.
- **Validación de compatibilidad de runtimes:** sirve como caso de prueba para verificar que Radiance 2.9.0 puede cargar un MoE cuantizado a IQ2_XXS con expertos en tier jerárquico y n-gram en disco. Útil para equipos que evalúan motores de inferencia alternativa a llama.cpp.
- **Investigación sobre cuantización extrema:** permite estudiar el efecto de IQ2_XXS uniforme en las 40 capas comparando las salidas con el checkpoint FP8 y MXFP4 original. El autor advierte que la cuantización cambia las salidas.
- **Evaluación de la plantilla de chat en Jinja:** el repositorio incluye `chat-template-ds41-1214.jinja` para probar el manejo de modo thinking y la devolución de HTTP 501 que el servidor produce sin ella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las pruebas de humo (8/8 en `/v1/completions` y 8/8 en chat con la plantilla sobrescrita, aunque con prefijos extraños en algunas respuestas) "no son una puntuación de calidad general".

Entorno medido el 2026-12-15: 4 × Radeon AI PRO R9700 (gfx1201, 32 GiB), 251 GiB de RAM, 96 núcleos de CPU, TP4, KV cache FP8, pool de host de 200.000 MiB, hasta 4 secuencias activas simultáneas (8 peticiones concurrentes implican encolado). La decodificación especulativa y el n-gram quedan desactivados (`num-speculative-tokens: 0`, `spec-ngram: 0`).

## Requisitos de hardware

- **VRAM:** no disponible un valor exacto; el fichero pesa 250,42 GiB en disco y la configuración de referencia usa 4 GPU de 32 GiB (128 GiB de VRAM total) con pool de host de 200.000 MiB.
- **GPU recomendadas:** Radeon AI PRO R9700 (gfx1201) para el ejemplo medido. No se documenta soporte en otras GPU.
- **GPU de consumo:** no cabe en una única GPU de consumo; el ejemplo exige 4 GPU RDNA4.
- **Almacenamiento:** al menos 501 GiB para las 126 partes más el fichero unido, además del espacio de caché y runtime. Se recomienda `disk-tier` para pesos y n-gram, con `weights-disk-tier: true` y `ngram-placement: disk`.
- **Despliegue:** runtime Radiance 2.9.0 (no llama.cpp) en imagen `docker.io/stilldeadcode/radiance:2.9.0` vía Podman, con `--privileged`, `/dev/kfd`, `/dev/dri` y `--ulimit memlock=-1`.
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | no disponible | no disponible en la ficha | HF oficial `deepseek-ai` |
| DeepSeek-V4.1-Flash-1214-GGUF (Xylolabs) | no disponible | no disponible | no disponible | no disponible | HF `Xylolabs` |
| Este modelo (IQ2_XXS, Radiance) | no disponible | 1.048.576 configurados | 8/8 pruebas de humo, sin benchmark | MIT | HF `wimmmm`, 0 descargas |

No se dispone en la información proporcionada de los datos de parámetros, contexto ni licencia de los checkpoints comparable del modelo base, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- **No es GGUF ni funcional en llama.cpp:** el fichero `.rad` solo se carga con Radiance 2.9.0.
- **CuVisa de cuantización a IQ2_XXS:** la cuantización aplicada a los 40 capas de expertos altera las salidas respecto al original, según reconoce el autor.
- **Chat roto por defecto:** sin sobrescribir la plantilla con `chat-template-ds41-1214.jinja`, el servidor devuelve HTTP 501 en peticiones de chat. El modo thinking está activado por defecto y consume tokens de razonamiento; hay que presupuestarlos (el ejemplo usa `max_tokens: 2048`).
- **Algunas respuestas presentan prefijos extraños** incluso con la plantilla corregida, según las pruebas de humo.
- **No hay soporte de tool calling:** inutiliza el modelo para flujos de agentes con herramientas.
- **Visión y decodificación especulativa desactivadas:** solo texto puro; sin aceleración por especulación.
- **Contexto de 1M no verificado:** es un límite de configuración, no una longitud de recuperación validada empíricamente. Riesgo de degradación de la atención en posiciones lejanas.
- **Sesgos e idiomas:** no disponible.
- **Riesgo de alucinación:** propio de un modelo de texto generativo; no consta evaluación.
- **Licencia MIT:** permite uso comercial, con las implicaciones del modelo base que no se detallan en la ficha.
- **Despliegue con `--privileged` y sin autenticación:** el ejemplo escucha en 127.0.0.1 sin auth y relaja el aislamiento del contenedor. Solo para hosts y orígenes confiables.
- **Tamaño de almacenamiento extremo:** 501 GiB libres son un requisito real para hacer la conversión desde las 126 partes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-1214-iq2xxs-radiance
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repo GGUF con la matriz de importancia: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Commit de la release 2.9.0: https://codeberg.org/StillDeadcode/radiance/commit/acd90986892f8c6da16342989a24fc4850191d2a
- Imagen de contenedor: `docker.io/stilldeadcode/radiance:2.9.0`
