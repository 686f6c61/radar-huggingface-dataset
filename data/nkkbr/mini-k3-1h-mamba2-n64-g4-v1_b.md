# nkkbr/Mini-K3-1H-mamba2-n64-g4-v1_B

## Resumen

Mini-K3-1H-mamba2-n64-g4-v1_B es un checkpoint de investigación publicado por el usuario nkkbr en Hugging Face. Se trata de un experimento de ablación arquitectónica dentro del backbone Mini-K3, una versión reducida de la arquitectura Kimi-K3 orientada al preentrenamiento a pequeña escala. En concreto, el autor sustituye nueve de los mezcladores de secuencia KDA del diseño base por mezcladores Mamba-2/SSD, manteniendo intactos el resto de componentes: cuatro capas Gated MLA con modo posicional NoPE, un enrutador Stable LatentMoE, residuales de atención por bloques de 4, tokenizador y cabeza de lenguaje no atada.

El modelo tiene 1.004.532.064 parámetros lógicos (de los cuales 341.307.744 se consideran activos según la definición del proyecto), una anchura oculta de 1024 y 13 capas decodificadoras. Se ha entrenado desde cero sobre 16.000 millones de tokens objetivo válidos, con secuencias de 8192 tokens, en BF16 (con parámetros de control de Mamba y del enrutador en FP32). No incluye ninguna fase de post-entrenamiento, por lo que no es un asistente instruido.

Su relevancia es metodológica: permite comparar el comportamiento de mezcladores SSM frente a atención en un mismo esqueleto, con semilla, orden de datos y regla de inicialización congelados, y con pruebas explícitas de aislamiento causal entre documentos empaquetados. Es un proxy de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Transformer-Mamba2 (9 capas Mamba-2/SSD + 4 capas Gated MLA, MoE enrutado) |
| Parametros totales | 1.004.532.064 |
| Parametros activos | 341.307.744 (según definición del proyecto) |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16; controles Mamba y router en FP32) |

Detalles adicionales de arquitectura: anchura oculta 1024, 13 capas decodificadoras; índices de capa Mamba-2 `[1, 2, 3, 5, 6, 7, 9, 10, 11]` y Gated MLA `[4, 8, 12, 13]`; Mamba-2 con expansión 2, 32 cabezas × 64 canales, dimensión de estado 64, 4 grupos B/C y convolución depthwise causal de kernel 4; MLA en modo NoPE con puerta de salida; 64 expertos enrutados, 2 compartidos y top-k 4; vocabulario 163840, BOS 163584, EOS 163586, PAD 163839.

## Arquitectura y entrenamiento

El modelo combina dos tipos de mezclador de secuencia en una pila de 13 capas. Nueve capas usan Mamba-2/SSD con proyecciones conjuntas y controles de estado (`A_log`, `D`, `dt_bias`), y cuatro capas usan Gated MLA sin codificación posicional (NoPE) con puerta de salida. El bloque MoE es un Stable LatentMoE con 64 expertos enrutados, 2 compartidos y top-k 4. Los residuales de atención se agrupan en bloques de 4. El tokenizador y la cabeza de lenguaje no atada conservan el diseño del baseline Mini-K3-1H.

El entrenamiento consume exactamente 16.000.000.000 objetivos válidos de siguiente token en 24.415 pasos de optimizador, con longitud de secuencia 8192 y lotes local/global de 5/80. Cada ejecución parte de una inicialización aleatoria en el token cero, con checkpoints intermedios en 0,5B, 1B, 2B, 4B, 8B y 12B. El optimizador combina Muon para parámetros matriciales y AdamW como respaldo, con exención de weight decay para `A_log`, `D` y `dt_bias`. Los documentos empaquetados están causalmente aislados: MLA usa atención causal específica por documento y Mamba-2 recibe los mismos identificadores de documento indexados tanto en la convolución causal como en el escaneo SSD, reiniciando historial y estado recurrente en cada frontera. El autor reporta pruebas de aislamiento multi-frontera y multi-semilla, una compuerta de kernels fusionados y tres actualizaciones reales de 8K/B5 antes del entrenamiento formal. No hay RLHF, DPO ni ninguna fase de post-entrenamiento.

## Capacidades

- Generación de texto autoregresiva como modelo de lenguaje preentrenado (predicción de siguiente token).
- Razonamiento y código: no se han publicado evaluaciones específicas; el modelo solo ha recibido preentrenamiento, sin ajuste instructivo.
- Tool calling / function calling: no soportado de forma nativa (no hay post-entrenamiento).
- Agentes y razonamiento multi-paso: no disponible como capacidad fiable; requiere ajuste posterior.
- Capacidades multilingües: no documentadas; el vocabulario es de 163.840 entradas pero no se especifica la composición idiomática.
- Capacidad especial: modo de investigación para ablación de mezcladores (Mamba-2 frente a KDA) con aislamiento causal entre documentos empaquetados.
- Sin visión ni audio: el checkpoint es explícitamente text-only.

