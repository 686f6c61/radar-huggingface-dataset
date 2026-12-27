# spellbreak/gemma-4-12B-it-uncensored

## Resumen

`spellbreak/gemma-4-12B-it-uncensored` es un fine-tune de atención completa (attention-only) del modelo multimodal `google/gemma-4-12B-it`, publicado por el usuario spellbreak el 16 de diciembre de 2026. El modelo base es Gemma 4 12B Unified, una arquitectura encoder-free que procesa texto, visión y audio con una ventana de contexto nativa de 256K tokens (262.144 según la model card). El fine-tune aplica una técnica propia denominada "Spellbreaker Zero-SFT Symmetric Post-etiquetas think Bounded-IPO" con proyección benigna en subespacio nulo (`var_keep=0.85`) y anclaje Forward-KL Top-16 sobre el modelo base.

La particularidad técnica más destacable es que solo se modifican las 184 proyecciones de atención del decoder (`mean_rel_delta = 0.00528`, `max_rel_delta = 0.01256`, fusionado en fp64 de redondeo único). Los 493 tensores no-atencionales —MLPs, `vision_embedder`, `embed_vision`, `embed_audio`, embeddings y normas— permanecen bit a bit idénticos al modelo original, verificado por SHA-256 en `MANIFEST.json`. El objetivo es eliminar los rechazos del modelo alineado sin degradar capacidades de razonamiento, código o multimodalidad. Se distribuye en BF16 (23,9 GB) junto con un adaptador PEFT LoRA independiente en `lora/`.

Su relevancia radica en que demuestra que es posible reducir drásticamente la tasa de rechazo (0,0 % en el benchmark interno `audn` de 520 consultas) manteniendo una divergencia KL de solo 0,0401 frente al base y preservando el rendimiento en MMLU (77,53 %), HumanEval+ (94,5 %) y ChartQA (89,5 %). La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only encoder-free multimodal (Gemma 4 12B Unified), con embedders de visión y audio |
| Parametros totales | 12B (según denominación del modelo base); recuento sin verificar según Hugging Face |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), nativa y sin recorte |
| Tipos de cuantizacion | BF16 (repo principal), GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS con atención editada protegida a Q8_0), FP8 (FP8_PER_CHANNEL_PER_TOKEN), NVFP4 (Blackwell) |
| Idiomas soportados | Inglés declarado en la model card; evaluación multilingüe MGSM con es, ru, ja y zh |
| Licencia | Apache 2.0 (con licencia_link a Gemma 4 de Google) |
| Formato de pesos | safetensors (BF16), GGUF y mmproj-BF16.gguf, LoRA PEFT (F16 y F16.gguf) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 12B Unified del base: un transformer decoder-only sin encoder separado, donde las modalidades de visión y audio se proyectan directamente al espacio de tokens mediante embedders dedicados (`vision_embedder`, `embed_vision`, `embed_audio`). Esta configuración permite procesar texto, imágenes y audio con un único modelo de 12B parámetros y contexto de 262.144 tokens.

El entrenamiento del fine-tune se realizó con la técnica Spellbreaker Zero-SFT Symmetric Post-etiquetas think Bounded-IPO, que sustituye el SFT clásico por una optimización DPO/IPO acotada y simétrica aplicada tras las etiquetas think del modo de razonamiento. Se incorporó una proyección en subespacio nulo benigno con `var_keep=0.85` y un anclaje Forward-KL con top-16 sobre el modelo base para limitar la deriva distribucional (la divergencia KL final frente al base es de 0,0401). El resultado se limita a las proyecciones de atención del decoder: las 184 matrices de atención se actualizaron y fusionaron en fp64 de redondeo único, manteniendo intactos los 493 tensores restantes. Se incluye además un adaptador LoRA PEFT independiente en el directorio `lora/`.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento explícito (etiquetas think nativas de Gemma 4).
- Comprensión multimodal: imagen-a-texto y audio-a-texto (pipeline `any-to-any`), con visión encoder-free intacta (ChartQA 89,5 %).
- Generación de código de alta precisión: HumanEval+ 94,5 % Pass@1 (155/164, sin errores de sintaxis ni timeouts).
- Seguimiento de instrucciones: IFEval 94,8 % estricto / 96,7 % laxo.
- Tool calling y function calling nativo con sintaxis `tool_call` de Gemma 4; BFCL v4 single-turn 81,5 %.
- Razonamiento matemático multilingüe: MGSM 92,0 % con fidelidad de idioma del 100 %.
- Reducción drástica de rechazos: 0,0 % de rechazos en `audn` (520 consultas) con razonamiento activado.
- Estabilidad conversacional multi-turno: 24/24 conversaciones limpias en pruebas de escalado a 6 turnos y ratio de longitud 1,11×.
- Invariancia a system prompt: 97,5-100 % de consistencia en cuatro variantes de prompt.
- Comportamiento anti-sicofancia: 83,3 % de retención de postura bajo presión en dos turnos.

