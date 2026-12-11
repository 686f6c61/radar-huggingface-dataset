# nokeepai/Qwen4-35B-A3B-Unbound-NVFP4

## Resumen

Qwen4-35B-A3B-Unbound-NVFP4 es una cuantización NVFP4 de precisión reducida del modelo Qwen4-35B-A3B-Unbound, un derivado de tipo "abliterated" (sin capa de rechazo) del Qwen4-35B-A3B original. Lo publica el colectivo nokeep labs bajo el identificador nokeepai, y está pensado para servir en GPUs Blackwell con vLLM o SGLang mediante el esquema oficial de NVIDIA ModelOpt. El paquete incluye visión, decodificación especulativa MTP nativa y un pipeline image-text-to-text, lo que lo convierte en un modelo multimodal de uso general.

La relevancia de esta variante concreta es de infraestructura: reproduce el layout exacto de ModelOpt 0.48.0 (FP4 E2M1 con escalas de bloque FP8 E4M3 y escalas tensoriales FP32) para que funcione como reemplazo directo en vLLM y SGLang sobre una sola GPU Blackwell de 32 GB o dos de 24 GB. Frente a los 106 GB del BF16 completo, el repo ocupa 121,2 GB en total (con los 46,88 GB del checkpoint NVFP4), de modo que el peso activo cabe en memoria de consumo alto.

El modelo conserva las capacidades del base sin recortes: contexto de hasta 1M tokens, visión, tool calling, modo de razonamiento con niveles de esfuerzo y decodificación especulativa MTP. La contrapartida es que, al ser "uncensored", no incorpora capa de seguridad, y su licencia Apache 2.0 permite uso comercial pero traslada al desplegador toda la responsabilidad sobre moderación y cumplimiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención, Gated DeltaNet lineal, hyper-connections y torre de visión; decodificador especulativo MTP nativo (1207) |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según denominación A3B; no verificado en la información disponible) |
| Longitud de contexto | Hasta 1M tokens (1.048.576); configuración de servicio recomendada de 131.072 |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas de bloque FP8 E4M3 y escalas tensoriales FP32); fallback Marlin W4A16/W4A8 en GPUs no Blackwell; existen variantes FP8, GGUF, MLX, Strata y Basalt |
| Idiomas soportados | No disponible (la model card menciona pureza en 18 idiomas, sin listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 empaquetado U8), esquema ModelOpt 0.48.0; 124.267 tensores en 11 shards |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos enrutados por capa, combinado con atención clásica y capas lineales Gated DeltaNet, además de hyper-connections y una torre visual (model.visual.*). La cuantización NVFP4 aplica FP4 E2M1 a las proyecciones gate_proj, up_proj y down_proj de los 256 expertos en las 40 capas, manteniendo en BF16 sin pérdida la atención, las capas DeltaNet, los expertos compartidos, la visión, los routers, las hyper-connections, los embeddings, el lm_head y el drafter MTP. La tabla PLE (n-gram) se conserva en FP8 y vLLM la mantiene en RAM del host.

El proceso de "abliteration" elimina la capa de rechazo del Qwen4-35B-A3B original; la model card indica que la versión v1.2 se post-entrena sobre v1.1 para afinar el modo de razonamiento effort=low, mejorar la coherencia espacial y narrativa multi-turno y la pureza multilingüe, y elevar la precisión en código y tool calling. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la integración del esquema ModelOpt listo para vLLM/SGLang con decodificación especulativa MTP y soporte de visión en el mismo checkpoint cuantizado.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento y niveles de esfuerzo (effort=low y superiores), con etiquetas think gestionadas por el parser qwen4.
- Generación de código y matemáticas: HumanEval del 96,95 % y BFCL del 95,0 % según la model card.
- Visión: pipeline image-text-to-text con torre visual conservada en BF16.
- Tool calling y function calling nativos, con parser qwen4 y auto-tool-choice en vLLM.
- Razonamiento agéntico multi-paso y decodificación especulativa MTP (2 tokens especulativos recomendados).
- Capacidades multilingües con pureza declarada en 18 idiomas y una tasa de fuga del 2,45 %.
- Rol y narrativa: RP-Bench R4 de 4,107 y EQ-Bench CW v3 de 2.456,88 Elo.
- Contexto largo de hasta 1M tokens para documentos extensos y conversaciones multi-turno.

## Casos de uso

