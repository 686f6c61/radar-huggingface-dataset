# third-intelligence/edama-petit-0.1-31b-a3b-nvfp4

## Resumen

edama-petit-0.1-31b-a3b-nvfp4 es la variante cuantizada en NVFP4 (coma flotante de 4 bits) del modelo de razonamiento edama-petit-0.1-31b-a3b, entrenado desde cero por Third Intelligence con foco en japones e ingles. El modelo base emplea una arquitectura hibrida Mamba-2 + atencion + MoE, basada en la arquitectura NVIDIA Nemotron 3 Nano (`NemotronHForCausalLM`), con 31.2B parametros totales y unos 3.2B activos por token.

La cuantizacion se aplico mediante post-training quantization con NVIDIA Model Optimizer 0.49.0 sobre las proyecciones de expertos enrutados y compartidos de los 23 bloques MoE, manteniendo en BF16 los routers, los bloques Mamba-2, los bloques de atencion, los embeddings y la cabeza de salida. El resultado reduce el peso de unos 62 GB en BF16 a 19.6 GB, pensado para servirse con vLLM sobre GPU NVIDIA Blackwell.

Se trata de una research preview publicada bajo licencia Apache 2.0, orientada a investigacion y evaluacion, no validada para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion + MoE (`NemotronHForCausalLM`, basada en NVIDIA Nemotron 3 Nano) |
| Parametros totales | 31.2B |
| Parametros activos | Aproximadamente 3.2B por token |
| Longitud de contexto | 32K-64K tokens (comprobada hasta unos 64K; `--max-model-len` recomendado de 65536 en vLLM) |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones, 4 bits); el repositorio base ofrece BF16, FP8, GGUF (Q4_0, Q4_K_M, Q5_K_M, Q8_0, NVFP4) y MLX (4-bit, 8-bit, NVFP4) |
| Idiomas soportados | Principalmente japones e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

Datos adicionales de la cuantizacion: las capas cuantizadas son las proyecciones de expertos enrutados y compartidos de los 23 bloques MoE; permanecen en BF16 los routers MoE, los bloques Mamba-2, los bloques de atencion, los embeddings y la cabeza de salida. El tamano del repositorio es de 19.6 GB (frente a unos 62 GB en BF16). Tokenizer y plantilla de chat son los mismos que los del modelo base.

## Arquitectura y entrenamiento

El modelo combina capas Mamba-2 (espacios de estado) con bloques de atencion y 23 bloques de mezcla de expertos (MoE), siguiendo la arquitectura NemotronH de NVIDIA. Con 31.2B parametros totales y unos 3.2B activos por token, el coste computacional por token es el de un modelo de aproximadamente 3B, lo que permite throughput alto sin renunciar a la capacidad de un modelo de 31B.

El modelo base fue entrenado desde cero por Third Intelligence (autores: Kan Hatakeyama, Holy-fox y Atsushi Saito) con enfasis en japones e ingles. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante NVFP4 es una cuantizacion post-entrenamiento generada con NVIDIA Model Optimizer 0.49.0, sin reentrenamiento adicional documentado.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento con modo de pensamiento explicito: la plantilla de chat abre un bloque think por defecto, con presupuesto de razonamiento recomendado de 32.768 tokens y cierre forzado si no termina.
- Soporte de tool calling en el formato estandar `tools` de OpenAI, con parser `qwen3_coder` en vLLM.
- Compatibilidad con el parser de razonamiento `nemotron_v3` de vLLM, que separa `reasoning_content` del contenido final.
- Capacidad de desactivar el razonamiento mediante `chat_template_kwargs` con `enable_thinking: False`.
- Compatible con endpoints de la API de Chat Completions de OpenAI.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente en japones e ingles: el modelo gestiona conversaciones multi-turno con una ventana de 32K-64K tokens, suficiente para historiales largos e integracion de contexto de cuenta, y el modo de pensamiento desactivable reduce la latencia en consultas simples.
- Generacion de codigo asistida con tool calling: integrable en pipelines que invocan herramientas externas mediante el formato OpenAI `tools`, por ejemplo ejecucion de tests o consultas a APIs; el autor advierte de que el function calling es debil, por lo que conviene validar en el caso concreto.
- Razonamiento en japones para analisis documental: con foco nativo en japones, es adecuado para resumen, extraccion y clasificacion de documentos japoneses con cadenas de razonamiento controladas por presupuesto de tokens.
- Evaluacion de investigacion en cuantizacion FP4: sirve como caso de estudio para medir el impacto de NVFP4 sobre un MoE hibrido Mamba-2 + atencion en Blackwell, comparando contra las variantes BF16 y FP8 del mismo modelo.
- Prototipado de agentes multi-paso: el modo de pensamiento con presupuesto de 32.768 tokens y el cierre forzado permiten construir agentes que razonan antes de actuar, aunque en produccion habria que acotar el numero de pasos.
- Despliegue de bajo coste en servidores Blackwell: con 19.6 GB de pesos, cabe en una unica GPU de 24 GB o superior, lo que habilita servir un modelo de 31B en hardware mas asequible que el requerido por la version BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de esta version NVFP4 en la informacion disponible. La model card indica explicitamente que los resultados del modelo base se midieron con pesos BF16 y que las puntuaciones de la version NVFP4 no se han medido.

