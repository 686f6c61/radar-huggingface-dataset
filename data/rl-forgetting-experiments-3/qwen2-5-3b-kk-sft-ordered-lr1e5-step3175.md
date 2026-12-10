# RL-Forgetting-Experiments-3/qwen2.5-3b-kk-sft-ordered-lr1e5-step3175

## Resumen

El modelo `qwen2.5-3b-kk-sft-ordered-lr1e5-step3175` es un checkpoint de ajuste fino supervisado (SFT) publicado por el usuario `RL-Forgetting-Experiments-3` sobre el modelo base Qwen2.5-3B de Alibaba Qwen. Con 3.085.938.688 parámetros (aproximadamente 3,09 mil millones), se trata de un transformer decoder-only de la familia Qwen2, adaptado mediante una única época de SFT con una tasa de aprendizaje de 1e-5 y publicado en el paso de optimizador 3175. El nombre interno del experimento es "kk_ordered", lo que sugiere que forma parte de un estudio comparativo sobre olvido catastrófico (catastrophic forgetting) en el ajuste fino.

El modelo no es un lanzamiento de producción, sino un artefacto de investigación: la model card indica explícitamente que es "inference-complete, not resumable", es decir, que todos los ficheros de pesos necesarios para inferencia están presentes, pero la serialización posterior del estado del optimizador y de los parámetros previos falló, por lo que no se pueden reanudar entrenamientos desde este checkpoint. Esta distinción es relevante para quien evalúe el modelo, ya que limita su uso a inferencia y evaluación, no a continuación de entrenamiento.

