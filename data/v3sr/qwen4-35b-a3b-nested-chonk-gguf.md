# V3sr/Qwen4-35B-A3B-Nested-chonk-GGUF

## Resumen

Qwen4-35B-A3B-Nested-chonk-GGUF es un repositorio de cuantizaciones GGUF calibrádas de las exportaciones físicas de presupuesto de expertos ("M128" y "M64") derivadas de Transl/Nested-MoE-Qwen4-35B-A3B, una adaptación nested MoE del modelo Qwen/Qwen4-35B-A3B. Lo mantiene el usuario V3sr y combina el cuerpo MoE podado con una tabla Engram PLE cuantizada a Q8_0.

La relevancia del artefacto estriba en que el formateo permite ejecutar un modelo MoE de 39,4 mil millones de parámetros totales con presupuesto de expertos reducido, dejando la tabla Engram (18,1 GiB) en RAM del sistema y manteniendo solo el cuerpo MoE activo en VRAM. Según la model card, el cuerpo cuantizado cabe en GPUs de 16-24 GB (presupuesto M128) o de 12-16 GB (presupuesto M64) cuando se usa el runtime chonk.cpp con la variable de entorno `CHONK_QWEN4_HOST_PLE=1`.

La cuantización publicada en el repositorio es `Q4_K_M` con protecciones F16 en SSM, conexiones hiperbólicas, indexador y capa nextn, y Q8_0 en atención, capas compartidas, embeddings y cabeza LM. El archivo pesa 33,99 GiB y pasa una puerta de divergencia KL media de 0,0208 frente a la exportación BF16 equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE anidada (nested MoE) derivada de Qwen/Qwen4-35B-A3B, con tabla Engram PLE y componentes SSM/hyper connections |
| Parametros totales | 39.401.452.672 (metadatos del Hub) |
| Parametros activos | 8 expertos activos por token sobre 128 de 256 en M128 (o 64 de 256 en M64); número exacto de parámetros activos no disponible |
| Longitud de contexto | No especificada de forma fija en la model card; los ejemplos de lanzamiento usan 16.384 tokens |
| Tipos de cuantizacion | Q4_K_M (cuerpo MoE), F16 (SSM, conexiones hiperbólicas, indexador, nextn), Q8_0 (atención, capas compartidas, embeddings, cabeza LM, tabla Engram) |
| Idiomas soportados | No disponible (no se declaran idiomas en los metadatos) |
| Licencia | Apache 2.0 (pesos base y adaptación Nested MoE); el runtime chonk.cpp es MIT |
| Formato de pesos | GGUF (fichero único autocontenido con cuerpo MoE y tabla Engram) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con 39,4 mil millones de parámetros totales. Sobre él, el proyecto Transl/Nested-MoE produce exportaciones "nested" en las que se reduce físicamente el número de expertos por capa: M128 conserva 128 de 256 expertos por capa y M64 conserva 64 de 256, manteniendo 8 expertos activos por token (arXiv:2612.37744). La model card no detalla los datos de entrenamiento originales del Qwen4 (tokens, composición ni fases de RLHF/DPO).

La contribución específica del repositorio es la cuantización: se aplica un imatrix calibrado y se protege en precisión superior (F16 o Q8_0) el tronco no-MoE (SSM, conexiones hiperbólicas, indexador, nextn, atención, capas compartidas, embeddings, cabeza LM y tabla Engram). Cada archivo supera una comprobación greedy en inglés y una puerta de divergencia KL media ≤ 0,050 frente a la exportación BF16 física correspondiente. La tabla Engram PLE (18,1 GiB en Q8_0) se distribuye dentro del GGUF y chonk.cpp la transmite desde RAM del host, de modo que no consume VRAM.

## Capacidades