## Casos de uso

- Ablación arquitectónica controlada: comparar el rendimiento de mezcladores Mamba-2 frente a KDA manteniendo semilla, orden de datos, tokenizador e inicialización comunes; útil para investigadores que estudian SSM frente a atención en regímenes de ~1B parámetros.
- Estudio de eficiencia de contexto largo: con 8192 tokens de secuencia de entrenamiento y estado recurrente de dimensión 64, sirve para medir coste y calidad en tareas de modelado de lenguaje con documentos empaquetados y fronteras estrictas.
- Investigación sobre MoE en modelos pequeños: el enrutador con 64 expertos, 2 compartidos y top-k 4 permite analizar equilibrio de carga, colapso de expertos y latencia en un modelo de 1B.
- Reproducción de recetas de preentrenamiento: los manifiestos y registros de compuertas incluidos en `training/` permiten replicar el pipeline de datos y las pruebas de aislamiento causal.
- Base para ajuste fino posterior: al ser un checkpoint preentrenado limpio, puede servir como punto de partida para SFT o DPO en dominios concretos, aunque su tamaño limita la calidad frente a modelos mayores.
- Validación de kernels: el código incluye una ruta Mamba portable y diferenciable, útil para verificar implementaciones fusionadas de SSD antes de escalar.
- Docencia y experimentación con arquitecturas híbridas: el paquete autocontenido (`config.json`, `configuration_mini_k3.py`, `modeling_mini_k3.py`, `mamba2_mixer.py`) permite inicializar el modelo aleatoriamente sin el checkout de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que las métricas de NLL/perplejidad y diagnósticos se encuentran en los registros de ejecución, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB solo para pesos (1.004.532.064 × 2 bytes), más activaciones y estado recurrente; en la práctica, entre 3 y 6 GB según longitud de contexto y lote.
- En FP32: unos 4 GB solo de pesos.
- Cuantización: no se publican pesos GGUF ni cuantizados; habría que generarlos a partir de los safetensors.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) debería poder cargar el modelo en BF16; A100/H100 para entrenamiento o evaluación por lotes.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas de 8 GB o superiores.
- Opciones de despliegue: PyTorch nativo con el código incluido (`modeling_mini_k3.py`, `mamba2_mixer.py`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la arquitectura híbrida con Mamba-2 probablemente requiera kernels específicos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-mamba2-n64-g4-v1_B | 1,00B (341M activos) | 8.192 | Híbrida Mamba-2 + Gated MLA, MoE | no disponible | Hugging Face |
| Mini-K3-1H (baseline del autor) | ~1,00B | 8.192 | KDA + Gated MLA, MoE | no disponible | Referenciado en la model card |
| Mamba-2 de referencia (paper) | variable | variable | SSM puro | Apache 2.0 (código) | Papers y repos públicos |

La comparación con modelos de propósito general de ~1B (Llama 3.2 1B, Qwen2.5 1.5B, Gemma 2 2B) no es directa: aquellos están post-entrenados para instrucciones y este es un checkpoint de preentrenamiento con fines de ablación. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- No es un asistente instruido: no ha recibido SFT, RLHF ni DPO, por lo que no sigue instrucciones de forma fiable.
- Riesgo de alucinación alto en uso conversacional o de recuperación de hechos, propio de un modelo preentrenado de 1B con 16B tokens.
- Sesgos: no documentados; el dataset de entrenamiento no se describe en detalle, lo que impide evaluar sesgos de dominio o idioma.
- Idiomas: no se especifican los idiomas soportados ni la proporción del corpus.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor.
- Contexto limitado a 8192 tokens de entrenamiento; no se garantiza generalización más allá.
- Arquitectura no estándar: la ruta Mamba incluida es una referencia diferenciable, no el kernel fusionado de entrenamiento, por lo que el rendimiento en inferencia puede diferir.
- Resultados no extrapolables: el propio autor advierte que los resultados a este tamaño y mezcla de datos necesitan confirmación antes de extrapolar a Kimi-K3 completo u otros sistemas Mamba.
- Repositorio de 16,4 GB con 29 descargas y 0 likes: ecosistema mínimo, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-mamba2-n64-g4-v1_B
- Repositorio del autor en Hugging Face (perfil): https://huggingface.co/nkkbr
- Paper de Mamba-2/SSD (referencia arquitectónica): no disponible en la información proporcionada
- Blog o demo oficial: no disponible en la información proporcionada
