# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 es una versión cuantizada en NVFP4 del modelo hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored, un derivado "uncensored y abliterated" del Mistral 5 Nano Preview (familia NemoChonk), un modelo de mezcla de expertos (MoE) de 95,2B parámetros totales con 6,7B activos. El trabajo de cuantización y publicación lo firma el usuario Xylolabs sobre el checkpoint de hletrd, y mantiene la licencia Mistral 5 Ecosystem Open-Weight License.

El modelo resuelve el problema de servir en una única GPU un modelo multimodal (entrada de texto e imagen, salida de texto) con ventana de contexto de 1 millón de tokens y razonamiento configurable, reduciendo el peso de los pesos a 65,62 GB en formato NVFP4 (compressed-tensors) para su uso en vLLM con las extensiones de Mistral. Según la model card, la cuantización W4A16 se mantiene dentro de 0,0034 de KL media respecto al checkpoint de referencia sin censura, y en configuraciones W4A4 el modelo registra 0/24 rechazos en HarmBench y 0/12 en XSTest, por lo que es relevante para equipos que necesitan un modelo de gran tamaño desplegable en hardware de una sola GPU (H200, B200 o DGX Spark) y sin filtros de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, preentrenada conjuntamente con NVIDIA (Nemotron Coalition) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4) con compressed-tensors; checkpoint de referencia en MXFP4 + BF16 |
| Idiomas soportados | Aproximadamente 50 (no se detalla la lista) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | compressed-tensors / NVFP4 (repositorio de 65,7 GB) |

## Arquitectura y entrenamiento

Se trata de un transformer con arquitectura de mezcla de expertos (MoE) de 95,2B parámetros totales y 6,7B activos por token, lo que separa el coste de cómputo del tamaño total del modelo. El tokenizador es el n4-v6, con un vocabulario de unos 262k tokens. El modelo original se preentrenó de forma conjunta entre Mistral y NVIDIA en el marco del Nemotron Coalition, y admite entrada multimodal (texto e imagen) con salida exclusivamente textual. El modelo publicado por Xylolabs es una cuantización NVFP4 del checkpoint de hletrd, que a su vez es un derivado sin censura (abliterated) del Mistral 5 Nano Preview; no modifica los pesos de entrenamiento más allá de la cuantización.

La innovación técnica principal visible en la model card es la cuantización NVFP4 optimizada para vLLM: el repositorio incluye un `params.json` que indica los ajustes sin necesidad de flag de cuantización, y requiere el backend de MoE `humming` y el modo de tokenizador `mistral`. La card reporta que la cuantización W4A16 reproduce el checkpoint de referencia con 0,0034 de KL media (0,0036 en Wiki, 0,0025 en Chat, 0,0040 en Held) y 97,0-97,8% de acuerdo Top-1, mientras que W4A4 sube a 0,0273 de KL media con 92,2-94,5% de acuerdo Top-1.

## Capacidades

- Generación de texto y razonamiento multietapa, con esfuerzo de razonamiento configurable (low, high, max; por defecto high).
- Entrada multimodal: texto e imagen, con salida de texto.
- Ventana de contexto de 1M tokens, adecuada para documentos largos y sesiones agenticas extendidas.
- Soporte de tool calling y flujos de agentes (la model card incluye instrucciones para agents de programación y automatización).
- Capacidades multilingües en torno a 50 idiomas.
- Checkpoint sin censura: la card reporta 0/24 rechazos en HarmBench y 0/12 en XSTest (configuración W4A4).
- No se documentan capacidades de audio ni de generación de imagen.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens, sin truncar el contexto de la sesión.
- Copilotos de código en producción: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE para generación de código y revisión de cambios.
- Análisis de documentos largos y contratos: ingesta de PDFs extensos de cientos de páginas con salida resumida o estructurada, usando contexto de 1M tokens.
- Automatización agéntica: el esfuerzo de razonamiento `max` permite encadenar pasos multi-herramienta en tareas complejas, y `low` reduce latencia en llamadas sensibles al tiempo.
- Procesamiento de imágenes con texto asociado: tickets con capturas, facturas escaneadas o pantallazos que requieren descripción o extracción de información, dado que el modelo acepta imagen y texto.
- Investigación sobre modelos sin filtros: como checkpoint abliterated con métricas de rechazo documentadas, sirve para estudiar alineación, seguridad y comportamiento de modelos sin censura.
- Traducción y resumen multilingüe: cobertura de aproximadamente 50 idiomas para resúmenes y traducción en entornos de volumen alto, donde los 6,7B activos abaratan el coste por token.