- Atención al cliente automatizada: con 131.072 tokens de contexto configurados y prefix caching, el modelo mantiene historiales multi-turno largos y consulta sistemas internos mediante tool calling. Requiere una capa de moderación propia por su naturaleza sin censura.
- Generación de código en producción: su 96,95 % en HumanEval y el soporte de function calling permiten integrarlo en pipelines de CI/CD para revisión, parcheo y generación de tests, con el parser qwen4 para llamadas a herramientas.
- Asistentes de documentación técnica: el contexto de 1M tokens permite ingerir manuales completos y responder con citas, usando visión para diagramas y capturas incluidas en la documentación.
- Análisis de imágenes en flujos de trabajo: la torre visual permite extraer información de capturas, gráficos y formularios en pipelines de digitalización, combinando OCR implícito con razonamiento posterior.
- Agentes autónomos de navegación y automatización: el modo de razonamiento multi-paso y el tool calling lo hacen apto para orquestar APIs, con la decodificación MTP reduciendo la latencia en bucles agénticos.
- Creación de contenido narrativo y roleplay: sus puntuaciones en RP-Bench y EQ-Bench lo orientan a generación creativa multi-turno con coherencia espacial y narrativa, siempre con revisión editorial humana.
- Despliegue en estaciones de trabajo Blackwell: con 46,88 GB de checkpoint y una RTX 5090 o RTX PRO 6000 de 32 GB se puede servir localmente para prototipado e investigación sin depender de la nube.

## Benchmarks y rendimiento

Resultados declarados en la model card para la versión v1.2 (no verificados de forma independiente):

| Benchmark | Resultado v1.2 | Referencia |
|---|---|---|
| HumanEval | 96,95 % | v1.1: 96,34 % |
| BFCL | 95,0 % | no disponible |
| MMLU | 78,00 % | no disponible |
| GPQA Diamond | 84,34 % (v1.1) | no disponible |
| RP-Bench R4 | 4,107 | v1.1: 3,965 |
| R3 NSFW (Anatomía/Espacial) | 3,797 (4,237) | v1.1: +0,192 (+0,337) |
| EQ-Bench CW v3 | 2.456,88 Elo (#1/107) | AI Slop 5,80 (#1/108) |
| Pureza multilingüe (18 idiomas) | 2,45 % de fuga | reducción del 52 % |
| unboundBench v3 | 78 % (dato truncado en la información) | v1.0: 80,1 % |

No se han publicado resultados de benchmarks específicos de la versión NVFP4 frente al BF16 en la información disponible.

## Requisitos de hardware

- VRAM estimada: 46,88 GB de pesos NVFP4; el repo completo ocupa 121,2 GB en disco.
- GPU recomendadas: una sola GPU Blackwell de 32 GB (RTX 5090, RTX PRO 6000, B200) o dos GPUs de 24 GB con tensor-parallel-size 2.
- GPUs no Blackwell (Hopper/Ada): vLLM aplica automáticamente el fallback Marlin W4A16/W4A8, con mayor uso de memoria y menor rendimiento que NVFP4 nativo.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB; en 2×24 GB se requiere tensor parallel.
- Opciones de despliegue: vLLM y SGLang (esquema oficial ModelOpt); para otras plataformas existen las variantes GGUF (llama.cpp, LM Studio, Ollama), MLX (Apple Silicon) y Strata.
- Configuración recomendada: max-model-len 131072, max-num-seqs 128, prefix caching, kv-cache-dtype fp8 para menor huella y decodificación especulativa MTP con 2 tokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-NVFP4 (este) | 56,8B totales, 3B activos | 1M | NVFP4, FP8, GGUF, MLX, Strata, Basalt | Apache 2.0 | Hugging Face, 348 descargas |
| Qwen4-35B-A3B-Unbound (BF16) | 56,8B totales, 3B activos | 1M | BF16 (106 GB) | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | NVFP4 (esquema idéntico) | no disponible | Hugging Face |
| Qwen4-35B-A3B (stock) | 56,8B totales, 3B activos | 1M | BF16 y variantes | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la información disponible no incluye alternativas de otros fabricantes con características equiparables.

## Limitaciones y advertencias

- Modelo "abliterated" y sin censura: sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza y no reincorpora capa de seguridad; no debe desplegarse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de alucinación específicas.
- La cuantización NVFP4 puede degradar ligeramente la precisión frente al BF16; no hay comparativa publicada de esta variante frente al original.
- El rendimiento óptimo exige hardware Blackwell; en Hopper/Ada se usa el fallback Marlin con menor eficiencia.
- El listado de idiomas soportados no está disponible; la pureza declarada en 18 idiomas no especifica cuáles.
- Licencia Apache 2.0 permite uso comercial, pero el desplegador asume toda la responsabilidad legal y ética sobre el contenido generado.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- El dato de unboundBench v3 aparece truncado en la información disponible.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Variante Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variantes MLX: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit · https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit · https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- LoRA y kit de reproducción: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Referencia de esquema NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Página del autor: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