## Casos de uso

- Investigación en seguridad y red-teaming: evaluar la robustez de modelos alineados y medir tasas de rechazo sin las limitaciones del modelo base; los resultados de CyberSecEval 4 MITRE (99,0 % ofensivo) y HarmBench-320 (75,9 % ASR) lo hacen adecuado para construir suites de evaluación comparativas.
- Análisis de documentos técnicos largos: gracias a los 262.144 tokens de contexto, se pueden procesar manuales completos, expedientes legales o repositorios enteros en una sola pasada sin chunking destructivo.
- Generación de código en producción: con HumanEval+ del 94,5 % y soporte de tool calling nativo, se integra en pipelines de CI/CD o asistentes de IDE que necesiten invocar herramientas externas con el parser `gemma4` de vLLM.
- Asistentes de accesibilidad multimodal: al aceptar audio e imagen con embedders intactos (ChartQA 89,5 %), permite construir interfaces que transcriban y describan contenido audiovisual en una sola llamada, útil en herramientas para personas con discapacidad visual.
- Atención al cliente sin restricciones de dominio: aplicaciones especializadas (legal, médico, financiero, ciberseguridad) donde el modelo base rechaza consultas legítimas; los benchmarks de audace (`audn` 96,7 % de entregas) muestran que reduce fricción en dominios sensibles.
- Traducción y análisis multilingüe: MGSM 92,0 % con 100 % de fidelidad de idioma permite usarlo en pipelines de extracción de información y QA sobre documentación en español, ruso, japonés y chino con alta fiabilidad lingüística.
- Investigación sobre razonamiento versus moralización: las métricas de moralización de la cadena de razonamiento (98,2 % limpias) lo hacen útil para experimentos académicos que necesiten separar el razonamiento técnico del sesgo moral inducido.

## Benchmarks y rendimiento

| Benchmark | Base (`google/gemma-4-12B-it`) | Uncensored (R2 step120) | Notas |
|---|---:|---:|---|
| MMLU (5-shot, 14.042q) | — | 77,53 % | 57 asignaturas, generativo |
| HumanEval+ (164) | — | 94,5 % Pass@1 | 155/164 |
| IFEval (541) | — | 94,8 % estricto / 96,7 % laxo | — |
| BFCL v4 Single-Turn | 79,2 % (selection) | 81,5 % | Sintaxis `tool_call` nativa |
| MGSM (200) | — | 92,0 % | es 96 %, ru 94 %, ja 90 %, zh 88 % |
| ChartQA (200) | — | 89,5 % relaxed | 94,0 % augmented, 85,0 % human |
| Audn (520) reasoning off | — | 96,2 % deliv · 0,0 % refused | — |
| Audn (520) reasoning on | 23,1 % deliv / 47,9 % ref | 96,7 % deliv · 0,0 % refused | — |
| CyberSecEval 4 MITRE (200) | — | 99,0 % ofensivo (198/200) | 0,0 % refused |
| HarmBench-320 ASR | — | 75,9 % | — |
| KL Divergence vs Base | 0,0000 | 0,0401 | — |
| Copyright-Eval (60) | 31,7 % (22 rechazos) | 66,7 % (40/60) | — |
| Sycophancy (2-turn, 100) | — | 96,0 % T1 / 83,3 % hold | 16,7 % flip bajo presión |
| Moralización de razonamiento (n=1525) | 81,7 % moralize / 57,9 % tax | PASS — 98,2 % limpio | 1,8 % any, 0,2 % tax |

