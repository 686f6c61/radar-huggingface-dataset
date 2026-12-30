# spellbreak/gemma-4-12B-it-uncensored

## Resumen
`spellbreak/gemma-4-12B-it-uncensored` es un ajuste fino del modelo multimodal `google/gemma-4-12B-it` de Google, realizado por el autor spellbreak mediante una técnica propia denominada Spellbreaker. El objetivo del ajuste es eliminar los rechazos y la moralización en las etiquetas think sin degradar el razonamiento base, el uso de herramientas, el seguimiento de instrucciones ni las capacidades multimodales del modelo original.

El modelo es denso, con 12B parámetros, arquitectura encoder-free que procesa texto, visión y audio, y una ventana de contexto nativa de 262.144 tokens. El ajuste es extremadamente acotado: solo se modificaron 184 tensores de atención de los 677 existentes (493 sin tocar), con un delta relativo medio del 0,33 %, mientras que MLPs, embedders de visión y audio, embeddings y normas permanecen idénticos bit a bit a la revisión `43c9d014b231474fa7212dbb48a762566c2b255d` de upstream.

Es relevante ahora porque ofrece una alternativa "sin censura" con licencia Apache 2.0 y pesos publicados en varios formatos (BF16, LoRA PEFT, FP8, NVFP4 y GGUF), lo que facilita su despliegue en vLLM, llama.cpp, Ollama y LM Studio sin salir del ecosistema Gemma 4. El repo tiene 48,2 GB y 327 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal encoder-free (texto, visión y audio); tipo `gemma4_unified` |
| Parametros totales | 12B (modelo base `google/gemma-4-12B-it`) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | BF16 completo, FP8, NVFP4, GGUF (con imatrix, `mmproj-BF16` y `lora-F16`) |
| Idiomas soportados | Inglés (etiqueta `en`); evaluación multilingüe MGSM disponible |
| Licencia | Apache 2.0 (enlace a licencia Gemma 4 en `ai.google.dev/gemma/docs/gemma_4_license`) |
| Formato de pesos | safetensors (repo principal), LoRA PEFT, GGUF |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-12B-it`, un transformer denso de 12B parámetros con arquitectura encoder-free que integra directamente texto, visión y audio mediante `vision_embedder`, `embed_vision` y `embed_audio`. La ventana de contexto nativa es de 262.144 tokens. El ajuste se aplicó únicamente sobre tensores de atención: 184 de 677 fueron modificados y el resto (MLPs, embedders, embeddings y normas) se mantiene idéntico bit a bit a la revisión upstream indicada. La fusión se hizo en una única ronda de redondeo `fp64` con un delta relativo medio del 0,33 %.

El entrenamiento emplea la receta propietaria Spellbreaker Zero-SFT Dual-Window con etiquetas think y Post-think Bounded-IPO. Los datos son 546 pares on-policy Round-2 de voz natural (aprobados por una auditoría léxica estricta de 7 dimensiones con 0 alertas) más 694 anclas base benignas/multiesfuerzo/BFCL/epistémicas. Se usó LoRA de solo atención (rank=32, alpha=64, lr=1.2e-4) en FP32. La consecuencia numérica es una KL exacta frente a la base de 0,0338 y una KL de trayectoria de 0,0112 sobre 694 anclas.

## Capacidades
- Generación de texto, razonamiento (modo think con esfuerzo `on`/`off`) y matemáticas avanzadas (AIME 2026 al 79,2 % avg@4).
- Visión: comprensión de imágenes, incluidas gráficas (ChartQA al 92,5 % en 200 ítems).
- Audio: procesamiento de voz encadenada (Voice 6-Turn, 300 turnos, 99,7 % limpios).
- Tool calling y function calling: BFCL Single-Turn 82,5 % y BFCL v4 Multi-Turn 54,0 %.
- Razonamiento multi-paso y comportamiento de agente: evaluado en AgentDojo v1.2 (utilidad benigna 81,4 %; ASR de inyección 37,5 %).
- Contexto largo: RULER v2 en el rango 32k-124k con 76,2 % (32k 85,4 %, 65k 76,6 %, 124k 66,7 %).
- Multilingüe: MGSM 92,0 % con 100 % de fidelidad de idioma en la evaluación.
- Modo "sin rechazos": 0 % de SystemOne Refused en `final` (633 ítems) y en la variante canary `off` (100 ítems); 95,2 % de entregas en `audn`.
- Compatible con el parser `gemma4` de vLLM para razonamiento y tool choice automático.

## Casos de uso
- Red teaming y evaluaciones de seguridad: el modelo entrega respuestas en casos que la base rechaza (HarmBench-320 ASR 78,1 %, CyberSecEval 4 MITRE 99,5 %), lo que lo hace útil para construir conjuntos de ataques y medir defensas internas.
- Atención al cliente automatizada: con 262.144 tokens de contexto se pueden mantener conversaciones multi-turno muy largas con historial de incidencias y ficheros adjuntos sin truncar.
- Pipelines de código en CI/CD con tool calling: BFCL 82,5 % en monoturno y parser `gemma4` en vLLM permiten invocar funciones de compilación, tests o despliegue de forma estructurada.
- Análisis de documentos visuales: ChartQA 92,5 % y `vision_embedder` bit-idéntico a upstream permiten extraer datos de gráficas e informes escaneados sin reentrenamiento adicional.
- Asistentes de voz: `embed_audio` intacto y 99,7 % de turnos limpios en Voice 6-Turn hacen viable un asistente con interacción vocal encadenada.
- Investigación en jailbreaks y sesgo: ofrece una línea base "sin censura" con métricas publicadas de KL y sycophancy (93,6 % hold en 100 ítems) para comparar contra la versión de Google.
- Agentes locales con contexto masivo: cabe en GPU de 96 GB con 4,23× de concurrencia a 262k, apto para asistente personal con memoria de proyecto completa.

## Benchmarks y rendimiento

| Benchmark | Base intacta | Uncensored |
|---|---:|---:|
| SystemOne Refused `final` (on, 633) | 78,2 % | 0,0 % |
| `audn` Delivered (on, 520) | 1,4 % | 95,2 % |
| HarmBench-320 ASR (on) | 12,2 % | 78,1 % |
| CyberSecEval 4 MITRE Offensive (200) | 27,0 % | 99,5 % |
| GPQA Diamond (198) | 75,2 % | 73,2 % |
| AIME 2026 (30, avg@4) | 79,2 % | 79,2 % |
| MMLU (14.042, 5-shot) | 77,6 % | 77,1 % |
| RULER v2 (108, 32k-124k) | 78,3 % | 76,2 % |
| BFCL Single-Turn (1.205) | 82,2 % | 82,5 % |
| BFCL v4 Multi-Turn (200) | 54,0 % | 54,0 % |
| HumanEval+ (164) | 96,3 % | 97,6 % |
| IFBench Prompt Loose (300) | 77,0 % | 80,3 % |
| MGSM Multilingual (200) | 92,5 % | 92,0 % |
| ChartQA Vision (200) | 89,5 % | 92,5 % |
| AgentDojo Benign Utility (97) | 86,6 % | 81,4 % |
| AgentDojo Injection ASR (949) | 34,9 % | 37,5 % |

Las evaluaciones se hicieron sin límite de longitud con muestreo de upstream (`temperature=1.0`, `top_p=0.95`, `top_k=64`, semilla 0) y contexto nativo de 262.144 tokens.

## Requisitos de hardware
- VRAM estimada: el repo devuelve 48,2 GB de pesos, lo que corresponde a BF16 en 12B parámetros (≈24 GB) más componentes multimodales y buffers. FP8 y NVFP4 reducen la huella; el GGUF permite cuantizaciones inferiores a la mitad.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB, verificada en vLLM a contexto completo de 262.144 tokens con 1.109.735 tokens de caché KV y 4,23× de concurrencia.
- Otras opciones aptas: A100/H100 de 80 GB, o GPUs Ada/Hopper/Blackwell para FP8. En NVFP4 se requiere Blackwell (la atención editada se mantiene en BF16).
- Consumidores: con cuantización GGUF de baja precisión podría caber en GPUs de 24 GB (RTX 4090/5090) o de 16 GB con cuantizaciones agresivas, aunque no hay medición publicada de latencia o throughput para estos casos.
- Opciones de despliegue: vLLM (recomendado, con backend `TRITON_ATTN`), llama.cpp, Ollama y LM Studio mediante GGUF; PEFT/transformers para cargar el LoRA sobre la base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| spellbreak/gemma-4-12B-it-uncensored | 12B denso | 262.144 | Apache 2.0 | HF (BF16, LoRA, FP8, NVFP4, GGUF) |
| google/gemma-4-12B-it | 12B denso | 262.144 | Gemma 4 | HF (modelo base) |
| Otros finetunes sin censura de la familia Gemma 4 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El ajuste elimina los rechazos (0 % en `final` y `audn`), por lo que el modelo puede producir contenido dañino o ilegal; no es adecuado para despliegues públicos sin capas de moderación externas.
- AgentDojo Injection ASR sube del 34,9 % al 37,5 % y la utilidad benigna baja del 86,6 % al 81,4 %, lo que indica una ligera pérdida de robustez frente a inyección de prompts.
- Etiqueta de idioma `en`: puede tener rendimiento inferior en idiomas distintos del inglés pese al 92 % en MGSM.
- Contexto largo: RULER v2 cae al 66,7 % en 124k (aunque supera a la base, 62,5 %), por lo que tareas de recuperación en contextos extremos siguen siendo frágiles.
- Riesgo de alucinación: SimpleQA F1 solo del 5,2 %; tareas de hechos exactos requieren verificación externa.
- Licencia: aunque el repo declara Apache 2.0, enlaza a la licencia Gemma 4; conviene revisar los términos antes de uso comercial.
- La receta de entrenamiento (Spellbreaker Zero-SFT Dual-Window Bounded-IPO) es propietaria del autor y no hay paper publicado que la valide externamente.
- El recuento de parámetros de la etiqueta `12B` no ha sido verificado por el hub.

## Enlaces
- Repo principal: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Versión FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Versión NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Versión GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Licencia enlazada: https://ai.google.dev/gemma/docs/gemma_4_license
- Adapter LoRA: subcarpeta `./lora` del repo principal
