# nkkbr/Mini-K3-1H-decay-g2-v2_C

## Resumen

Mini-K3-1H-decay-g2-v2_C es un checkpoint de preentrenamiento de aproximadamente mil millones de parámetros lógicos publicado por el usuario nkkbr en Hugging Face. Forma parte de una familia de veinte arquitecturas comparadas de forma controlada que reproducen a pequeña escala los operadores del modelo Kimi-K3: KDA (atención lineal con decaimiento), Gated MLA, Attention Residuals por bloques, Stable LatentMoE, activaciones SiTU, puertas de salida y Quantile Balancing. El objetivo es estudiar cómo afectan variaciones concretas de arquitectura al entrenamiento, no ofrecer un modelo listo para producción.

Esta variante concreta corresponde a un experimento de granularidad de decaimiento con dos grupos contiguos por cabeza en las capas KDA. El run original se detuvo antes del checkpoint de inicialización por una discrepancia en el diseño serializado de `dt_bias`; se reinició desde cero tokens manteniendo el orden de datos, la semilla y la receta de optimizador originales, cambiando únicamente la serialización portátil. El checkpoint final ha consumido 16.000 millones de tokens objetivo con una longitud de secuencia de 8192.

Es relevante ahora porque permite a investigadores reproducir y comparar ablaciones arquitectónicas de Kimi-K3 a escala asequible, con manifiestos JSON que documentan revisiones de datos, hashes de schedule y configuración de optimizador. No es un asistente: es un checkpoint intermedio de investigación sin post-entrenamiento ni evaluación downstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido: 9 capas KDA (atención lineal) + 4 capas Gated MLA, con MoE enrutado |
| Parámetros totales | 1.015.025.092 |
| Parámetros activos | 351.800.772 por token |
| Longitud de contexto | 8192 tokens (longitud de entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), con código standalone `modeling_mini_k3.py` y `configuration_mini_k3.py` |

## Arquitectura y entrenamiento

El modelo tiene 13 capas decoder: 9 capas KDA en los índices [1, 2, 3, 5, 6, 7, 9, 10, 11] y 4 capas Gated MLA en [4, 8, 12, 13]. La anchura oculta es 1024, con 12 cabezas de atención y anchura de cabeza KDA de 128. La convolución causal depthwise de KDA usa kernel de 4, y esta variante emplea 2 grupos de decaimiento contiguos por cabeza. MLA usa modo posicional NoPE y puerta de salida activada. Hay 1 capa densa antes del bloque MoE, con 64 expertos enrutados, 2 compartidos y top-k de 4, y anchura oculta de experto enrutado de 512. El bloque de Attention Residuals tiene tamaño 4. El vocabulario es de 163840 tokens, con BOS 163584, EOS de generación 163586 y PAD 163839.

El entrenamiento consumió 16.000 millones de tokens objetivo válidos en 24.415 pasos de optimizador, con secuencia de 8192 y dtype BF16 (estado de decaimiento KDA, convolución, normalización y control del router en FP32). La receta usa Muon por cabeza para matrices Q/K/V expandidas por cabeza, Muon para el resto de matrices, AdamW para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza, decaimiento coseno, 1 % de warmup lineal y Quantile Balancing online con histograma de 1000 bins. El router selecciona expertos con scores sesgados y los combina con scores sigmoideos sin sesgo renormalizados. No hubo post-entrenamiento. Los documentos empaquetados están aislados: MLA usa máscara causal bloqueada por documento y KDA reinicia estado recurrente e historial de convolución corta Q/K/V en cada frontera de segmento.

## Capacidades

- Generación de texto autoregresiva a nivel de token, como checkpoint de preentrenamiento.
- Modelado de lenguaje con contexto de hasta 8192 tokens.
- Razonamiento y conocimiento factual limitados por el tamaño y la ausencia de post-entrenamiento.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas.
- Sin modo thinking, visión ni audio.
- Capacidad de servir como banco de pruebas para comparar variantes arquitectónicas de Kimi-K3.

## Casos de uso

- Ablación arquitectónica controlada: comparar esta variante de 2 grupos de decaimiento KDA contra las otras 19 arquitecturas del mismo estudio, usando los manifiestos JSON para verificar que datos, semilla y optimizador son idénticos.
- Investigación sobre atención lineal: analizar cómo la granularidad de decaimiento en KDA afecta a la perplejidad de desarrollo a lo largo de 16.000 millones de tokens, con métricas NLL registradas en W&B y JSONL.
- Estudio de MoE a pequeña escala: examinar el comportamiento del router con 64 expertos enrutados, top-k 4 y Quantile Balancing, útil para validar recetas de enrutamiento antes de escalar.
- Reproducción de experimentos: el código standalone (`modeling_mini_k3.py`, `configuration_mini_k3.py`) y los scripts `initialize_model.py` y `smoke_test.py` permiten cargar el modelo sin depender del checkout original de entrenamiento.
- Validación de serialización de checkpoints: este run documenta un fallo de layout de `dt_bias` y su corrección, por lo que sirve como caso de estudio de portabilidad de checkpoints entre entrenamiento y distribución.
- Base para experimentos de continuación de preentrenamiento: al ser un checkpoint intermedio con estado de optimizador no publicado, puede usarse para probar recetas de fine-tuning o continuación desde pesos BF16 en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo durante el entrenamiento en W&B y en las métricas JSONL del run.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB solo para pesos (1,015 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 3 y 5 GB según longitud de secuencia y batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 en batch pequeño; A100, H100 o RTX 4090 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y similares.
- Opciones de despliegue: el repositorio incluye código PyTorch standalone; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF ni convertidores publicados, la integración en esos motores requeriría trabajo adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-decay-g2-v2_C | 1.015 M | 352 M | 8192 | no disponible | Hugging Face, checkpoint de investigación |
| Kimi-K3 (referencia a escala completa) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Otras variantes Mini-K3-1H del mismo estudio | ~1.000 M | no disponible | 8192 | no disponible | mismas condiciones, 20 arquitecturas comparadas |

No se dispone de datos de benchmarks ni de especificaciones de modelos externos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento intermedio, no un asistente: no sigue instrucciones y no debe usarse en producción conversacional.
- No ha sido evaluado en tareas downstream; su calidad real se desconoce.
- Los rankings arquitectónicos a esta escala y con longitud de entrenamiento de 8192 tokens necesitan confirmación antes de extrapolarse a Kimi-K3 completo.
- Las salidas pueden ser inexactas, sesgadas, inseguras o repetitivas, según advierte el autor.
- La licencia no está disponible, por lo que el uso comercial queda sin marco legal claro.
- Los idiomas soportados no están documentados.
- El estado del optimizador no se publica, lo que limita la reproducción exacta del entrenamiento.
- Este run requirió reinicio por un fallo de serialización de `dt_bias`; aunque se corrigió solo la serialización portátil, conviene verificar los hashes de código y manifiesto incluidos.
- Los datasets de origen conservan sus propias licencias y no se redistribuyen en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-decay-g2-v2_C
- Repositorio del experimento (referenciado en la model card como "experiment repository"): no disponible como URL directa en la información proporcionada
- W&B del run: no disponible como URL directa en la información proporcionada
- Paper de Kimi-K3: no disponible en la información proporcionada
