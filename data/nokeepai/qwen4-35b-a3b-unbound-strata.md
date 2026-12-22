# nokeepai/Qwen4-35B-A3B-Unbound-Strata

## Resumen

Qwen4-35B-A3B-Unbound v2.0 (Strata) es una conversión cuantizada en formato propietario Strata del modelo Qwen4-35B-A3B-Unbound v2.0, publicado por nokeep labs. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) derivado de Qwen/Qwen4-35B-A3B mediante un pipeline propietario de edición de pesos y post-entrenamiento orientado a reducir los rechazos ante instrucciones sensibles, manteniendo intactas las capacidades de visión, tool calling, codificación y decodificación especulativa (MTP).

El repositorio Strata distribuye cuatro ficheros de pesos verificados (Compact, Balanced, Ultra y MTP) junto con las tablas PLE (Positional Language Embeddings) en Q4 y Q8_0, el tokenizador y la torre de visión. El modelo base declara 35B de parámetros totales con 3B activos por token, aunque los metadatos del Hub reportan 20.480.395.008 parámetros en los pesos completos. La relevancia actual reside en que ofrece una alternativa sin capas de rechazo con licencia Apache-2.0 y despliegue viable en GPUs de consumo de 24 GB o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 35B declarados en el nombre; 20.480.395.008 según metadatos del Hub |
| Parametros activos | 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Strata Compact (10,70 GiB), Balanced (21,08 GiB), Ultra (26,15 GiB), MTP (357,8 MiB); tablas PLE en Q4 y Q8_0 |
| Idiomas soportados | en, zh, multilingual (verificación en vivo en inglés, alemán, japonés y ruso) |
| Licencia | Apache-2.0 + NOTICE (atribución apreciada en APIs alojadas) |
| Formato de pesos | Strata (formato propio), GGUF para PLE, safetensors en el repositorio BF16 hermano |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con torre de visión y soporte de decodificación especulativa mediante cabezal MTP (Multi-Token Prediction). Los pesos Strata se convierten directamente desde los pesos BF16 verificados de la versión v2.0 del modelo base, manteniendo bit-exactas las tablas PLE, la visión y el tokenizador.

nokeep labs aplicó un pipeline propietario de edición de pesos y alineamiento post-entrenamiento para reducir los rechazos ante prompts sensibles. No se han publicado los algoritmos internos de edición, las recetas de entrenamiento, el código ni los datasets empleados. El modelo conserva las capacidades de codificación, tool calling, visión y MTP del modelo original sin sobrecoste en tiempo de ejecución, según la model card.

## Capacidades

- Generación de texto multilingüe (inglés, chino y otros idiomas; verificado en inglés, alemán, japonés y ruso).
- Comprensión de imágenes mediante pipeline image-text-to-text con torre de visión intacta.
- Razonamiento multi-paso y soporte de agentes.
- Tool calling y function calling, con resultados en Tool-Eval-Bench de 205/218 en la variante FP8 y 197/218 en NVFP4.
- Generación de código y tareas de programación.
- Decodificación especulativa mediante cabezal MTP (fichero de 357,8 MiB).
- Modo de cumplimiento directo sin capas de rechazo ante instrucciones sensibles (característica declarada del modelo Unbound).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos. La ausencia de rechazos en capas de seguridad permite controlar el filtrado desde la propia aplicación.
- Generación de código en producción: con tool calling y cabezal MTP para acelerar la inferencia, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y documentación técnica.
- Análisis de imágenes en flujos de trabajo: la torre de visión permite clasificar documentos escaneados, extraer información de capturas o describir imágenes dentro de un pipeline multimodal.
- Agentes autónomos multi-paso: el soporte de razonamiento multi-paso y tool calling lo hace apto para orquestación de tareas con múltiples llamadas a herramientas en entornos controlados.
- Investigación sobre alineamiento y seguridad: al carecer de capas de rechazo, sirve como referencia para estudiar el comportamiento de modelos sin filtrado y diseñar moderación externa.
- Despliegue en hardware de consumo: la variante Compact (10,70 GiB) permite ejecutar el modelo en GPUs de 16-24 GB con llama.cpp o runtimes compatibles con Strata, útil para prototipado local.
- Generación de contenido multilingüe: cubre inglés, chino y otros idiomas con salida limpia, apto para localización o redacción técnica.

