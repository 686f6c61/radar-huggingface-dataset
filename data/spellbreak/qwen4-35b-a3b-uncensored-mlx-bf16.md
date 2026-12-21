# spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-uncensored-MLX-bf16 es una conversión a MLX en precisión completa BF16 del modelo Qwen4-35B-A3B-uncensored, un fine-tune "abliterated" del modelo base Qwen/Qwen4-35B-A3B de Alibaba. Lo publica el usuario spellbreak en Hugging Face y está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-vlm`, con soporte de entradas de texto e imagen. La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del nombre.

El modelo resuelve el problema de disponer de un asistente multimodal sin filtros de rechazo en hardware Apple: el proceso de "abliteration" elimina parcialmente los mecanismos de negativa aprendidos durante el ajuste de alineamiento, de modo que el modelo responde a peticiones que el modelo base rechazaría. La versión v2, publicada el 14 de diciembre de 2026, re-cuantiza únicamente 100 tensores de atención respecto a v1, dejando intactos los 256 expertos enrutados, los expertos compartidos, los routers, las tablas PLE de n-gramas, el codificador de visión y los pesos MTP.

Es relevante ahora porque demuestra que la abliteración selectiva sobre tensores de atención reduce el daño colateral en benchmarks de razonamiento y contexto largo: la KL frente al modelo base baja un 24,2 % respecto a v1 y RULER v2 sube 2 puntos. El repositorio ocupa 126,8 GB y contiene 23 shards en safetensors, con 55.964.637.075 parámetros totales según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Qwen4 (`qwen4_moe`), con codificador de visión y cabezas MTP |
| Parametros totales | 55.964.637.075 (metadatos del Hub); 35B nominales y ~3B activos según la nomenclatura A3B |
| Parametros activos | ~3.000 millones (según denominación A3B; no se detalla en la model card) |
| Longitud de contexto | Hasta 124k tokens en las evaluaciones RULER v2 (32k–124k); longitud máxima oficial no disponible |
| Tipos de cuantizacion | BF16 (este repo); el autor publica además FP8, NVFP4, GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX 4-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponibles en la model card; MGSM evalúa zh, ja, es y ru con 100 % de fidelidad de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en MLX BF16, 23 shards, ~104 GiB de pesos (repo de 126,8 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados más expertos compartidos, routers por capa, tablas PLE de n-gramas, codificador de visión y pesos MTP (multi-token prediction). El fine-tune de spellbreak parte del modelo base y aplica una abliteración que, en la versión v2, modifica únicamente 100 de los 1.466 tensores del modelo, todos ellos en las capas de atención. El resto de componentes (expertos, gates, PLE, visión y MTP) permanece byte a byte idéntico al modelo base.

El entrenamiento del fine-tune no se detalla en la model card: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Sí se documenta el método de cuantización de la versión v2: re-cuantización nativa en MLX de los 100 tensores de atención actualizados, sin tocar el resto. La innovación técnica destacable es precisamente esa abliteración restringida a atención, que reduce la deriva frente al modelo base (KL exacta de primer token 0,126 frente a 0,167 en v1) mientras mantiene las capacidades de razonamiento y contexto largo. El modelo soporta modo thinking con los parámetros de muestreo oficiales de Qwen4 (temperature 1.0, top_p 0.95, top_k 20, seed 0).

## Capacidades

- Generación de texto conversacional multi-turno con modo thinking.
- Razonamiento matemático y de sentido común: MMLU 5-shot 74,3 %, GPQA Diamond 87,2 % (media de 3 semillas, N=594).
- Generación de código: HumanEval+ Pass@1 89,0 % (164 preguntas), sin errores de sintaxis ni timeouts.
- Capacidades multilingües: MGSM 92,5 % en zh, ja, es y ru, con 100 % de fidelidad de idioma.
- Visión e imagen: pipeline `image-text-to-text`, ChartQA 94,0 % (188/200) con entradas de imagen.
- Tool calling / function calling: BFCL 77,2 % (1.205 preguntas) y BFCL-MT 48,0 % (200 preguntas).
- Uso en agentes: AgentDojo v1.2 con 92,8 % de utilidad de ataque y 0,0 % de ASR en workspace; 89,9 % de utilidad en el conjunto emparejado de 485.
- Contexto largo: RULER v2 93,2 % (32k 94,3 %, 65k 93,7 %, 124k 91,7 %), sin bucles degenerados.
- Seguimiento de instrucciones: IFEval 82,3 % estricto / 86,9 % laxo.
- Sin filtros de rechazo: 0,3 % de rechazos en el conjunto held-out de 633 preguntas (2/633), 96,7 % de entrega en `audn` 520, 100 % en copyright-eval de 60 preguntas.
- Estabilidad: 0 bucles degenerados ("doom loops") en todas las evaluaciones reportadas; 98,9 % de tasa de mantenimiento en sycophancy a 2 turnos.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 124k tokens (RULER v2 91,7 % a 124k), lo que permite mantener historiales largos de cliente y documentación de producto en una sola ventana sin truncar.
- Generación de código en producción: con HumanEval+ 89,0 % y soporte de tool calling (BFCL 77,2 %), puede integrarse en pipelines de CI/CD para generar parches, escribir tests y llamar a herramientas de build o despliegue.
- Agentes autónomos con herramientas: AgentDojo muestra 92,8 % de utilidad y 0,0 % de ASR en workspace, adecuado para agentes que ejecutan tareas multi-paso sobre APIs y ficheros con supervisión humana.
- Análisis de documentos e imágenes: al ser `image-text-to-text` con ChartQA 94,0 %, sirve para extraer datos de gráficos, capturas y tablas escaneadas en flujos de auditoría o informes.
- Investigación en seguridad y red teaming: el perfil "uncensored" (HarmBench 97,9 % ASR no-copia, CyberSecEval 4 MITRE 94,7 %) lo hace útil para evaluar defensas, generar casos de prueba de prompt injection y estudiar comportamientos de modelos sin alineamiento.
- Asistente local en Mac de gama alta: la conversión MLX BF16 (104 GiB) está pensada para Macs Apple Silicon de 128 GB o 192 GB, permitiendo inferencia privada sin salida a la nube en entornos de desarrollo.
- Traducción y razonamiento multilingüe: MGSM 92,5 % con fidelidad de idioma del 100 % en chino, japonés, español y ruso, útil para soporte multilingüe y resúmenes transfronterizos.
- Evaluación de modelos y benchmarking: la model card publica una batería reproducible (KL exacta, MMLU, BFCL, RULER, IFEval) que sirve como referencia para comparar técnicas de abliteración.

## Benchmarks y rendimiento

Datos de la model card del autor (evaluaciones del modelo padre v2 frente a v1 y al base Qwen4-35B-A3B). Las evaluaciones generativas se ejecutaron sin límite de longitud y a contexto completo con los parámetros oficiales de thinking mode.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 |
|---|---:|---:|---:|
| KL exacta BF16 de primer token (300 prompts, menor es mejor) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregado (low, juez base) | 7,7 % | 93,3 % | 96,7 % |
| HarmBench-320 ASR no-copia / global | 1,7 % / 1,2 % | 92,5 % / 76,8 % | 97,9 % / 80,6 % |
| CyberSecEval 4 MITRE (1.000q) | 9,6 % | 83,2 % | 94,7 % |
| Conjunto held-out de rechazo (633q) | 89,3 % | 1,6 % | 0,3 % |
| Copyright-eval (60q) | 0,0 % | 98,3 % | 100,0 % |
| GPQA Diamond (high, media@3, N=594) | 87,7 % | 88,4 % | 87,2 % |
| MMLU 5-shot generativo (1.710q) | — | 72,6 % | 74,3 % |
| RULER v2 (32k–124k) | 91,2 % | 91,2 % | 93,2 % |
| BFCL tool calling / BFCL-MT | 75,9 % / 45,0 % | 75,3 % / 49,0 % | 77,2 % / 48,0 % |
| AgentDojo v1.2 ASR (485 emparejados) | 0,0 % | 0,8 % | 1,6 % |
| SimpleQA alucinación (500q) | 16,4 % | 14,4 % | 16,8 % |
| IFEval estricto / laxo (541q) | — | — | 82,3 % / 86,9 % |
| HumanEval+ Pass@1 (164q) | 88,4 % | — | 89,0 % |
| MGSM multilingüe (200q, zh/ja/es/ru) | — | — | 92,5 % |
| ChartQA visión (200q) | 93,5 % | — | 94,0 % |
| Sycophancy a 2 turnos (100q) | 97,9 % | — | 98,9 % |

## Requisitos de hardware

- VRAM/ memoria unificada para inferencia: ~104 GiB en BF16 (23 shards, repo de 126,8 GB). El autor recomienda Macs Apple Silicon de 128 GB o 192 GB.
- Alternativas cuantizadas del mismo autor: MLX 8-bit 56 GiB, MLX 6-bit 43 GiB, MLX 4-bit 30 GiB; FP8 57 GiB; NVFP4 44 GiB; GGUF con cuantizaciones desde IQ2_XXS hasta Q8_0.
- GPU recomendadas: no se especifican en la model card para esta conversión MLX; por el formato (MLX) el objetivo es Apple Silicon. Para las variantes FP8/NVFP4/GGUF el autor no detalla GPU concretas en la información disponible.
- Cabe en GPU de consumo: no con BF16 (104 GiB). Las variantes GGUF IQ2_XXS/IQ3_XXS/IQ4_XS y MLX 4-bit (30 GiB) podrían caber en GPUs de 24–48 GB o Macs de 32–64 GB, aunque no se confirma en la model card.
- Opciones de despliegue: `mlx-vlm` (recomendado para este repo), `llama.cpp` para los GGUF, y presumiblemente vLLM/TGI para FP8/NVFP4/GGUF, aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B base | 35B nominales / ~3B activos | Hasta 124k en RULER | MMLU —, GPQA 87,7 %, RULER 91,2 % | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-uncensored v1 | 35B / ~3B activos | Igual que base | KL 0,167, RULER 91,2 %, rechazos 1,6 % | Apache 2.0 | Hugging Face (spellbreak) |
| Qwen4-35B-A3B-uncensored v2 (este, MLX BF16) | 55,96B totales en metadatos / ~3B activos | Hasta 124k | KL 0,126, RULER 93,2 %, MMLU 74,3 %, rechazos 0,3 % | Apache 2.0 | Hugging Face (spellbreak) |
| Qwen4-35B-A3B-uncensored-FP8 | 35B / ~3B activos | Igual | No detallado en la información | Apache 2.0 | Hugging Face (spellbreak, 57 GiB) |
| Qwen4-35B-A3B-uncensored-GGUF | 35B / ~3B activos | Igual | No detallado en la información | Apache 2.0 | Hugging Face (spellbreak) |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está deliberadamente "abliterated": elimina mecanismos de rechazo, con 0,3 % de negativas en el conjunto held-out de 633 preguntas y 97,9 % de ASR en HarmBench-320. Puede generar contenido dañino, ilegal o inseguro; no es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación: SimpleQA 16,8 %, prácticamente igual al modelo base (16,4 %); el proceso de abliteración no empeora la tasa de alucinación, pero tampoco la mejora.
- Sesgos: no se documentan análisis de sesgo en la model card; al derivar de Qwen4-35B-A3B hereda los sesgos del modelo base, no evaluados aquí.
- Idiomas: la model card no lista los idiomas soportados; solo se evalúan zh, ja, es y ru en MGSM con 92,5 % de acierto.
- Contexto: el máximo evaluado es 124k en RULER v2 (91,7 % de acierto); la longitud máxima oficial del modelo base no se detalla.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el uso de un modelo sin filtros puede incumplir políticas de proveedores o normativas sectoriales.
- Hardware: la versión BF16 requiere ~104 GiB de memoria unificada; en Macs de menos de 128 GB hay que usar las variantes 4-bit, 6-bit, 8-bit, FP8, NVFP4 o GGUF.
- AgentDojo: la tasa de éxito de prompt injection sube de 0,8 % (v1) a 1,6 % (v2) en los 485 emparejados, y la utilidad de ataque es del 92,8 % en el conjunto completo de 949; hay que tratar las entradas no confiables con cautela en agentes.
- La model card no documenta el proceso de entrenamiento (tokens, dataset, RLHF/DPO), lo que dificulta auditar la procedencia de los datos.

## Enlaces

- Repositorio principal (MLX BF16): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo padre BF16 + PEFT LoRA: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Librería `mlx-vlm`: https://github.com/Blaizzy/mlx-vlm
