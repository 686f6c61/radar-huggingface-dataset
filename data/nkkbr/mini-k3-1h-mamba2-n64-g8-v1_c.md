# nkkbr/Mini-K3-1H-mamba2-n64-g8-v1_C

## Resumen

Mini-K3-1H-mamba2-n64-g8-v1_C es un checkpoint de investigación de tipo text-only publicado por el usuario nkkbr en Hugging Face. Se trata de una ablación arquitectónica dentro del backbone Mini-K3, un proxy a pequeña escala inspirado en Kimi-K3, en el que nueve mezcladores de secuencia KDA se han sustituido por mezcladores Mamba-2/SSD, manteniendo el resto del diseño del baseline (capas Gated MLA sin codificación posicional, Stable LatentMoE, Attention Residuals de bloque 4, tokenizador y cabeza de lenguaje no atada). No es una reproducción de Nemotron ni del Kimi-K3 completo: es un experimento controlado para medir el efecto de cambiar el mecanismo de mezcla de secuencias.

El modelo tiene 1.009.273.696 parámetros lógicos totales y 346.049.376 parámetros activos definidos por el proyecto, con una anchura oculta de 1024 y 13 capas de decodificador. Se entrenó desde cero sobre exactamente 16.000.000.000 tokens objetivo válidos, con secuencias de 8.192 tokens y sin post-entrenamiento (no hay instruction tuning ni RLHF). Es, por tanto, un modelo base de investigación, no un asistente listo para producción.

Su relevancia es metodológica: todos los brazos del estudio (cuatro variantes Mamba y la referencia Mini-K3-1H) comparten mezcla de datos tokenizada congelada, orden de datos, semilla e inicialización de parámetros comunes, lo que permite comparaciones limpias. El repositorio incluye además los registros de las pruebas de aislamiento causal entre documentos empaquetados, un detalle poco habitual y valioso para quien quiera auditar el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida transformer-Mamba-2/SSD con MoE (Stable LatentMoE) y Gated MLA NoPE |
| Parámetros totales | 1.009.273.696 |
| Parámetros activos | 346.049.376 (definidos por el proyecto) |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16; controles Mamba y router en FP32) |

Otros datos técnicos relevantes: anchura oculta 1024, 13 capas de decodificador, vocabulario de 163.840 tokens (BOS 163.584, EOS 163.586, PAD 163.839), 64 expertos enrutados y 2 compartidos con top-k 4, y tamaño del repositorio de 16,5 GB.

## Arquitectura y entrenamiento

La arquitectura es híbrida. Nueve capas (índices 1, 2, 3, 5, 6, 7, 9, 10 y 11) usan mezcladores Mamba-2/SSD con expansión 2, 32 cabezas de 64 canales, dimensión de estado 64, 8 grupos B/C y convolución depthwise causal de kernel 4. Las cuatro capas restantes (índices 4, 8, 12 y 13) son Gated MLA en modo NoPE (sin codificación posicional) con puerta de salida. La capa de mezcla de expertos es Stable LatentMoE con 64 expertos enrutados, 2 compartidos y top-k 4. Los Attention Residuals de bloque 4 y la cabeza de lenguaje no atada completan el diseño del baseline Mini-K3-1H.

El entrenamiento consumió 16.000.000.000 objetivos válidos en 24.415 pasos de optimizador, con longitud de secuencia 8.192 y batch local/global de 5/80. Cada ejecución parte de una inicialización aleatoria en el token cero, con checkpoints intermedios en 0,5B, 1B, 2B, 4B, 8B y 12B. El optimizador combina Muon para parámetros matriciales con AdamW como respaldo; los parámetros `A_log`, `D` y `dt_bias` de Mamba quedan exentos de weight decay. Los documentos empaquetados están causalmente aislados: MLA usa atención causal específica por documento y Mamba-2 recibe los mismos IDs indexados tanto en la convolución causal como en el escaneo SSD, reiniciando historial y estado recurrente en cada frontera. La puerta de verificación comprueba que la pérdida sobre un documento posterior produce gradiente exactamente nulo sobre entradas anteriores; la diferencia medida entre documentos empaquetados y lanzados por separado está acotada a 0,03125 por árboles de reducción FP32 distintos.

## Capacidades

