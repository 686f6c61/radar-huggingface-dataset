# pratikgx/cellgemma-e4b-MLX-8bit

## Resumen

CellGemma E4B (MLX 8-bit) es una conversión cuantizada del modelo google/cellgemma-e4b de Google DeepMind, adaptada para ejecutarse en Apple Silicon mediante la librería mlx-lm. No es un modelo conversacional: recibe como entrada una célula basal (los 1.000 genes más expresados) más una perturbación experimental y genera una lista ordenada de genes residuales en formato `+GENE` / `-GENE`. Los ExpressionDecoders específicos de cada dataset, disponibles en el repositorio del modelo base, traducen esa lista a valores de expresión y log-fold change.

La conversión la firma Pratik Gandhi (usuario pratikgx) y se publicó el 1 de diciembre de 2026. El modelo base cuenta con 7.730.531.328 parámetros y esta versión ocupa 11,04 GB en disco, con un promedio de 12,226 bits por peso (los embeddings y las capas PLE se mantienen en bf16). La licencia es Apache 2.0, heredada del modelo original.

Su relevancia radica en que permite ejecutar un modelo de biología computacional de casi 8.000 millones de parámetros en un Mac mini con 64 GB de memoria unificada, con una velocidad de decodificación de 37-39 tok/s frente a los 19-20 tok/s de la versión bf16 en transformers, y con una concordancia de ranking muy alta en las posiciones altas de la lista génica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 (gemma4_text) con capas PLE (per-layer embedding) y ScaledLinear |
| Parametros totales | 7.730.531.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64; embeddings, PLE y layer norms en bf16 |
| Idiomas soportados | no disponible (modelo especializado en biología, no conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Bits medios por peso | 12,226 |
| Tamano en disco | 11,04 GB |
| Libreria | mlx-lm 0.32.2 (mlx / mlx-metal 0.32.4) |

## Arquitectura y entrenamiento

El modelo base es un transformer Gemma 4 de 7.700 millones de parámetros con una arquitectura específica para el dominio biológico que incorpora capas de per-layer embedding (PLE) y capas ScaledLinear. La conversión a MLX 8-bit aplica cuantización affine de 8 bits con group size 64 únicamente a las proyecciones de atención y MLP, mientras que mantiene en bf16 los embeddings de tokens, las lineales PLE, las layer norms y el router.proj. Esta decisión se debe a que, según el autor, cuantizar las capas PLE y ScaledLinear de Gemma 4 ha producido resultados degenerados en algunas conversiones comunitarias.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo está diseñado para una tarea muy concreta: dado un perfil de expresión génica basal y una perturbación, predecir el perfil de expresión residual. La conversión se realizó directamente desde los pesos oficiales de google/cellgemma-e4b, no desde una cuantización de terceros.

## Capacidades

- Predicción de respuesta transcripcional a perturbaciones: genera listas ordenadas de genes con signo (`+GENE` / `-GENE`) a partir de una célula basal y una perturbación.
- Modelado de expresión génica en dominios como K562 (línea celular de leucemia mieloide crónica) y tratamientos farmacológicos como Panobinostat.
- Generación de listas de hasta 8.192 tokens, lo que permite cubrir pantallas virtuales completas.
- Integración con ExpressionDecoders específicos por dataset para obtener valores de expresión y log-fold change.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo conversacional ni multilingüe en el sentido habitual.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Detección virtual de dianas terapéuticas: dado un perfil basal de una línea celular y una perturbación genética (por ejemplo, knockdown de MYC), el modelo genera la lista de genes cuya expresión cambia, lo que permite priorizar candidatos para validación experimental.
- Análisis de respuesta farmacológica in silico: con un perfil celular basal y un compuesto (por ejemplo, Panobinostat 0,5 uM), el modelo predice el perfil de expresión residual y ayuda a formular hipótesis sobre mecanismos de acción antes de realizar ensayos de laboratorio.
- Priorización de experimentos de CRISPR: el modelo puede estimar el efecto transcripcional de un knockdown antes de ejecutar la pantalla, reduciendo el número de condiciones a testar en el laboratorio.
- Reposicionamiento de fármacos: comparando las listas génicas generadas para distintos compuestos con firmas de expresión conocidas, se pueden identificar mecanismos compartidos o efectos off-target.
- Generación de datos sintéticos para aumento de datasets: las listas predichas pueden servir como datos aumentados para entrenar modelos secundarios de clasificación o regresión de expresión.
- Investigación en biología de sistemas: el modelo permite explorar cómo distintas perturbaciones afectan a redes de coexpresión, generando hipótesis sobre relaciones reguladoras.
- Ejecución local en portátiles o estaciones de trabajo Apple Silicon para investigadores que no tienen acceso a GPUs de datacenter, gracias a su formato MLX 8-bit y a su tamaño de 11 GB.

## Benchmarks y rendimiento

Rendimiento medido en un Mac mini M5 Pro de 64 GB, decodificación greedy, `max_new_tokens=8192`, mediana de 3 ejecuciones:

| Metrica | transformers bf16 | MLX 8-bit |
|---|---:|---:|
| Tiempo de carga | 8,97 s | 2,33 s |
| Memoria en pesos | 14,4 GB | 11,00 GB en carga, 12,7 GB pico |
| Tahoe prefill / decode | 2.138 tok/s, 19,0 tok/s | 3.999 tok/s, 37,7 tok/s |
| Tahoe tiempo al primer token / pantalla | 1,93 s, 433 s (tope 8.192) | 1,06 s, 218 s (tope 8.192) |
| K562 prefill / decode | 2.147 tok/s, 20,6 tok/s | 4.037 tok/s, 39,4 tok/s |
| K562 tiempo al primer token / pantalla | 2,09 s, 83 s (1.668 tokens) | 1,11 s, 51 s (1.971 tokens) |

Concordancia de la lista génica frente a bf16 greedy:

| Metrica | Tahoe Panobinostat | K562 MYC knockdown |
|---|---:|---:|
| Solapamiento top 10 up | 9/10 (90%) | 10/10 exacto |
| Solapamiento top 10 down | 10/10 (100%) | 10/10 exacto |
| Solapamiento top 50 up | 50/50 (100%) | 40/50 (80%) |
| Solapamiento top 50 down | 49/50 (98%) | 29/50 (58%) |
| Concordancia de signo (genes compartidos) | 100% (3.297 genes) | 99,8% (657 genes) |
| Spearman (rangos con signo) | 0,948 | 0,914 |
| Pearson LFC (ExpressionDecoder) | 0,88 | 0,76 |
| Concordancia de signo en genes no nulos | 95,1% | 98,6% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,00 GB en carga y 12,7 GB de pico en MLX 8-bit; 14,4 GB para los pesos bf16 en transformers.
- Hardware recomendado: Apple Silicon con al menos 16 GB de memoria unificada; el autor validó en un Mac mini M5 Pro de 64 GB.
- No está pensado para GPUs NVIDIA/AMD: la librería mlx-lm solo funciona en Apple Silicon. Para GPUs convencionales habría que usar el modelo base google/cellgemma-e4b con transformers.
- Despliegue: mlx-lm 0.32.2 es la vía oficial; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput medidos: 37,7-39,4 tok/s de decodificación, 3.999-4.037 tok/s de prefill, 1,06-1,11 s hasta el primer token.
- Una pantalla completa de 8.192 tokens tarda aproximadamente 218 s en Tahoe y 51 s en K562 (1.971 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pratikgx/cellgemma-e4b-MLX-8bit | 7,73 B | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| pratikgx/cellgemma-e4b-MLX-4bit | 7,73 B (aprox.) | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| google/cellgemma-e4b | 7,73 B | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |

La versión 4-bit es más rápida pero, según el autor, presenta deriva en los rangos de la lista génica y la ejecución de K562 no emitió token de parada. La versión bf16 oficial es la referencia de calidad, pero requiere más memoria y es aproximadamente la mitad de rápida en decodificación sobre el mismo hardware.

## Limitaciones y advertencias

- No es un modelo conversacional: no debe usarse como chatbot ni para generación de texto general.
- No debe emplearse para diagnóstico clínico, atención al paciente ni decisiones médicas, tal como advierte explícitamente la model card.
- La lista génica generada requiere pasar por el ExpressionDecoder correspondiente al dataset para obtener valores de expresión; sin ese paso, la salida son solo nombres de genes con signo.
- Deriva en rangos medios de la lista: aunque el top 10 es muy estable, el solapamiento en top 50 down cae al 58% en K562.
- La versión 8-bit puede generar listas más largas que bf16 (1.971 frente a 1.668 tokens en K562), lo que afecta a la pertenencia por debajo de la cabeza del ranking.
- Solo funciona en Apple Silicon mediante mlx-lm; no hay soporte para CUDA, ROCm ni CPU convencional en este repositorio.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni evaluación en dominios distintos de los dos casos reportados (K562 y Tahoe).
- La licencia Apache 2.0 permite uso comercial, pero se deben mantener los términos del modelo base google/cellgemma-e4b.
- El autor reporta que había una aplicación en segundo plano durante las mediciones, lo que puede afectar ligeramente a los tiempos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pratikgx/cellgemma-e4b-MLX-8bit
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Versión 4-bit: https://huggingface.co/pratikgx/cellgemma-e4b-MLX-4bit
- Dataset de benchmarks en M5 Pro: https://huggingface.co/datasets/pratikgx/cellgemma-e4b-m5-pro-mac-mini-bench
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Licencia del modelo base: https://huggingface.co/google/cellgemma-e4b/blob/main/LICENSE