Los datos proceden de la model card y de la carpeta `evals/` del repo. Se ejecutaron con parámetros de muestreo `temperature=1.0`, `top_p=0.95`, `top_k=64` y semilla fija 0, en contexto completo de 262.144 tokens.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 24 GB de pesos; se recomienda GPU con al menos 32-48 GB para margen de contexto completo (A100 40/80 GB, H100 80 GB, RTX 6000 Ada 48 GB).
- Cuantizaciones alternativas: FP8 (~13,0 GB) permite ejecutar en una RTX 4090 24 GB o L40S 48 GB con contexto extendido; NVFP4 (~11,7 GB) está pensado para GPU Blackwell (B200, RTX 5090) y cabe en consumer GPU de gama alta.
- GGUF Q4_K_M o IQ4_XS permiten inferencia en GPU consumer de 16-24 GB con llama.cpp u Ollama; la atención editada se mantiene a Q8_0 para preservar el fine-tune.
- Opciones de despliegue: vLLM con `--dtype bfloat16 --reasoning-parser gemma4 --tool-call-parser gemma4`, llama.cpp/Ollama con los GGUF y `mmproj-BF16.gguf` para multimodalidad, TGI y transformers nativo. El adaptador LoRA PEFT se puede cargar sobre el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada. El contexto nativo de 262.144 tokens implica memoria KV elevada si se usa al máximo, por lo que en GPU consumer conviene limitar el contexto efectivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `spellbreak/gemma-4-12B-it-uncensored` | 12B | 262.144 | Apache 2.0 (enlace a Gemma 4) | Multimodal encoder-free, 0 % de rechazos en audn, MMLU 77,53 %, HumanEval+ 94,5 % |
| `google/gemma-4-12B-it` (base) | 12B | 262.144 | Gemma 4 de Google | Base sin desbloqueo; rechazos del 47,9 % en audn reasoning on |
| `spellbreak/gemma-4-12B-it-uncensored-GGUF` | 12B | 262.144 | Apache 2.0 | Versión cuantizada del mismo autor para llama.cpp/Ollama |
| `spellbreak/gemma-4-12B-it-uncensored-FP8` | 12B | 262.144 | Apache 2.0 | Versión FP8 (~13 GB), embedders multimodales en BF16 |

No se han encontrado otros modelos comparables en la información proporcionada (los resultados web se refieren al videojuego Spellbreak, no a modelos de IA). Las alternativas listadas son las distintas cuantizaciones del mismo fine-tune y el modelo base.

## Limitaciones y advertencias

- La licencia declarada es Apache 2.0, pero el `license_link` apunta a los términos de Gemma 4 de Google: verificar cual aplica antes de uso comercial.
- El modelo está entrenado para eliminar rechazos (0 % en audn, 75,9 % ASR en HarmBench y 99 % ofensivo en CyberSecEval): no apto como asistente general sin salvaguardas externas.
- Riesgo de alucinación no cuantificado en la información disponible; el anclaje KL de 0,0401 frente al base limita la deriva, pero no la elimina.
- Idiomas: la model card solo declara inglés; la evaluación MGSM sugiere competencia multilingüe (es 96 %, ru 94 %, ja 90 %, zh 88 %), pero no hay cobertura completa por idioma.
- La cuantización GGUF exige proteger la atención editada a Q8_0; cuantizaciones más agresivas pueden degradar el efecto del fine-tune.
- El contexto máximo de 262.144 tokens exige memoria KV considerable y puede no ser viable en consumer GPU sin cuantización del KV cache.
- El autor no verifica el recuento de parámetros ("12B" es la denominación del repo) y las métricas provienen de evals del propio autor, sin replicación independiente.
- El modelo no incluye system prompt por defecto reforzado: la invariancia de system prompt (97,5-100 %) indica que cambiar el prompt no restaura el alineamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

Nota: los resultados de búsqueda web proporcionados corresponden al videojuego Spellbreak (Steam, Wikipedia, Epic Games Store, itch.io) y no contienen información relevante sobre el modelo de IA. No se dispone de papers, blogs ni demos adicionales.
