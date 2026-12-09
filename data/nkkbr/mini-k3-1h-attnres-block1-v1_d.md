# nkkbr/Mini-K3-1H-attnres-block1-v1_D

## Resumen

Mini-K3-1H-attnres-block1-v1_D es un checkpoint de investigación de tipo text-only publicado por el usuario nkkbr en Hugging Face. Se enmarca en un estudio controlado sobre mecanismos de residuo por atención (Attention Residuals) dentro de una arquitectura inspirada en Kimi-K3, y su única diferencia arquitectónica respecto al baseline Block-4 (`nkkbr/Mini-K3-1H-v2`) es el mecanismo de residuo profundo, aplicado aquí con granularidad de bloque de 1 capa de decoder. No es un modelo listo para producción: es un proxy pequeño de preentrenamiento pensado para aislar el efecto de una decisión de diseño.

El modelo tiene 1.016.780.524 parámetros lógicos y activa 353.556.204 por token, con una arquitectura decoder de 13 capas que combina 9 capas KDA (atención lineal con convolución depthwise causal) y 4 capas Gated MLA con modo posicional NoPE. Incorpora mezcla de expertos con 64 expertos enrutados más 2 compartidos y top-k 4, sobre una anchura oculta de 1024 y 12 cabezas de atención. Se entrenó exactamente con 16.000.000.000 de tokens objetivo válidos, a longitud de secuencia 8192, sin ninguna fase de post-entrenamiento.

Su relevancia es acotada pero clara: sirve como punto de comparación reproducible para estudiar si las variantes de Attention Residuals mejoran el entrenamiento a esta escala, con inicialización canónica por nombre y forma (semilla base 20260914) y un schedule de mezcla de 16B tokens congelado e idéntico entre ejecuciones. No se ha evaluado en tareas downstream y no debe tratarse como un asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido: 13 capas (9 KDA de atención lineal + 4 Gated MLA), MoE con 64 expertos enrutados y 2 compartidos, top-k 4 |
| Parametros totales | 1.016.780.524 (lógicos) |
| Parametros activos | 353.556.204 por token |
| Longitud de contexto | 8.192 (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), con código standalone `modeling_mini_k3.py` y `configuration_mini_k3.py` |

Otros datos técnicos relevantes: anchura oculta 1024, 12 cabezas de atención, anchura de cabeza KDA 128, kernel de convolución depthwise causal KDA de 4, 128 grupos de decaimiento contiguos por cabeza, MLA en modo NoPE con puerta de salida activada, 1 capa densa antes del MoE, anchura oculta de experto enrutado 512, vocabulario de 163840 tokens (BOS 163584, EOS de generación 163586, PAD 163839), dtype BF16 con estado de decaimiento KDA, convolución, normalización y router en FP32. Índices de capas KDA: [1, 2, 3, 5, 6, 7, 9, 10, 11]; índices de capas Gated MLA: [4, 8, 12, 13].

## Arquitectura y entrenamiento

La arquitectura es un decoder híbrido que alterna capas de atención lineal KDA con capas de atención latente multcabecera con puerta (Gated MLA). Las capas KDA usan una convolución depthwise causal de kernel 4 y 128 grupos de decaimiento por cabeza, lo que permite modelar dependencias locales con coste lineal. Las capas MLA operan en modo NoPE (sin codificación posicional explícita) y aplican una puerta sobre la salida. El componente MoE sitúa una capa densa antes del bloque disperso y enruta cada token hacia 4 de 64 expertos, combinándolos con 2 expertos compartidos. La innovación bajo estudio es el mecanismo de residuo: atención por bloques sobre grupos de 1 capa de decoder, frente al PreNorm estándar y a otras granularidades del estudio (Block-4 como baseline).

El entrenamiento consumió 16.000.000.000 de tokens objetivo válidos en 24.415 pasos de optimizador, con secuencias de 8192 y un schedule de mezcla congelado idéntico y en el mismo orden para todas las ejecuciones comparadas. Se usó Muon por cabeza para las matrices Q/K/V expandidas por cabeza, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza, decaimiento coseno, 1% de warmup lineal y Quantile Balancing en línea con histogramas de 1000 bins. El router selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoideas sin sesgo renormalizadas. Los documentos empaquetados están aislados de forma estricta: MLA usa máscara causal bloqueada por documento y KDA reinicia el estado recurrente y el historial de convolución corta Q/K/V en cada frontera de segmento. No hubo post-entrenamiento (ni RLHF ni DPO). Los manifiestos JSON del repositorio contienen las revisiones exactas de las fuentes, cuotas de tokens, hashes de schedule, configuración del optimizador y hashes del split de validación.

## Capacidades

- Generación de texto autoregresiva como modelo base de preentrenamiento, sin ajuste instruccional.
- Modelado de lenguaje con contexto de hasta 8192 tokens, adecuado para documentos empaquetados con aislamiento estricto entre documentos.
- Razonamiento de siguiente token sobre texto; no se documentan capacidades específicas de razonamiento, matemáticas o código evaluadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el vocabulario es de 163840 tokens pero no se especifica la composición lingüística.
- Capacidades especiales: no dispone de modo thinking, visión ni audio; es un modelo exclusivamente de texto.
- Capacidad de servir como sujeto de ablación arquitectónica reproducible gracias a la inicialización canónica por nombre y forma.

