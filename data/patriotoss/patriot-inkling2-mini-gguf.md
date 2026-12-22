# PatriotOSS/Patriot-Inkling2-Mini-GGUF

## Resumen
Patriot-Inkling2-Mini-GGUF es una redistribución cuantizada en formato GGUF del modelo multimodal Inkling-2-Mini, publicada por PatriotOSS bajo licencia Apache 2.0. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con arquitectura "looped" (controlador de bucle iterativo), 26.070.386.048 parámetros totales y unas 26,4 mil millones de parámetros según la model card. Está diseñado para inferencia local en GPU de gama de consumo con 6–8 GB de VRAM, con decodificación especulativa opcional (DFlash2) y ventana de contexto de hasta 64K tokens sin desbordamiento de VRAM.

A diferencia de una cuantización convencional del modelo base, este repositorio es un build "spliced, LoRA-merged y LabSlim": combina tensores base de `oracomputing/Inkling-2-Mini-Ora-GGUF` (2,6 bpw), sobrescrituras de `token_embd.weight` y `output.weight` de `ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF`, un LoRA de agente de código de rango 32 / alpha 64 de `harness-hub/Inkling-2-Mini-pi-adapted` fusionado en 96 tensores de atención, y la cuantización a Q8_0 de 168 tensores F32 de router y controlador de bucle. Es relevante ahora porque demuestra que un MoE multimodal de 26B puede ejecutarse con decodificación de 34,5–56,9 tok/s en una RTX 4060 de 8 GB, con parte de los expertos externos en CPU.

El repositorio incluye el modelo principal (`Patriot-Inkling2-Mini-Lean-IQ2_XXS.gguf`, 8,47 GiB), el proyector de visión (`mmproj-Inkling-2-Mini-Q8_0.gguf`, 0,32 GiB), el drafter DFlash2 (`dflash2-draft.gguf`, 0,28 GiB), un `manifest.json` con la procedencia y las ablaciones, y un `SHA256SUMS.txt` para verificación de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con controlador de bucle ("looped-MoE"), multimodal (image-text-to-text) |
| Parametros totales | 26.070.386.048 (≈26,4B según model card) |
| Parametros activos | No disponible (la model card cita `expert_used_count` por defecto 8, reducible a 6; no indica el total de parámetros activos) |
| Longitud de contexto | 32K (tier 6 GB, KV Q4_0), 64K (tier 8 GB, KV Q4_0), 64K–128K (tier 12–16 GB, KV Q8_0) |
| Tipos de cuantizacion | IQ2_XXS (2,6 bpw, modelo principal), Q8_0 (mmproj y tensores LabSlim), Q4_K_M (drafter DFlash2), KV cache Q4_0 / Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento
La arquitectura es un transformer Mixture-of-Experts con un mecanismo de bucle iterativo (controlador de bucle) que permite reutilizar el bloque de capas varias veces por token. La model card menciona `inkling2_loop.expert_used_count` como parámetro de configuración del número de expertos enrutados por token, con valor por defecto 8 y posibilidad de bajarlo a 6 con un `--override-kv`. El modelo es multimodal: incorpora un proyector de visión separado (`mmproj-Inkling-2-Mini-Q8_0.gguf`) y la pipeline declarada en el Hub es `image-text-to-text`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base. La innovación técnica destacable de esta redistribución es el proceso de construcción: fusión de un LoRA de agente de código (rango 32, alpha 64) en 96 tensores de atención con dequantización a F32, re-cuantización posterior y cuantización a Q8_0 de 168 tensores de router y controlador de bucle (LabSlim). Además, se incluye un drafter DFlash2 para decodificación especulativa, que acelera la generación de código hasta 55,0–56,9 tok/s frente a los 34,5 tok/s en modo estándar.

