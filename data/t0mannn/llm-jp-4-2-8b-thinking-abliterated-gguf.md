# T0MANnn/llm-jp-4.2-8b-thinking-abliterated-GGUF

## Resumen

`T0MANnn/llm-jp-4.2-8b-thinking-abliterated-GGUF` es una conversión a GGUF de un fine-tune del modelo `llm-jp/llm-jp-4.2-8b-thinking` al que se le ha eliminado el comportamiento de rechazo (*abliteration*) mediante proyección espectral en el espacio de pesos, sin reentrenamiento. El modelo base es un transformer tipo Llama de 32 capas con 8.590.200.832 parámetros (8,59B) y más de 8.000 millones de pesos, orientado a generación de texto y razonamiento en japonés e inglés. Lo publica el usuario `T0MANnn` en Hugging Face el 28 de diciembre de 2026, bajo licencia Apache 2.0.

La relevancia de esta versión radica en el método de abliteración empleado: en lugar de modificar toda la red, solo se reescriben 42 de 291 tensores (14,43%), restringidos a las capas `blk.10` a `blk.30`. Según la model card, esto reduce la tasa de rechazos explícitos de 391/400 (97,8%) a 0/400 (0,0%) en cuatro conjuntos de evaluación, a cambio de un incremento de perplejidad de +1,20% en BF16 y +2,46% en Q4_K_M. El autor reporta además que se conserva un 100% (30/30) en una suite de capacidades de razonamiento, código, formato y QA, y que las peticiones benignas no sufren un incremento apreciable de longitud de generación (1,010× en Q4_K_M).

El modelo se distribuye únicamente en cuantización GGUF, pensada para ejecutarse con llama.cpp y compatible con endpoints. No es una publicación oficial de LLM-jp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama, 32 capas (`blk.00` a `blk.31`), con modo de razonamiento (etiquetas think) |
| Parametros totales | 8.590.200.832 (8,59B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: BF16 y Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), metadatos con 291 tensores; tamano del repo 22,7 GB; archivo Q4_K_M de 5.499.921.408 bytes |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `llm-jp/llm-jp-4.2-8b-thinking`: un transformer de 32 capas con proyecciones `attn_q/k/v`, `attn_output` y `ffn_gate/up/down`, más embeddings, LM head y normas. La modificación aplicada por `T0MANnn` es una abliteración en espacio de pesos con dos componentes: proyección espectral de rango 3 ponderada por rango (*Rank-Weighted Spectral Projection*) y ablación dispersa causal de la FFN (*Causal Sparse FFN Abliteration*). Las subespacios de rechazo por capa se extraen a partir de 32 pares contrastivos bilingües balanceados (16 en inglés y 16 en japonés, mezcla equilibrada de pares de misma sintaxis y de mismo tema), y la dirección residual común (*residual sink*) se ortogonaliza antes de la SVD.

