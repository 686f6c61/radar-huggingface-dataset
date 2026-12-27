# smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF

## Resumen
Qwen4-35B-A3B-Plato-v5-Coding-GGUF es una cuantización GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario smoothovalrock (Clifford Swartz) bajo el proyecto Plato. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 56.376.690.560 parámetros totales en los pesos del repositorio y aproximadamente 3B de parámetros activos, orientado a generación de texto, código y razonamiento agéntico con tool calling paralelo.

La variante Plato v5 aplica un proceso de destilación de capacidades de codificación y tool calling paralelo procedente de DeepSeek-V4.1-Flash-1214 sobre el modelo base, junto con cuantización GGUF optimizada (imatrix, GSQ y RCO) y una reducción del volumen de razonamiento interno (etiquetas think) de entre el 28% y el 53%, lo que se traduce en respuestas entre 1,4 y 2,1 veces más rápidas según el autor. El repositorio ocupa 85,1 GB e incluye múltiples niveles de cuantización y un proyector de visión mmproj-BF16.

Es relevante porque propone una alternativa de despliegue local en Ollama, LM Studio y llama.cpp para tareas de codificación y agentes, con cuantizaciones adaptadas a distintos rangos de VRAM (desde 12-16 GiB hasta 24 GiB o más), y con mejoras declaradas en herramientas paralelas (BFCL) y adherencia a instrucciones (IFEval) respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según el modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 3B (según nomenclatura A3B y model card) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de llama-server usa -c 65536 |
| Tipos de cuantizacion | GGUF: UD-Q4_K_M, GSQ-RCO-Q3_K, UD-IQ2_XXS, entre otros niveles mencionados; shard IQ4_NL para PLE |
| Idiomas soportados | Inglés (en) |
| Licencia | MITNC-1.0 (MIT + No Claude) para deltas y trabajo de cuantización; pesos base Qwen/Qwen4-35B-A3B bajo Apache-2.0 |
| Formato de pesos | GGUF (shards en raíz del repositorio); proyector de visión mmproj-BF16.gguf |

## Arquitectura y entrenamiento
El modelo se basa en Qwen4-35B-A3B, un transformer MoE con aproximadamente 56.376.690.560 parámetros totales y unos 3B activos por token. La variante Plato v5 no reentrena el modelo desde cero: según la model card, aplica deltas propios, cuantización y ajuste orientado a razonamiento y tool calling, modificando únicamente 410 matrices densas del tronco (Q8_0/Q6_K) y 40 routers MoE en FP32, sin tocar los expertos enrutados cuantizados. Esta estrategia busca evitar pérdidas de re-cuantización en los expertos del MoE.

El entrenamiento o ajuste declarado incluye destilación de DeepSeek-V4.1-Flash-1214 en codificación y tool calling paralelo, con énfasis en eficiencia de tokens: reducción del 28%-53% en tokens de razonamiento (etiquetas think) y respuestas 1,4-2,1 veces más rápidas. La model card también menciona técnicas de cuantización imatrix, GSQ y RCO, y un proceso de "abliteration" en una variante separada (Heretic v5, fuera de este repositorio). No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades
- Generación de texto conversacional y razonamiento en inglés.
- Generación de código, con mejoras declaradas en BigCodeBench-Hard, LiveCodeBench v6 y VerilogEval (spec-to-RTL).
- Tool calling y function calling, con soporte específico para tool calling paralelo (evaluado con BFCL).
- Comportamiento agéntico y razonamiento multi-paso orientado a tareas de codificación.
- Cumplimiento estricto de formato e instrucciones (IFEval).
- Modo de razonamiento eficiente en tokens: menos tokens en etiquetas think y respuestas más rápidas.
- Soporte de visión mediante el proyector mmproj-BF16.gguf incluido en el repositorio (la model card lo describe como vision projector).
- Compatible con endpoints y despliegue local en GGUF (Ollama, LM Studio, llama.cpp).
- Capacidades multilingües: solo inglés declarado; no se especifican otros idiomas.

## Casos de uso
- Asistente de programación en local para desarrolladores: usar el modelo en LM Studio o llama.cpp con cuantización UD-Q4_K_M en equipos con 24 GB o más de VRAM para autocompletar, explicar y refactorizar código con menos tokens de razonamiento y latencia inferior.
- Agentes de edición de código en IDE (OpenCode, Cline, Roo): el soporte de tool calling paralelo (BFCL 89,1% declarado) permite encadenar lecturas de archivos, búsquedas y ediciones en un mismo paso, reduciendo rondas de conversación.
- Generación de RTL en Verilog: para pipelines de diseño hardware que convierten especificaciones a código Verilog, el modelo declara un 85,9% en VerilogEval con un 39% menos de tokens que el modelo base.
- Automatización de tareas de CI/CD con agentes: integrado mediante llama-server con opción --jinja y tool calling, puede ejecutar pasos multi-paso de revisión, parcheo y validación de código dentro de flujos automatizados.
- Asistentes de soporte técnico con formato estricto: el resultado declarado de 100% en IFEval lo hace adecuado para respuestas que deben seguir plantillas o esquemas JSON estrictos en producción.
- Prototipado de aplicaciones multimodales locales: el proyector mmproj-BF16 permite incorporar entrada de imagen junto a texto en entornos con recursos limitados, útil para descripción de capturas o análisis de diagramas.
- Evaluación e investigación de eficiencia de razonamiento: investigadores pueden comparar niveles de cuantización (UD-IQ2_XXS, GSQ-RCO-Q3_K, UD-Q4_K_M) y medir el impacto en tokens de razonamiento y velocidad en hardware consumer.