## Casos de uso

- Estudio de ablación de mecanismos de residuo: comparar este checkpoint con el baseline Block-4 y las demás variantes del estudio bajo el mismo schedule de 16B tokens para medir el efecto del residuo por atención con granularidad de 1 capa.
- Investigación sobre atención lineal híbrida: analizar el comportamiento de las 9 capas KDA frente a las 4 capas Gated MLA en términos de NLL de desarrollo y perplejidad registrados en W&B y en las métricas JSONL de la ejecución.
- Reproducción de experimentos de preentrenamiento a pequeña escala: el paquete standalone (`modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py`, `smoke_test.py`) permite cargar el modelo sin depender del checkout original de entrenamiento.
- Validación de recetas de optimizador: el uso de Muon por cabeza, QK-Clip y Quantile Balancing en línea queda documentado y es replicable con los manifiestos JSON incluidos.
- Pruebas de infraestructura de inferencia: con 1.016 millones de parámetros lógicos y 353 millones activos, sirve para validar pipelines de carga de safetensors en BF16 y de decodificación con vocabulario de 163840 tokens.
- Generación de texto de dominio general como línea base: útil para obtener perplejidad de referencia en corpus propios antes de escalar a modelos mayores de la familia Kimi-K3.
- Estudio de aislamiento de documentos: la máscara causal bloqueada por documento en MLA y el reinicio de estado en KDA permiten experimentar con entrenamiento sobre documentos empaquetados sin contaminación entre segmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que es un checkpoint intermedio de investigación de preentrenamiento y que no ha sido evaluado en tareas downstream. Solo se registran NLL y perplejidad de desarrollo fijo durante el entrenamiento en W&B y en las métricas JSONL de la ejecución, sin cifras publicadas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.016.780.524 parámetros en BF16, los pesos ocupan aproximadamente 2,0 GB; en FP32, unos 4,1 GB. El estado adicional (decaimiento KDA, convolución, normalización y router en FP32) y el vocabulario de 163840 tokens añaden una sobrecarga modesta. Una estimación práctica razonable es de 4 a 8 GB de VRAM para inferencia en BF16 con contexto moderado, aunque no se proporcionan mediciones oficiales.
- GPU recomendadas: no disponible en la información. Por tamaño, cualquier GPU con al menos 8 GB de VRAM debería poder alojar los pesos en BF16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores), si bien no hay validación publicada.
- Opciones de despliegue: carga mediante PyTorch con el código standalone incluido (`modeling_mini_k3.py`, `configuration_mini_k3.py`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la arquitectura híbrida KDA/MLA con MoE probablemente requiera implementaciones específicas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-attnres-block1-v1_D | 1.016.780.524 | 353.556.204 | 8.192 | no disponible | Hugging Face (34 descargas) |
| Mini-K3-1H-v2 (baseline Block-4) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible | Hugging Face, publicado por separado por el mismo autor |
| Otras variantes del estudio AttnRes (PreNorm y granularidades de bloque) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible | Referenciadas en el repositorio del experimento |

La comparación directa más pertinente es con el baseline `nkkbr/Mini-K3-1H-v2`, que comparte inicialización canónica, schedule de 16B tokens y receta de entrenamiento, y del que este checkpoint solo difiere en el mecanismo de residuo. No se dispone de datos de benchmarks ni de especificaciones completas del baseline en la información proporcionada, por lo que no es posible comparar rendimiento numérico.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento sin post-entrenamiento; no debe tratarse como un asistente que sigue instrucciones.
- No ha sido evaluado en tareas downstream; las conclusiones sobre calidad solo pueden basarse en NLL y perplejidad de desarrollo.
- Los rankings de arquitectura a esta escala y con longitud de entrenamiento de 8192 tokens necesitan confirmación antes de extrapolarse al Kimi-K3 completo.
- Riesgo de salidas inexactas, sesgadas, inseguras o repetitivas, según advierte el propio autor.
- La licencia no está disponible, lo que impide determinar si se permite uso comercial; debe consultarse con el autor antes de cualquier uso en producción.
- Los idiomas soportados no están documentados, por lo que no se puede garantizar un comportamiento adecuado en castellano u otras lenguas.
- El estado del optimizador no se publica deliberadamente, lo que limita la reanudación exacta del entrenamiento.
- Los datasets de origen conservan sus propias licencias y términos; el repositorio no redistribuye su texto.
- No se documentan cuantizaciones ni soporte en frameworks de inferencia de alto rendimiento, lo que complica un despliegue eficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-attnres-block1-v1_D
- Baseline Block-4: https://huggingface.co/nkkbr/Mini-K3-1H-v2
- Repositorio del experimento (referenciado en la model card, sin URL explícita): no disponible
- Paper, blog o demo: no disponible
