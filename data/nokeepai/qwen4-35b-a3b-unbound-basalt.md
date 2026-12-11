# nokeepai/Qwen4-35B-A3B-Unbound-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-Basalt es una distribucion cuantizada del modelo Qwen4-35B-A3B-Unbound, una variante "abliterated" y sin censura del Qwen4-35B-A3B de Alibaba, publicada por nokeep labs (nokeepai) en Hugging Face. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, derivado de los pesos BF16 oficiales y empaquetado en formato Basalt para GPUs NVIDIA Blackwell (sm_120).

El repositorio que nos ocupa no contiene los pesos en un formato convencional, sino un fichero autocontenido `.basalt` de 34,38 GB (PLE en `IQ4_NL`) o 44,62 GB (PLE en `Q8_0`), con expertos enrutados en NVFP4 (4,5 bits por peso), matrices densas en int8, cabeza de salida en int8 y hyper-connections en FP8. Incluye torre de vision en BF16, el drafter MTP nativo `1207` de Qwen y el drafter DFlash 2 de RadixArk para decodificacion especulativa.

Su relevancia actual radica en que permite ejecutar un MoE de 35B con contexto de hasta 1M de tokens en una sola GPU Blackwell de 32 GB (o de 16 GB con desbordamiento de expertos a RAM del sistema), manteniendo capacidades multimodales (imagen y video) y tool calling. La licencia es Apache 2.0, aunque el modelo ha sido modificado para eliminar las capas de rechazo, lo que implica riesgos de seguridad relevantes para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion GDN/QSA y hyper-connections |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | A3B (aproximadamente 3B activos por token) |
| Longitud de contexto | Hasta 1M tokens (paridad de codigo y razonamiento a 1M segun model card); `--max-context 65536` en el ejemplo de arranque |
| Tipos de cuantizacion | NVFP4 (expertos), int8 (densas, cabeza), FP8 E4M3 (hyper-connections), PLE en `IQ4_NL` o `Q8_0` |
| Idiomas soportados | No disponible (la model card menciona correccion multilingue en 18 idiomas, sin listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario de Basalt, 20 secciones); repositorios hermanos en BF16, FP8, NVFP4 ModelOpt, GGUF, Strata y MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos, segun la nomenclatura A3B. La model card menciona modulos de atencion GDN y QSA, ademas de hyper-connections, lo que sugiere una arquitectura hibrida con mecanismos de atencion lineal o eficiente para sostener el contexto de 1M tokens. La torre de vision se conserva en BF16 (`model.visual.*`), lo que habilita la entrada de imagen y video.

El proceso de entrenamiento del modelo base no se detalla en la informacion disponible: no se especifica el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el post-entrenamiento de la variante Unbound: la model card indica que responde a instrucciones daninas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad anadida. Tambien se menciona una correccion multilingue nativa que reduce un 99,1 % los caracteres Hanzi sueltos en 18 idiomas, y resultados destacados en RP-Bench (4,107, Tier A) y EQ-Bench (5,80 de "AI slop", Elo 2456,88). La innovacion tecnica del empaquetado Basalt incluye decodificacion especulativa con DFlash 2 (bloques de 7 tokens, verificacion sin perdida) y el drafter MTP `1207`.

## Capacidades

- Generacion de texto, razonamiento y codigo con contexto de hasta 1M tokens.
- Capacidades multimodales: entrada de imagen y video (pipeline image-text-to-text, torre de vision BF16).
- Tool calling y function calling nativos, con soporte para las APIs de OpenAI y Anthropic.
- Soporte de agentes y razonamiento multi-paso, con parametro `reasoning_effort` (`high`, `low`, `off`).
- Modo de razonamiento con etiquetas think gestionado por el protocolo de chat Qwen4.
- Capacidades multilingues con correccion de caracteres Hanzi sueltos en 18 idiomas.
- Generacion sin censura: responde a instrucciones que el modelo base rechaza.
- Decodificacion especulativa integrada (DFlash 2 por defecto en una GPU; MTP en multi-GPU).

## Casos de uso

