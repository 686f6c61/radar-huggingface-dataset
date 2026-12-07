# reaperdoesntknow/TameLM

## Resumen

TameLM es un checkpoint de modelo de lenguaje de tipo experimental publicado por el usuario reaperdoesntknow en Hugging Face. Se presenta como una implementación de una arquitectura propia denominada TAMELM (model type `tamelm_two_axis`), que combina atención enrutada, atención de profundidad y una mezcla de expertos (MoE) sin descarte de tokens (dropless). No es una arquitectura nativa de Transformers: requiere código personalizado (`modeling_tamelm.py`) y ejecución con remote code habilitado. El checkpoint cuenta con 1.431.506.840 parámetros totales según los pesos en safetensors y un repositorio de 11,5 GB.

El modelo se enmarca explícitamente como un concepto de investigación sobre una configuración arquitectónica concreta, no como un modelo listo para producción. La model card es inusualmente cauta: advierte que los nombres de arquitectura y los campos de configuración describen la implementación, no una capacidad de razonamiento demostrada ni resultados de benchmarks. No se documenta receta de entrenamiento, composición del dataset, número de tokens ni evaluación reproducible.

Su relevancia actual es limitada y acotada al ámbito de la investigación arquitectónica: resulta interesante por su combinación de atención de profundidad, enrutado de atención y un esquema fold/unfold de razonamiento, pero carece de licencia declarada, de idiomas documentados y de cualquier validación empírica publicada. Cualquier uso en producción exigiría una evaluación independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atención enrutada, atención de profundidad y MoE dropless |
| Parametros totales | 1.431.506.840 |
| Parametros activos | no disponible (16 expertos con top-k 2, pero sin desglose de parámetros activos) |
| Longitud de contexto | 8192 tokens (límite configurado) |
| Tipos de cuantizacion | no disponible (dtype configurado: float32; no se publican pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors (con `config.json`, tokenizer y `modeling_tamelm.py`) |

Otros parámetros de configuración publicados: 12 capas, dimensión de embedding 768, 32 cabezas de query, 2 cabezas key/value, dimensión oculta de experto 1536, modo de profundidad `attention` con dimensión 256, 8 cabezas de profundidad y 4 slots de profundidad, backend de atención `flex`, backend de expertos `grouped`, vocabulario de 49152 tokens y versión de Transformers registrada 5.5.0. El uso de caché está desactivado (`use_cache: false`).

## Arquitectura y entrenamiento

La arquitectura es un transformer de 12 capas con un esquema de atención particular: 32 cabezas de query frente a solo 2 cabezas key/value (atención con compartición de claves/valores), backend FlexAttention y un módulo de atención de profundidad con 256 dimensiones, 8 cabezas y 4 slots. La capa MoE emplea 16 expertos con top-k 2 y dimensión oculta de 1536, con backend de GEMM agrupado (Triton). El export incluye además la implementación `FoldUnfoldReasoning`, configurada con `reasoning_mode="fold_unfold"`, 3 pasos de razonamiento, 2 slots, 4 cabezas, lectura directa, fold inicial, revisión completa y sesgo de posición relativa, junto con embeddings sinusoidales y 2 bancos de expertos con top-k 2 por banco.

No se documenta ningún dato sobre entrenamiento: ni número de tokens, ni composición del dataset, ni licencias de los datos, ni duración, ni optimizador, ni hardware, ni criterios de selección de checkpoint. Tampoco se indica si hubo RLHF, DPO u otra fase de alineamiento. La model card insiste en que los ajustes arquitectónicos no constituyen resultados de razonamiento medidos, y que el dtype configurado no refleja la precisión de entrenamiento. La implementación incluye alternativas densas/de referencia y aceleración opcional mediante CUDA FlexAttention y Triton grouped-GEMM, cuya compatibilidad depende del runtime, el hardware y los paquetes instalados.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`), condicionada a que el código personalizado cargue correctamente en el entorno.
- Arquitectura con mezcla de expertos (16 expertos, top-k 2) que, en teoría, permite mayor capacidad por parámetro activo, aunque no se publica el número de parámetros activos.
- Mecanismo de razonamiento fold/unfold configurado (3 pasos, revisión completa), sin evidencia publicada de su eficacia.
- Atención de profundidad con 4 slots y 8 cabezas, orientada a procesar información en varias pasadas internas.
- Ventana de contexto configurada de 8192 tokens; no se ha validado la calidad en contexto largo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado como capacidad funcional.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles.

## Casos de uso

- Investigación en arquitecturas de atención: el modelo sirve como banco de pruebas para estudiar atención enrutada, atención de profundidad y MoE dropless en un checkpoint de 1,4 mil millones de parámetros, comparando su comportamiento con implementaciones densas de referencia incluidas en el propio código.
- Estudio del esquema fold/unfold de razonamiento: permite experimentar con los 3 pasos de razonamiento y la revisión completa configurados, midiendo si aportan mejoras en tareas de deducción multi-paso frente a la variante sin fold.
- Análisis de eficiencia de MoE con top-k 2: útil para medir el equilibrio entre 16 expertos y el coste computacional real, así como el rendimiento del backend Triton grouped-GEMM en distintas GPU.
- Reproducción y auditoría de código personalizado: al requerir `modeling_tamelm.py` y remote code, es un caso práctico para validar flujos de carga segura, fijado de revisiones y revisión de implementaciones no nativas de Transformers.
- Evaluación de robustez y sesgos en modelos no alineados: al no documentarse RLHF ni evaluación de seguridad, sirve para estudiar el comportamiento de un modelo base sin alineamiento explícito en tareas controladas de laboratorio.
- Pruebas de integración con FlexAttention: permite verificar la compatibilidad del backend `flex` con distintas versiones de PyTorch y CUDA en pipelines de investigación, antes de adoptar arquitecturas similares en entornos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no se afirman puntuaciones de benchmark, mejoras comparativas ni garantías de preparación para producción.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 5,7 GB solo para pesos (1,43 mil millones de parámetros × 4 bytes), más activaciones, caché de atención y buffers del tokenizer; en la práctica, se recomienda reservar al menos 10-12 GB para contexto moderado.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), por lo que no hay estimaciones oficiales para 8 o 4 bits; una cuantización a 8 bits reduciría los pesos a unos 1,4 GB y a 4 bits a unos 0,7 GB, pero requeriría conversión manual y validación del código personalizado.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo con 12-16 GB de VRAM o más (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4090), aunque la compatibilidad de FlexAttention y Triton grouped-GEMM depende del hardware y de las versiones instaladas.
- Para entornos de servidor, A100 o H100 ofrecerían margen amplio, pero no hay datos de throughput ni latencia publicados.
- Opciones de despliegue: al ser código personalizado con `auto_map`, requiere Transformers con remote code habilitado; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF dificulta su uso en llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La configuración registra `use_cache: false`, lo que previsiblemente penaliza la generación autoregresiva al no reutilizar la caché KV.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TameLM | 1,43 mil millones | 8192 | TAMELM (MoE, atención de profundidad) | no disponible | Hugging Face, código personalizado |
| Modelos densos tipo ~1,5B (p. ej., variantes de la familia Qwen o Llama) | ~1,5 mil millones | variable, habitualmente 32k o más | Transformer denso estándar | normalmente permisiva (Apache 2.0 o similar) | Hugging Face, soporte nativo en Transformers y vLLM |
| Modelos MoE pequeños de investigación | variable | variable | MoE con top-k | variable | Hugging Face, a menudo con código personalizado |

La comparación cuantitativa de rendimiento no está disponible porque TameLM no publica benchmarks. Frente a modelos densos de tamaño similar, sus diferencias principales son la arquitectura no estándar, la ausencia de licencia declarada, la falta de idiomas documentados y la necesidad de ejecutar código remoto, lo que lo sitúa en un plano de investigación más que de uso práctico.

## Limitaciones y advertencias

- No se declara licencia en el repositorio; es imprescindible confirmar los términos con el propietario antes de redistribuir o desplegar, y las notas de terceros no constituyen una licencia global del checkpoint.
- El modelo requiere ejecución de código remoto (`modeling_tamelm.py`); debe revisarse la implementación y fijarse una revisión concreta del repositorio para garantizar reproducibilidad.
- No hay receta de entrenamiento, evaluación reproducible ni criterios de selección de checkpoint documentados.
- No se han publicado benchmarks, por lo que no existe evidencia de calidad en razonamiento, código, matemáticas o multilingüismo.
- Riesgo de alucinación y de contenido sesgado o inseguro: la model card recomienda evaluar precisión, sesgo, memorización y seguridad antes de usar las salidas en cualquier aplicación.
- La ventana de 8192 tokens es un límite configurado, no una garantía de calidad en contexto largo.
- `use_cache: false` puede degradar la latencia en generación larga.
- La compatibilidad de FlexAttention y Triton grouped-GEMM depende del runtime y del hardware; no se ha validado una receta de carga y generación de extremo a extremo.
- No se declaran idiomas soportados; el comportamiento en castellano no está verificado.
- No se ofrecen pesos cuantizados oficiales, lo que limita el despliegue en hardware modesto sin trabajo adicional de conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/TameLM
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/TameLM/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/config.json
- Implementación personalizada: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/modeling_tamelm.py
