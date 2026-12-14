# Xylolabs/clairic-flash-NVFP4

## Resumen

clairic-flash-NVFP4 es una cuantización en formato NVFP4 (FP4 de 4 bits con escalas por grupos de 16 pesos) del modelo multimodal Cloudflare/clairic-flash, publicada por Xylolabs. El modelo base pertenece a la familia qwen3_5 según los tags de Hugging Face y está orientado a tareas image-text-to-text y generación de texto conversacional. Esta versión reduce el checkpoint a 9,4 GB en el repositorio, manteniendo los pesos de visión y el proyector en BF16.

La relevancia de esta ficha radica en que documenta una de las primeras distribuciones públicas de pesos NVFP4 para un modelo multimodal de la familia Qwen 3.5, con métricas de degradación explícitas frente al modelo BF16 original (KL y acuerdo top-1 sobre WikiText-2, chat y texto reservado). La cuantización fue realizada con OBS/GPTQ en grupos de 16 pesos y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

Es importante señalar que el paquete excluye el fichero `clair_head.safetensors` y el código `clairic_runtime` del autor original, y que la model card advierte de que la aceleración nativa W4A4 requiere hardware NVIDIA Blackwell. En Hopper se ejecuta con `HummingNvFp4LinearKernel` en modo weight-only FP4 con activaciones BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3_5 según tags; detalles no disponibles |
| Parametros totales | no disponible (el recuento del Hub no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de despliegue usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits) con grupos de 16 pesos; variantes W4A16 y W4A4; visión y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clairic-flash es un transformer multimodal de la familia qwen3_5 (según los tags del repositorio) que procesa entradas de imagen y texto y genera texto. No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento, el volumen de tokens ni si se aplicaron técnicas de RLHF o DPO. La model card del autor de la cuantización no reproduce esos detalles y remite a la model card upstream para consultarlos.

La innovación técnica de esta publicación es el proceso de cuantización: se aplica OBS/GPTQ con grupos de 16 pesos para producir pesos NVFP4, dejando los pesos de visión y el proyector en BF16. Se ofrecen dos configuraciones, W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4 simuladas con escalas de entrada calibradas). Según la model card, la aceleración nativa W4A4 requiere NVIDIA Blackwell; en Hopper se ejecuta con `HummingNvFp4LinearKernel` en modo weight-only. El paquete excluye el fichero `clair_head.safetensors` y el código `clairic_runtime` del modelo original, lo que condiciona su uso directo.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation).
- Procesamiento de imagen y texto combinados (image-text-to-text), con pesos de visión en BF16.
- Razonamiento y generación de código: capacidades heredadas del modelo base, no verificadas de forma independiente en esta cuantización.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible en la información proporcionada.
- Inferencia cuantizada NVFP4 con vLLM mediante `--quantization modelopt_fp4`.

## Casos de uso

- Despliegue de un modelo multimodal en GPUs Blackwell con aceleración W4A4: la cuantización NVFP4 está diseñada para aprovechar la aceleración FP4 nativa de esta generación, reduciendo el coste por token en inferencia de visión-lenguaje.
- Servicio conversacional con imágenes en producción: el modelo acepta entradas image-text-to-text y puede gestionar diálogos multi-turno; conviene fijar `--max-model-len` según la ventana real del modelo base, que no se documenta aquí.
- Prototipado en una sola GPU de 24 GB: con 9,4 GB de pesos, el checkpoint deja margen para caché KV y overhead del runtime, aunque el contexto máximo práctico depende del modelo base.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten comparar NVFP4 frente a Q4_K_M de llama.cpp (37/40 en ambas, con KL medio 0,024406 frente a 0,044530) para decidir el formato de despliegue.
- Investigación sobre degradación por cuantización en modelos multimodales: la separación entre W4A16 y W4A4 con métricas por dominio (WikiText-2, chat, texto reservado) facilita estudiar el impacto de cuantizar activaciones.
- Integración en pipelines de transformers: al estar en safetensors y con `library_name: transformers`, puede cargarse en flujos de experimentación que no usen vLLM, siempre que se resuelva la ausencia de `clair_head.safetensors` y `clairic_runtime`.

