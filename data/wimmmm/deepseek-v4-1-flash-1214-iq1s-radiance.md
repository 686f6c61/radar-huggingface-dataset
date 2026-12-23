# wimmmm/deepseek-v4.1-flash-1214-iq1s-radiance

## Resumen

DeepSeek-V4.1-Flash-1214 UD-IQ1_S for Radiance es una cuantización de un solo archivo del checkpoint oficial de mezcla de expertos (MoE) `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `wimmmm` en Hugging Face. El objetivo es ejecutar el modelo en GPUs AMD RDNA4 (gfx1201, por ejemplo Radeon AI PRO R9700) mediante el runtime Radiance, no mediante llama.cpp. El artefacto resultante, `deepseek41-1214-ud-iq1s.rad`, ocupa 243,39 GiB y se distribuye en 122 partes que deben verificarse con SHA256 y concatenarse antes de su uso.

La conversión se realizó con `rad-convert` (Radiance 2.9.0) a partir del tronco oficial en FP8 y de los expertos en MXFP4, aplicando una matriz de importancia específica de la versión. El nombre de la cuantización (IQ1_S) describe únicamente a los expertos enrutados, no a todo el archivo: otras componentes usan IQ2_XXS, Q6_K, Q5_K, Q8_0, IQ4_NL y algunos tensores pequeños se mantienen en coma flotante. No se aplicó abliteración ni edición de comportamiento, aunque la propia cuantización puede alterar las salidas.

Su relevancia actual es acotada pero práctica: permite cargar un modelo MoE de gran tamaño con una ventana configurada de 1.048.576 tokens en un clúster de cuatro GPUs de consumo profesional AMD mediante colocación jerárquica de expertos (parte en VRAM, parte en RAM de host y parte en disco). Es un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, y con soporte de chat condicionado a un template Jinja externo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; checkpoint base DeepSeek-V4.1-Flash-1214 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configurada en el YAML de ejemplo) |
| Tipos de cuantización | IQ1_S (expertos enrutados gate/up y down), IQ2_XXS (resto de expertos enrutados), Q6_K, Q5_K, Q8_0 (atención y expertos compartidos), IQ4_NL (Engram), tensores pequeños en coma flotante |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance), 122 partes concatenadas; 243,39 GiB (261.333.177.348 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos. La conversión distingue explícitamente entre expertos enrutados y el resto de componentes: 34 capas gate/up y 20 capas down usan IQ1_S, mientras que las 6 capas gate/up y 20 capas down restantes usan IQ2_XXS. La atención y los expertos compartidos emplean una mezcla de Q6_K, Q5_K y Q8_0, con algunos tensores pequeños conservados en coma flotante. Los embeddings de tokens y la cabeza de salida usan Q6_K, y el módulo Engram usa IQ4_NL con tablas hash derivadas del tokenizador y la configuración correspondientes.

La cuantización se generó con `rad-convert` de Radiance 2.9.0 a partir del tronco FP8 y los expertos MXFP4 del checkpoint oficial, usando una matriz de importancia específica de la versión publicada por Xylolabs. Las estadísticas de gate y up se fusionaron y las entradas de capa se difundieron a nombres por experto. La visión y el módulo DSpark se omitieron, y la decodificación especulativa queda desactivada (`num-speculative-tokens: 0`, `spec-ngram: 0`). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo conversacional mediante el endpoint `/v1/chat/completions` y también mediante `/v1/completions`.
- Modo de razonamiento (thinking) activado por defecto en el template de chat suministrado; puede desactivarse pasando `"chat_template_kwargs": {"enable_thinking": false}`.
- Contexto largo: la configuración de ejemplo fija `max-model-len` en 1.048.576 tokens, aunque la model card advierte que ese valor es un límite de capacidad y no una garantía de calidad en toda la ventana.
- Procesamiento por lotes: hasta 4 secuencias activas (`max-num-seqs: 4`) y 4096 tokens por lote (`max-num-batched-tokens: 4096`).
- Caché KV en FP8 y caché de prefijos de 4096 MiB.
- Capacidades multimodales: no disponibles; la visión se omitió en la conversión.
- Tool calling / function calling: no soportado según la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente; el modo thinking está disponible, pero no hay soporte de herramientas.
- Multilingüismo: no disponible (el campo de idiomas del repo está vacío).

## Casos de uso

- Evaluación de modelos MoE de gran tamaño en hardware AMD RDNA4: el artefacto está pensado para probar el checkpoint DeepSeek-V4.1-Flash-1214 en GPUs gfx1201 con el runtime Radiance, sin depender de CUDA ni de llama.cpp.
- Procesamiento de documentos muy largos: con 1.048.576 tokens de contexto configurados, el modelo puede ingerir libros completos, bases de código extensas o expedientes largos en una sola petición, siempre que el clúster tenga memoria suficiente para la caché KV en FP8.
- Servicio de chat interno en entorno controlado: el ejemplo de despliegue escucha en `127.0.0.1:8000` sin autenticación, adecuado para un host de confianza o para pruebas internas de laboratorio.
- Experimentación con colocación jerárquica de expertos: la configuración `placement: expert_tiered` con `host-pool-mib: 200000` y `weights-disk-tier: true` sirve para estudiar el equilibrio entre VRAM, RAM de host y disco en modelos MoE que no caben íntegros en GPU.
- Banco de pruebas de cuantización agresiva: comparar la calidad de salida de IQ1_S/IQ2_XXS frente al checkpoint original FP8/MXFP4 en tareas de razonamiento aritmético sencillo, como la prueba de humo incluida (17 + 25 = 42).
- Integración en pipelines de generación de texto por lotes: el endpoint `/v1/completions` con hasta 4 secuencias concurrentes permite procesar solicitudes en cola en un servidor dedicado, aceptando la latencia adicional por encolamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta pruebas de humo: 8 de 8 superadas mediante `/v1/completions` con marcadores de DeepSeek, verificando fragmentos de respuesta esperados y detectando salidas vacías o repetitivas. El propio autor advierte que superar estas pruebas no constituye una medida general de calidad.

Datos de ejecución medidos el 2026-12-14 en 4 × Radeon AI PRO R9700 (gfx1201, 32 GiB cada una), 251 GiB de RAM y 96 núcleos de CPU, con TP4, caché KV en FP8, pool de host de 200.000 MiB y hasta 4 secuencias activas:

| Parámetro de ejecución | Valor |
|---|---|
| GPUs | 4 × Radeon AI PRO R9700 (32 GiB) |
| Tensor parallel | 4 |
| Caché KV | FP8 |
| Pool de host | 200.000 MiB |
| Secuencias activas máximas | 4 |
| Pruebas de humo | 8/8 superadas |
| Throughput y latencia | no disponible |

## Requisitos de hardware

- VRAM: el modelo pesa 243,39 GiB en disco y se reparte entre VRAM, RAM de host y disco mediante `placement: expert_tiered`. En la configuración medida se usan 4 GPUs de 32 GiB (128 GiB de VRAM total) más un pool de host de 200.000 MiB.
- RAM de host: al menos 251 GiB en la máquina de referencia; el pool configurado es de 200.000 MiB.
- Almacenamiento: la descarga requiere al menos 487 GiB para las 122 partes más el archivo concatenado, además de espacio para caché y runtime.
- GPUs soportadas: AMD RDNA4 (gfx1201), como la Radeon AI PRO R9700. No hay soporte documentado para NVIDIA ni para otras arquitecturas AMD en este artefacto.
- GPU de consumo: no cabe en una GPU de consumo individual; requiere un clúster multigpu con acceso a `/dev/kfd` y `/dev/dri`.
- Despliegue: runtime Radiance 2.9.0 en contenedor Podman (`docker.io/stilldeadcode/radiance:2.9.0`). No es compatible con llama.cpp, vLLM, Ollama ni TGI según la model card.
- Latencia y throughput: no disponibles; el autor indica que con 8 peticiones concurrentes hay encolamiento porque solo se admiten 4 secuencias activas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| wimmmm/deepseek-v4.1-flash-1214-iq1s-radiance | no disponible | 1.048.576 tokens | MIT | Radiance (AMD RDNA4) | 0 descargas, 0 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | no disponible | no disponible | checkpoint oficial de referencia |
| Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | no disponible | llama.cpp (GGUF) | matriz de importancia de referencia |

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, runtime y licencia.

## Limitaciones y advertencias

- La cuantización IQ1_S es muy agresiva en los expertos enrutados y puede degradar la calidad de salida respecto al checkpoint original; el autor lo advierte explícitamente.
- El nombre del archivo (IQ1_S) no describe todo el modelo: hay componentes en IQ2_XXS, Q6_K, Q5_K, Q8_0, IQ4_NL y coma flotante.
- Tool calling no soportado, lo que impide su uso en pipelines de agentes con funciones.
- La visión y el módulo DSpark se omitieron; la decodificación especulativa está desactivada.
- El chat requiere un template Jinja externo (`chat-template-ds41-1214.jinja`) colocado junto al modelo; sin él, el servidor devuelve HTTP 501. El template por defecto activa el modo thinking, por lo que hay que reservar tokens suficientes para razonamiento y respuesta.
- El ejemplo de despliegue usa `--privileged` y `--network host` sin autenticación, lo que relaja el aislamiento del contenedor; solo debe usarse con imágenes de confianza.
- El contexto de 1.048.576 tokens es un límite de capacidad, no una garantía de calidad en toda la ventana.
- El rendimiento medido corresponde a una configuración concreta (4 × R9700, TP4, FP8 KV); no hay datos de latencia ni throughput publicados.
- El repositorio tiene cero descargas y cero likes, y la fecha de creación es posterior a la de la consulta de referencia; se trata de un artefacto muy reciente y sin validación comunitaria.
- La licencia MIT del artefacto no necesariamente cubre las condiciones del checkpoint base, cuyos términos no se detallan en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-1214-iq1s-radiance
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Matriz de importancia (GGUF de referencia): https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Release v2.9.0 de Radiance: https://codeberg.org/StillDeadcode/radiance/commit/acd90986892f8c6da16342989a24fc4850191d2a
- Imagen de contenedor: docker.io/stilldeadcode/radiance:2.9.0