## Benchmarks y rendimiento

Resultados declarados en la model card (modelo base Qwen4-35B-A3B frente a Plato v5 Coding):

| Benchmark | Qwen4-35B-A3B (base) | Plato v5 Coding |
|---|---|---|
| Suite held-out de 384 tareas | 62,24% | 64,84% (10 resueltas netas más; también se cita 67,19% con 19 resueltas netas y p=0,00794) |
| BFCL Parallel Tool Calling | 76,56% | 89,1% |
| IFEval | 95,31% | 98,44% (la tabla de mejoras cita 100,0%) |
| BigCodeBench-Hard | 20,3% | 21,9% (53% menos tokens por solución) |
| VerilogEval Spec-to-RTL | 82,8% | 85,9% (39% menos tokens) |
| LiveCodeBench v6 | 10,9% | 18,8% |
| Tokens de razonamiento | Línea base | -28% a -53% (1,4-2,1 veces más rápido) |

Nota: los datos provienen exclusivamente de la model card del autor; no se han verificado de forma independiente. La model card incluye también una comparación en BigCodeBench-Hard #53 con hardware idéntico a 30 tok/s: 1.636 tokens (54,5 s) para el base frente a 329 tokens (11,0 s) para Plato v5.

## Requisitos de hardware
- VRAM estimada según la model card: 24 GB o más para UD-Q4_K_M; 16-20 GB para GSQ-RCO-Q3_K; 12-16 GB para UD-IQ2_XXS. El rango total declarado de variantes es de 11,1 a 22,0 GiB.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el rango de VRAM sugiere GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) para Q4_K_M y GPUs de 12-16 GB para cuantizaciones inferiores.
- Cabe en GPU consumer: sí, según los rangos de VRAM indicados por el autor en cuantizaciones IQ2_XXS, Q3_K y Q4_K_M.
- Opciones de despliegue: Ollama (ollama run hf.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF:UD-Q4_K_M), LM Studio (lms get), llama.cpp (llama-server con -c 65536 -ngl 999 -fa on --jinja). El repositorio está estructurado para carga directa en LM Studio con shards en la raíz.
- Latencia y throughput estimados: la model card cita ejecuciones a 30 tok/s en hardware no especificado; la mejora declarada es de 1,4-2,1 veces en tiempo de respuesta respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v5-Coding-GGUF | 56,4B totales / ~3B activos | No disponible (ejemplo con 65536) | 64,84% en suite de 384 tareas; BFCL 89,1% | MITNC-1.0 (deltas) + Apache-2.0 (base) | Hugging Face, GGUF |
| Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | No disponible | 62,24% en suite de 384 tareas; BFCL 76,56% | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Plato-v5 (deltas y informes) | Mismo base | No disponible | Mismo rendimiento que la variante GGUF | MITNC-1.0 | Hugging Face; el patcher de 1,61 GiB permite aplicar sobre cuantizaciones Unsloth existentes |
| Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF | Mismo base | No disponible | Variante sin censura; sin métricas comparativas en la información proporcionada | MITNC-1.0 | Hugging Face |

No se dispone de datos comparativos con modelos de terceros de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado principalmente en inglés, puede tener un rendimiento inferior en otros idiomas.
- Riesgo de alucinación: no evaluado en la model card; como modelo generativo de código, puede producir APIs, funciones o referencias inexistentes.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no se especifica de forma explícita, aunque el ejemplo de servidor usa 65.536 tokens.
- Restricciones de licencia: los deltas y el trabajo de cuantización usan MITNC-1.0 (MIT + No Claude), que prohíbe su uso con productos de Anthropic/Claude; los pesos base Qwen4-35B-A3B permanecen bajo Apache-2.0. Es necesario revisar el archivo LICENSE antes de uso comercial.
- Caveats para producción: los benchmarks son declarados por el autor y no verificados de forma independiente; las cuantizaciones de muy baja precisión (UD-IQ2_XXS) pueden degradar la calidad; la model card incluye una variante "uncensored" separada, por lo que esta versión "Clean" no debe asumirse libre de filtros sin verificación.
- El repositorio ocupa 85,1 GB, por lo que la descarga completa requiere espacio en disco considerable; conviene descargar solo el shard de la cuantización deseada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Repositorio de deltas e informes (Plato v5): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Variante Heretic Uncensored: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Hermano denso de 30B (Muse Glimmer 1.5): https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF
- Colección Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/smoothovalrock/plato-muse-glimmer-15-native-int4-and-heretic-ggufs-6b2750599166be37cabc2400
- Colección Nemotron Cascade 3: https://huggingface.co/collections/smoothovalrock/plato-nemotron-cascade-3-hybrid-mamba-moe-and-heretic-ggufs-6b301af24fdd601f5154e89c
- GitHub del autor (platos-key): https://github.com/Clifford-Swartz/platos-key
- Substack del autor: https://smoothovalrock.substack.com
- X del autor: https://x.com/SmoothOvalRock
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF/resolve/main/LICENSE
- Demo en vídeo (BigCodeBench-Hard #53): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF/resolve/main/assets/plato-v5-demo-7x.mp4
