# nokeepai/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-GGUF es la distribución en formato GGUF del modelo Qwen4-35B-A3B-Unbound, un fine-tuning sin censura (abliterated) del modelo base Qwen4-35B-A3B desarrollado por nokeep labs. El repositorio, publicado por el usuario nokeepai, ofrece los pesos cuantizados listos para su ejecución local con llama.cpp, LM Studio, Ollama o Unsloth Desktop, incluyendo el proyector de visión y el módulo de decodificación especulativa MTP.

El modelo conserva la arquitectura MoE del Qwen4 original, con 56.376 millones de parámetros totales según los pesos en safetensors del modelo base, de los cuales una fracción reducida se activa por token (de ahí la denominación A3B). Está orientado a casos de uso de rol conversacional, escritura creativa y despliegue local sin capas de seguridad añadidas, y su licencia Apache-2.0 facilita la redistribución y el uso comercial.

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo repositorio GGUF: cuantizaciones con matriz de importancia (imatrix) de 633 entradas, soporte de visión mediante proyector multimodal y decodificación especulativa MTP embebida en cada cuantización. Todo ello apunta a un modelo pensado para ejecución en hardware de consumo con memoria unificada o GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, con tensores MTP/NextN y PLE/Engram) |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | No disponible (denominación A3B sugiere ~3 mil millones activos) |
| Longitud de contexto | 1M tokens (según model card; configuración recomendada 65.536) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M, IQ2_M |
| Idiomas soportados | No disponible (menciona corrección multilingüe en 18 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que incorpora componentes específicos de la familia Qwen4: tensores de decodificación especulativa MTP (Multi-Token Prediction) actualizados a la versión 1207, una tabla de embeddings n-gram PLE/Engram que puede descargarse a NVMe o RAM, y tensores de hiperconexión. La cuantización preserva layouts de tensor específicos: `ssm_beta_alpha` en f32, `ple_conv1d` en bf16, y `attn_qkv_gate`, `token_embd`, `output` y tensores de hiperconexión en q8_0.

El proceso de cuantización emplea la matriz de importancia de 633 entradas de bartowski (`Qwen4-35B-A3B-imatrix.gguf`) y ha sido verificado con pruebas de humo de `llama-completion` sobre Q4_K_M. El fine-tuning "Unbound" elimina las capas de rechazo del modelo original (abliterated), de modo que el modelo sigue instrucciones dañinas que el Qwen4 estándar declina. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset de ajuste.

## Capacidades

- Generación de texto conversacional y escritura creativa, con modo de razonamiento conmutable mediante `reasoning_effort` (`high`, `low`, `off`).
- Razonamiento de múltiples pasos y paridad en tareas de código y razonamiento con contexto de hasta 1M tokens.
- Capacidades de visión a través del proyector multimodal (`--mmproj`), con soporte para gráficos y preguntas sobre imágenes.
- Soporte multilingüe con corrección de caracteres Hanzi errantes en 18 idiomas (reducción del 95,7% según la model card).
- Decodificación especulativa MTP embebida en cada cuantización, con drafter externo opcional.
- Capacidad de rol y conversación multi-turno, con métricas declaradas de baja repetición de frases en 14 turnos (0,9%).
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Rol conversacional y escritura creativa local: el modelo está optimizado para roleplay (Tier A en RP-Bench) y ofrece modo de razonamiento `low` con temperatura 0,6-0,8, adecuado para sesiones interactivas en hardware de consumo con Q4_K_M.
- Asistente personal sin moderación: al no incluir capa de seguridad, puede emplearse en entornos controlados donde se requiere que el modelo no rechace instrucciones, siempre con moderación propia en la interfaz.
- Análisis de imágenes y documentos gráficos: el proyector de visión permite pasar imágenes con `--mmproj` para tareas de descripción, extracción de datos de gráficos (ChartQA declarado al 80%) y preguntas sobre capturas.
- Generación de código en pipelines locales: la paridad declarada con el modelo base en tareas de código y el contexto de 1M tokens permiten procesar repositorios completos en una sola pasada con llama.cpp.
- Chat multilingüe: la corrección de Hanzi en 18 idiomas y el soporte de contexto largo lo hacen apto para atención al cliente en varios idiomas sin parches en tiempo de ejecución.
- Despliegue en estaciones de trabajo con memoria unificada: las cuantizaciones IQ2_M e IQ3_M permiten ejecutar el modelo en portátiles con 24-32 GB de RAM y GPU de 12-16 GB mediante descarga de la tabla PLE a NVMe.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo en condiciones controladas.

## Benchmarks y rendimiento

| Benchmark | Resultado declarado |
|---|---|
| RP-Bench | Tier A (#1 en Qwen) |
| EQ-Bench Slop Score | 5,66 (#1 de 108) |
| ChartQA (visión) | 80% |
| MMMU (visión) | 52% |
| Bucles dañinos | 0,4% |
| Bucles en herramientas de código | 0,30% |
| Repetición de frases en rol (14 turnos) | 0,9% |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q8_0 requiere 60 GB (memoria unificada de 64-96 GB o multi-GPU); Q6_K 53,3 GB; Q5_K_M 43,1 GB; Q4_K_M 37,3 GB; IQ4_XS 32,2 GB; IQ3_M 31,5 GB; IQ2_M 25,5 GB.
- GPU recomendadas: A100 o H100 para Q8_0 y Q6_K; RTX 4090 (24 GB) para IQ3_M e IQ4_XS con RAM de apoyo; GPUs de 12-16 GB para IQ2_M con descarga de PLE a NVMe.
- Cabe en GPU de consumo: sí, con IQ2_M en 24-32 GB de RAM y GPU de 12-16 GB; Q4_K_M en configuraciones de 24-32 GB de VRAM más 32-64 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama, Unsloth Desktop; el modelo base BF16 para vLLM, SGLang y Transformers.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP puede acelerar la generación según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-GGUF | 56,38 mil M | 1M | Apache-2.0 | GGUF | Abliterated, visión, MTP |
| Qwen4-35B-A3B (base) | 56,38 mil M | 1M | Apache-2.0 | safetensors | Con capas de seguridad |
| Qwen4-35B-A3B-Unbound (BF16) | 56,38 mil M | 1M | Apache-2.0 | safetensors | Pesos completos para vLLM/SGLang |
| Qwen4-35B-A3B-Unbound-Basalt | 56,38 mil M | 1M | Apache-2.0 | NVFP4 | Optimizado para Blackwell |

No se dispone de información sobre modelos de otros fabricantes comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo abliterated sin capa de seguridad: sigue instrucciones dañinas que el Qwen4 estándar rechaza; no debe desplegarse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas específicas de alucinación.
- Idiomas soportados no documentados formalmente, aunque la model card menciona corrección en 18 idiomas.
- Licencia Apache-2.0 permite uso comercial, pero exige conservar el archivo NOTICE con la atribución a Qwen4-35B-A3B-Unbound by nokeep.
- El contexto de 1M tokens requiere memoria considerable; la configuración recomendada es de 65.536 tokens para uso diario.
- No se debe elevar `repeat-penalty` por encima de 1,05, ya que la higiene de bucles está integrada en los pesos.
- El repositorio tiene 0 descargas y 5 likes en el momento de la consulta, lo que sugiere validación comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Repositorio Basalt (NVFP4): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Repositorio LoRA / Repro Kit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Guía de metodología y evaluación: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/main/docs/METHODOLOGY.md
- Página de nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