El interés de este modelo reside en su valor como evidencia empírica dentro de un experimento controlado sobre olvido catastrófico, más que en sus capacidades absolutas. Al derivar de Qwen2.5-3B, hereda la arquitectura y el tokenizador del modelo base, pero el ajuste fino adicional puede haber alterado su distribución de salida de forma significativa. No se dispone de información sobre el dataset de SFT, los idiomas objetivo ni la licencia, lo que condiciona cualquier evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.085.938.688 (aprox. 3,09 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B soporta hasta 32.768 tokens, pero no se confirma que este checkpoint lo preserve) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 123,4 GB |
| Modelo base | Qwen/Qwen2.5-3B |
| Paso de optimizador | 3175 |
| Epocas de entrenamiento | 1 |
| Tasa de aprendizaje | 1e-5 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B: un transformer decoder-only denso con atención de múltiples cabezas, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). No se trata de un modelo MoE ni de una arquitectura híbrida SSM. Sobre esta base, el autor aplicó una época de SFT con tasa de aprendizaje 1e-5, un valor relativamente bajo que sugiere un ajuste conservador orientado a medir el olvido catastrófico sin destruir completamente las capacidades previas del modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni de innovaciones técnicas como decodificación especulativa o atención lineal. La model card únicamente documenta la existencia de un `delivery_manifest.json` con la línea de linaje y los checksums de los pesos, lo que apunta a una práctica de reproducibilidad centrada en la integridad de los artefactos más que en la documentación del procedimiento de entrenamiento. El fallo en la serialización del estado del optimizador impide reanudar el entrenamiento y sugiere que el pipeline de guardado no se completó correctamente.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` con tag `conversational`, por lo que el modelo está orientado a diálogo multi-turno.
- Razonamiento y código: hereda las capacidades del modelo base Qwen2.5-3B, aunque no se han publicado evaluaciones que confirmen su preservación tras el SFT.
- Soporte de tool calling / function calling: no confirmado en la información disponible; el modelo base Qwen2.5 lo soporta, pero este checkpoint no lo documenta.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se especifican idiomas en la model card.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.
- Inferencia completa: todos los ficheros de pesos necesarios para inferencia están presentes en el repositorio.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como punto de medida en un experimento comparativo de ajuste fino; se usaría para evaluar la degradación de capacidades del modelo base tras una época de SFT con LR 1e-5 en el paso 3175.
- Reproducción de experimentos académicos: dado que el repositorio incluye un manifiesto de linaje y checksums, permite verificar la integridad de los pesos y reproducir evaluaciones sobre el mismo checkpoint exacto.
- Evaluación de la estabilidad del ajuste fino: comparar las salidas de este checkpoint con las de Qwen2.5-3B original en tareas de razonamiento y generación permite cuantificar el desplazamiento de distribución inducido por el SFT.
- Generación de texto conversacional en entornos controlados: el tag `conversational` y el pipeline `text-generation` permiten desplegarlo como chatbot de referencia en pruebas internas, siempre que se valide antes su calidad.
- Baseline en pipelines de evaluación de modelos: puede integrarse como modelo de comparación en suites que midan retención de conocimiento tras ajuste fino, junto a otros checkpoints del mismo experimento.
- Estudio de la relación entre paso de optimizador y degradación: al estar etiquetado con el paso 3175, permite trazar curvas de olvido en función del número de pasos si se dispone de otros checkpoints de la misma serie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,1 GB para pesos; en 4 bits, aproximadamente 1,6 GB.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, L40S o RTX 6000 Ada para despliegues de producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para fp16 con contexto amplio.
- GPU de consumo: cabe en RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB y superiores en fp16; en cuantización 4 bits cabe en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp y Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen2.5-3b-kk-sft-ordered-lr1e5-step3175 | 3,09 B | No disponible | No disponible | Hugging Face (10 descargas) | Checkpoint de investigación, no reanudable |
| Qwen/Qwen2.5-3B | 3,09 B | 32.768 tokens | Apache 2.0 (modelo base) | Hugging Face, ampliamente disponible | Modelo base oficial, documentado y evaluado |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Apache 2.0 | Hugging Face | Variante alineada para instrucciones del mismo base |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Meta | Alternativa de tamaño similar con contexto mucho mayor |

La comparación con el modelo base es la más informativa: este checkpoint no aporta mejoras documentadas sobre Qwen2.5-3B y su interés es experimental. Frente a Llama 3.2 3B, la diferencia principal es la longitud de contexto y el régimen de licencia, aunque en el caso de este checkpoint la licencia no está declarada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; debe contactarse con el autor o asumirse la licencia del modelo base (Apache 2.0) con cautela, ya que el SFT puede introducir obligaciones adicionales no documentadas.
- Checkpoint no reanudable: la serialización del estado del optimizador falló; no es posible continuar el entrenamiento desde este punto.
- Dataset de SFT no documentado: se desconoce la composición, el idioma y el volumen de los datos de ajuste, lo que impide evaluar sesgos introducidos.
- Riesgo de olvido catastrófico: al ser un experimento sobre olvido, es esperable que el modelo haya degradado capacidades del base; no debe asumirse paridad con Qwen2.5-3B sin evaluación previa.
- Riesgo de alucinación: inherente a los modelos de 3 B parámetros; sin datos de alineación posteriores al SFT, el riesgo puede ser mayor que en la variante Instruct oficial.
- Idiomas no especificados: no se garantiza un rendimiento multilingüe; el uso en castellano requiere validación empírica.
- Contexto no confirmado: aunque el base soporta 32.768 tokens, no se documenta que este checkpoint preserve la ventana completa.
- Trazabilidad limitada: solo 10 descargas y 0 likes; no hay evidencia de uso en producción ni de validación por terceros.
- Tamaño del repo desproporcionado (123,4 GB) para un modelo de 3 B: sugiere la presencia de múltiples artefactos de entrenamiento o estados intermedios, lo que complica la descarga y el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RL-Forgetting-Experiments-3/qwen2.5-3b-kk-sft-ordered-lr1e5-step3175
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Variante Instruct del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de text-generation-inference: https://huggingface.co/docs/text-generation-inference