- Generación de texto autoregresiva como modelo base preentrenado.
- Razonamiento y modelado de lenguaje general, sin ajuste instructivo.
- Capacidad multilingüe: no documentada; el tokenizador tiene 163.840 entradas pero no se especifica la composición de idiomas.
- Tool calling / function calling: no disponible; no hay post-entrenamiento que lo habilite.
- Soporte de agentes y razonamiento multi-paso: no disponible por la misma razón.
- Capacidades especiales: ninguna declarada (sin visión, audio ni modo thinking).
- Valor como artefacto de investigación: permite estudiar el efecto de sustituir KDA por Mamba-2 en un backbone híbrido con MoE bajo condiciones controladas.

## Casos de uso

- Ablación arquitectónica controlada: comparar esta variante Mamba-2 con las otras tres variantes Mamba y con la referencia Mini-K3-1H usando la misma mezcla de datos, semilla e inicialización, para aislar el efecto del mezclador de secuencias en la perplejidad.
- Investigación sobre eficiencia de estado recurrente: analizar el comportamiento de Mamba-2 con dimensión de estado 64 y 8 grupos B/C en secuencias de 8K, midiendo coste de memoria frente a atención completa.
- Estudio de aislamiento causal en documentos empaquetados: reutilizar los registros de `training/` y los tests multi-frontera y multi-semilla como referencia metodológica para validar pipelines propios de datos empaquetados.
- Reproducción de recetas de preentrenamiento: el repositorio incluye `config.json`, `configuration_mini_k3.py`, `modeling_mini_k3.py`, `mamba2_mixer.py` y tokenizador, lo que permite inicializar el modelo aleatoriamente sin el checkout de entrenamiento y experimentar con la receta.
- Base para fine-tuning exploratorio: al ser un checkpoint base de 1B con 346M parámetros activos, puede servir para probar adaptaciones de dominio a pequeña escala antes de escalar a modelos mayores.
- Docencia y divulgación: ejemplo compacto y auditable de arquitectura híbrida MoE con mezcladores SSM y MLA NoPE, útil para explicar estos componentes con un modelo que cabe en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las métricas de NLL y perplejidad de entrenamiento, así como diagnósticos a nivel de fuente, están en los registros de ejecución, pero no se incluyen cifras en la información proporcionada. Tampoco hay comparaciones numéricas con la referencia Mini-K3-1H ni con las otras variantes Mamba.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB solo para pesos (1.009 millones de parámetros × 2 bytes), más caché de activaciones y estados recurrentes de Mamba; en la práctica, entre 3 y 5 GB para secuencias de 8K.
- En FP32: unos 4 GB solo de pesos, más overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 son válidas. El modelo cabe holgadamente en GPU de consumo.
- Despliegue: al ser un modelo de investigación con código de modelado propio (`modeling_mini_k3.py`, `mamba2_mixer.py`), no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI; la carga estándar es mediante PyTorch y `transformers` con `trust_remote_code` si el autor lo habilita. La ruta Mamba incluida es una referencia diferenciable, no el kernel SSD fusionado usado en entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mini-K3-1H-mamba2-n64-g8-v1_C | 1.009M totales / 346M activos | 8.192 | no disponible | Hugging Face, 26 descargas |
| Mini-K3-1H (referencia del mismo autor) | mismo backbone, mezcladores KDA | 8.192 | no disponible | referenciado en la model card |
| Otras variantes Mamba del estudio | mismo backbone | 8.192 | no disponible | referenciadas en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto y disponibilidad. Para alternativas de propósito general de tamaño similar (por ejemplo, modelos de 1B ampliamente usados), no hay datos en la información disponible que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es un proxy de investigación a pequeña escala; los resultados a este tamaño, mezcla de datos y longitud de fila de 8K necesitan confirmación antes de extrapolarse a Kimi-K3 completo u otros sistemas Mamba.
- No es un asistente ajustado por instrucciones: no debe esperarse comportamiento conversacional, seguimiento de instrucciones ni tool calling.
- Licencia no disponible: no se puede asumir permiso para uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación inherente a un modelo base preentrenado sin alineación.
- Sesgos desconocidos: no se documenta composición del dataset ni filtrado, por lo que no se pueden evaluar sesgos de forma informada.
- Longitud de contexto limitada a 8.192 tokens en entrenamiento; no se documenta extensión por RoPE u otra técnica.
- El estado del optimizador no está publicado, lo que impide reanudar el entrenamiento exactamente.
- El código de modelado es propio y la ruta Mamba incluida es una referencia diferenciable; el rendimiento en inferencia puede diferir del sistema de entrenamiento con kernel fusionado.
- Solo 26 descargas y 1 like en el momento de la consulta: ecosistema mínimo, poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-mamba2-n64-g8-v1_C
- Repositorio con registros de entrenamiento y manifiestos: carpeta `training/` dentro del repositorio de Hugging Face
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada
