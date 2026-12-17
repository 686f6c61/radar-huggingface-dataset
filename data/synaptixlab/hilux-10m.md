# SynaptixLab/Hilux-10M

## Resumen

Hilux-10M es un modelo de lenguaje causal de 9,85 millones de parametros desarrollado por SynaptixLab, construido sobre una arquitectura decoder de estilo Llama propia denominada `MicroLlama`. Se ha entrenado desde cero con 2,2 mil millones de tokens sobre una mezcla de TinyStories, fineweb-edu y smollm-corpus, y esta pensado para inferencia local ultraligera, experimentacion arquitectonica y despliegue en dispositivos con recursos muy limitados.

A pesar de su escala reducida, incorpora componentes propios de los transformers modernos: Grouped-Query Attention con 8 cabezas de consulta y 2 de clave/valor, QK-Norm por cabeza, RoPE con theta 100.000, SwiGLU y embeddings atados. El modelo ocupa unos 19,7 MB en `float16` y tiene una ventana de contexto de 512 tokens, lo que lo situa en la categoria de tiny-LM para tareas acotadas y experimentacion, no para uso general de produccion.

Su relevancia actual radica en que permite reproducir y estudiar tecnicas de entrenamiento modernas (WSD, Z-loss, enmascaramiento causal a nivel de documento) en un presupuesto de computo minimo, ejecutable incluso en una GPU NVIDIA Tesla T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (`micro_llama`, `MicroLlamaForCausalLM`) con GQA, SwiGLU, RoPE y QK-Norm |
| Parametros totales | 9.853.376 (~9,85 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | No disponible (pesos publicados en `float16`) |
| Idiomas soportados | Ingles (segun la model card); no se detallan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`float16`) |

## Arquitectura y entrenamiento

Hilux-10M emplea un decoder causal de 11 capas con `hidden_size` de 256 y `intermediate_size` de 704 en las capas FFN SwiGLU. La atencion usa 8 cabezas de consulta de dimension 32 y 2 cabezas KV (ratio GQA 4:1), con normalizacion RMSNorm por cabeza sobre query y key (epsilon 1e-6). Las embeddings de entrada y la cabeza de salida estan atadas, y el vocabulario es de 8.192 tokens con un tokenizador BPE propio. El entrenamiento aplica enmascaramiento causal a nivel de documento en los limites de `<|endoftext|>` para evitar fugas de contexto entre secuencias empaquetadas.

El preentrenamiento cubre 2,20 mil millones de tokens en 33.569 pasos de optimizacion, con un tamano de lote efectivo de 65.536 tokens por paso (micro-lote 16, acumulacion de gradiente 8, longitud de secuencia 512). Se uso AdamW fusionado (beta1 0,9, beta2 0,95, epsilon 1e-8, weight decay 0,1) con un esquema Warmup-Stable-Decay: 3 % de warmup lineal, LR pico constante de 1,0e-3 y decaimiento coseno del 15 % hasta 1,0e-5. Como estabilizadores se aplicaron clipping de gradiente a 1,0, regularizacion Z-loss de 1e-4 y proyecciones residuales escaladas por profundidad. Todo el entrenamiento se realizo en una NVIDIA Tesla T4 en precision mixta FP16.

## Capacidades

- Generacion de texto autoregresiva en ingles con prompts cortos.
- Razonamiento basico y continuacion de historias simples, favorecido por el entrenamiento con TinyStories.
- Generacion de codigo muy limitada, sin garantias de correccion sintactica.
- Matematicas elementales de baja complejidad; sin capacidades avanzadas demostradas.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; la model card solo declara ingles.
- Sin modo de vision, audio ni etiquetas think.

## Casos de uso

- Experimentacion arquitectonica: sirve como banco de pruebas para validar cambios en GQA, QK-Norm o esquemas de LR con un coste de entrenamiento minimo en una T4.
- Educacion e investigacion: permite estudiar el ciclo completo de preentrenamiento de un LM (tokenizacion BPE, empaquetado con enmascaramiento por documento, WSD, Z-loss) en un solo fichero de 19,7 MB.
- Generacion de historias cortas: el entrenamiento con TinyStories lo hace adecuado para completar prompts narrativos simples en aplicaciones de demostracion o prototipos infantiles.
- Pruebas de pipelines de inferencia: util para validar integraciones con `transformers` con `trust_remote_code=True` antes de desplegar modelos mayores en el mismo stack.
- Despliegue en dispositivos edge: su huella de ~19,7 MB en FP16 permite ejecutarlo en entornos con memoria muy restringida donde otros modelos no caben, para tareas de completado muy acotadas.
- Filtrado o scoring ligero: puede emplearse como modelo de perplejidad para puntuar frases cortas en ingles y detectar texto anomalo en pipelines de datos, siempre que las secuencias no superen 512 tokens.
- Prototipado de tokenizadores: su vocabulario BPE de 8.192 tokens y su tokenizador propio permiten probar flujos de tokenizacion personalizados sin cargar modelos grandes.

## Benchmarks y rendimiento

La model card solo publica la progresion de perdida de validacion y perplejidad durante el entrenamiento. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Paso | Tokens vistos | Learning rate | Validation CE loss | Validation perplexity |
|---|---|---|---|---|
| 18.000 | 1,180 B | 1,00e-03 | 2,6493 | 14,14 |
| 19.000 | 1,245 B | 1,00e-03 | 2,6356 | 13,95 |
| 29.000 | 1,901 B | 9,79e-04 | 2,5864 | 13,28 |
| 33.000 | 2,163 B | 3,95e-05 | 2,5009 | 12,19 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 MB para los pesos en `float16`, mas overhead de activaciones y del runtime de PyTorch (tipicamente menos de 1 GB en total).
- GPU recomendadas: cualquier GPU con soporte FP16; el propio autor entreno en una NVIDIA Tesla T4. Tambien es viable en A100, H100, RTX 4090 o RTX 3090, aunque resultan sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via oficial. Al no haber pesos GGUF publicados, llama.cpp y Ollama requeririan conversion previa. vLLM y TGI no estan documentados para esta arquitectura personalizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hilux-10M | 9,85 M | 512 | Apache 2.0 | Hugging Face (`SynaptixLab/Hilux-10M`) |
| TinyLlama-1.1B | 1.100 M | 2.048 | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1.024 | MIT | Hugging Face |

Hilux-10M es entre uno y dos ordenes de magnitud menor que las alternativas listadas, por lo que su comparativa directa en rendimiento no es significativa. Su ventaja es la huella (19,7 MB) y la simplicidad de entrenamiento reproducible; sus desventajas son la ventana de contexto de 512 tokens, el vocabulario reducido de 8.192 tokens y la ausencia de benchmarks publicados. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con fineweb-edu y smollm-corpus es esperable que herede sesgos de esos corpus, pero no hay analisis publicado.
- Riesgo de alucinacion: alto en relacion con su escala; con 9,85 M de parametros la fidelidad factual es muy limitada.
- Limitaciones de contexto e idioma: ventana de 512 tokens y soporte declarado solo en ingles; el vocabulario de 8.192 tokens penaliza el rendimiento fuera de dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio del autor; conviene auditar `modeling_microllama.py` antes de desplegarlo en produccion.
- Caveat de produccion: no hay benchmarks estandar ni pesos cuantizados publicados; no se recomienda para tareas de generacion abierta en produccion ni para aplicaciones que requieran razonamiento, codigo o conocimiento factual.
- El repositorio tiene un tamano reportado de 0,0 GB y muy pocas descargas (1), lo que sugiere un proyecto reciente o experimental sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynaptixLab/Hilux-10M
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