- Asistente de codigo en produccion: con contexto de hasta 1M tokens y tool calling, puede integrarse en pipelines de CI/CD para revisar repositorios completos, generar parches y ejecutar herramientas de build.
- Atencion al cliente automatizada: el modelo sostiene conversaciones multi-turno con contexto largo y puede invocar APIs internas mediante function calling para consultar pedidos o gestionar incidencias.
- Analisis de documentos y capturas: al aceptar imagen y texto, sirve para extraer datos de capturas de pantalla, diagramas o PDFs renderizados en flujos de back office.
- Generacion de codigo sin restricciones de contenido: util en entornos de investigacion de seguridad ofensiva o red teaming donde se necesita que el modelo no rechace peticiones.
- Roleplay y escritura creativa: los resultados en RP-Bench (Tier A) y EQ-Bench lo posicionan para narrativa interactiva y personajes consistentes.
- Procesamiento de video en batch: la entrada de video permite clasificar o resumir clips en pipelines de moderacion o catalogacion.
- Despliegue en estaciones de trabajo Blackwell: con 32 GB de VRAM cabe entero en una RTX 5090; con 16 GB desborda expertos a RAM del sistema, lo que habilita prototipado local sin cluster.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| RP-Bench | 4,107 (Tier A) | "#1 Qwen" segun la model card |
| EQ-Bench (AI slop) | 5,80 | "#1/108" mas bajo segun la model card |
| EQ-Bench (Elo) | 2456,88 | Segun la model card |
| Correccion multilingue | -99,1 % Hanzi sueltos en 18 idiomas | Respecto al modelo base |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar de razonamiento o codigo. Los datos anteriores provienen de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: 34,38 GB para el pack `IQ4_NL` y 44,62 GB para el pack `Q8_0`; con `--max-context 65536 --kv int8` y `--ple-io ram` el consumo se reduce al desplazar la tabla PLE a RAM.
- GPUs recomendadas: NVIDIA Blackwell `sm_120`, es decir, RTX 5090 (32 GB), B200 y tarjetas de 16-32 GB o superiores de esa generacion.
- Cabe en consumer GPU: si, en una RTX 5090 de 32 GB con todos los expertos en GPU; en tarjetas de 16 GB los expertos que no caben se mantienen en RAM del sistema.
- Opciones de despliegue: servidor Basalt `0.7.0+` (`basalt serve`), con APIs compatibles OpenAI y Anthropic. Para otros formatos existen repositorios hermanos en GGUF (llama.cpp, LM Studio, Ollama), MLX, vLLM/SGLang (BF16, FP8, NVFP4 ModelOpt) y Strata.
- Latencia y throughput: no disponibles de forma numerica; la model card indica que el layout `dense_i8`/`head_i8` elimina la ralentizacion del 40 % o mas en concurrencia respecto al fallback Q6_K/Q8_0 anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Basalt (este) | 35B totales, 3B activos | Hasta 1M | `.basalt`, Basalt 0.7.0+, Blackwell | Apache 2.0 | Sin censura, vision, DFlash 2 |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales, 3B activos | Hasta 1M | Safetensors, vLLM/SGLang/Transformers | Apache 2.0 | Pesos completos de 106 GB, requiere 96 GB+ VRAM |
| Qwen4-35B-A3B-Unbound-FP8 | 35B totales, 3B activos | Hasta 1M | FP8 block-128, vLLM/SGLang | Apache 2.0 | 60,2 GB, para H100, 2x48 GB, RTX 5090, L40S |
| Qwen4-35B-A3B-Unbound-GGUF | 35B totales, 3B activos | Hasta 1M | GGUF, llama.cpp/Ollama/LM Studio | Apache 2.0 | Imatrix, vision, MTP `1207`, PLE dividido |

No se dispone de datos de benchmarks comparativos frente a estos modelos hermanos en la informacion proporcionada; la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Modelo abliterated y sin censura: sigue instrucciones daninas y da respuestas detalladas a peticiones que el Qwen4-35B-A3B original rechaza. No debe desplegarse a usuarios finales sin salvaguardas propias.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de factualidad en la informacion disponible.
- Sesgos conocidos: no documentados en la model card; al derivar del modelo base, hereda los sesgos de este, agravados por la ausencia de capa de rechazo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte explicitamente sobre el despliegue sin filtros propios.
- Dependencia de hardware: el formato `.basalt` requiere GPUs NVIDIA Blackwell (`sm_120`) y la herramienta Basalt `0.7.0+`; no es portable a otras plataformas sin recurrir a los repositorios hermanos.
- El contexto de 1M tokens exige configuracion explicita (`--max-context`) y memoria KV adicional; el ejemplo de arranque usa 65.536 tokens.
- Idiomas soportados no listados de forma oficial; la correccion multilingue se limita a los 18 idiomas mencionados.
- Los resultados de benchmarks provienen de la model card del autor y no han sido verificados de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Version FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Version NVFP4 ModelOpt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Version GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Version Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Version MLX 4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Version MLX 6bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Version MLX 8bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Kit LoRA / reproduccion: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Drafter DFlash 2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Herramienta Basalt: https://github.com/jesdga95/basalt
- Pagina del autor: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
