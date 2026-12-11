# pilipalalala/qwen4_hybrid_300m

## Resumen
HybridLM-300M es un prototipo de arquitectura de modelo de lenguaje publicado por el usuario pilipalalala en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de aproximadamente 301,8 millones de parámetros totales que combina varias técnicas de atención y de mezcla de expertos en una sola pila: un 75 % de las capas usan atención lineal (Gated DeltaNet), un 25 % usan atención dispersa con compresión KV de estilo MLA y, además, incorpora capas MoE de grano fino y módulos de memoria condicionada por n-gramas llamados Engram.

El modelo no es un modelo entrenado y listo para producción, sino una implementación de referencia de una arquitectura híbrida compatible con `transformers` (incluye `Trainer`, `generate()`, `save_pretrained()` y `AutoModelForCausalLM` con `trust_remote_code=True`). Su interés radica en que ejemplifica una tendencia actual: sustituir la atención cuadrática clásica por mecanismos lineales y dispersos, combinándolos con MoE para reducir el coste computacional manteniendo capacidad de representación.

La información pública es muy limitada: no hay datos de entrenamiento, benchmarks ni idiomas declarados, y el repositorio tiene cero descargas y cero likes en el momento de la consulta. Por tanto, esta ficha describe la arquitectura declarada y advierte explícitamente de todo lo que no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: atención lineal (GatedDeltaNetAttention) + MLA con atención dispersa (MLASparseAttention) + MoE + Engram |
| Parametros totales | 301.802.528 |
| Parametros activos | no disponible (MoE con Top-2 de 16 expertos enrutados + 1 compartido, pero sin desglose oficial de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código Python personalizado en el repo) |

## Arquitectura y entrenamiento
La arquitectura se organiza en 16 capas: 12 capas de atención lineal `GatedDeltaNetAttention` (con convolución corta causal, regla Delta con compuerta y caché de estado recursivo O(1)) y 4 capas de `MLASparseAttention`, que combinan compresión KV de bajo rango al estilo DeepSeek-V3 con RoPE desacoplado y un indexador ligero de atención dispersa por bloques. A esto se añade una capa densa SwiGLU y 15 capas MoE de grano fino con 16 expertos enrutados, activación Top-2, un experto compartido y una pérdida auxiliar de equilibrio de carga.

El modelo incorpora además dos módulos Engram en las capas 1 y 9: tablas hash de n-gramas multinivel con compuerta dependiente del contexto y convolución causal profunda, que actúan como memoria condicionada. Un `HybridCache` unificado gestiona el estado recursivo de la atención lineal, el KV comprimido de MLA, el indexador disperso y la ventana de tokens históricos del Engram.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens, el uso de RLHF/DPO ni de ninguna fase de ajuste. El autor no documenta resultados de entrenamiento ni curvas de pérdida.

## Capacidades
- Generación de texto autoregresiva mediante `generate()` de `transformers`.
- Compatibilidad con `AutoModelForCausalLM` y `trust_remote_code=True`.
- Soporte de `Trainer`, `save_pretrained()` y `push_to_hub()` para entrenamiento y publicación.
- Arquitectura diseñada para eficiencia en contexto largo gracias a la atención lineal y a la caché recursiva O(1).
- Memoria condicionada por n-gramas (Engram) para reforzar patrones locales.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Investigación en arquitecturas híbridas: sirve como banco de pruebas para comparar atención lineal frente a atención dispersa en tareas controladas, ya que el código es modificable y está integrado en `transformers`.
- Prototipado de modelos pequeños en entornos con recursos limitados: con ~300 M de parámetros y pesos en safetensors, se puede cargar en una GPU de consumo para experimentos de ajuste fino supervisado.
- Estudio de mecanismos MoE de grano fino: permite analizar el comportamiento de 16 expertos con Top-2 y experto compartido en un modelo de escala manejable.
- Evaluación de módulos Engram: útil para medir el impacto de la memoria por n-gramas en tareas de modelado de lenguaje con dependencias locales.
- Docencia y formación: ejemplo didáctico de implementación de caché híbrida (`HybridCache`) y de atención con compresión KV.
- Base para experimentos de decodificación y perplejidad: al ser compatible con `Trainer`, se puede usar para validar pipelines de entrenamiento antes de escalar a modelos mayores.
- No se recomienda su uso en producción real de atención al cliente, generación de código o agentes, dado que no hay evidencia de entrenamiento ni benchmarks publicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en fp32, unos 1,2 GB solo para pesos (301,8 M × 4 bytes); en bf16/fp16, unos 0,6 GB. La caché híbrida (estado recursivo, KV comprimido, indexador y ventana Engram) añade consumo adicional no cuantificado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para pruebas en precisión reducida; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas según el tamaño del lote.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB o más, aunque no se ha verificado oficialmente.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de código personalizado hace improbable su integración directa sin adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HybridLM-300M (pilipalalala) | 301,8 M | no disponible | Apache 2.0 | Hugging Face, código personalizado |
| Qwen2.5-0.5B | ~500 M | 32 K (según versión) | Apache 2.0 | Hugging Face, ampliamente soportado |
| SmolLM2-360M | ~360 M | 8 K (según versión) | Apache 2.0 | Hugging Face, soporte nativo en transformers |
| TinyLlama-1.1B | ~1,1 B | 2 K | Apache 2.0 | Hugging Face, muy extendido |

La comparación es orientativa: los modelos de la tabla son modelos entrenados y evaluados, mientras que HybridLM-300M es un prototipo arquitectónico sin benchmarks publicados. No se dispone de datos de rendimiento para comparar de forma cuantitativa.

## Limitaciones y advertencias
- No hay información sobre datos de entrenamiento, por lo que se desconocen sesgos y calidad real del modelo.
- Riesgo elevado de alucinación y de salidas incoherentes si los pesos no han sido entrenados o lo han sido de forma limitada.
- Longitud de contexto no documentada; la caché híbrida puede comportarse de forma distinta a la esperada en secuencias largas.
- Idiomas soportados no declarados; no se garantiza un buen rendimiento en castellano ni en ningún otro idioma.
- Requiere `trust_remote_code=True` y ejecución de código Python del repositorio, lo que implica riesgos de seguridad en entornos no controlados.
- Compatibilidad limitada con herramientas estándar de inferencia (vLLM, llama.cpp, Ollama) al tratarse de una arquitectura personalizada.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de entrenamiento verificado hace desaconsejable su uso en producción.
- El repositorio tiene cero descargas y cero likes, sin evidencia de validación por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/pilipalalala/qwen4_hybrid_300m
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
