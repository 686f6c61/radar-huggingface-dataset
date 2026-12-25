# Xylolabs/DaisyRose-27B-MLX-4bit

## Resumen
DaisyRose-27B-MLX-4bit es una cuantización en 4 bits, en formato MLX y solo texto, del modelo RadixArk/DaisyRose-27B, publicada por Xylolabs para su uso con la librería `mlx-lm`. El repositorio original declara la arquitectura `qwen3_5` y fue etiquetado originalmente con el pipeline `image-text-to-text`, aunque la model card de esta conversión indica explícitamente que se trata de pesos MLX solo texto.

El modelo base tiene 27.000 millones de parámetros según su nombre, y la cuantización reduce el tamaño del repositorio a 16,0 GB frente a los 29,08 GB de la variante MLX 8-bit. Está orientado a ejecución local sobre Apple Silicon mediante MLX, con soporte opcional de decodificación especulativa MTP en oMLX 0.8.6rc1 o superior.

Su relevancia radica en que permite ejecutar un modelo de 27B en 4 bits dentro de hardware Apple con memoria unificada moderada manteniendo una divergencia media de KL de 0,019 frente al BF16 en WikiText-2 y un 93,52% de acuerdo top-1. La licencia Apache 2.0 facilita su reutilización en proyectos comerciales.

