# pratikgx/cellgemma-e4b-MLX-4bit

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional desarrollado por Google DeepMind. A diferencia de los modelos conversacionales, CellGemma no está diseñado para mantener diálogos: recibe como entrada una célula basal (los 1.000 genes más expresados) junto con una perturbación experimental (por ejemplo, un knockdown o un fármaco) y genera una lista residual de genes ordenada por relevancia, con formato `+GENE` / `-GENE`. Los ExpressionDecoders específicos de cada dataset, disponibles en el repositorio base, traducen esa lista a valores de expresión y log-fold change.

La ficha que nos ocupa es una conversión cuantizada a 4 bits en formato MLX del modelo original `google/cellgemma-e4b`, publicada por el usuario pratikgx para su ejecución en Apple Silicon. La conversión emplea un predicado "PLE-safe" que mantiene en bf16 los embeddings de tokens, los lineales de embedding por capa (PLE), las layer norms y fuerza el router a 8 bits, cuantizando únicamente las proyecciones de atención y MLP a 4 bits afín con grupo de 64.

El modelo cuenta con 7.730.531.328 parámetros y un tamaño en disco de 9,23 GB, con un promedio de 10,213 bits por peso (los embeddings y PLE dominan el tamaño del archivo). Es relevante para investigadores que necesiten ejecutar inferencia biológica en hardware de Apple sin GPU dedicada, aunque el propio autor advierte que la fidelidad del ranking génico se degrada frente a bf16 y que la versión de 8 bits es preferible cuando la exactitud de las listas es crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 (gemma4_text) con embedding por capa (PLE) |
| Parametros totales | 7.730.531.328 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso fija max_tokens=8192 en generación) |
| Tipos de cuantizacion | 4-bit afín con grupo de 64 en atención y MLP; embeddings, PLE y layer norms en bf16; router en 8-bit; media de 10,213 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, librería mlx-lm) |

## Arquitectura y entrenamiento

El modelo base es CellGemma E4B de Google DeepMind, construido sobre la arquitectura Gemma 4 con atención y capas MLP estándar, e incorpora embedding por capa (PLE) y capas ScaledLinear, una particularidad de Gemma 4 que el autor de la conversión señala como sensible a la cuantización. La conversión se realizó desde los pesos oficiales de `google/cellgemma-e4b` con `mlx-lm` 0.32.2 y `mlx`/`mlx-metal` 0.32.4, en CPU, aplicando un predicado PLE-safe: los módulos `embed*` y `per_layer_*` permanecen en bf16, las layer norms no se cuantizan, las proyecciones de atención y MLP pasan a 4 bits afín con grupo de 64 y `router.proj` se fuerza a 8 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card del derivado tampoco detalla innovaciones de decodificación más allá del uso de decodificación greedy (temperatura 0.0) en las mediciones, aunque la card oficial del modelo base también documenta muestreo con temperatura 0.7 y `do_sample=True`. El modelo no es conversacional: su tarea es generar listas residuales de genes a partir de una célula basal y una perturbación.

## Capacidades

- Generación de listas residuales de genes ordenadas (`+GENE` / `-GENE`) a partir de una célula basal (top 1.000 genes) y una perturbación.
- Predicción de dirección de cambio de expresión génica (signo) con alta concordancia frente a bf16: 100% en Tahoe y 99,7% en K562 sobre genes compartidos.
- Generación de listas largas: en las pruebas alcanzó el límite de 8.192 tokens en ambos prompts oficiales.
- Integración con ExpressionDecoders específicos de dataset para obtener valores de expresión y log-fold change.
- Ejecución en Apple Silicon mediante MLX, con carga rápida (1,88 s) y bajo consumo de memoria (9,19 GB en carga, 10,8 GB pico).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step según la información disponible.
- No es un modelo de chat ni multilingüe general; su dominio es la biología de perturbaciones.
- No dispone de visión ni audio.

## Casos de uso

- Análisis de knockdown génico: dado un gen diana silenciado (por ejemplo MYC en K562), el modelo genera una lista de genes cuya expresión cambia, útil para priorizar hipótesis en experimentos de pérdida de función antes de validación por RNA-seq.
- Predicción de respuesta farmacológica: con una perturbación como Panobinostat 0,5 uM, el modelo produce el perfil residual de genes que, pasado por el ExpressionDecoder de Tahoe, estima log-fold changes para cribados in silico.
- Exploración de mecanismos de estrés celular: la versión 4-bit tiende a encabezar la lista con genes de estrés de retículo endoplasmático (HSP90B1, HSPA5, PDIA4, CALR), lo que puede servir para estudiar respuestas UPR en modelos de cultivo.
- Generación de candidatos para validación experimental: la alta concordancia de signo (100% en Tahoe, 99,7% en K562) permite usar el modelo para filtrar direccionalidad de cambios antes de ensayos de qPCR o Western blot.
- Prototipado rápido en portátiles Apple: con 9,19 GB de memoria en carga y 51,1 tok/s de decodificación en un M5 Pro de 64 GB, permite iterar sobre prompts biológicos sin acceso a GPU de datacenter.
- Docencia y formación en biología computacional: el modelo ilustra cómo un LLM especializado transforma una entrada estructurada (célula + perturbación) en una salida génica interpretable, con tiempos de pantalla de 162 s por lista completa.
- Integración en pipelines de análisis transcriptómico: la salida `+GENE`/`-GENE` se puede parsear y pasar a los decoders oficiales para generar matrices de expresión sintéticas que alimenten análisis downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona mediciones de rendimiento de inferencia y de concordancia génica frente a bf16 en un M5 Pro de 64 GB, con decodificación greedy y `max_new_tokens=8192`, mediana de 3 ejecuciones:

