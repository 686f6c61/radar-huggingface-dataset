# SlayerLab/pollock-mini-lm-125m

## Resumen

Pollock 1.6 (revisión r008) es un modelo de lenguaje base de tipo decoder-only, entrenado desde cero por SlayerLab como experimento educativo y reproducible. Con 127,8 millones de parámetros nativos y una arquitectura GPT-2 modificada que sustituye el bloque MLP con activación GELU por un bloque SwiGLU, el modelo se posiciona en la franja de los modelos pequeños orientados a investigación y aprendizaje, no a producción.

El modelo se entrena sobre un corpus propio en inglés, `SlayerLab/minimal-en-corpus-5b`, una mezcla de 15 fuentes filtradas por idioma, deduplicadas y descontaminadas frente a benchmarks. La exposición total planificada es de 15.700 millones de tokens sobre un corpus de 5.400 millones, con una longitud de contexto máxima de 2.048 tokens y un vocabulario byte-level BPE de 12.288 entradas.

Su relevancia es fundamentalmente metodológica: documenta con detalle el proceso de entrenamiento (historial de revisiones, checksums, partición de parámetros entre optimizadores Muon y AdamW) y sirve como referencia práctica para quien quiera entrenar o estudiar modelos pequeños. No es un asistente conversacional ni un modelo apto para uso comercial de alto riesgo; el propio autor lo declara explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 con bloque SwiGLU |
| Parametros totales | 127.820.544 nativos; 127.975.936 en el artefacto Transformers (incluye tensores bias a cero) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (no se documentan en la informacion proporcionada) |
| Idiomas soportados | inglés (en) |
| Licencia | other, `mixed-upstream-dataset-terms` |
| Formato de pesos | safetensors (con `custom_code` de Transformers) |

Datos adicionales de arquitectura: 16 capas, 12 cabezas de atención, dimensión de embedding 768, anchura SwiGLU de 2.144, vocabulario de 12.288 tokens. Tokenizer byte-level BPE con pre-tokenización estilo GPT-2. Tokens especiales: `|endoftext|`, `|im_start|`, `|im_end|`.

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con atención causal estándar y una única innovación estructural respecto a nanoGPT: la sustitución del MLP GELU por un MLP SwiGLU con anchura intermedia de 2.144, ajustada para mantenerse dentro del presupuesto de menos de 128 millones de parámetros. Requiere una clase propia, `PollockForCausalLM`, porque `GPT2LMHeadModel` no implementa esta variante. La conversión a Transformers 5.15.1 muestra una diferencia absoluta máxima de logits de 0.0 sobre una muestra determinista de forma `[2, 64]`, lo que indica equivalencia numérica entre la implementación nativa y la empaquetada.

El entrenamiento usa una partición híbrida de optimizadores: Muon para las matrices ocultas de atención y MLP, y AdamW fusionado (betas 0.9/0.95) para embeddings, la cabeza de salida atada, parámetros de normalización y biases. El reparto se verifica antes del entrenamiento para evitar solapamientos y garantizar cobertura completa. La configuración de datos emplea una permutación global con semilla fija sobre ventanas de tokens invariantes, asignación disjunta de posiciones entre rangos DDP, enmascarado del último batch incompleto y registro del cursor global, la topología y los ajustes de barajado en cada checkpoint. Secuencia de 2.048 tokens, micro-batch de 6 por GPU, acumulación de 40 pasos globales (10 por GPU) y batch efectivo de 491.520 tokens. La tasa de aprendizaje va de 1e-2 a 1e-3 en Muon y de 3e-4 a 3e-5 en AdamW durante los dos primeros epochs. El checkpoint elegido corresponde a la actualización 32.000, con loss de validación 2,4507743919.

## Capacidades