- Generación de texto conversacional y razonamiento en el pipeline `text-generation`.
- Ejecución local en llama.cpp y chonk.cpp con la variable `CHONK_QWEN4_HOST_PLE=1` para streaming de la tabla Engram desde RAM.
- Uso en servidor OpenAI-compatible mediante `llama-server` con flags `-c 16384`, `-ngl 99`, `-fa on`, `-ctk q8_0`, `-ctv q8_0` y `--jinja`.
- Carga en un único GGUF autocontenido, lo que simplifica el despliegue (no requiere ficheros separados para el cuerpo y para Engram).
- Soporte de presupuestos de expertos reducidos: M128 (cuerpo apto para 16-24 GB de VRAM) y M64 (apto para 12-16 GB), con la misma arquitectura subyacente.
- Capacidades adicionales específicas (tool calling, agentes, visión, audio, modo thinking) no están declaradas en la información disponible.

## Casos de uso

- Despliegue local de un modelo Qwen4 35B en una GPU consumidora de 24 GB (p. ej. RTX 4090): usando el presupuesto M128 con la tabla Engram en RAM, el cuerpo MoE cabe en VRAM y permite inferencia a 16k de contexto con llama-server.
- Estación de trabajo con GPU de 12-16 GB: el presupuesto M64 mantiene el cuerpo MoE en VRAM y la tabla Engram en host, habilitando ejecución local del modelo con el runtime chonk.cpp.
- Servicio de API interna compatible con OpenAI: lanzando `llama-server --jinja` sobre el GGUF se expone un endpoint para aplicaciones de chat y generación de texto.
- Evaluación de estrategias de poda de expertos en MoE: el repositorio facilita comparar M128 frente a M64 con ficheros únicos, recibos SHA-256 y logs de `llama-perplexity`, adecuado para investigación sobre compresión de MoE.
- Benchmarking de cuantizaciones: los ficheros `qwen4_nested_receipt.json` y `receipts/` permiten reproducir la puerta KLD y el PPL en WikiText 2 frente a la exportación BF16.
- Prototipado de chatbots en inglés: el autor valida los archivos con una comprobación greedy de generación en inglés, lo que da una referencia mínima para integrar el modelo en prototipos conversacionales.
- Integración en pipelines existentes basados en llama.cpp: al ser GGUF stock-compatible, se puede reutilizar el código actual de llama.cpp sin migraciones a otro runtime.

## Benchmarks y rendimiento

La model card publica métricas de la cuantización `M128-Q4_K_M-F16p.gguf` frente a su exportación BF16 física y frente al modelo base Qwen4-35B-A3B en WikiText 2 (8 x 512 tokens):

| Metrica | Qwen4-35B-A3B-Nested-M128-Q4_K_M-F16p | Referencia BF16 M128 | Modelo base Qwen4-35B-A3B |
|---|---:|---:|---:|
| Tamaño GGUF | 33,99 GiB | 74,22 GiB (BF16) | no disponible |
| Mean KLD vs BF16 | 0,020788 ± 0,000856 | 0 | — |
| WikiText 2 PPL | 11,3032 | 11,2197 | no disponible |
| Same Top 1 | 91,62% | 100% | — |
| 9-task mean (según paper) | — | 74,66 | no disponible |

No se han publicado resultados de benchmarks específicos de este repositorio en tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; la cifra 74,66 corresponde a la media de 9 tareas reportada en el paper para la exportación M128 BF16, no para el GGUF cuantizado.

## Requisitos de hardware

