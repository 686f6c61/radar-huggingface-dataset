# SLM-Records/Nexus-Labs__Nexus-v1-10M

## Resumen

Nexus-v1-10M es un modelo de lenguaje base de 9,97 millones de parametros (9 971 968, incluidas las embeddings) con arquitectura Qwen2 (`Qwen2ForCausalLM`), publicado por Nexus-Labs (repositorio SLM-Records en el Hub). Ha sido preentrenado desde cero sobre 1 120 millones de tokens de texto en ingles en aproximadamente 58 minutos usando una unica GPU de portatil (NVIDIA RTX 5090 Laptop). No esta ajustado por instrucciones: es un modelo de completado puro.

Su relevancia es experimental y de investigacion: sirve como referencia reproducible de un "small language model" entrenado con presupuesto minimo y como base para estudiar escalado, tokenizacion y seleccion de datos. El tokenizador BPE de 8 192 tokens mantiene aproximadamente cuatro quintas partes de los parametros en las capas transformer. La ventana de contexto de entrenamiento es de 512 tokens.

Se distribuye bajo licencia Apache-2.0 en formato safetensors y compatible con `transformers`, TGI y endpoints de inferencia. No incluye modo de razonamiento, vision ni capacidades de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (`Qwen2ForCausalLM`), transformer decoder-only con embeddings de entrada/salida compartidas |
| Parametros totales | 9 971 968 (2 097 152 corresponden a la tabla de embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible como artefactos publicados; los pesos se publican en safetensors (entrenamiento en float32 con autocast bfloat16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura: anchura 256, 10 capas, 4 cabezas de atencion de 64 dimensiones, 2 cabezas key-value (grouped-query attention), RoPE con base 1 000 000, MLP SwiGLU de 768, vocabulario de 8 192 tokens.

## Arquitectura y entrenamiento

Transformer decoder-only de tipo Qwen2 con embeddings de entrada y salida atadas. La atencion usa grouped-query attention (4 cabezas de consulta y 2 de clave-valor), RoPE con base 1 000 000 y MLP SwiGLU de 768. El tokenizador es un BPE a nivel de bytes de 8 192 tokens entrenado sobre 160 MB de la mezcla de entrenamiento, con normalizacion NFC, separacion de cada digito en un token propio y `<|endoftext|>` (id 0) como fin de documento y padding. Sobre el mismo texto produce aproximadamente 1,19 veces mas tokens que el tokenizador de Qwen2.5.

Entrenamiento desde inicializacion aleatoria (semilla 42), una sola pasada (epoch) de 1 120 millones de tokens repartidos en 1,41 millones de documentos en ingles, durante 34 272 pasos (64 secuencias de 512 tokens por paso). Optimizador AdamW (beta 0,9/0,95, weight decay 0,1, eps 1e-8), clipping de gradiente 1,0, learning rate pico 1,5e-3 con 500 pasos de warmup y decaimiento coseno hasta 1,5e-4. Precision float32 en pesos con autocast bfloat16. Perdida de validacion final: 2,426 sobre 1 000 secuencias retenidas. No hay RLHF ni DPO.

Composicion de datos: FineWeb-Edu (sample-10BT) 28,4 %, Cosmopedia v2 28,2 %, NVIDIA Nemotron-Pretraining-Specialized 18,5 %, FineMath-4+ 11,4 %, NuminaMath-CoT 8,1 %, DCLM-baseline y Ultra-FineWeb 5,4 %. La seleccion se hizo con dos clasificadores fastText de relevancia entrenados sobre los splits de entrenamiento de ARC-Easy/Challenge, HellaSwag y PIQA; para la categoria aritmetica se usaron problemas de GSM8K y Orca-Math de NuminaMath-CoT. Los clasificadores puntuaron 75,9 millones de documentos candidatos (48,2 mil millones de tokens) y se eliminaron documentos con secuencias de 10 palabras compartidas con los conjuntos de validacion o test de ARC, HellaSwag, PIQA y ArithMark-3.

## Capacidades

- Generacion de texto autoregresiva en ingles (completado, no chat).
- Razonamiento basico de baja calidad: la puntuacion en ARC-Challenge queda por debajo del azar y HellaSwag apenas por encima.
- Aritmetica elemental y problemas escolares de matematicas, con resultados limitados (ArithMark-3: 35,90; ArithMark-2: 32,08).
- Capacidades multilingues: no, solo ingles.
- Tool calling / function calling: no soportado (modelo base sin ajuste por instrucciones).
- Agentes y razonamiento multi-paso: no soportado.
- Vision, audio, modo de pensamiento o decodificacion especulativa: no disponibles.
- Integracion con `transformers`, text-generation-inference y endpoints compatibles.

## Casos de uso

- Investigacion sobre escalado de SLM: replicar el pipeline de entrenamiento (1 120M tokens, 34 272 pasos) y comparar con Nexus-v1-3M para estudiar el efecto del tamano y el presupuesto de datos en tareas de conocimiento.
- Estudio de tokenizadores: evaluar el impacto de un vocabulario BPE de 8 192 tokens (1,19x mas tokens que Qwen2.5 en el mismo texto) en la relacion parametros-en-transformador frente a parametros-en-embeddings.
- Seleccion y filtrado de datos de preentrenamiento: el modelo sirve como referencia para validar heuristicas de clasificadores fastText por categoria y control de fuga entre splits.
- Prototipado de inferencia en hardware minimo: el modelo cabe en GPU de portatil y permite probar servidores (TGI, `transformers`) en entornos sin recursos, con 512 tokens de contexto.
- Investigacion sobre extraccion de conocimiento en modelos diminutos: medir con `lm-eval` (acc_norm y log-likelihood) cuanta informacion de ciencias y matematicas escolares retiene un modelo de ~10M parametros tras una pasada.
- Ejercicios docentes de decodificacion y evaluacion: estudiar la diferencia entre log-likelihood normalizada y cruda (caso ArithMark-2 frente a ArithMark-3) con un modelo reproducible en minutos.

## Benchmarks y rendimiento

Evaluacion zero-shot en float32, batch size 16, con el harness `lm-eval` 0.4.13. Los numeros crudos estan en `eval_results.json` del repositorio.

| Benchmark | Puntuacion | Metrica |
|---|---|---|
| ARC-Easy | 41,41 | acc_norm |
| ARC-Challenge | 23,98 | acc_norm |
| HellaSwag | 27,79 | acc_norm |
| PIQA | 60,55 | acc_norm |
| ArithMark-3 | 35,90 | exactitud con log-likelihood normalizada por longitud |
| ArithMark-2 | 32,08 | exactitud con log-likelihood cruda |

ArithMark-4 no se ejecuto por ser un conjunto retenido. El propio autor estima, con un ajuste lineal sobre 10 modelos publicos y un error tipico de unos ±4,7 puntos, un valor aproximado de ArithMark-4 de ~30 (rango probable 26-35) y un Intelligence Index del Open SLM Leaderboard de ~10,8 (9,5-12,1). Sin ArithMark-4, el indice calculado es 11,70. Estas cifras son estimaciones, no puntuaciones oficiales.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en float32 para pesos (unos 40 MB de pesos, ~10M parametros), mas la memoria de activaciones y KV cache; el contexto maximo de 512 tokens hace que el KV cache sea despreciable.
- GPU recomendadas: cualquier GPU, desde una RTX 5090 Laptop (hardware usada en entrenamiento) hasta tarjetas de gama baja; el entrenamiento completo cabe en una unica GPU de portatil.
- Consumer GPU: si, cabe en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers`, text-generation-inference, endpoints compatibles de Hugging Face y conversiones a GGUF/llama.cpp (formato no publicado oficialmente por el autor).
- Latencia y throughput: no disponibles; el autor solo reporta los 58 minutos de entrenamiento, no mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nexus-v1-10M | 9,97M | 512 | Apache-2.0 | ~3x tamano de Nexus-v1-3M, mismo tokenizador y mezcla de datos |
| Nexus-v1-3M | no disponible | no disponible | no disponible | Version pequena del mismo autor; referencia directa de escalado |
| Qwen2.5 (tokenizador) | no comparable | no disponible | no disponible | Solo referencia de comparacion de tokenizacion: 1,19x menos tokens que el tokenizador de Nexus |
| Otros modelos de ~10M del Open SLM Leaderboard | no disponible | no disponible | no disponible | No se ha dispuesto de fichas detalladas de alternativas comparables |

No se dispone de una comparativa cuantitativa completa con modelos de la misma categoria (10M de parametros) en la informacion facilitada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones, no sirve tal cual para asistencia conversacional.
- Alto riesgo de alucinacion: el autor advierte que genera texto fluido pero con frecuencia incorrecto.
- Rendimiento bajo: ARC-Challenge (23,98) por debajo del azar y HellaSwag (27,79) apenas por encima.
- Solo ingles; cualquier uso en castellano o en otros idiomas degrada la calidad gravemente.
- Contexto muy limitado: 512 tokens en entrenamiento, sin extension funcional documentada.
- Entrenado en una sola pasada sobre ~1B de tokens, con datos seleccionados por clasificadores para cuatro categorias concretas; sesgos y brechas de cobertura derivados de la mezcla y de FineWeb-Edu/Cosmopedia.
- Posible sesgo de contaminacion parcial: aunque se filtraron secuencias de 10 palabras frente a validacion y test, ArithMark-4 quedo sin verificar.
- Licencia de los pesos: Apache-2.0, pero los datos de entrenamiento tienen licencias mixtas (ODC-By, Apache-2.0, CC-BY-4.0, CC-BY-SA-4.0, GFDL y terminos de DeepSeek o Phi-4 para algunos subconjuntos sinteticos de Nemotron); conviene revisarlas antes de usos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha, sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/Nexus-Labs__Nexus-v1-10M
- Modelo relacionado (Nexus-v1-3M): https://huggingface.co/Nexus-Labs/Nexus-v1-3M
