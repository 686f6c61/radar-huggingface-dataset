# third-intelligence/edama-petit-0.1-31b-a3b-fp8

## Resumen

edama-petit-0.1-31b-a3b-fp8 es la version cuantizada en FP8 del modelo de razonamiento edama-petit-0.1-31b-a3b, entrenado desde cero por Third Intelligence (Kan Hatakeyama, Holy-fox y Atsushi Saito) con enfasis en japones e ingles. Se trata de un modelo de tipo mixture-of-experts (MoE) con arquitectura hibrida Mamba-2 + atencion + MoE, basada en la arquitectura NVIDIA Nemotron 3 Nano (`NemotronHForCausalLM`), con 31.2B parametros totales y aproximadamente 3.2B activos por token.

La relevancia de esta variante FP8 radica en que reduce el peso de los pesos de unos 62 GB en BF16 a 32.6 GB, manteniendo en BF16 las capas criticas para la precision (routers MoE, bloques Mamba-2, bloques de atencion, embeddings y head de salida) y cuantizando unicamente las proyecciones de expertos enrutados y compartidos de los 23 bloques MoE. El modelo se distribuye como research preview bajo licencia Apache 2.0, pensado para servir con vLLM en GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion + MoE (NemotronHForCausalLM, basada en NVIDIA Nemotron 3 Nano) |
| Parametros totales | 31.2B |
| Parametros activos | ~3.2B por token |
| Longitud de contexto | 32K-64K tokens recomendados (verificado hasta ~64K) |
| Tipos de cuantizacion | FP8 (pesos y activaciones, post-training con NVIDIA Model Optimizer 0.49.0); el modelo base ofrece BF16, NVFP4, GGUF (Q4_0, Q4_K_M, Q5_K_M, Q8_0) y MLX (4-bit, 8-bit, NVFP4) |
| Idiomas soportados | Principalmente japones e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina bloques Mamba-2 (state space models) con bloques de atencion y bloques MoE, siguiendo el diseno de NVIDIA Nemotron 3 Nano. Cuenta con 23 bloques MoE; en esta version FP8 se cuantizan las proyecciones de expertos enrutados y compartidos, mientras que los routers MoE, los bloques Mamba-2, los bloques de atencion, los embeddings y la head de salida permanecen en BF16. La cuantizacion se realizo post-entrenamiento con NVIDIA Model Optimizer 0.49.0.

El modelo fue entrenado desde cero por Third Intelligence con foco en japones e ingles. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base incluye modo de razonamiento con etiquetas think y soporte de tool calling mediante el formato estandar de OpenAI.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento con modo de pensamiento (etiquetas think), con presupuesto de thinking recomendado de 32,768 tokens y cierre forzado si no termina.
- Soporte de tool calling / function calling mediante el formato estandar de OpenAI (`tools`), con parser `qwen3_coder` en vLLM.
- Capacidad de razonamiento multi-paso orientada a agentes.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`).
- No se mencionan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Atencion al cliente en japones: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32K-64K tokens, adecuado para historiales largos de soporte en japones e ingles.
- Generacion de codigo asistida con tool calling: integrable en pipelines mediante la API compatible con OpenAI y el parser de tool calling de vLLM.
- Razonamiento matematico y logico en japones: el modo de thinking con presupuesto de 32,768 tokens permite resolver problemas complejos paso a paso.
- Investigacion y evaluacion academica: al ser un research preview con licencia Apache 2.0, es adecuado para experimentacion en laboratorios que estudian modelos hibridos SSM-atencion-MoE.
- Despliegue en produccion con vLLM: la cuantizacion FP8 reduce el peso a 32.6 GB, permitiendo servir el modelo en una sola GPU de 40-80 GB.
- Agentes automatizados con herramientas: el soporte de tool calling y razonamiento multi-paso permite construir agentes que invocan APIs externas.
- Procesamiento de documentos largos en japones: la ventana de 32K-64K tokens permite analizar contratos, informes o articulos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de benchmarks del modelo base se midieron con pesos BF16 y que las puntuaciones de esta version FP8 no han sido medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso FP8 ocupa 32.6 GB, por lo que se recomienda al menos 40 GB de VRAM para servir con margen para KV cache y overhead.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100 (80 GB), L40S (48 GB); el modelo esta pensado para servirse con vLLM en GPUs NVIDIA.
- Cabe en consumer GPU: no en GPUs de 24 GB (RTX 4090) en FP8; para consumer GPU seria necesario usar las variantes GGUF (17.8-33.2 GB) o NVFP4 (19.6 GB) con llama.cpp o MLX.
- Opciones de despliegue: vLLM (recomendado para FP8, con `--reasoning-parser nemotron_v3` y `--tool-call-parser qwen3_coder`), Transformers; el modelo base ofrece tambien llama.cpp (GGUF) y MLX-LM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-fp8 | 31.2B totales, ~3.2B activos (MoE) | 32K-64K | Apache 2.0 | Hugging Face, vLLM |
| edama-petit-0.1-31b-a3b (BF16) | 31.2B totales, ~3.2B activos (MoE) | 32K-64K | Apache 2.0 | Hugging Face, vLLM, Transformers |
| edama-petit-0.1-31b-a3b-nvfp4 | 31.2B totales, ~3.2B activos (MoE) | 32K-64K | Apache 2.0 | Hugging Face, vLLM |
| edama-petit-0.1-31b-a3b-gguf | 31.2B totales, ~3.2B activos (MoE) | 32K-64K | Apache 2.0 | Hugging Face, llama.cpp |

No se dispone de datos de benchmarks ni de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un research preview: no ha sido validado para uso en produccion y no debe usarse para decisiones que afecten a salud, seguridad, derechos o finanzas de personas.
- Los resultados de benchmarks del modelo base se midieron con pesos BF16; las puntuaciones de esta version FP8 no han sido medidas.
- Problemas conocidos del modelo base que aplican a esta version: razonamiento inestable en problemas dificiles, tool calling debil y contexto verificado solo hasta ~64K tokens.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible de forma explicita, pero aplica el caveat general de research preview.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de research preview desaconseja su uso en produccion.
- Idiomas: principalmente japones e ingles; el rendimiento en otros idiomas no esta documentado.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-fp8
- Modelo base (BF16): https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Variante NVFP4: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-nvfp4
- Variante GGUF: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- Variante MLX: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-mlx
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
