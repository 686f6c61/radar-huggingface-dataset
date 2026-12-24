# Velsid/ru-moe-224m-a110m

## Resumen
ru-moe-224m-a110m es un modelo de lenguaje en ruso de tipo mezcla de expertos (MoE) desarrollado por Velsid, autor independiente, y publicado en Hugging Face bajo licencia Apache-2.0. Forma parte de un estudio controlado que compara una arquitectura densa y varias variantes MoE con el mismo coste computacional por token: mismo tokenizador, corpus, profundidad, anchura, optimizador y presupuesto de tokens, cambiando solo el bloque MLP. El modelo tiene 223.568.929 parámetros totales y activa 110.322.721 por token sobre 24 expertos con top-8.

La relevancia es metodológica y de investigación: se usa como referencia reproducible para entender si la esparsidad MoE mejora la calidad por parámetro en modelos pequeños entrenados desde cero, sobre un corpus ruso de 3.000 millones de tokens. No es un modelo de producción: es un experimento de laboratorio con ventana de contexto de 1.024 tokens y entrenamiento en un único idioma.

El repositorio incluye dos checkpoints: `base/` (preentrenamiento puro) y `chat/` (tras SFT v3 y DPO), más un tokenizador BPE propio de 32.000 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (12 capas, d=768, 12 cabezas, RoPE, QK-norm, ReLU², embeddings atados; 24 expertos, top-8, modelo experto oculto 384) |
| Parametros totales | 223.568.929 |
| Parametros activos | 110.322.721 por token |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible en la model card (pesos publicados en bf16, embedding en fp32) |
| Idiomas soportados | Ruso (ru); inglés y código fuera de distribución |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con módulo PyTorch personalizado (no compatible con `transformers`) |
| Tokenizador | BPE propio de 32k (`tokenizer.json`), con tokens de chat `<|user|>`, `<|assistant|>` y `<|endoftext|>` |
| Tamaño del repositorio | 1,5 GB |
| Variantes publicadas | `base/` y `chat/` |

## Arquitectura y entrenamiento
El modelo es un transformer denso-corporal con un bloque MLP sustituido por una capa MoE de 24 expertos con routing top-8 y anchura oculta de 384 por experto (8 × 384 = 3.072, equivalente a la anchura activa del modelo denso de la comparación). Usa RoPE, QK-norm, activación ReLU² y embeddings atados entre entrada y cabeza de salida. En GPU las capas MoE emplean un kernel Triton de grouped-GEMM; en CPU hay una ruta pura en PyTorch.

El preentrenamiento consumió 3.000 millones de tokens de Wikipedia en ruso y FineWeb-2 (rus_Cyrl), con una versión filtrada (`ru110_clean`) que elimina 178.710 documentos de FineWeb-2 pertenecientes a clústeres de temas excluidos. La pérdida de validación en el conjunto compartido es 2,7898 (original) y 2,7450 (filtrado). El ajuste SFT v3, que descongela todo salvo el router (lr 1e-4, 1 época), utilizó 110.488 ejemplos: d0rj/alpaca-cleaned-ru, t-tech/T-Wix con respuestas de hasta 700 tokens y 20.497 pares de preguntas-respuestas factuales cortas destilados de la API de DeepSeek, excluyendo los 500 hechos de evaluación; cada 8.º micro-lote era un lote de preentrenamiento. El ajuste DPO del checkpoint `chat/` usó 4.281 pares de preferencias (β=0,1, lr 1e-6, NLL sobre la elegida con α=0,2, 267 pasos, router congelado), donde la respuesta rechazada era la propia respuesta errónea del modelo según una comprobación por palabras clave. El entrenamiento se hizo con una sola semilla por modelo.

## Capacidades
- Generación de texto en ruso con tokenizador y tokens de chat específicos.
- Finalización de frases y respuesta a preguntas factuales cortas (modo cloze y modo chat).
- Conversación de un turno con formato `<|user|>` / `<|assistant|>` y respuestas cortas (evaluadas hasta 48 tokens).
- Ajuste por instrucciones moderado mediante SFT sobre Alpaca y T-Wix en ruso.
- Preferencias alineadas con DPO para reducir respuestas incorrectas confiadas.
- No incluye tool calling, function calling, capacidades de agente, razonamiento multi-paso explícito, visión, audio ni modo thinking.
- No tiene capacidades multilingües efectivas: inglés y código están fuera de distribución.

## Casos de uso
- Estudio comparativo denso vs MoE en español académico: el modelo sirve como referencia controlada para medir el efecto de la esparsidad en calidad de ruso cuando el coste activo por token es idéntico al de un denso de 110M.
- Reproducción de recetas de preentrenamiento: tokenizador, corpus filtrado, hiperparámetros SFT y DPO están documentados en el repositorio de GitHub, útiles para investigar alineación de modelos pequeños.
- Evaluación de kernels MoE: la implementación con grouped-GEMM en Triton y ruta CPU pura permite comparar rendimiento de inferencia en distintas plataformas.
- Docencia de arquitecturas MoE: 24 expertos top-8 con expertos de 384 ocultas es un tamaño manejable para estudiar routing, balanceo de expertos y congelado del router.
- Clasificación ligera o filtrado de texto ruso como tarea derivada: aunque no está entrenado para ello, su ventana de 1.024 tokens y tamaño permiten fine-tuning en CPU o en una sola GPU de consumo.
- Generación de texto corto en ruso en entornos de prototipado offline: con 1,5 GB en safetensors y ruta CPU, se puede ejecutar en máquinas sin GPU para experimentos de juguete.
- Evaluación de alucinación factual: la comparación de 500 preguntas rusas con doble verificación (por significado y por palabras clave) es un banco reproducible para estudiar alucinaciones en modelos pequeños.