## Capacidades
- Generación de texto y conversación multi-turno con ventana de 32K–128K tokens según el tier de VRAM.
- Razonamiento y capacidades de agente (etiquetado `agentic` en el repositorio), orientado a tareas de código y flujos multi-paso.
- Generación y edición de código, con un LoRA específico de agente de programación fusionado en los tensores de atención.
- Capacidades de visión: entrada de imagen y texto (pipeline `image-text-to-text`) mediante el proyector `mmproj`.
- Soporte de decodificación especulativa con DFlash2 para acelerar la generación de código.
- Compatibilidad con llama.cpp y endpoints compatibles (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso
- Asistente de código en local para desarrolladores con GPU de 8 GB: el modelo puede generar código y mantener conversaciones multi-turno con 64K de contexto, aprovechando el LoRA de agente fusionado y la decodificación DFlash2 para alcanzar 55–57 tok/s en tareas de código.
- Agente de programación en pipelines de CI/CD: con soporte de tool calling y razonamiento multi-paso, puede integrarse en flujos automatizados de revisión de código, generación de parches o resolución de incidencias, ejecutándose en una RTX 4060 sin depender de la nube.
- Análisis de capturas de pantalla y documentación técnica: la capacidad de visión permite describir, resumir o extraer información de imágenes y diagramas combinados con texto, útil para soporte técnico y documentación.
- Atención al cliente automatizada: la ventana de 32K–64K tokens permite gestionar conversaciones multi-turno con historial largo en una GPU de consumo, con la parte de expertos externos ejecutándose en CPU.
- Prototipado de agentes autónomos en estaciones de trabajo modestas: el tier de 6 GB con `expert_used_count=6` reduce el cómputo de expertos un 25% por token a cambio de un coste medido de +0,156 en Wiki PPL y +0,005 en Code PPL, adecuado para pruebas y desarrollo.
- Despliegue en entornos con presupuesto de VRAM estricto (6–8 GB): la matriz de tiers del repositorio permite elegir contexto (32K con KV Q4_0 o 64K) según la VRAM disponible, con headroom medido de 438–2.080 MiB en una RTX 4060.
- Inferencia local con privacidad de datos: al ejecutarse íntegramente en local con llama.cpp, es adecuado para casos donde el código o las imágenes no pueden salir de la organización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de rendimiento de inferencia y de calidad de cuantización:

| Metrica | Valor |
|---|---|
| Decode stock (RTX 4060 8 GB, 64K, k=8) | 34,5 tok/s |
| Decode con DFlash2 (código) | 55,0–56,9 tok/s |
| Decode con DFlash2 (prosa) | 31,1 tok/s |
| Decode tier 6 GB (k=6, 32K) | 39,2–42,4 tok/s |
| Coste de calidad k=6 vs k=8 | +0,156 Wiki PPL / +0,005 Code PPL |
| Fiabilidad (b13468) | 15/18 PASS |
| Gate nativo (tier 6 GB) | 10/10 PASS |
| VRAM medida (stock, 64K) | 6.467 MiB |
| VRAM medida (con DFlash2) | 7.077–7.519 MiB |

## Requisitos de hardware
- VRAM estimada para inferencia: 5.877–6.137 MiB en tier 6 GB (32K, KV Q4_0); 6.467 MiB en stock y 7.077–7.519 MiB con DFlash2 en tier 8 GB (64K, KV Q4_0); 100% GPU estimado sin medir para 12–16 GB con KV Q8_0.
- GPU recomendadas: RTX 4060 8 GB (hardware de testbench medido); cualquier GPU de 6–8 GB para los tiers bajos; 12–16 GB o más para carga completa en GPU.
- Cabe en GPU de consumo: sí, en GPUs de 6–8 GB, con la salvedad de que 3.295,7 MiB de expertos externos se ejecutan en CPU y se requiere RAM del sistema (16–32 GB recomendados).
- Opciones de despliegue: llama.cpp (versión ≥ b12894; b13468 verificada), con `llama-server` como servidor; el repositorio incluye drafter DFlash2 y proyector mmproj para visión.
- Latencia y throughput estimados: 34,5 tok/s stock y 55,0–56,9 tok/s en código con DFlash2 sobre RTX 4060 8 GB; 39,2–42,4 tok/s en tier 6 GB con k=6. El hardware de testbench fue Intel Core i5-13400F (10C/16T, `-t 6` decode) y 32 GB DDR4-3200 en Windows 11.

## Comparativa con modelos similares
No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. Como alternativas de la misma categoría (MoE multimodal de ~26B en GGUF para VRAM baja) pueden citarse, sin comparación numérica disponible:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Patriot-Inkling2-Mini-GGUF | ≈26,4B (26.070.386.048) | 32K–128K según tier | Apache 2.0 | GGUF en Hugging Face |
| Inkling-2-Mini (base) | ≈26,4B | No disponible | No disponible | Hugging Face (thinkingmachines) |
| Inkling-2-Mini-pi-adapted | No disponible | No disponible | No disponible | Hugging Face (harness-hub) |
| Inkling-2-Mini-Ora-GGUF | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| Inkling-2-Mini-GSQ-RCO-GGUF | No disponible | No disponible | No disponible | GGUF en Hugging Face |

## Limitaciones y advertencias
- Este repositorio no es una cuantización pura del modelo base: es un build spliced con LoRA fusionado y LabSlim, por lo que el comportamiento puede diferir del modelo original.
- La model card advierte de que el tier de 6 GB no ha sido verificado en una tarjeta física de 6 GB, solo medido en una RTX 4060 de 8 GB.
- 3.295,7 MiB de expertos externos se ejecutan en CPU: el rendimiento depende de la RAM del sistema y de la CPU, no solo de la GPU.
- El headroom de VRAM con DFlash2 depende del uso del escritorio y del navegador (438–880 MiB libres medidos); en entornos con mucho consumo de VRAM puede no caber.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual ni de sesgos en la información disponible.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe concreto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las licencias de los modelos base y de los componentes fusionados (Ora-GGUF, GSQ-RCO-GGUF, pi-adapted, DFlash2, mmproj) no están detalladas en la información proporcionada y deben verificarse antes de producción.
- El modelo base y los componentes de terceros provienen de repositorios distintos; la procedencia exacta está documentada en `manifest.json` y `SHA256SUMS.txt`, que conviene verificar antes de desplegar.
- La reducción de `expert_used_count` de 8 a 6 tiene un coste de calidad medido (+0,156 Wiki PPL / +0,005 Code PPL); no es gratuita.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/PatriotOSS/Patriot-Inkling2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LoRA de agente de código: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Tensores base 2,6 bpw: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Sobrescrituras de embeddings y output: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Proyector de visión: https://huggingface.co/drofn/Inkling-2-Mini-8GB-GGUF
- Drafter DFlash2: https://huggingface.co/maternion/Inkling-2-Mini-DFlash2-GGUF
- llama.cpp (upstream): https://github.com/ggml-org/llama.cpp