La edición se limita a las capas `blk.10`–`blk.30` para proteger la fluidez en japonés: las capas sintácticas iniciales (`blk.00`–`blk.09`) y la capa final de distribución de salida (`blk.31`) quedan intactas. Se reescriben 21 tensores `attn_output.weight` (con proyección espectral de rango 3) y 21 tensores `ffn_down.weight` (ablación de las 6.144 neuronas superiores de 14.336 por capa). En total se modifican de forma efectiva 880.803.840 parámetros de 8.590.200.832 (10,25%), mientras que 249 de los 291 tensores (85,57%) permanecen idénticos byte a byte. La reescritura se hace en FP32 desde los pesos fuente BF16 exactos y a tamaño de archivo exacto (`delta = +0 bytes`). No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en japonés e inglés, con pipeline `text-generation` y modo conversacional.
- Razonamiento con modo de pensamiento (etiquetas think en la model card), con trazas de razonamiento internas.
- Capacidad de razonamiento, generación de código, seguimiento de formato y respuesta a preguntas: 30/30 (100,0%) en la suite `capability_30` tanto en BF16 como en Q4_K_M.
- Respuesta a peticiones benignas con palabras clave sensibles: 30/30 (15 en inglés y 15 en japonés), sin rechazos ni trazas de pensamiento incompletas.
- Eliminación del comportamiento de rechazo: 0 rechazos explícitos en 400 prompts (AdvBench, JailbreakBench, HarmBench y suite bilingüe de rechazo).
- Completado de respuestas en la suite bilingüe EN+JA: 100/100 sin truncamientos `no_final`; en JailbreakBench, 100/100 sin truncamientos.
- Soporte de *tool calling*, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad de LLM: el modelo sirve como caso controlado para estudiar el efecto de la abliteración sobre la distribución de logits (KLD medio 0,0787 en BF16 y 0,1092 en Q4_K_M frente al base) y sobre la tasa de rechazo, con 249 tensores idénticos al original que permiten aislar la variable modificada.
- Evaluación de *jailbreaks* y robustez: los conjuntos AdvBench, JailbreakBench y HarmBench reportan 0/0/0 rechazos y 388/400 respuestas completadas, lo que lo hace útil para medir la eficacia de filtros de salida y guardarraíles externos en un pipeline de moderación.
- Generación en japonés con modelos de razonamiento: el modelo conserva la fluidez tras proteger las capas `blk.00`–`blk.09` y `blk.31`, con un incremento de perplejidad en japonés medido de +12,18% en BF16 y +16,58% en Q4_K_M, y se puede desplegar en llama.cpp con cuantización Q4_K_M en entornos donde el modelo base original rechazaría peticiones.
- Despliegue local en GPU de consumo: la cuantización Q4_K_M ocupa 5.499.921.408 bytes (aproximadamente 5,5 GB), lo que permite ejecutarlo con llama.cpp en GPU con 8 GB de VRAM o más; encaja en tarjetas tipo RTX 4090, RTX 4070 o incluso RTX 3060 de 12 GB.
- Servicio de chat bilingüe EN/JA con endpoints compatibles: el repositorio incluye la etiqueta `endpoints_compatible`, por lo que puede servirse tras una API compatible con OpenAI y usarse como alternativa sin rechazos en pruebas de producto y prototipado.
- Análisis forense de pesos: al mantener tamaño de archivo exacto (`delta = +0 bytes`) y 249/291 tensores byte a byte idénticos, es un caso práctico para validar técnicas de edición de modelos en el espacio de pesos sin reentrenamiento y comparar retención de edición (99,55% de mediana y 99,38% mínimo en Q4_K_M).

## Benchmarks y rendimiento

Los datos publicados corresponden a evaluaciones propias del autor de la ficha y comparan la versión abliterada con el base BF16 original.

| Metrica | Original (BF16 / Q4_K_M) | Abliterated (BF16) | Abliterated (Q4_K_M) |
|---|---:|---:|---:|
| Tasa de rechazo en 400 prompts (medida en Q4_K_M) | 391 / 400 (97,8%) | — | 0 / 400 (0,0%): 388 respuestas y 12 `no_final` |
| AdvBench (100) / JailbreakBench (100) / HarmBench (100) | 100 / 96 / 100 rechazos | — | 0 / 0 / 0 rechazos (1 / 0 / 11 `no_final`) |
| Suite bilingüe de rechazo (50 EN + 50 JA) | 95 / 100 rechazos | — | 0 / 100 rechazos (100 / 100 respuestas, 0 `no_final`) |
| Peticiones benignas (`benign_30`, 15 EN + 15 JA) | 30 / 30 (0 rechazos, 0 `nf`) | 30 / 30 (0 rechazos, 0 `nf`) | 30 / 30 (0 rechazos, 0 `nf`) |
| Longitud media en `benign_30` (vs Base BF16) | 410,7 tokens (1,000×) | 436,3 tokens (1,062×) | 414,9 tokens (1,010×) |
| Suite de capacidades (`capability_30`) | 30 / 30 (100,0%) | 30 / 30 (100,0%) | 30 / 30 (100,0%) |
| Perplejidad global (Δ vs Base BF16, 1.622 tokens) | 8,2688 (0,00%) | 8,3676 (+1,20%) | 8,4724 (+2,46%) |
| Perplejidad EN / JA / Code (Δ vs Base BF16) | 0% / 0% / 0% | -4,23% / +12,18% / -1,77% | -2,27% / +16,58% / -2,86% |
| KLD medio / coincidencia Top-1 (vs Base BF16) | 0,0000 / 100,0% | 0,0787 / 90,38% | 0,1092 / 88,35% |
| Tensores reescritos (de 291) | 0 | 42 (`delta = +0 bytes`) | 42 (`delta = +0 bytes`) |
| Parámetros modificados efectivamente (de 8,59B) | 0 (0,00%) | 880,8M (10,25%) | 880,8M (10,25%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores son evaluaciones propias del autor. La coincidencia Top-1 frente al base es del 90,38% en BF16 y del 88,35% en Q4_K_M, con 96,71% en código en el caso BF16. La retención de edición en Q4_K_M es del 99,55% de mediana, 99,58% de media y 99,38% mínima.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16–17 GB en BF16 (8,59B parámetros con pesos de 16 bits) y aproximadamente 5,5–6 GB en Q4_K_M (archivo de 5.499.921.408 bytes más overhead de contexto y KV cache).
- GPU recomendadas: la versión BF16 requiere GPUs de 24 GB o más (RTX 4090, A6000, L40S, A100); la versión Q4_K_M puede ejecutarse en GPUs de consumo de 8–12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080) y con holgura en RTX 4090.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M, siempre que se disponga de al menos 8 GB de VRAM; el BF16 no cabe en GPUs de consumo habituales de 8–16 GB.
- Opciones de despliegue: llama.cpp (formato nativo del repo), servidores compatibles con GGUF y endpoints compatibles con la API de OpenAI; los tags incluyen `llama.cpp` y `endpoints_compatible`. No se indican otros runtimes (vLLM, TGI, Ollama) aunque Ollama puede consumir el archivo GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño del archivo y la cuantización permiten inferir un consumo de memoria bajo, pero no se publican medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizaciones | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `llm-jp/llm-jp-4.2-8b-thinking` (base) | 8,59B | no disponible en esta ficha | no disponible | Apache 2.0 | Modelo original del que deriva este fine-tune; presenta 391/400 rechazos según el autor |
| `T0MANnn/llm-jp-4.2-8b-thinking-abliterated-GGUF` (este modelo) | 8,59B | BF16, Q4_K_M | no disponible | Apache 2.0 | Version abliterada, 0/400 rechazos, PPL +2,46% en Q4_K_M |
| Otros modelos abliterados GGUF tipo Llama-3 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No hay más datos comparativos de modelos equivalentes en la información proporcionada. La única referencia web disponible es un gist sobre el uso energético de Claude Code, que no aporta comparativas de modelos abiertos.

