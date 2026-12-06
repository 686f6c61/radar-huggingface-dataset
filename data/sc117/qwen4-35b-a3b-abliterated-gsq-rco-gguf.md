# SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF es una cuantización GGUF de tipo "abliterated" (sin censura) derivada del modelo ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, que a su vez es una versión GSQ-RCO del Qwen4-35B-A3B de Alibaba. El autor de esta ficha es SC117, que aplica una técnica quirúrgica de "tensor-transplant" para eliminar el comportamiento de rechazo del modelo base sin reentrenar, modificando únicamente 78 tensores de las capas residuales intermedias (L8–L33) y dejando los 833 tensores restantes byte-idénticos al original.

El modelo es un Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que lo hace especialmente adecuado para despliegue en hardware de consumo. Se distribuye en dos cuantizaciones de baja VRAM: IQ3_XXS (14,03 GB, para tarjetas de 16 GB) e IQ2_S (11,88 GB, para tarjetas de 12 GB). Incluye una capa MTP (Multi-Token Prediction) de 30 tensores en Q4_K que actúa como draft para decodificación especulativa.

Su relevancia actual reside en que permite ejecutar un modelo MoE de 35B en GPUs de consumo con 12–16 GB de VRAM, manteniendo decodificación especulativa funcional (44,6 % de aceptación MTP) y un comportamiento sin rechazos. La licencia Apache-2.0 facilita su uso comercial, aunque el proceso de abliteration conlleva implicaciones éticas y de seguridad que deben evaluarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con capa MTP de decodificación especulativa |
| Parametros totales | 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (14,03 GB), IQ2_S (11,88 GB); capa MTP en Q4_K |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts: 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad representacional de un modelo grande. Incluye una capa MTP (Multi-Token Prediction) de 30 tensores cuantizada en Q4_K que sirve como draft model para decodificación especulativa, con una tasa de aceptación reportada de 44,6 % / 44,5 % usando `--spec-type draft-mtp` en llama.cpp.

El proceso de abliteration de SC117 es quirúrgico: se proyectan exactamente 78 tensores "residual writers" de las capas L8–L33 desde BF16 sin pérdida usando una receta "P3 Rank-2" bloqueada, y se recodifican a tipos GGML RCO exactos por tensor. Los 833 tensores restantes (de 911 totales), incluyendo los pesos GSQ upstream fuera de L8–L33, el `token_embd` en BF16 y la capa MTP, permanecen byte-idénticos al upstream. El delta de tamaño es de ±0 B y la auditoría BLAKE2B pasa con 0 errores. No se dispone de información sobre el dataset de entrenamiento original del Qwen4-35B-A3B ni sobre si hubo RLHF/DPO.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento multi-paso y matemáticas (heredado del modelo base Qwen4).
- Generación de código (capacidad esperable del modelo base, no verificada en esta ficha).
- Comportamiento sin rechazos (abliterated/uncensored): no activa respuestas de negativa ante prompts que el modelo original rechazaría.
- Decodificación especulativa mediante capa MTP integrada (44,6 % de aceptación).
- Compatible con llama.cpp y el ecosistema GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no confirmadas explícitamente.
- Visión o audio: no disponible.

## Casos de uso

- Despliegue en GPU de consumo para investigación: el modelo cabe en 12 GB (IQ2_S) o 16 GB (IQ3_XXS), permitiendo experimentar con un MoE de 35B en tarjetas como RTX 3060 12 GB o RTX 4070 Ti Super 16 GB sin necesidad de hardware de datacenter.
- Generación de texto creativo sin restricciones: la abliteration elimina los rechazos, útil para escritura de ficción, guiones o contenido que el modelo base filtraría; requiere revisión humana por implicaciones éticas.
- Inferencia local con decodificación especulativa: la capa MTP integrada acelera la generación en llama.cpp con `--spec-type draft-mtp`, reduciendo la latencia por token en comparación con decodificación autoregresiva pura.
- Prototipado de aplicaciones multilingües en inglés y chino: el modelo cubre ambos idiomas de forma nativa, adecuado para herramientas de traducción o asistentes bilingües.
- Investigación sobre abliteration y edición de pesos: el enfoque de tensor-transplant quirúrgico (78/911 tensores modificados, auditoría BLAKE2B) sirve como caso de estudio reproducible para estudiar cómo se localiza el comportamiento de rechazo en modelos MoE.
- Evaluación comparativa de cuantizaciones de baja precisión: las dos variantes (IQ3_XXS e IQ2_S) permiten medir el impacto de la cuantización agresiva en la calidad de un MoE de 35B con 3B activos.
- Fine-tuning o adaptación sobre GGUF: no recomendado directamente sobre GGUF; para entrenamiento habría que partir del modelo base en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la tasa de aceptación de la capa MTP en decodificación especulativa:

| Metrica | Valor |
|---|---|
| Aceptación MTP (variante 1) | 44,6 % |
| Aceptación MTP (variante 2) | 44,5 % |
| Tensores modificados | 78 / 911 |
| Delta de tamano | ±0 B |
| Auditoría BLAKE2B | PASS (0 errores) |

## Requisitos de hardware

- VRAM estimada: 14,03 GB para IQ3_XXS (tarjetas de 16 GB) y 11,88 GB para IQ2_S (tarjetas de 12 GB), según datos del autor.
- GPU recomendadas: RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB, RTX 4080/4090 (16–24 GB) para IQ3_XXS; RTX 3060 12 GB, RTX 4070 12 GB para IQ2_S.
- Cabe en GPU de consumo: sí, en las tarjetas indicadas; el modelo está diseñado específicamente para "low-VRAM".
- Opciones de despliegue: llama.cpp (con soporte `--spec-type draft-mtp` para la capa MTP); no se mencionan vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa con 44,6 % de aceptación MTP debería mejorar el throughput frente a decodificación estándar, pero no se aportan cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B | 3B | no disponible | Apache-2.0 | GGUF (IQ3_XXS, IQ2_S) | Abliterated, MTP, low-VRAM |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | 3B | no disponible | Apache-2.0 | GGUF | Modelo base upstream, con rechazos |
| Qwen4-35B-A3B (original) | 35B | 3B | no disponible | Apache-2.0 | safetensors | Modelo original de Alibaba |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B | 3B | no disponible | Apache-2.0 | GGUF (4-bit+) | Variante UD del mismo autor, mayor precisión |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento cuantitativas con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que puede producir contenido dañino, sesgado o ilegal sin filtro; es responsabilidad del desplegador implementar salvaguardas externas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta variante.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- La cuantización IQ2_S (11,88 GB) es muy agresiva y puede degradar la calidad respecto a IQ3_XXS o al modelo en BF16; no se aportan métricas de perplejidad comparativas.
- Longitud de contexto no disponible; no se puede confirmar el soporte de ventanas largas.
- El modelo base es un Qwen4 de Alibaba; verificar los términos de la licencia Apache-2.0 y las políticas de uso aceptable del modelo original antes de uso comercial.
- La capa MTP en Q4_K puede introducir divergencias menores en la decodificación especulativa; la tasa de aceptación del 44,6 % implica que más de la mitad de los tokens draft se rechazan.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni reportes independientes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base (upstream GSQ-RCO): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante UD-GGUF (4-bit+) del mismo autor: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/README.zh-CN.md
- Paper referenciado (arxiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arxiv:2605.00649): https://arxiv.org/abs/2605.00649