## Benchmarks y rendimiento

Evaluación sobre 500 preguntas factuales en ruso. En negrita, respuestas calificadas por significado con juicio ciego de un LLM y revisión manual de discrepancias; entre paréntesis, solo la comprobación por palabras clave. `cloze` = completar frase con el modelo preentrenado; `t48` = respuesta de chat en greedy hasta 48 tokens.

| Modelo | Params | Val loss (orig) | Val loss (clean) | Pretrain cloze | SFT v3 t48 | Chat (DPO) t48 |
|---|---|---|---|---|---|---|
| Dense 110M | 110M | 2,8201 | 2,7972 | 83 (89) | 96 (104) | 106 (111) |
| MoE-24 (224M total, ~110M activos) | 224M | 2,7898 | 2,7450 | 112 (118) | 123 (127) | 122 (130) |
| MoE-64 (507M total, ~110M activos) | 507M | 2,7765 | 2,7308 | 111 (118) | 109 (114) | 115 (121) |
| MoE-64, segunda época de preentrenamiento | 507M | 2,6945 | 2,6487 | 128 (137) | 127 (134) | 151 (157) |

No hay resultados de benchmark estándar (MMLU, HumanEval, GSM8K) publicados. El ruido de generación es de aproximadamente ±5 respuestas entre ejecuciones.

## Requisitos de hardware
- Memoria para pesos: aproximadamente 0,45 GB en bf16 para 224M parámetros totales (embeddings en fp32, capas lineales en bf16); el repositorio completo ocupa 1,5 GB.
- VRAM estimada para inferencia: entre 1 y 2 GB con batch pequeño y contexto de 1.024 tokens, dado el tamaño y la ventana corta.
- Cabe en cualquier GPU de consumo actual (RTX 3060, 4060, 4090) e incluso en iGPU o CPU.
- Recomendable GPU con soporte Triton para usar el kernel grouped-GEMM; en CPU funciona la ruta PyTorch pura pero con menor rendimiento.
- No es compatible con vLLM, TGI, llama.cpp ni Ollama: la arquitectura es un módulo PyTorch personalizado y no existe conversión a GGUF publicada.
- Despliegue: repositorio https://github.com/vel5id/ru-moe-vs-dense con `generate.py` y el módulo `arch/model_arch.py`; descarga con `huggingface-cli`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ru-moe-224m-a110m | 223,6M | 110,3M | 1.024 | Apache-2.0 | Hugging Face, PyTorch |
| Dense 110M (misma comparación) | 110M | 110M | 1.024 | Apache-2.0 | mismo repositorio GitHub |
| MoE-64 (507M total, ~110M activos) | 507M | ~110M | 1.024 | Apache-2.0 | mismo repositorio GitHub |
| ru-moe-224m-a110m (segunda época MoE-64) | 507M | ~110M | 1.024 | Apache-2.0 | mismo repositorio |

En la evaluación interna de 500 preguntas rusas, ru-moe-224m-a110m supera al denso de 110M en todos los regímenes (112 vs 83 en cloze; 123 vs 96 en SFT v3; 122 vs 106 en DPO) con el mismo coste activo por token. Frente a MoE-64 (507M total), rinde ligeramente mejor en SFT v3 (123 vs 109) y DPO (122 vs 115), aunque MoE-64 con dos épocas de preentrenamiento lo supera (151 en DPO).

## Limitaciones y advertencias
- Modelo pequeño de investigación: alucina hechos con confianza y no es apto para ningún uso en producción, según el propio autor.
- Solo ruso: inglés y código quedan fuera de distribución.
- Contexto de 1.024 tokens, insuficiente para conversaciones largas, documentos o agentes.
- Entrenado con una única semilla por configuración; el ruido de generación es de aproximadamente ±5 respuestas entre ejecuciones.
- Arquitectura PyTorch personalizada, no `transformers`; requiere el código del repositorio para ejecutarse.
- No hay cuantizaciones publicadas ni formatos GGUF/ONNX; el uso en CPU es posible pero probablemente lento.
- Licencia Apache-2.0 para los pesos, pero los datos mantienen sus propias licencias: FineWeb-2 y T-Wix (ODC-By), alpaca-cleaned-ru (CC BY 4.0) y Wikipedia (CC BY-SA).
- Parte de los datos de SFT se generaron mediante la API de DeepSeek, lo que puede implicar obligaciones derivadas de sus términos de servicio.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o toxicidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Velsid/ru-moe-224m-a110m
- Repositorio de código y comparativa denso vs MoE: https://github.com/vel5id/ru-moe-vs-dense
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset d0rj/alpaca-cleaned-ru: https://huggingface.co/datasets/d0rj/alpaca-cleaned-ru
- Dataset t-tech/T-Wix: https://huggingface.co/datasets/t-tech/T-Wix
- Dataset danasone/wikipedia_ru: https://huggingface.co/datasets/danasone/wikipedia_ru