## Requisitos de hardware

- Peso de los pesos: 19.6 GB en NVFP4, frente a unos 62 GB en BF16 y 32.6 GB en FP8.
- VRAM estimada para inferencia: como minimo unos 20-24 GB solo para pesos; con cache KV para 32K-64K tokens y overhead de vLLM, se recomienda una GPU de 40-48 GB o superior, o tensor parallelism en varias GPU.
- GPU recomendadas: NVIDIA Blackwell (serie B100/B200/GB200) para NVFP4 nativo; el autor indica que el formato esta pensado para servirse con vLLM sobre Blackwell.
- Cabe en consumer GPU: si el soporte NVFP4 esta disponible, los 19.6 GB de pesos caben en GPUs de 24 GB como la RTX 4090 (Ada Lovelace); no obstante, NVFP4 requiere kernels especificos y el soporte en arquitecturas anteriores a Blackwell no esta documentado en la informacion disponible.
- Opciones de despliegue: vLLM (recomendado, con `--reasoning-parser nemotron_v3` y `--tool-call-parser qwen3_coder`); para llama.cpp existe la variante GGUF del modelo base con cuantizaciones Q4_0, Q4_K_M, Q5_K_M, Q8_0 y NVFP4 (17.8-33.2 GB); para Apple Silicon existe la variante MLX (4-bit, 8-bit, NVFP4, 19.6-34.5 GB).
- Latencia y throughput: no disponibles; con unos 3.2B parametros activos por token se espera un throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

No hay datos de benchmarks publicados para esta variante, por lo que la comparativa se limita a caracteristicas estructurales y de formato.

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-nvfp4 | 31.2B | ~3.2B | 32K-64K | NVFP4 (19.6 GB) | Apache 2.0 |
| edama-petit-0.1-31b-a3b (BF16) | 31.2B | ~3.2B | 32K-64K | BF16 (~62 GB) | Apache 2.0 |
| edama-petit-0.1-31b-a3b-fp8 | 31.2B | ~3.2B | 32K-64K | FP8 (32.6 GB) | Apache 2.0 |
| edama-petit-0.1-31b-a3b-gguf | 31.2B | ~3.2B | 32K-64K | Q4_0 a Q8_0, NVFP4 (17.8-33.2 GB) | Apache 2.0 |

Comparativa con modelos de otras familias: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Research preview: no validada para produccion; el autor desaconseja su uso en decisiones que afecten a salud, seguridad, derechos o finanzas.
- Rendimiento sin medir en NVFP4: los benchmarks del modelo base corresponden a BF16 y no se ha medido el impacto de la cuantizacion de 4 bits.
- Razonamiento inestable en problemas dificiles, segun los problemas conocidos del modelo base.
- Function calling debil: el propio autor lo senala como limitacion conocida.
- Contexto comprobado solo hasta unos 64K tokens; no hay garantias mas alla de ese limite.
- Sesgos y calidad limitada fuera de japones e ingles: el entrenamiento se centra en esos dos idiomas.
- Riesgo de alucinacion: no se documentan tasas de alucinacion; como modelo de razonamiento de investigacion, conviene validar las salidas.
- Dependencia de hardware Blackwell y de vLLM para NVFP4: el soporte en otros runtimes o GPUs no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero la condicion de research preview limita la recomendacion de uso en produccion.

## Enlaces

- Repositorio Hugging Face (NVFP4): https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-nvfp4
- Modelo base (BF16): https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Variante FP8: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-fp8
- Variante GGUF: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- Variante MLX: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-mlx
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
