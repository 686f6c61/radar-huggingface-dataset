# SLM-Records/GODELEV__Archaea-74M

## Resumen
Archaea-74M es un modelo de lenguaje causal de tipo decoder-only con aproximadamente 74 millones de parametros, entrenado desde cero por SLM-Records (identificador en el Hub: GODELEV) sobre el corpus GODELEV/BetterDataset-2M. Sigue una arquitectura estilo LLaMA con Grouped Query Attention (GQA), tokenizador GPT-2 y una ventana de contexto de 1024 tokens.

Es un checkpoint intermedio de una tirada de preentrenamiento planificada de 1.6 mil millones de tokens: se han consumido unos 1.23 mil millones (77 % del total, 18.800 de 25.000 pasos), con perdida final de 2.9488 y perplejidad final de 19.08 (mejor perplejidad registrada: 16.56). Su relevancia es acotada: sirve como referencia de modelos pequenos entrenados desde cero, como base para experimentos de scaling o fine-tuning, y como ejemplo reproducible de entrenamiento de un LM de escala decenas de millones de parametros en BF16.

No es un modelo instruido ni alineado: la model card muestra generaciones de continuacion con repeticiones, deriva tematica y razonamiento factual inconsistente, propias de un base model de este tamano con menos de 1.3B tokens vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA con Grouped Query Attention (GQA) |
| Parametros totales | 74.016.256 (aprox. 74 millones) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (el autor solo documenta pesos en BF16 y carga en float16/float32; no se publican versiones cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos en BF16; repo de 0.3 GB) |

Otros datos de configuracion: hidden size 512, intermediate size 1408, 8 capas, 8 cabezas de atencion, 2 KV heads (ratio GQA 4:1), activacion SiLU, normalizacion RMSNorm, tokenizador GPT-2.

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only de 8 capas con hidden size 512, feed-forward de 1408 y atencion con 8 cabezas de consulta y 2 cabezas de clave-valor, lo que reduce el uso de memoria de la KV-cache en un factor 4 respecto a atencion multi-cabeza clasica. Usa RMSNorm y activacion SiLU, y un tokenizador GPT-2, lo que limita la eficiencia del vocabulario para texto tecnico y no ingles.

El preentrenamiento se hizo sobre GODELEV/BetterDataset-2M, un corpus multisource de aproximadamente 1.6B tokens que mezcla texto web general, contenido conversacional, material de conocimiento, contenido educativo, ejemplos tipo instruccion y texto tecnico y de programacion. Optimizacion con AdamW, scheduler OneCycleLR, learning rate pico 6e-4, weight decay 0.1, gradient clipping 1.0, longitud de secuencia 1024, batch efectivo 64 y precision BF16. El entrenamiento se detuvo en 18.800 de 25.000 pasos planificados (1.23B de 1.6B tokens, 77 %), con perdida inicial 10.9223, perdida final 2.9488 y mejor perdida 2.8071. No se documenta RLHF, DPO ni ninguna fase de alineacion posterior.

## Capacidades
- Generacion de texto por continuacion de prompt en ingles; el uso previsto es la completacion libre, no la instruccion.
- Capacidades basicas de modelado del lenguaje: coherencia local, prediccion de la siguiente palabra y estructura gramatical simple (BLiMP 74.91 %).
- Razonamiento de sentido comun muy limitado: PIQA 58.54 %, HellaSwag 27.31 %, WinoGrande 51.54 %.
- Conocimiento general bajo: MMLU 25.07 %, ARC-Challenge 22.70 %, OpenBookQA 26.00 %.
- No soporta de forma documentada tool calling, function calling, agentes ni razonamiento multi-paso.
- No hay modo de razonamiento explicito ni etiquetas think.
- No tiene vision, audio ni otras modalidades.
- Multilingue: no; solo ingles.
- No es un modelo de chat: no hay plantilla de prompt conversacional publicada en la informacion disponible.

## Casos de uso
- Experimentos de scaling y curriculum de preentrenamiento: util como punto de referencia de un modelo de 74M entrenado con 1.23B tokens para medir perplejidad y perdida en condiciones controladas (perplejidad final 19.08).
- Base para fine-tuning de dominio: partir de un checkpoint ya entrenado en 1.23B tokens reduce el coste frente a entrenar desde cero; su tamano de 74M permite ajustes completos o LoRA en una sola GPU de gama media.
- Prototipado de pipelines de generacion de texto en ingles: sirve para validar infraestructura (tokenizacion GPT-2, carga con Transformers, despliegue con servidores de inferencia) antes de pasar a modelos mayores.
- Investigacion en eficiencia de atencion: la configuracion GQA 4:1 (8 cabezas de consulta, 2 KV) frente a MHA es un caso de estudio reproducible para medir ahorro de memoria de KV-cache con 74M parametros.
- Evaluacion comparativa de tokenizadores: al usar el tokenizador GPT-2, permite comparar directamente con modelos que emplean el mismo vocabulario y aislar el efecto de la arquitectura.
- Docencia y trabajo de laboratorio: un modelo de 0.3 GB en el repo y de 74M parametros cabe en CPU y en cualquier GPU consumer, lo que simplifica las practicas de entrenamiento e inferencia.
- Analisis de sesgos en corpus web/conversacionales: dado que BetterDataset-2M mezcla fuentes web, conversacionales y educativas, el modelo puede usarse para estudiar que tipo de contenido domina en las continuaciones generadas.