- VRAM estimada para el cuerpo MoE cuantizado: 16-24 GB para M128 con tabla Engram en RAM y 12-16 GB para M64 con tabla Engram en RAM (cifras indicadas por el autor).
- RAM del host adicional: aproximadamente 18,1 GiB para la tabla Engram en Q8_0, transmitida por chonk.cpp con `CHONK_QWEN4_HOST_PLE=1`.
- Tamaño en disco del GGUF M128 Q4_K_M: 33,99 GiB (36.500.629.568 bytes).
- GPUs recomendadas: 16-24 GB para M128 (por ejemplo, RTX 4090, RTX 5080/5090 o GPUs de clase A6000); 12-16 GB para M64 (por ejemplo, RTX 4080, 4070 Ti).
- Compatible con GPUs de consumo en los rangos indicados; no se documenta soporte para GPUs de menos de 12 GB.
- Opciones de despliegue: llama.cpp técnicamente compatible (según el autor), chonk.cpp v2.0 recomendado con `CHONK_QWEN4_HOST_PLE=1`, y `llama-server` con flags `-c 16384 -ngl 99 -fa on -ctk q8_0 -ctv q8_0 --jinja`. Otros runtimes (vLLM, TGI, Ollama) no están documentados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Expertos activos | Contexto | Licencia | Notas |
|---|---:|---:|---:|---|---|
| V3sr/Qwen4-35B-A3B-Nested-chonk-GGUF (M128) | 39,4 B | 8 activos / 128 de 256 | 16.384 en ejemplos | Apache 2.0 (pesos) | Cuantización GGUF verificada con puerta KLD ≤ 0,050 |
| Transl/Nested-MoE-Qwen4-35B-A3B (M128 BF16) | no disponible (exportación física M128) | 8 activos / 128 de 256 | no disponible | Apache 2.0 | Modelo base del GGUF; 74,22 GiB en disco |
| Qwen/Qwen4-35B-A3B | 39,4 B | 8 activos / 256 de 256 | no disponible | Apache 2.0 | Modelo base sin poda; datos de tolerancia y benchmarks no disponibles |
| V3sr/Qwen4-35B-A3B-chonk-GGUF | no disponible | no disponible | no disponible | Apache 2.0 | Otro pack de cuantización del mismo autor, referenciado en la model card |

No se dispone de información para comparar con alternativas de otros fabricantes (por ejemplo, Llama o Mistral de tamaño equivalente) en la documentación aportada.

## Limitaciones y advertencias

- Idiomas soportados no declarados: la única verificación mencionada es una comprobación greedy en inglés; el comportamiento multilingüe no está documentado.
- La reducción del número de expertos (M128 o M64 frente a los 256 originales) implica una pérdida de calidad respecto al modelo Qwen4-35B-A3B sin podar; la model card no cuantifica esa pérdida global.
- La puerta KLD media de 0,0208 se midió en WikiText 2 con 8 x 512 tokens; no se documentan evaluaciones en tareas generativas largas, código o matemáticas.
- Requiere `CHONK_QWEN4_HOST_PLE=1` en chonk.cpp para que la tabla Engram se transmita desde RAM; sin ese ajuste el uso de VRAM puede ser muy superior o la carga no ser viable.
- No se documenta compatibilidad con runtimes distintos de llama.cpp y chonk.cpp; el uso en vLLM, TGI o Ollama no está verificado.
- El modelo es de tamaño considerable para GPU consumidora: incluso con M64 el cuerpo MoE ocupa VRAM de 12-16 GB y la tabla Engram exige ~18,1 GiB de RAM del host.
- Licencia Apache 2.0 con atribución a Transl9/Nested-MoE y Qwen; debe mantenerse la atribución al redistribuir.
- No hay datos de sesgos conocidos, seguridad o evaluaciones de alucinación en la documentación disponible.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto reciente (creado el 23 de diciembre de 2026) sin validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/V3sr/Qwen4-35B-A3B-Nested-chonk-GGUF
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptación Nested MoE: https://huggingface.co/Transl/Nested-MoE-Qwen4-35B-A3B
- Paper Nested-MoE: https://arxiv.org/abs/2612.37744
- Código Nested-MoE: https://github.com/Transl9/Nested-MoE
- Runtime chonk.cpp: https://github.com/V3sr/chonk.cpp
- Releases de chonk.cpp: https://github.com/V3sr/chonk.cpp/releases
- Licencia de chonk.cpp: https://github.com/V3sr/chonk.cpp/blob/main/LICENSE
- Pack completo Qwen4 35B chonk-GGUF: https://huggingface.co/V3sr/Qwen4-35B-A3B-chonk-GGUF
- Catálogo del autor: https://huggingface.co/V3sr