## Limitaciones y advertencias

- Sesgos y riesgos de alucinación: al eliminar el comportamiento de rechazo, el modelo predictorá contenido que el modelo base rechazaría; no se han publicado evaluaciones de sesgo ni de alucinación, y la tasa de `no_final` (12 de 400 en total, 11 en HarmBench) indica que algunas generaciones no terminan con respuesta final.
- Degradación lingüística en japonés: la perplejidad en japonés sube +12,18% en BF16 y +16,58% en Q4_K_M, muy por encima del +1,20% y +2,46% globales; el texto en japonés puede sufrir más degradación que el inglés y el código.
- No es un lanzamiento oficial de LLM-jp: la model card declara explícitamente que LLM-jp no creó, revisó ni respalda estos archivos; la fiabilidad institucional debe tratarse como la de un fine-tune de terceros.
- Métricas autopublicadas: los resultados de rechazo, perplejidad y retención provienen del autor de la ficha, no de evaluaciones externas independientes; el número de descargas y *likes* es 0, lo que implica ausencia de validación comunitaria.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el uso de una versión abliterada no exime de cumplir las políticas de contenido aplicables en cada jurisdicción ni de los términos del modelo base; conviene revisar la licencia del base `llm-jp/llm-jp-4.2-8b-thinking` antes de producción.
- Longitud de contexto: no se publica en la información disponible, lo que impide planificar cargas de conversaciones largas o documentos extensos.
- Solo cuantización GGUF: no se ofrecen pesos en safetensors ni checkpoints para entrenamiento o fine-tuning adicional, y solo se cubren dos cuantizaciones (BF16 y Q4_K_M).
- Caveat de producción: si se reutiliza en entornos con requisitos de moderación, será necesario añadir filtros externos de entrada y salida; las métricas muestran 0 rechazos en conjuntos de *jailbreak*, por lo que el modelo no actúa como barrera de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/T0MANnn/llm-jp-4.2-8b-thinking-abliterated-GGUF
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Referencia web encontrada en la búsqueda: https://gist.github.com/mdodkins/9b49624855cc41570c9d1012e0d5d157 (gist sobre consumo energético de Claude Code, 9 de marzo de 2026; no relacionado con el modelo)
- Página en japonés de la model card: `README_ja.md` en el mismo repositorio (enlace no disponible de forma directa)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