- Generación de texto y completado de secuencias en inglés, en modo base (no instruido ni conversacional).
- Modelado de lenguaje causal: predicción del siguiente token, útil para perplexity y evaluación lingüística.
- Razonamiento de sentido común físico y científico a nivel básico, según los resultados declarados en PIQA, SciQ y ARC.
- Juicios de gramaticalidad en pares mínimos lingüísticos (BLiMP), con 78,0 % de accuracy declarada.
- Soporte de tokens de plantilla de chat (`|im_start|`, `|im_end|`) en el tokenizer, aunque el modelo no ha sido ajustado para diálogo.
- Capacidades multilingües: no disponibles; solo inglés.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación educativa sobre entrenamiento de LLM: el modelo sirve como caso de estudio completo y reproducible, con historial de revisiones, checksums y decisiones de diseño documentadas, para cursos y tutoriales de entrenamiento desde cero.
- Experimentos de arquitectura comparada: permite medir el efecto de sustituir MLP GELU por SwiGLU manteniendo constante el resto de la configuración (tokenizer, corpus, contexto, capas, anchura y batch efectivo), lo que aísla la contribución de ese cambio.
- Evaluación lingüística controlada: su rendimiento en BLiMP y LAMBADA lo hace útil como línea base pequeña en estudios de adquisición de gramática y coherencia a larga distancia en modelos de menos de 128 M de parámetros.
- Pruebas de pipelines de tokenización y preprocesado: al usar un tokenizer byte-level BPE propio con vocabulario de 12.288 tokens, sirve para validar herramientas de tokenización, conversión de formatos y verificación de equivalencia numérica entre implementaciones.
- Desarrollo y depuración de infraestructura de inferencia: su tamaño reducido permite probar servidores, cuantizaciones y rutas de despliegue en hardware modesto antes de escalar a modelos mayores.
- Generación de texto de relleno y prototipado rápido: para demos, tests de interfaz o generación de texto sintético en inglés donde no se requiera calidad alta ni coherencia prolongada.
- Reproducción de recetas de optimizadores híbridos: el reparto Muon/AdamW documentado sirve para experimentar con esquemas de optimización en modelos pequeños sin coste elevado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| Minimal EN validation (split completo) | Loss | 2,4507743919 |
| BLiMP | Accuracy | 0,780358209 |
| LAMBADA OpenAI | Accuracy | 0,3132156026 |
| LAMBADA OpenAI | Perplexity | 42,073792848 |
| HellaSwag | Accuracy normalizada | 0,3043218482 |
| PIQA | Accuracy normalizada | 0,6169749728 |
| SciQ | Accuracy normalizada | 0,643 |
| ARC-Easy | Accuracy normalizada | 0,4255050505 |
| ARC-Challenge | Accuracy normalizada | 0,2474402730 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos (127,8 M de parámetros) más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para contextos de 2.048 tokens.
- En fp16/bf16: alrededor de 0,26 GB de pesos; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, sin restricciones prácticas; incluso en iGPU y en CPU con rendimiento aceptable.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requerido por la clase `PollockForCausalLM`); otras rutas como vLLM, llama.cpp, Ollama o TGI no están documentadas en la información disponible y probablemente requieran conversión manual de pesos y definición de arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Pollock 1.6 (r008) | 127,8 M | 2.048 | other (términos del dataset) | Base, solo inglés, SwiGLU, Muon + AdamW |
| GPT-2 small | 124 M | 1.024 | MIT | Referencia histórica; MLP GELU, tokenizer BPE de 50.257 tokens |
| nanoGPT (config. por defecto) | ~124 M | variable | MIT | Implementación educativa de referencia; sin SwiGLU por defecto |
| Pythia-160M | 160 M | 2.048 | Apache 2.0 | Suite de investigación con checkpoints intermedios y datos públicos |

La comparación de rendimiento frente a estas alternativas no está disponible en la información proporcionada; los benchmarks publicados por el autor no incluyen resultados de modelos de referencia.

## Limitaciones y advertencias

- Modelo base no instruido: no sigue instrucciones ni mantiene diálogos coherentes; no debe usarse como asistente conversacional.
- Solo inglés: no hay soporte multilingüe documentado; el corpus es exclusivamente anglófono.
- Contexto limitado a 2.048 tokens, insuficiente para tareas de documento largo o recuperación extensa.
- Riesgo alto de alucinación y de generación incoherente en secuencias largas, propio de un modelo de 128 M de parámetros con 15.700 millones de tokens de exposición.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Licencia `other` con nombre `mixed-upstream-dataset-terms`: las condiciones de uso comercial dependen de los términos agregados de las 15 fuentes del corpus; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- El autor declara explícitamente que el modelo no está destinado a producción ni a usos de alto riesgo.
- Requiere `trust_remote_code=True` y una clase personalizada, lo que añade riesgo de seguridad y complejidad de despliegue frente a arquitecturas estándar.
- No se documentan sesgos específicos ni evaluaciones de seguridad; al entrenarse sobre un corpus subjetivamente seleccionado, pueden persistir sesgos de las fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/pollock-mini-lm-125m
- Dataset de entrenamiento: https://huggingface.co/datasets/SlayerLab/minimal-en-corpus-5b
- Licencia: https://huggingface.co/SlayerLab/pollock-mini-lm-125m/blob/main/LICENSE.md
- Historial técnico r008: https://huggingface.co/SlayerLab/pollock-mini-lm-125m/blob/main/training-history/r008.md
- Changelog: https://huggingface.co/SlayerLab/pollock-mini-lm-125m/blob/main/CHANGELOG.md
- nanoGPT (implementación de referencia): https://github.com/karpathy/nanoGPT