## Benchmarks y rendimiento

La model card del checkpoint de referencia (Mistral 5 Nano Preview) publica resultados del Artificial Analysis Intelligence Index v5.0.2, aunque la tabla aparece truncada en la información disponible. Los valores visibles son:

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B/6,7B | Inkling 2 Small 594B/17B | Qwen4 35B A3B (xhigh) | Qwen3.8-Flash-Next 125B/6B |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | no disponible (truncado) | no disponible | no disponible | no disponible |

Además, la card de cuantización reporta métricas de fidelidad frente al checkpoint sin cuantizar:

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Chat Top-1 | Held Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| W4A16_NVFP4 | 65,62 GB | 0,0036 | 0,0025 | 0,0040 | 0,0034 | 97,0% | 97,8% | 97,5% |
| W4A4_NVFP4 | 65,62 GB | 0,0266 | 0,0184 | 0,0368 | 0,0273 | 92,2% | 94,5% | 92,3% |

La card remite a BENCHMARKS.md para pruebas de capacidad frente al modelo base, perplejidad y comprobaciones de prompts, no incluidas en el material disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 65,6 GB; la caché para un contexto de 32K añade aproximadamente 0,3 GB.
- Hardware recomendado según la card: una GPU NVIDIA H200 o B200, o un DGX Spark de 128 GB.
- El modelo base se documenta para una H100 o H200 en FP8; la versión NVFP4 está pensada para GPU Blackwell o hardware compatible con NVFP4.
- No cabe en GPU de consumo estándar de 24 GB; requeriría hardware de 80 GB o más (o configuraciones multi-GPU).
- Despliegue: vLLM con el fork Mistral5-NemoChonk-Preview, comando `vllm serve ... --tokenizer-mode mistral --gpu-memory-utilization 0.8 --moe-backend humming`.
- No se documentan latencia ni throughput concretos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Intelligence Index (Max) | Licencia | Formato / disponibilidad |
|---|---|---|---:|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 (este) | 95,2B / 6,7B | 1M | no disponible para el checkpoint cuantizado; 35,7 en la base | Mistral 5 Ecosystem Open-Weight License | NVFP4, vLLM |
| Mistral 5 Nano Preview (base) | 95,2B / 6,7B | 1M | 35,7 | Mistral 5 Ecosystem Open-Weight License | MXFP4, 1x H100/H200 |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B (xhigh) | 35B / 3B | no disponible | 24,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28,2 | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint es "uncensored" y "abliterated": el modelo puede generar contenido que otros modelos rechazarían; la card reporta 0/24 rechazos en HarmBench, lo que implica ausencia de mecanismos de rechazo y exige moderación externa en producción.
- No está diseñado para diagnóstico médico, asesoría legal ni decisiones de alto impacto sin revisión humana, según la model card del modelo base.
- Riesgo de alucinación estándar en modelos de lenguaje de este tamaño y contexto; no se publican datos específicos de factualidad en la información disponible.
- La cuantización W4A4 introduce mayor degradación (KL media 0,0273 y acuerdo Top-1 de ~92-94%) que W4A16; para tareas sensibles conviene W4A16.
- La licencia Mistral 5 Ecosystem Open-Weight License restringe usos; deben revisarse LICENSE.md y NOTICE antes de uso comercial.
- El despliegue requiere un fork de vLLM específico (Mistral5-NemoChonk-Preview) y el backend MoE `humming`, con flag de tokenizador `mistral`; no funciona en vLLM estándar sin esas extensiones.
- Repositorio con 65,7 GB: la descarga y la carga en memoria son costosas y requieren hardware Blackwell o compatible para NVFP4.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4
- Modelo base (uncensored): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Fork de vLLM Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Organización Mistral en Hugging Face: https://huggingface.co/mistralai