Nota: el recuento de parámetros no está verificado y el tamaño de pesos o VRAM no debe inferirse del identificador del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según etiqueta del repositorio; detalles completos no disponibles) |
| Parametros totales | 27B según denominación del modelo (recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX en safetensors (librería `mlx`, pipeline `image-text-to-text` según metadatos del repo) |

## Arquitectura y entrenamiento
El repositorio etiqueta el modelo base con la cadena `qwen3_5`, lo que apunta a la familia Qwen 3.5, pero la model card no detalla capas, mecanismo de atención, número de cabezas, ni si emplea mezcla de expertos. Tampoco se documentan datos de entrenamiento, número de tokens, composición del corpus, ni procesos de ajuste como RLHF o DPO. La model card de la conversión no describe innovaciones técnicas propias de la cuantización más allá de señalar que los pesos fueron convertidos a MLX y cuantizados a 4 bits.

El único detalle técnico específico que aporta el autor es el soporte de decodificación especulativa MTP (multi-token prediction) cuando se sirve a través de `oMLX >= 0.8.6rc1` con la opción `mtp_enabled = true`. La conversión se acompaña de métricas de fidelidad frente al modelo en BF16 (divergencia KL media y acuerdo top-1) sobre WikiText-2, datos de chat y texto reservado.

## Capacidades
- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones en inglés por defecto (idiomas no especificados).
- Ejecución local en Apple Silicon mediante `mlx-lm` (versión recomendada 0.32.2).
- Decodificación especulativa MTP opcional en oMLX 0.8.6rc1 o posterior.
- Compatible con el flujo de `mlx_lm.generate` y `mlx_lm.chat`.
- Capacidad multimodal no confirmada: el pipeline del repositorio figura como `image-text-to-text`, pero la model card indica explícitamente que son pesos MLX solo texto.
- Tool calling, uso de agentes, matemáticas, código y thinking mode no están documentados en la información disponible.

## Casos de uso
- Asistente conversacional local en Mac: el modelo puede servirse con `mlx_lm.chat` o vía oMLX para mantener conversaciones multi-turno íntegramente en el equipo, sin enviar prompts a la nube.
- Generación de texto en cuadernos y aplicaciones de investigación: con 4 bits y 16 GB de pesos, cabe en un Mac con memoria unificada de 24-32 GB para tareas de redacción, resumen y análisis exploratorio de documentos.
- Prototipado de pipelines con decodificación especulativa: activar `mtp_enabled = true` en oMLX permite reducir latencia en escenarios donde la longitud de generación importa, como asistentes interactivos o generación de borradores largos.
- Evaluación comparativa de cuantizaciones: el autor publica métricas KL y acuerdo top-1 frente al BF16 y al 8-bit, por lo que el modelo sirve como referencia para medir el impacto de cuantizar a 4 bits en tareas propias.
- Base para ajuste fino o LoRA local: al estar bajo Apache 2.0 y en formato MLX safetensors, es un punto de partida válido para experimentos de adaptación en dominios específicos con hardware Apple.
- Servicio interno de bajo coste: desplegado con `omlx serve --model-dir ./models`, permite ofrecer un endpoint de inferencia al equipo en una máquina Apple sin dependencia de GPUs dedicadas.

## Benchmarks y rendimiento
El autor publica métricas de fidelidad frente al modelo original en BF16 (divergencia KL y acuerdo top-1). No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Métrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamaño | 16,00 GB | 29,080144 GB |
| WikiText-2 KL | 0,019141 | 0,001034 |
| WikiText-2 top-1 | 93,52% | 97,887% |
| Chat KL | 0,030330 | 0,002293 |
| Chat top-1 | 94,82% | 98,623% |
| Held-out KL | 0,037781 | 0,001117 |
| Held-out top-1 | 93,60% | 98,539% |

## Requisitos de hardware
- Pesos en 4 bits: 16,0 GB en disco (equivalente a memoria unificada necesaria para cargarlos, más margen para caché KV y el runtime).
- Memoria recomendada: al menos 24-32 GB de memoria unificada en Apple Silicon para una ejecución cómoda; equipos con 16 GB quedan al límite.
- GPU compatibles: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante MLX; no se documenta soporte CUDA, ROCm ni CPU genérica.
- GPUs NVIDIA o AMD: no hay pesos GGUF ni safetensors estándar publicados en este repositorio; se requeriría reconvertir los pesos.
- Despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` con `omlx serve`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato | KL WikiText-2 |
|---|---|---|---|---|---|---|
| DaisyRose-27B MLX 4-bit (este) | 27B (no verificado) | no disponible | 4-bit MLX | Apache 2.0 | MLX safetensors | 0,019141 |
| DaisyRose-27B MLX 8-bit | 27B (no verificado) | no disponible | 8-bit MLX | Apache 2.0 | MLX safetensors | 0,001034 |
| RadixArk/DaisyRose-27B (BF16) | 27B | no disponible | BF16 | no disponible en esta ficha | safetensors | referencia |

No hay información suficiente sobre modelos alternativos de la misma categoría (27B en 4 bits para Apple Silicon) para ofrecer una comparativa externa fiable; quedaría como "no disponible".

## Limitaciones y advertencias
- La cuantización 4-bit degrada la fidelidad frente al BF16: KL media de 0,019 a 0,038 según el conjunto y acuerdo top-1 del 93,5% al 94,8%, con pérdida notable frente al 8-bit (por debajo de 0,003 de KL).
- El repositorio está etiquetado con `pipeline_tag: image-text-to-text`, pero la model card aclara que los pesos son solo texto. Cualquier expectativa de capacidades de visión debe tratarse como no soportada.
- Solo se publica ejecución vía MLX en Apple Silicon; no hay GGUF, no hay soporte CUDA documentado y el despliegue en GPUs NVIDIA o AMD requeriría conversión adicional.
- El modelo base `RadixArk/DaisyRose-27B` no documenta idiomas, contexto ni datos de entrenamiento en la información disponible, por lo que no se puede garantizar comportamiento en castellano ni en otros idiomas.
- No hay información sobre sesgos, alucinaciones ni resultados de benchmarks de tarea; cualquier uso en producción debería ir precedido de evaluación propia.
- El recuento de parámetros no está verificado; no debe asumirse que el modelo tiene exactamente 27B ni dimensionar infraestructura a partir del nombre.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio incluye un fichero NOTICE con atribuciones que conviene revisar antes de redistribuir los pesos.
- La variante 4-bit fue reemplazada el 2026-12-02; si se cachearon pesos anteriores conviene volver a descargar el repositorio.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-4bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-8bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/daisyrose-27b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Componente de conversión/cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repositorio: BENCHMARKS.md (en el propio repo de Hugging Face)