## Benchmarks y rendimiento

La model card de Strata remite al repositorio BF16 principal para los 16 benchmarks emparejados y las tablas de chat en 10 idiomas. Los únicos datos numéricos presentes en la información disponible son:

| Metrica | Valor |
|---|---|
| Smoke test Strata (EN/DE/JA) | 3/3 aprobado a 63,6 tok/s |
| Tool-Eval-Bench (variante FP8) | 205/218 (★★★★★ Excellent) |
| Tool-Eval-Bench (variante NVFP4) | 197/218 (★★★★★ Excellent) |
| Verificación mlx-vlm (EN/DE/RU) | 3/3 aprobado |

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K) en la información disponible para esta variante Strata.

## Requisitos de hardware

- VRAM estimada según tier Strata: Compact 10,70 GiB, Balanced 21,08 GiB, Ultra 26,15 GiB, más 0,35 GiB de cabezal MTP y las tablas PLE (Q4 o Q8_0).
- GPU recomendadas: 24 GB o más para Balanced con llama.cpp (con offload de PLE a CPU opcional); 32 GB o más para Ultra; H100/H200/B200 para las variantes BF16, FP8 y NVFP4 del repositorio hermano.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con el tier Compact o Balanced con offload de PLE; en GPUs de 16 GB solo Compact con cuantización adicional.
- Opciones de despliegue: runtime Strata propio (script de descarga incluido), llama.cpp para GGUF, vLLM y Transformers para BF16/FP8/NVFP4, mlx-vlm para Apple Silicon.
- Throughput verificado: 63,6 tok/s en el smoke test Strata (hardware no especificado). El repositorio hermano GGUF cubre 23,8-55,9 GiB según cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Strata | 35B totales / 3B activos (20,48B en metadatos) | no disponible | Apache-2.0 + NOTICE | Strata, GGUF (PLE) |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | no disponible | Apache-2.0 + NOTICE | BF16, FP8, NVFP4, GGUF, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | safetensors |
| Qwen4-35B-A3B-Unbound-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 + NOTICE | GGUF 23,8-55,9 GiB |

La diferencia principal entre el modelo Strata y sus hermanos es el formato de pesos: Strata ofrece tiers de tamaño reducido (10,70-26,15 GiB) con runtime propio, mientras que GGUF cubre el ecosistema llama.cpp y BF16/FP8/NVFP4 apuntan a servidores con vLLM. Frente al Qwen4-35B-A3B original, la variante Unbound elimina las capas de rechazo mediante edición de pesos.

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: la model card advierte explícitamente que responde a prompts sensibles o peligrosos sin rechazos por capas. Es obligatorio añadir moderación independiente antes de exponerlo a usuarios finales o conectar herramientas.
- Riesgo de alucinación no cuantificado en la información disponible; al carecer de capas de rechazo, puede generar contenido incorrecto sin señales de advertencia.
- Longitud de contexto no disponible en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero exige conservar el fichero NOTICE según la sección 4(d); se aprecia atribución en APIs alojadas.
- Los algoritmos de edición de pesos y los datasets de post-entrenamiento son propietarios y no se han publicado, lo que limita la reproducibilidad y la auditoría del proceso de alineamiento.
- El formato Strata es propietario y requiere su runtime específico; no es compatible con vLLM, llama.cpp ni TGI sin conversión.
- La discrepancia entre los 35B declarados en el nombre y los 20,48B de los metadatos del Hub debe verificarse antes de dimensionar hardware.
- El repositorio ocupa 407,8 GB en total, lo que exige planificación de almacenamiento si se descargan todos los tiers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variante MLX-4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Variante MLX-6bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Sitio de nokeep labs: https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
