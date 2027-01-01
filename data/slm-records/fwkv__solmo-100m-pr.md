# SLM-Records/FWKV__SoLMo-100M-PR

## Resumen
SoLMo-100M es un modelo de lenguaje base bilingüe (inglés y rumano) de aproximadamente 100 millones de parámetros, desarrollado por FWKV Project y FlameF0X. Se presenta como una revisión de pre-lanzamiento (Revisión 31122026) con pesos parcialmente entrenados. Su rasgo más distintivo es que no es un Transformer: sustituye la autoatención por un SSM recurrente diagonal causal combinado con redes SwiGLU, lo que elimina la caché KV y reduce el coste de memoria en inferencia a un estado constante por token.

El modelo está entrenado con predicción del siguiente token sobre un presupuesto objetivo de 5.000 millones de tokens (2.250M en inglés, 2.250M en rumano y 500M de código), con una longitud de contexto de 1.024 tokens y un tokenizador derivado de `IvmeLabs/Ivme-Conversate-v3.1-Base`. Los pesos publicados corresponden a un entrenamiento parcial (2.000 millones de tokens, 123.000 de 305.175 pasos), por lo que su rendimiento es todavía limitado.

Es relevante ahora porque documenta una receta abierta de lenguaje de 100M sin atención, entrenada en una única GPU T4, y porque incluye pesos reanudables con estado del flujo de datos: un caso práctico para quienes investigan arquitecturas recurrentes alternativas y modelos pequeños de bajo coste.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal sin autoatencion: SSM recurrente diagonal causal + SwiGLU, RMSNorm pre-norm y residuales; 29 capas, ancho 512, FFN 1.536, embeddings de entrada/salida compartidos |
| Parametros totales | 99.617.792 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors en el Hub; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles, rumano y codigo |
| Licencia | Apache-2.0 (pesos); los datos subyacentes tienen terminos propios |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json` y tokenizador; requiere `transformers==4.49.0` y la definicion de modelo del codigo de entrenamiento (`custom_code`) |

## Arquitectura y entrenamiento
SoLMo no contiene autoatencion, ni cabezas de atencion, ni embeddings posicionales. Cada bloque combina un SSM recurrente diagonal causal, en el que cada canal mantiene un estado actualizado como `s[t] = a·s[t-1] + (1-a)·SiLU(u[t])` con escala temporal aprendida por canal, y una red feed-forward SwiGLU, todo con RMSNorm pre-normalizacion y conexiones residuales. El entrenamiento utiliza una formulacion exacta de la recurrencia mediante convolucion FFT (calculada en FP32), mientras que la generacion usa un recorrido recurrente paso a paso con memoria constante por token. Al ser recurrente, el modelo no tiene cache KV y su memoria de inferencia no crece con el contexto como en los modelos de atencion.

El preentrenamiento es de prediccion del siguiente token con secuencias de 1.024 tokens, AdamW (β = 0,9 / 0,95), decaimiento de peso 0,10, tasa de aprendizaje maxima 3e-4 con calentamiento lineal sobre 50M tokens y decaimiento coseno hasta el 10 %, lotes de 1 secuencia x 16 pasos de acumulacion (unos 16K tokens por paso de optimizador), precision mixta FP16 con gradient scaler, MAI-2 Grad Clipping y hardware objetivo de una unica NVIDIA T4. Las fuentes son FineWeb (1,30B tokens EN), FineWeb-Edu (0,55B), FineMath 4+ (0,40B), FineWeb-2 ron_Latn (2,25B RO) y stackv2_edu_filtered (0,50B de codigo con licencias permisivas), con filtrado por longitud y heuristica de calidad, deduplicacion exacta en ventana acotada y una muestra de validacion reservada. No hay RLHF, DPO ni alineacion posterior; los checkpoints se guardan cada 1.000 pasos incluyendo el estado del flujo de datos.

## Capacidades
- Generacion de texto autoregresiva y continuacion/completado de texto, en ingles y rumano.
- Modelado de codigo en la mezcla de preentrenamiento, con datos filtrados por licencia permisiva.
- Modelado de lenguaje sin atencion, util como objeto de estudio para comparar SSM recurrentes frente a Transformers.
- Base para ajuste fino (SFT) en tareas posteriores, siempre que se anada la definicion de modelo del codigo de entrenamiento.
- Inferencia con memoria constante por token gracias a la ausencia de cache KV.
- No dispone de tool calling, function calling, modo de razonamiento explicito, vision, audio ni capacidades de agente; la model card no documenta ninguna de ellas.
- No es un modelo de chat ni de instrucciones: no incluye etiquetas think ni plantilla conversacional.

## Casos de uso
- Investigacion en arquitecturas sin atencion: usar los pesos y el codigo de entrenamiento como linea base reproducible de un SSM diagonal de 100M y comparar perplejidad y coste de memoria frente a Transformers del mismo tamano.
- Continuacion y completado de texto en ingles y rumano: generar parrafos o resenas en esos idiomas como modelo base, con contexto de 1.024 tokens y sin esperar respuestas factuales fiables.
- Prototipado de ajuste fino en rumano de bajo recurso: partir del checkpoint y aplicar SFT sobre un corpus pequeno de dominio (noticias, soporte tecnico) usando una unica GPU T4.
- Generacion de completado de codigo experimental: el 10 % del presupuesto es codigo de licencia permisiva, lo que permite estudiar el comportamiento de un SSM de 100M en autocompletado de fragmentos cortos.
- Banco de pruebas de inferencia con memoria constante: medir latencia y huella de memoria de un modelo recurrente frente a un Transformer equivalente en entornos con VRAM muy ajustada.
- Docencia y demostracion de tokenizacion bilingue: el tokenizador propio ampliado con tokens especiales de SoLMo sirve para ilustrar el impacto del tokenizador en modelos de 100M.
- Evaluacion de sesgos y toxicidad en modelos base sin alinear: el modelo, sin RLHF, es un caso claro para medir que produce un preentrenamiento puro antes de cualquier alineacion.

## Benchmarks y rendimiento
Resultados publicados tras 2.000 millones de 5.000 millones de tokens (123.000 de 305.175 pasos), 0-shot y filtro `none`. La model card indica que deben volver a ejecutarse.

| Tarea | Version | Metrica | Valor | Error estandar |
|---|---|---|---|---|
| arc_challenge | 1 | acc | 0,1988 | ± 0,0117 |
| arc_challenge | 1 | acc_norm | 0,2244 | ± 0,0122 |
| arc_easy | 1 | acc | 0,3354 | ± 0,0097 |
| arc_easy | 1 | acc_norm | 0,3342 | ± 0,0097 |
| hellaswag | 1 | acc | 0,2664 | ± 0,0044 |
| hellaswag | 1 | acc_norm | 0,2635 | ± 0,0044 |
| piqa | 1 | acc | 0,5734 | ± 0,0115 |
| piqa | 1 | acc_norm | 0,5724 | ± 0,0115 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de evaluacion en rumano en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 99,6M de parametros, aproximadamente 0,4 GB en FP16/bf16 solo para pesos, mas overhead de estados recurrentes y activaciones; cabe de sobra en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se planteo para una unica NVIDIA T4 (Volta o posterior) por las limitaciones de FP16 y de soporte de las operaciones FFT; para inferencia basta cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superiores).
- Cabe en GPU consumer: si, incluidos portatiles con GPU integrada de gama media-baja y, incluso, ejecucion en CPU para pruebas de continuidad.
- Opciones de despliegue: `transformers==4.49.0` con el codigo de modelo propio (`trust_remote_code`); al no existir pesadores GGUF ni soporte en vLLM, llama.cpp u Ollama documentado, no se garantiza su despliegue en stacks estandar. Tamaño del repo: 0,4 GB.
- Latencia y throughput estimados: no disponibles. Al no haber cache KV, el coste por token es constante, pero no se han publicado mediciones.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| SoLMo-100M-PR | 99,6M | 1.024 | SSM recurrente diagonal + SwiGLU, sin atencion | Apache-2.0 | Pre-release, 2B/5B tokens entrenados |
| Olmo-100M (Ai2) | No disponible en la informacion | No disponible | Transformer decoder-only | Apache-2.0 | Referenciado por el autor como proyecto sin relacion |
| RWKV (BlinkDL) | Familia desde cientos de millones | Variable por version | RNN/SSM tipo RWKV | Apache-2.0 | Referenciado por el autor como proyecto sin relacion |
| Transformers de ~100M (p. ej. GPT-2 124M) | 124M | 1.024 | Transformer decoder-only | Modificada MIT | Referencia generica de la categoria |

La model card descarta explicitamente cualquier vinculo con Olmo/Ai2, RWKV y BlinkDL; las cifras de esos modelos no estan en la informacion proporcionada y no deben tomarse como datos verificados. En rendimiento, las metricas de SoLMo (ARC-easy 0,3342 acc_norm, HellaSwag 0,2635 acc_norm) son propias de un modelo de 100M con preentrenamiento parcial y no se dispone de comparativas publicadas con alternativas equivalentes.

## Limitaciones y advertencias
- Modelo subentrenado: solo 2.000 de 5.000 millones de tokens; la propia model card advierte de que puede comportarse de forma deficiente y que los pesos finales llegaran al terminar el entrenamiento.
- Sin RLHF, sin alineacion ni ajuste instructivo: puede generar contenido danino; no debe usarse como asistente de chat sin SFT y evaluacion de seguridad.
- Riesgo alto de alucinacion en preguntas factuales; no apto para decisiones sensibles ni de alto impacto.
- Contexto limitado a 1.024 tokens: no admite documentos largos ni conversaciones extensas.
- Cobertura lingüistica restringida a ingles, rumano y codigo; con otros idiomas el comportamiento es impredecible.
- Requiere codigo de arquitectura propio: no funciona con `transformers` estandar sin la definicion de modelo de `custom_code` y la version 4.49.0.
- Licencia de pesos Apache-2.0, pero los datos de origen (FineWeb/FineWeb-Edu/FineMath con ODC-By-1.0 y terminos de Common Crawl, y stackv2 con metadatos de licencia potencialmente inexactos) deben revisarse antes de redistribuir o usar comercialmente.
- Recuento de parametros y resultados de evaluacion proceden de una version intermedia; deben verificarse antes de citarlos.
- Nombre "SoLMo" sin relacion con Olmo ni con otros proyectos; no confundir con modelos de mayor escala.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/FWKV__SoLMo-100M-PR
- Organizacion FWKV: https://huggingface.co/FWKV
- Autor FlameF0X: https://huggingface.co/FlameF0X
- Tokenizador base: https://huggingface.co/IvmeLabs/Ivme-Conversate-v3.1-Base
- Paper de referencia (SSM/LRU): arXiv:2111.00396
- Paper de referencia (Mamba/SSM selectivos): arXiv:2203.14343
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset stackv2_edu_filtered: https://huggingface.co/datasets/common-pile/stackv2_edu_filtered