| Metrica | transformers bf16 | MLX 4-bit (este) | MLX 8-bit |
|---|---:|---:|---:|
| Carga | 8,97 s | 1,88 s | 2,33 s |
| Memoria en carga | 14,4 GB (pesos) | 9,19 GB | 11,00 GB |
| Memoria pico MLX | no disponible | 10,8 GB | 12,7 GB |
| Tahoe prefill / decode | 2.138 tok/s / 19,0 tok/s | 3.946 tok/s / 51,1 tok/s | 3.999 tok/s / 37,7 tok/s |
| Tahoe TTFT / pantalla | 1,93 s / 433 s (tope 8.192) | 1,05 s / 162 s (tope 8.192) | 1,06 s / 218 s (tope 8.192) |
| K562 prefill / decode | 2.147 tok/s / 20,6 tok/s | 3.614 tok/s / 44,4 tok/s | 4.037 tok/s / 39,4 tok/s |
| K562 TTFT / pantalla | 2,09 s / 83 s (1.668 tokens) | 1,24 s / 186 s (tope 8.192, sin parada) | 1,11 s / 51 s (1.971 tokens, paró) |

Concordancia de listas génicas frente a bf16 greedy:

| Metrica | Tahoe Panobinostat | K562 MYC knockdown |
|---|---|---|
| Solapamiento top-10 (up / down) | 5/10 (50%) / 9/10 (90%) | 6/10 (60%) / 3/10 (30%) |
| Rango exacto top-10 (up / down) | 0/10 / 2/10 | 0/10 / 0/10 |
| Solapamiento top-50 (up / down) | 39/50 (78%) / 45/50 (90%) | 36/50 (72%) / 19/50 (38%) |
| Rango exacto top-50 (up / down) | 2/50 / 2/50 | 3/50 / 1/50 |
| Concordancia de signo (genes compartidos) | 100% (2.949 genes) | 99,7% (761 genes) |
| Spearman (rangos con signo) | 0,921 | 0,900 |
| Pearson LFC (ExpressionDecoder) | 0,78 | 0,29 |
| Concordancia de signo en genes no nulos | 94,6% | 95,4% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,19 GB en carga y 10,8 GB pico en MLX para esta conversión 4-bit; el modelo bf16 requiere 14,4 GB solo para pesos.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor midió en un Mac mini M5 Pro de 64 GB. No se documentan pruebas en A100, H100 ni RTX 4090, y MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 16 GB de memoria unificada, aunque el pico de 10,8 GB deja poco margen; se recomienda 32 GB o más.
- Opciones de despliegue: `mlx-lm` 0.32.2 con `mlx`/`mlx-metal` 0.32.4. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos: 51,1 tok/s de decodificación y 1,05 s de TTFT en Tahoe; 44,4 tok/s y 1,24 s en K562; pantalla completa de 162 s en Tahoe y 186 s en K562 (este último sin emitir token de parada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| pratikgx/cellgemma-e4b-MLX-4bit | 7.730.531.328 | no disponible | MLX safetensors 4-bit | apache-2.0 | 51,1 tok/s decode, Spearman 0,921 (Tahoe) |
| pratikgx/cellgemma-e4b-MLX-8bit | no disponible | no disponible | MLX safetensors 8-bit | apache-2.0 | 37,7 tok/s decode, top-10 K562 exacto, parada correcta |
| google/cellgemma-e4b (bf16) | no disponible | no disponible | safetensors bf16 | apache-2.0 | 19,0 tok/s decode, referencia de fidelidad génica |

La comparativa se limita a las variantes del mismo modelo base documentadas en la información disponible; no se han identificado otros modelos biológicos de perturbaciones comparables en los datos proporcionados.

## Limitaciones y advertencias

- El modelo no es conversacional ni un chatbot: no debe usarse para diálogo general ni para tareas fuera de la predicción de listas génicas.
- No debe emplearse para diagnóstico clínico, atención al paciente ni decisiones médicas, según advierte explícitamente la model card.
- La fidelidad del ranking se degrada frente a bf16: el rango exacto en top-10 es 0/10 en varias categorías y el solapamiento top-50 baja al 38% en la lista down de K562.
- En el prompt K562, la versión 4-bit no emitió token de parada y alcanzó el tope de 8.192 tokens, con repetición de genes en la cola (por ejemplo DEFB131B 23 veces).
- El Pearson LFC en K562 cae a 0,29, muy por debajo del 0,78 de Tahoe, lo que indica que listas más largas alteran lo que ve el decoder.
- El autor recomienda la versión de 8 bits cuando la fidelidad de la lista génica es prioritaria.
- La cuantización de capas PLE y ScaledLinear de Gemma 4 ha producido resultados basura en conversiones comunitarias; esta conversión aplica un predicado PLE-safe, pero el riesgo de degradación persiste.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni cobertura idiomática.
- La licencia apache-2.0 permite uso comercial, pero deben mantenerse los términos del modelo base `google/cellgemma-e4b`.
- El rendimiento medido corresponde a un M5 Pro de 64 GB con una aplicación en segundo plano; los valores pueden variar en otro hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pratikgx/cellgemma-e4b-MLX-4bit
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Conversión 8-bit compañera: https://huggingface.co/pratikgx/cellgemma-e4b-MLX-8bit
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
- Licencia del modelo base: https://huggingface.co/google/cellgemma-e4b/blob/main/LICENSE
