# TraceofLight/SC117-Qwen4-35B-A3B-abliterated-CJKGate-UD-Q4_K_XL-Basalt

## Resumen
SC117-Qwen4-35B-A3B-abliterated-CJKGate-UD-Q4_K_XL-Basalt es un empaquetado en formato Basalt derivado de SC117/Qwen4-35B-A3B-abliterated-UD-GGUF, publicado por TraceofLight. Se trata de un modelo base Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parámetros) con las capas de seguridad eliminadas mediante "abliteration", orientado a respuestas sin rechazos y a un uso multilingüe en coreano, japonés, chino e inglés.

Su principal aportación técnica es el reemplazo de la cabeza de salida (`lm_head`) por una variante denominada CJKGate (procedente de Huihui-Qwen4-35B-A3B-abliterated-CJKGate v0.1.2), que integra un LoRA de corrección multilingüe destinado a reducir la fuga de idioma (mezcla de scripts latinos o extranjeros en respuestas CJK). Adicionalmente sustituye la tabla n-gramática (PLE) IQ4_NL por la versión Q8_0 de Unsloth, cuantiza los expertos por capas con una mezcla de Q4_K, Q5_K y Q6_K, e incluye un borrador de decodificación especulativa DFlash2 junto con MTP.

El modelo se distribuye en un único archivo Basalt de 46,21 GiB compatible con el motor Basalt v0.12.0, incluye torre de visión oficial y se publica bajo licencia Apache 2.0. Es relevante para quienes necesitan inferencia local de un MoE grande con soporte de imagen y texto y control específico del leakage de idioma CJK. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) Qwen4-35B-A3B, con torre de visión oficial y head Qwen4 MoE |
| Parametros totales | 35B (según nomenclatura oficial Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura oficial Qwen4-35B-A3B) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_XL (UD) en formato Basalt: capas densas Q8_0, expertos por capa con gate/up y down en Q4_K/Q5_K/Q6_K (ver tabla), cabeza de salida CJKGate Q8_0 + INT8, tabla PLE Q8_0 |
| Idiomas soportados | ko, ja, zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), empaquetado a partir de GGUF |

Detalle de cuantización de expertos por capa (tomado de la model card):

| Capas | gate / up | down |
|---|---|---|
| 0-15 | Q4_K | Q5_K |
| 16-23 | Q4_K | Q6_K |
| 24-39 | Q5_K | Q6_K |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (según la nomenclatura oficial), orientada a decodificación autoregresiva y con torre de visión para entrada imagen-texto. Sobre esta base, el autor realizó una ablación de rechazos ("abliterated") a partir de las pesas de SC117 y ajustó la cabeza de salida a una variante CJKGate: un `lm_head` con un LoRA multilingüe fusionado (procedente de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA) diseñado para reducir la mezcla de idiomas.

El empaquetado Basalt sustituye la tabla PLE (n-gram) IQ4_NL por la versión Q8_0 de Unsloth, mantiene un esquema híbrido de cuantización por capas (capas densas en Q8_0, capas expertas en Q4_K–Q6_K) y añade un borrador de decodificación especulativa DFlash2 junto con MTP (multiple token prediction) para acelerar la generación. No se han publicado datos específicos del conjunto de entrenamiento (número de tokens, composición del corpus ni uso de RLHF/DPO) en la información proporcionada.

## Capacidades
- Generación de texto multilingüe en coreano, japonés, chino e inglés.
- Modo "thinking" (pensamiento extendido) configurable, activable y desactivable en la generación.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con torre de visión oficial.
- Capacidades de razonamiento multi-paso y respuesta técnica (la model card indica que los resultados de capacidad están pendientes de actualizar).
- Respuestas sin rechazos de contenido ("abliterated", orientado a uso "uncensored").
- Reducción de fuga de idioma (leakage) en respuestas CJK gracias a la cabeza CJKGate.
- Decodificación especulativa con borrador DFlash2 y MTP para reducir latencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no confirmado explícitamente en la información proporcionada.

## Casos de uso
- Asistente conversacional local en coreano, japonés o chino: el modelo reduce drásticamente la fuga de palabras en script latino o extranjero dentro de respuestas CJK, por lo que es adecuado para productos orientados a usuarios hindi/ja/zh que exigen respuestas idiomáticamente limpias.
- Generación de contenido técnico con modo "thinking" desactivado: en escenarios donde la latencia y la consistencia de idioma importan (documentación, soporte, guiones), la ganancia medida en fugas (por ejemplo, 65,8 → 2,5 por 10.000 caracteres en coreano con thinking activado) reduce la corrección post-generación.
- Análisis de imagen y texto en aplicaciones de escritorio: con la torre de visión oficial, permite describir capturas, clasificar imágenes o extraer texto de documentos en un entorno de inferencia local.
- Despliegue en servidor propio con motor Basalt: el formato `.basalt` está optimizado para Basalt v0.12.0, lo que simplifica la carga del empaquetado cuantizado y de la decodificación especulativa.
- Redacción creativa y de ficción sin filtros de contenido: el modelo está ablacionado para no rechazar solicitudes, útil en flujos editoriales donde los guardarraíles del modelo base resultan limitantes (siempre con supervisión humana).
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el trade-off de calidad vs. velocidad entre Q4_K_XL (UD) y otras cuantizaciones (Q5, Q8) en el mismo motor, dado que la model card documenta las métricas de fuga de idioma frente a la versión sin CJKGate.
- Prototipado de asistentes bilingües o trilingües: al incluir explícitamente ko/ja/zh/en, permite construir demos de atención al cliente en esas combinaciones sin reentrenar.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks académicos convencionales (MMLU, HumanEval, GSM8K, etc.). El único dato cuantitativo disponible se refiere a fuga de idioma (leaks por 10.000 caracteres) medida frente al modelo base SC117 sin CJKGate:

