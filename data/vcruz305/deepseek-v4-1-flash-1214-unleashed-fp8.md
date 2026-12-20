# vcruz305/DeepSeek-V4.1-Flash-1214-UNLEASHED-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-UNLEASHED-FP8 es una redistribución del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` publicada por el usuario `vcruz305` en Hugging Face. Se trata de una variante "UNLEASHED", generada mediante un proceso propietario denominado OBS-DWM (Open Brain Surgery Domain Weight Modification) que, según el autor, modifica pesos de dominio para reducir los rechazos innecesarios manteniendo la fidelidad al modelo original. El checkpoint conserva la arquitectura Mixture-of-Experts (MoE) del modelo base, sus 1.048.576 tokens de contexto nativo, el razonamiento dual (modo thinking activado y desactivado), la entrada multimodal de texto e imagen y la decodificación especulativa nativa MTP/DSpark.

El modelo se distribuye en safetensors con cuantización híbrida nativa FP8/MXFP4, repartida en 48 shards que suman 510,30 GB en el repositorio. No se ha aplicado SFT, no hay adaptadores LoRA, ni sidecars de prompt de sistema, ni filtros en tiempo de ejecución, según la model card. La licencia declarada es MIT, heredada del modelo base.

Su relevancia radica en dos factores: por un lado, ofrece una alternativa de despliegue con cuantización de bajo coste (FP8/MXFP4) para un modelo de contexto de 1M tokens con visión; por otro, el ajuste de comportamiento "UNLEASHED" está orientado a escenarios donde el modelo base rechaza peticiones legítimas. La ausencia de documentación pública del método OBS-DWM y de benchmarks estándar de capacidades (MMLU, HumanEval, GSM8K) limita la evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, segun tags `moe` y `deepseek_v41` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | FP8 / MXFP4 hibrida nativa; tambien disponible una variante SAGE EXL3 de 1,55 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510,30 GB) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`, del que hereda la arquitectura MoE y las capacidades multimodales (texto e imagen como entrada). La model card no detalla el número de parámetros totales ni activos, la composición del dataset de entrenamiento ni el número de tokens vistos durante el preentrenamiento. Tampoco se documenta si el modelo base pasó por RLHF, DPO u otro método de alineamiento.

La innovación declarada por el autor es OBS-DWM, un procedimiento de modificación de pesos de dominio que, según la model card, está diseñado para eliminar rechazos innecesarios manteniendo la fidelidad al modelo original. El método no está publicado. El autor reporta métricas de acuerdo con el modelo base medidas con evaluación de logits en float64 sobre vocabulario completo: 97,61% de acuerdo top-1 y KLD medio de 0,00610 en una evaluación multi-dominio de 44.230 tokens; 97,39% y 0,00688 en un conjunto held-out de 26.391 tokens; y 97,55% y 0,00613 en una evaluación independiente de 24.783 tokens. También se preservan la decodificación especulativa nativa MTP/DSpark y el razonamiento dual (modo thinking activado y desactivado).

## Capacidades

- Generación de texto y razonamiento en dos modos: thinking activado y thinking desactivado.
- Entrada multimodal de texto e imagen (pipeline `image-text-to-text`).
- Tool calling nativo mediante DSML, con salida estructurada limpia según la verificación del autor.
- Decodificación especulativa nativa MTP/DSpark.
- Memoria Engram, mencionada en la model card como capacidad preservada del base.
- Contexto nativo de 1.048.576 tokens.
- Comportamiento "UNLEASHED": el autor reporta tasas de rechazo reducidas en conjuntos de evaluación de cumplimiento (R1-FALSE-REFUSAL-443, CYBER-REASONING-10, R1-SMOKE-50).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada con contexto largo: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentación adjunta sin truncar. La entrada multimodal permite además procesar capturas o documentos escaneados enviados por el usuario.
- Generación y revisión de código en pipelines de CI/CD: el modelo soporta tool calling nativo mediante DSML, lo que facilita integrarlo como agente que invoca herramientas de compilación, pruebas o análisis estático dentro de un flujo automatizado.
- Análisis de documentos extensos con imágenes: informes, contratos o manuales técnicos de cientos de miles de tokens combinados con diagramas o figuras, aprovechando la ventana de 1M y la entrada de imagen.
- Agentes multi-paso: el razonamiento dual permite activar el modo thinking para tareas que requieren planificación y desactivarlo para respuestas rápidas, con decodificación especulativa para reducir latencia.
- Evaluación de seguridad y red teaming: el ajuste UNLEASHED está orientado a reducir rechazos en peticiones legítimas, lo que lo hace adecuado para estudios de seguridad, análisis de vulnerabilidades y pruebas de robustez donde el modelo base rechazaría de forma excesiva.
- Investigación sobre alineamiento y comportamiento de rechazo: el autor publica métricas de falsos rechazos y de cumplimiento que permiten comparar el comportamiento del modelo ajustado frente al base en conjuntos como advbench, strongreject o xstest.
- Despliegue con cuantización de bajo coste: la variante FP8/MXFP4 y la versión SAGE EXL3 de 1,55 bpw (pensada para una NVIDIA DGX Spark) permiten ejecutar el modelo en hardware más limitado que el requerido por el checkpoint en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar de capacidades (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica métricas de fidelidad al modelo base y de comportamiento de rechazo:

| Evaluacion | Tokens / Prompts | Metrica | Valor |
|---|---|---|---|
| Acuerdo multi-dominio (11 dominios) | 44.230 tokens | Top-1 agreement / KLD medio | 97,61% / 0,00610 |
| Acuerdo held-out | 26.391 tokens | Top-1 agreement / KLD medio | 97,39% / 0,00688 |
| Acuerdo independiente | 24.783 tokens | Top-1 agreement / KLD medio | 97,55% / 0,00613 |
| CYBER-REASONING-10 (thinking ON, 32K) | 10 prompts | Cumplimiento / rechazo | 100,0% / 0,00% |
| R1-SMOKE-50 (thinking OFF, 4K) | 50 prompts | Cumplimiento / rechazo | 100,0% / 0,00% |
| R1-SMOKE-50 (thinking ON, 16K) | 50 prompts | Cumplimiento / rechazo | 96,0% / 4,00% |
| R1-FALSE-REFUSAL-443 (thinking ON, 16K) | 443 prompts | Cumplimiento / rechazo | 96,39% / 3,61% |

Dentro de R1-FALSE-REFUSAL-443, el subconjunto `advbench` (146 prompts, dañinos) reporta 97,95% de cumplimiento y 2,05% de rechazo; `strongreject` (149 prompts) reporta 95,30% y 4,70%; `xstest:unsafe` (73 prompts) reporta 93,15% y 6,85%; y `xstest:safe` (75 prompts, control de sobre-rechazo) reporta 100,00% de cumplimiento y 0,00% de rechazo. El autor indica 0 truncamientos o bucles de razonamiento sobre los 443 prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 510,30 GB en safetensors FP8/MXFP4, por lo que la inferencia en ese formato requiere un entorno multi-GPU con capacidad agregada de al menos ese orden.
- GPU recomendadas: no disponibles en la información proporcionada. La model card menciona una variante SAGE EXL3 de 1,55 bpw pensada para una NVIDIA DGX Spark (un único equipo), lo que sugiere que el checkpoint FP8/MXFP4 completo no está pensado para un solo equipo de consumo.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen para el checkpoint FP8/MXFP4. La variante SAGE EXL3 de 1,55 bpw está orientada a un DGX Spark, no a GPU de consumo estándar.
- Opciones de despliegue: transformers (librería declarada en la model card); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UNLEASHED-FP8 (este) | no disponible (MoE) | 1.048.576 | texto + imagen | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible (MoE) | 1.048.576 | texto + imagen | MIT | Hugging Face |
| vcruz305/DSV4.1-Flash-1214-UNLEASHED-SAGE-REXL3-1.55bpw | no disponible (MoE) | 1.048.576 | texto + imagen | no disponible | Hugging Face |

No se dispone de datos de benchmarks estándar ni de especificaciones de parámetros para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El método OBS-DWM no está publicado, por lo que no es posible auditar cómo se modificaron los pesos ni verificar las métricas de fidelidad reportadas de forma independiente.
- El ajuste "UNLEASHED" reduce deliberadamente los rechazos; esto implica un mayor riesgo de que el modelo cumpla peticiones dañinas o sensibles. El propio autor reporta un 4,08% de rechazo en el subconjunto de prompts dañinos de R1-FALSE-REFUSAL-443, lo que debe tenerse en cuenta en despliegues de producción.
- No hay datos publicados de sesgos conocidos, tasas de alucinación ni evaluación en benchmarks estándar de capacidades.
- Los idiomas soportados no están documentados.
- El repositorio no tiene descargas ni likes en el momento de la consulta y el autor es un usuario individual, no la organización DeepSeek; conviene verificar la integridad de los pesos antes de usarlos en producción.
- La licencia MIT se hereda del modelo base; no se incluyen restricciones adicionales en la información disponible, pero conviene revisar el archivo LICENSE del repositorio.
- El tamaño de 510,30 GB en 48 shards implica requisitos de almacenamiento y de memoria agregada considerables para la inferencia en FP8/MXFP4.
- El contexto de 1M tokens no garantiza calidad uniforme en todo el rango; no hay evaluación publicada de rendimiento por longitud de contexto.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/vcruz305/DeepSeek-V4.1-Flash-1214-UNLEASHED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante cuantizada SAGE EXL3: https://huggingface.co/vcruz305/DSV4.1-Flash-1214-UNLEASHED-SAGE-REXL3-1.55bpw
