# tuzuri-llm/Tuzuri-0.1B

## Resumen

Tuzuri-0.1B es un modelo de lenguaje de tipo decoder-only para diálogo en japonés, desarrollado desde cero (pesos inicializados aleatoriamente, sin partir de un checkpoint preentrenado) en el marco del proyecto Tuzuri LLM. Con 138,4 millones de parámetros, se sitúa en la clase 0,1B y está implementado en PyTorch nativo, no como un paquete `transformers.AutoModelForCausalLM`, por lo que requiere cargar su propia implementación (`trainer.py` y `model_source/`) junto con el tokenizer SentencePiece.

El modelo tiene dos propósitos declarados por el autor: servir de banco de pruebas para validar arquitectura, bucle de entrenamiento, tokenizer, conversión y despliegue antes de escalar al futuro Tuzuri-1B, y ofrecer un LLM japonés ligero para uso local y orientado a navegador. La arquitectura soporta hasta 2.048 tokens de contexto, aunque esta versión se entrenó con secuencias de solo 384 tokens, lo que limita de facto su uso en contextos largos.

Es relevante ahora como artefacto de investigación reproducible: incluye informes de conversión con hashes SHA-256 y verificación de integridad, código de entrenamiento y un ejemplo de carga verificado. No obstante, el propio autor lo etiqueta como experimental y no apto para producción ni para decisiones de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `TuzuriDecoderOnly` (Transformer decoder-only) |
| Parametros totales | 163.603.200 (safetensors); la model card declara 138.437.376 (~138,4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (arquitectura); entrenado con 384 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32); tokenizer SentencePiece (`tokenizer_v4.model`) |

Otras especificaciones: 16 capas, hidden size 768, 12 cabezas de atención, FFN de 2.048 con SwiGLU, vocabulario de 32.768, RoPE con `rope_theta = 10000.0`, RMSNorm, weight tying entre embeddings de entrada y salida, dtype float32, framework PyTorch.

## Arquitectura y entrenamiento

Tuzuri-0.1B es un Transformer decoder-only con atención multi-cabeza estándar (12 cabezas), normalización RMSNorm, activación SwiGLU en la FFN y codificación posicional rotatoria RoPE. Emplea weight tying entre la matriz de embeddings de entrada y la proyección de salida, lo que reduce el número de parámetros efectivos. El tokenizer es SentencePiece con un vocabulario de 32.768 tokens. La arquitectura admite hasta 2.048 tokens de contexto, pero el entrenamiento se realizó con una longitud máxima de secuencia de 384 tokens.

El entrenamiento partió de pesos inicializados aleatoriamente, con objetivo autoregresivo de predicción del siguiente token. No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del corpus, ni si hubo etapas de RLHF, DPO u optimización por preferencias; la model card indica explícitamente la ausencia de RLHF y de alineamiento de seguridad dedicado. El repositorio incluye el bucle de entrenamiento (`trainer.py`), los checkpoints best y last, y un informe de conversión (`CONVERSION_REPORT.json`) con estado PASS que verifica que el state dict en safetensors coincide exactamente con los checkpoints PyTorch originales (mismas claves, formas, dtypes y valores; diferencia máxima de logits de 0.0).

## Capacidades

- Generación de texto conversacional en japonés con formato de prompt `User:` / `Assistant:` y línea opcional `System:`.
- Diálogo multi-turno repitiendo las líneas `User:` / `Assistant:`.
- Predicción autoregresiva del siguiente token con muestreo desde los logits de la última posición.
- Capacidad de continuación de texto y respuestas breves dentro de la ventana entrenada (384 tokens).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo limitado al japonés; no se declaran otras lenguas.

## Casos de uso

- Investigación sobre modelos de lenguaje japoneses de pequeño tamaño: sirve como base reproducible para estudiar dinámicas de entrenamiento, tokenización y generación en un régimen de ~138M parámetros con coste computacional mínimo.
- Validación de pipeline antes de escalar a Tuzuri-1B: permite probar bucle de entrenamiento, conversión a safetensors, evaluación y despliegue en un modelo barato de entrenar, detectando fallos antes de invertir en el modelo mayor.
- Reproducción de la ejecución de entrenamiento registrada: el repositorio incluye `trainer.py`, configuración y checkpoints, lo que facilita replicar o continuar el entrenamiento en entornos académicos.
- Demo interactiva en navegador: el Space de Hugging Face (ZeroGPU con fallback a CPU) permite probar el diálogo japonés sin infraestructura propia, útil para demostraciones y docencia.
- Inferencia local en CPU para experimentos: al ser un modelo de ~138M parámetros en float32 (654 MB por checkpoint), puede ejecutarse en portátiles convencionales para pruebas de generación y comparación de métricas a nivel de token.
- Comparación de métricas token-level frente a comportamiento generativo: adecuado para estudiar la brecha entre perplejidad y calidad de texto en modelos pequeños, un fenómeno recurrente en esta escala.
- Prototipado de interfaces conversacionales en japonés de bajo coste: con la advertencia de que la calidad es experimental y no apta para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que solo se realizaron pequeñas comprobaciones internas y que no se reclama ninguna puntuación en benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en float32 para los pesos (654 MB por checkpoint), más overhead de activaciones y tokenizer; en la práctica, menos de 2 GB para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo, que también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: inferencia nativa en PyTorch mediante `load_safetensors_example.py` y `trainer.py`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que no es un paquete `transformers` estándar y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponible; el autor no publica cifras. El Space de demostración usa ZeroGPU con fallback a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tuzuri-0.1B | ~138,4M (card) / 163,6M (safetensors) | 2.048 (entrenado a 384) | MIT | Hugging Face, PyTorch nativo | Experimental, solo japonés, sin benchmarks |
| Modelos comparables de la clase 0,1B en japonés | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información verificada sobre alternativas directamente comparables en la misma categoría (modelos japoneses de ~0,1B) dentro del material proporcionado, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como artefacto de investigación y lo declara no apto para producción, decisiones de alto riesgo ni uso como asistente general.
- Riesgo de repeticiones, errores factuales, respuestas incompletas, texto incoherente y japonés poco natural, según la propia model card.
- Sin RLHF, sin optimización por preferencias y sin alineamiento de seguridad dedicado; no hay filtros de contenido documentados.
- Contexto efectivo limitado: aunque la arquitectura soporta 2.048 tokens, el entrenamiento se hizo con 384, por lo que contextos más largos quedan fuera de las condiciones de entrenamiento.
- Monolingüe en japonés; no se declara soporte de otros idiomas.
- Discrepancia entre el recuento de parámetros de la model card (138.437.376) y el de safetensors (163.603.200); conviene verificar el estado exacto del checkpoint antes de integrarlo.
- No es un paquete `transformers` estándar: requiere cargar la implementación propia, lo que complica la integración con ecosistemas como vLLM, TGI o llama.cpp.
- Licencia MIT: permisiva para uso comercial, pero la calidad experimental y la ausencia de alineamiento desaconsejan ese uso en la práctica.
- Sin benchmarks públicos: no es posible evaluar su rendimiento frente a alternativas con datos objetivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuzuri-llm/Tuzuri-0.1B
- Demo en navegador (Space): https://huggingface.co/spaces/keizodev/tuzuri-0.1b-demo
- Página del proyecto: https://llmresearch.site