## Benchmarks y rendimiento
Resultados publicados por el autor con EleutherAI LM Evaluation Harness, en configuracion 0-shot:

| Benchmark | Metrica | Resultado |
|---|---|---|
| HellaSwag | acc_norm | 27.31 % |
| PIQA | acc_norm | 58.54 % |
| WinoGrande | acc | 51.54 % |
| BoolQ | acc | 56.33 % |
| ARC-Easy | acc_norm | 39.06 % |
| ARC-Challenge | acc_norm | 22.70 % |
| OpenBookQA | acc_norm | 26.00 % |
| CommonsenseQA | acc | 19.66 % |
| LAMBADA | acc | 18.01 % |
| BLiMP | acc | 74.91 % |
| MMLU | acc | 25.07 % |
| SciQ | acc_norm | 57.70 % |
| COPA | acc | 61.00 % |
| RACE | acc | 24.78 % |
| SWAG | acc_norm | 41.98 % |
| TruthfulQA MC2 | acc | 46.46 % |
| WikiText-2 | Word Perplexity | 68.06 |

Tareas no ejecutadas segun el autor: SocialIQA (incompatibilidad de carga del dataset) y benchmarks aritmeticos (cambio de identificador de tarea en versiones recientes de lm-eval). No se proporcionan comparaciones con otros modelos en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: con 74M parametros en BF16/FP16 son aproximadamente 0.15 GB de pesos mas overhead de contexto (KV-cache con 2 KV heads y 1024 tokens es pequena); con cuantizacion a 8 bits o 4 bits, aunque no hay pesos cuantizados publicados, cabria en menos de 0.1 GB de pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente y sobrada; no requiere A100, H100, L40S ni similares. Incluso una GTX 1660 o una iGPU con suficiente memoria es viable.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU con memoria RAM convencional.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` (ruta oficial documentada); llama.cpp u Ollama requeririan conversion previa a GGUF porque el repo solo publica safetensors; vLLM y TGI son compatibles teoricamente por la arquitectura LLaMA-like, aunque no hay configuracion publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Archaea-74M | 74M | 1024 | MIT | Entrenado desde cero en 1.23B tokens de BetterDataset-2M; solo ingles; base model sin instruccion |
| GPT-2 small | 124M | 1024 | MIT | Base model de referencia en ingles con tokenizador GPT-2; muy usado en experimentos de escala |
| Pythia-70M | 70M | 2048 | Apache 2.0 | Modelo de investigacion con checkpoints intermedios publicados y dataset de entrenamiento documentado |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Escala superior; no es comparable directamente en tamano pero si como base de preentrenamiento pequeno |

No hay datos de benchmarks de los modelos comparados en la informacion proporcionada, por lo que no se incluye una comparacion numerica de rendimiento.

## Limitaciones y advertencias
- Sesgos conocidos: entrenado solo con texto en ingles, mezcla de web, conversacional y educativo, sin filtrado documentado; es esperable sesgo de dominio y linguo-cultural hacia contenido angloparlante.
- Riesgo alto de alucinacion y de incoherencia: la propia model card muestra continuaciones con repeticiones, deriva tematica y razonamiento factual inconsistente; MMLU 25.07 % y HellaSwag 27.31 % confirman un conocimiento muy limitado.
- Contexto limitado a 1024 tokens: no apto para tareas que requieran documentos largos.
- Solo ingles: no usar para generacion en castellano u otros idiomas.
- Licencia MIT: permisiva, permite uso comercial y modificacion sin restricciones adicionales, siempre que se conserve el aviso de copyright. No hay clausulas de uso aceptable publicadas.
- Es un base model sin alineacion: no es adecuado para atencion al cliente, asistentes ni ningun uso en produccion orientado a usuario final sin fine-tuning y filtros externos.
- Checkpoint incompleto: solo cubre el 77 % del calendario planificado (1.23B de 1.6B tokens) y su mejor perdida (2.8071) es anterior a la final (2.9488), lo que sugiere que el modelo final publicado no es el mejor checkpoint disponible.
- No hay plantilla de chat ni instrucciones de prompting; no soporta tool calling.
- Las tareas SocialIQA y aritmetica no fueron evaluadas, por lo que su rendimiento en esas areas es desconocido.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/GODELEV__Archaea-74M
- Repositorio referenciado en la model card: https://huggingface.co/GODELEV/Archaea-74M
- Dataset de entrenamiento: https://huggingface.co/datasets/GODELEV/BetterDataset-2M
- Vista de arquitectura (hfviewer): https://hfviewer.com/GODELEV/Archaea-74M
