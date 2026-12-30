# Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit

## Resumen

Sophon-Realtime-4B-Flash-MLX-4bit es una cuantización en 4 bits para Apple Silicon (framework MLX) del modelo adventists-ai/Sophon-Realtime-4B-Flash, realizada por Xylolabs. El modelo base es un transformer Qwen3 de 4.000 millones de parámetros orientado a generación de texto y uso conversacional, según los tags del repositorio. Esta variante cuantizada reduce el peso del modelo a 2,32 GB, permitiendo ejecutarlo localmente en equipos con chip Apple Silicon y tan solo 16 GB de memoria unificada.

El principal atractivo de esta ficha es su relación entre tamaño y fidelidad: el esquema de cuantización mezcla precisión de 4, 6 y 8 bits con cuantización de tipo OBS (grupo 64, escalas y sesgos en BF16) y alcanza un 88,89 % de coincidencia top-1 con la referencia BF16 en WikiText-2. Es relevante porque permite desplegar un modelo de 4B con hasta 32K de contexto en portátiles de gama media (MacBook Air, Mac mini de 16 GB) sin conexión a servidores.

Como enmienda editorial: el tamaño de los parámetros no es verificable de forma independiente; el sufijo "4B" proviene del nombre del modelo base y las cifras de VRAM y memoria se derivan del tamaño del repositorio (2,3 GB) y de las tablas de hardware publicadas por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, según tags) |
| Parametros totales | 4.000 millones (según nombre del modelo base, no verificado de forma independiente) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit / 6-bit / 8-bit mixta, OBS, afín con grupo 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base, adventists-ai/Sophon-Realtime-4B-Flash, es un transformer de tipo Qwen3 de aproximadamente 4.000 millones de parámetros, orientado a generación de texto y conversación (pipeline: text-generation, tag conversational). Xylolabs produce la cuantización mediante un esquema MLX específico para Apple Silicon que asignaa pesos de 4, 6 y 8 bits de forma mixta por capa/canal (grupo 64), manteniendo normas, escalas y sesgos en BF16 y aplicando cuantización OBS (Optimal Brain Surgeon).

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO u otras técnicas de alineación sobre el modelo base. Tampoco se detallan innovaciones arquitectónicas adicionales al esquema Qwen3 estándar.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Contexto largo de hasta 32K tokens según la tabla de hardware del autor.
- Las capacidades de razonamiento, código, matemáticas o tool calling no están documentadas en la información disponible; no se puede confirmar su presencia.
- Soporte de importación y ejecución directa con `mlx-lm` (comando `mlx_lm.generate` incluido en la model card).
- No hay indicios de soporte de visión ni audio en la información disponible.

## Casos de uso

- **Asistentes locales en macOS**: ejecutar un chatbot conversacional en un MacBook Air o Mac mini con 16 GB de memoria unificada mediante `mlx_lm`, sin dependencia de la nube y con 32K de contexto.
- **Análisis y resumen de documentos largos en local**: gracias a la ventana de 32K, el modelo puede procesar artículos extensos, informes técnicos o transcripciones y resumirlos sin enviar datos a terceros.
- **Prototipado de agentes en Apple Silicon**: usar `mlx-lm` como backend local para flujos experimentales, aprovechando la carga rápida (2,32 GB) y la integración con herramientas nativas de MLX.
- **Onboarding y pruebas de APIs**: servir como modelo de pruebas en pipelines de desarrollo para validar prompts antes de escalar a modelos mayores o en la nube.
- **Aplicaciones offline en campo**: desplegar en portátiles Apple sin conectividad (periodismo, trabajo de campo, entornos aislados), donde el peso reducido a 2,32 GB facilita distribución y carga en RAM.
- **Educación e investigación**: referencia práctica para estudiar el impacto de la cuantización mixta OBS (4/6/8 bits con grupo 64) comparando fidelidad KL y top-1 frente a BF16 con `mlx-lm`.

## Benchmarks y rendimiento

Datos de fidelidad frente a la referencia BF16 publicados por el autor:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 2,32 GB | 0,05030 | 88,89 % | 0,05598 | 89,49 % |
| Xylolabs MLX 8-bit | 4,27 GB | 0,00143 | 97,81 % | 0,00144 | 98,25 % |

Nótese la diferencia entre 4-bit (KL ≈ 0,05, top-1 ≈ 89 %) y 8-bit (KL ≈ 0,0014, top-1 ≈ 98 %). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **MacBook Air / Mac mini con 16 GB** de memoria unificada: 4-bit, contexto 32K.
- **MacBook Pro / Mac mini con 24 GB, 36 GB, 48 GB o 64 GB**: 4-bit, contexto 32K.
- **Mac Studio con 128 GB y Mac Studio Ultra con 256 GB**: 4-bit, contexto 32K.
- **Tamaño de pesos en disco**: 2,32 GB (repo reportado: 2,3 GB).
- **GPU NVIDIA / CUDA**: no es compatible de forma nativa con `mlx-lm`; esta cuantización está pensada exclusivamente para Apple Silicon.
- **Despliegue**: `mlx-lm` (`pip install -U mlx-lm`; `mlx_lm.generate --model Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit --prompt "Hello"`). No hay indicación de soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / plataforma | Fuente |
|---|---|---|---|---|---|
| **Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit** | ~4B (no verificado) | 32K (según autor) | apache-2.0 | safetensors MLX (Apple Silicon) | Este repo |
| Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit | ~4B (no verificado) | 32K (según autor) | apache-2.0 | safetensors MLX (Apple Silicon) | Hermano 8-bit, 4,27 GB |
| adventists-ai/Sophon-Realtime-4B-Flash | ~4B (no verificado) | no disponible | no disponible | BF16 (referencia) | Modelo base |
| Otros modelos Qwen3 4B cuantizados 4-bit | ~4B | 32K | Apache 2.0 / otras | GGUF, AWQ, etc. | No cuantificados en la búsqueda |

No se dispone de comparativas publicadas con otros modelos en la información proporcional; la comparación más directa es frente al 8-bit del mismo autor.

## Limitaciones y advertencias

- **Degradación por cuantización**: la coincidencia top-1 con la referencia cae a ~89 % (KL ≈ 0,05), notablemente inferior al 8-bit (~98 %, KL ≈ 0,0014). Para tareas sensibles a precisión, evaluar el 8-bit antes de producción.
- **Plataforma restringida**: es formato MLX exclusivo para Apple Silicon; no se ejecuta en GPUs NVIDIA ni en la mayoría de servidores Linux estándar sin herramientas extra.
- **Capacidades no verificadas**: no hay documentación de tool calling, código, matemáticas ni multilingüismo; no asumir estas funciones sin pruebas.
- **Sesgos y alucinaciones**: no documentados por el autor; hereda los posibles sesgos del modelo base Qwen3 de 4B.
- **Verificación de parámetros**: el nombre "4B" y el contexto de 32K provienen del autor/base y no han sido verificados de forma independiente.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base debe tener también licencia compatible (no confirmada en la información disponible).
- **Idiomas**: no disponible, por lo que no se garantiza un rendimiento sólido en español u otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Hermano 8-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit
- Model Zoo guide: https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-mlx-4bit/
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Repo de cuantización (referencia en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