## Benchmarks y rendimiento

Datos publicados en la model card de la cuantización (no del modelo base):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 9,361 GB | 0,022408 | 93,79% | 0,020975 | 93,69% | 0,029835 | 93,00% | 0,024406 | 30/33 + 7/7 |
| Xylolabs NVFP4-W4A4 | 9,361 GB | 0,067649 | 88,81% | 0,058491 | 89,74% | 0,076382 | 88,33% | 0,067508 | 31/33 + 6/7 |

Comparación con llama.cpp Q4_K_M citada en la model card: W4A16 obtuvo 37/40 con KL medio 0,024406, frente a 37/40 y KL medio 0,044530 de Q4_K_M estándar. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 9,4 GB en disco; en inferencia hay que sumar caché KV, overhead del runtime y, en su caso, buffers de activaciones. Con contexto corto (1024 tokens) debería encajar en GPUs de 16-24 GB, pero no se dispone de mediciones oficiales de VRAM pico.
- GPU recomendadas: NVIDIA Blackwell para aceleración W4A4 nativa; NVIDIA Hopper (H100) validada con `HummingNvFp4LinearKernel` en modo weight-only FP4 con activaciones BF16.
- GPU de consumo: no confirmado. La ruta de consumo más plausible es llama.cpp con GGUF (la model card compara con Q4_K_M), pero esta publicación no incluye pesos GGUF.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4` (comando de ejemplo: `vllm serve Xylolabs/clairic-flash-NVFP4 --quantization modelopt_fp4 --max-model-len 1024 --max-num-batched-tokens 8192`); carga vía transformers con soporte ModelOpt.
- Latencia y throughput: no disponibles. La model card solo indica que el modelo generó texto coherente en dos prompts greedy, con 0 y 1 tokens coincidentes antes de divergir del BF16 respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clairic-flash-NVFP4 | no disponible | no disponible | NVFP4 (W4A16 y W4A4) | Apache 2.0 | Hugging Face, 59 descargas |
| Cloudflare/clairic-flash (base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| llama.cpp Q4_K_M del mismo base | no disponible | no disponible | Q4_K_M (GGUF) | Apache 2.0 | Referenciado en la model card |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoría (modelos multimodales de tamaño similar); la comparación se limita al modelo base y a la cuantización Q4_K_M citada por el autor.

## Limitaciones y advertencias

- El paquete excluye `clair_head.safetensors` y el código `clairic_runtime`, por lo que no es un reemplazo directo del checkpoint original: es necesario resolver esas dependencias para un uso completo.
- La aceleración nativa W4A4 solo está disponible en NVIDIA Blackwell; en Hopper se ejecuta en modo weight-only, con menor ganancia de rendimiento.
- Degradación medible frente a BF16: KL medio de 0,024406 en W4A16 y 0,067508 en W4A4, con caída de acuerdo top-1 de aproximadamente 93,5% a 88,9% en W4A4.
- En la validación con prompts greedy, la divergencia respecto a BF16 ocurrió de forma inmediata (0 y 1 tokens coincidentes), lo que sugiere que la fidelidad token a token no está garantizada aunque la calidad agregada se mantenga.
- Sesgos conocidos: no documentados en la información disponible; deben evaluarse sobre el modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no documentada; el ejemplo de despliegue limita a 1024 tokens, lo que no implica que sea el máximo del modelo.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones efectivas derivan de la revisión upstream fijada; conviene revisar los avisos incluidos en el repositorio.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Revisión upstream fijada: https://huggingface.co/Cloudflare/clairic-flash/tree/36ad68b999560f56b57ef16a22180f8cb83c6d77
- Model card upstream: https://huggingface.co/Cloudflare/clairic-flash/blob/36ad68b999560f56b57ef16a22180f8cb83c6d77/README.md
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/clairic-flash-NVFP4/blob/main/BENCHMARKS.md