| Idioma de respuesta | Modo thinking | SC117 | Este modelo | Diferencia [IC 95%] |
|---|---|---|---|---|
| Coreano | off | 57,3 | 2,8 | −54,5 [−85,8; −30,3] |
| Coreano | on | 65,8 | 2,5 | −63,3 [−81,9; −46,9] |
| Japonés | off | 36,7 | 3,7 | −33,0 [−42,3; −25,1] |
| Japonés | on | 121,2 | 4,3 | −116,9 [−213,2; −63,1] |
| Chino | off | 1,9 | 0,6 | −1,3 [−2,5; −0,2] |
| Chino | on | 5,9 | 2,8 | −3,1 [−7,7; +2,4] |

El intervalo para chino con thinking activado incluye el cero, por lo que la mejora en ese caso no es estadísticamente significativa. El resto de comparativas de capacidad no están disponibles.

## Requisitos de hardware
- Tamaño del archivo Basalt: 46,21 GiB en disco (formato `.basalt`), por lo que se recomienda reservar ~48–50 GB de almacenamiento.
- VRAM estimada para inferencia: no disponible de forma oficial; orientativamente, con un MoE de 35B (3B activos) cuantizado en Q4_K_XL en formato Basalt, se necesita alojar los pesos completos en memoria (alrededor de 40–46 GB de VRAM si se carga íntegramente en GPU). Con offloading de expertos a CPU/RAM la VRAM puede reducirse sustancialmente.
- GPUs recomendadas: GPUs profesionales con ≥48 GB (A100 80GB, H100 80GB, L40S 48GB, RTX A6000 48GB) para carga completa. En GPUs de consumo (RTX 4090 24GB, RTX 5090) no cabe la carga completa; es viable con offloading parcial o configuraciones split.
- Opciones de despliegue: motor Basalt v0.12.0 (el empaquetado está realizado específicamente para este motor). Otros motores (llama.cpp, vLLM, Ollama, TGI) no están confirmados en la información proporcionada.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa (borrador DFlash2 + MTP) está integrada para reducirlos, pero no se publican cifras concretas.
- Ajustes recomendados de generación: temperature 1.0, top_p 0.95, top_k 20, presence_penalty 0, frequency_penalty 0.2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SC117-Qwen4-35B-A3B-abliterated-CJKGate-UD-Q4_K_XL-Basalt (este) | 35B MoE (3B activos) | no disponible | Apache 2.0 | Basalt | Cabeza CJKGate, PLE Q8_0, DFlash2+MTP, torre de visión |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B MoE | no disponible | Apache 2.0 | GGUF | Modelo base sin CJKGate; mayores tasas de fuga de idioma |
| Huihui-Qwen4-35B-A3B-abliterated-CJKGate | 35B MoE | no disponible | no disponible | GGUF | Fuente de la `lm_head` CJKGate; v0.1.2 |
| Qwen/Qwen4-35B-A3B (oficial) | 35B MoE (3B activos) | no disponible | Apache 2.0 | safetensors/GGUF (no confirmado) | Base con guardarraíles de seguridad y sin cabeceado CJKGate |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE | no disponible | Apache 2.0 | GGUF (Dynamic) | Cuantización dinámica de referencia y tabla PLE Q8_0 |

## Limitaciones y advertencias
- Al estar "abliterated" (sin rechazos), el modelo puede producir contenido sensible, sesgado o inseguro; se recomienda supervisión humana o filtros externos si se despliega en producción.
- Sesgos específicos no documentados; no se dispone de auditoría de sesgos en la información proporcionada.
- Riesgo de alucinación presente como modelo base típico, exacerbado por el modo thinking activado y por la eliminación de guardarraíles.
- Modo thinking activado en preguntas sobre temas relacionados con Corea, formuladas en japonés o chino: puede derivar en razonamiento interno en coreano. Este comportamiento se hereda de SC117.
- Los idiomas soportados son solo ko, ja, zh y en; no se incluye castellano de forma explícita, por lo que su calidad en español no está garantizada.
- La mejora de fuga en chino con thinking activado no es estadísticamente significativa (IC 95% incluye 0).
- Licencia Apache 2.0 permite uso comercial, pero el empaquetado `.basalt` está pensado para el motor Basalt v0.12.0; su interoperabilidad con otros motores no está confirmada.
- Tamaño de descarga de 49,6 GB (46,21 GiB en un solo archivo), lo cual complica su despliegue en hardware de consumo sin offloading.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto muy reciente, por lo que la validación comunitaria es nula.

## Enlaces
- Hugging Face: https://huggingface.co/TraceofLight/SC117-Qwen4-35B-A3B-abliterated-CJKGate-UD-Q4_K_XL-Basalt
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Cabeza CJKGate (fuente): https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate
- Qwen oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización dinámica y PLE Q8_0 (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA multilingüe fusionado: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
