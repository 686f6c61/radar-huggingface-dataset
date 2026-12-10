# nkkbr/Mini-K3-1H-attnres-block2-v1_B

## Resumen

Mini-K3-1H-attnres-block2-v1_B es un checkpoint de investigación de tipo text-only desarrollado por el usuario nkkbr, concebido como proxy a pequeña escala de la arquitectura Kimi-K3. Se trata de un modelo de 1.016.780.524 parámetros lógicos (353.556.204 activados por token) con arquitectura mixta de mezcla de expertos (MoE) y atención lineal, entrenado únicamente con preentrenamiento sobre 16.000 millones de tokens. Su propósito no es el uso en producción, sino servir como ablación controlada del mecanismo de residuales por profundidad denominado Attention Residuals, comparándolo con el baseline PreNorm y otras granularidades de bloque.

La relevancia de este checkpoint es metodológica: comparte inicialización, mezcla de datos congelada y orden de tokens con otras variantes del estudio, de modo que las diferencias observadas pueden atribuirse a la modificación arquitectónica y no al azar del entrenamiento. El modelo usa 13 capas decodificadoras, de las cuales 9 son KDA (atención lineal con decaimiento) y 4 son Gated MLA con modo posicional NoPE, además de 64 expertos enrutados más 2 compartidos con top-k 4.

No se ha publicado licencia, idiomas soportados ni evaluación downstream. Es un artefacto de investigación intermedio que no debe tratarse como asistente instruccional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer híbrido: 9 capas KDA (atención lineal con decaimiento) + 4 capas Gated MLA con NoPE; MoE con 64 expertos enrutados y 2 compartidos |
| Parametros totales | 1.016.780.524 (lógicos) |
| Parametros activos | 353.556.204 por token |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, con estado de control en FP32 donde la implementación lo define) |

Datos adicionales de arquitectura: anchura oculta 1.024, 12 cabezas de atención, anchura de cabeza KDA 128, kernel de convolución depthwise causal KDA de 4, 128 grupos de decaimiento contiguos por cabeza, 1 capa densa antes del MoE, anchura oculta de experto enrutado 512, mecanismo residual de atención por bloques de 2 capas decodificadoras. Índices de capas KDA: [1, 2, 3, 5, 6, 7, 9, 10, 11]; índices de capas Gated MLA: [4, 8, 12, 13]. Vocabulario 163.840, BOS 163.584, EOS de generación 163.586, PAD 163.839.

## Arquitectura y entrenamiento

El modelo es un decoder de 13 capas que alterna capas KDA (atención lineal con decaimiento y convolución depthwise causal de kernel 4) con capas Gated MLA en modo posicional NoPE y puerta de salida activada. La capa MoE emplea 64 expertos enrutados y 2 compartidos, con top-k 4 y anchura de experto 512; el router selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoid sin sesgo renormalizadas. La innovación objeto del estudio es el mecanismo residual: atención por bloques sobre grupos de 2 capas decodificadoras, en lugar de la residual estándar PreNorm.

El entrenamiento consumió exactamente 16.000.000.000 de objetivos válidos de pérdida en 24.415 pasos de optimizador, con secuencias de 8.192 tokens. Se usó Muon por cabeza para las matrices Q/K/V expandidas por cabeza, Muon para el resto de matrices, AdamW para vectores y embeddings, weight decay 0,1, QK-Clip por cabeza, decaimiento coseno, 1 % de calentamiento lineal y Quantile Balancing en línea con histograma de 1.000 bins. Los documentos empaquetados están aislados: MLA usa máscara causal bloqueada por documento y KDA reinicia estado recurrente e historial de convolución en cada frontera de segmento. No se realizó post-entrenamiento (ni RLHF ni DPO). La inicialización usa semilla base 20260914 con claves nombre-forma canónicas, de modo que los parámetros compartidos entre variantes arrancan byte-idénticos.

## Capacidades

- Generación de texto autoregresiva a nivel de siguiente token, sin ajuste instruccional.
- Razonamiento y código: no evaluados; no hay evidencia publicada de estas capacidades.
- Tool calling / function calling: no soportado (modelo solo preentrenado).
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no documentadas.
- Capacidad especial: modo de atención lineal KDA con estado recurrente y contexto efectivo de 8.192 tokens; mecanismo residual de atención por bloques de 2 capas.
- No dispone de visión, audio ni modo de pensamiento.

## Casos de uso

- Estudio de ablación arquitectónica: comparar el rendimiento de este checkpoint con el baseline Block-4 (`nkkbr/Mini-K3-1H-v2`) y las demás variantes bajo inicialización y datos idénticos, para aislar el efecto del mecanismo residual por bloques de 2 capas.
- Investigación sobre atención lineal: analizar el comportamiento de las 9 capas KDA con decaimiento y convolución depthwise en tareas de modelado de lenguaje, midiendo NLL y perplejidad en el split de desarrollo fijo.
- Prototipado de arquitecturas MoE a pequeña escala: validar recetas de enrutamiento (top-k 4, 64 expertos enrutados, 2 compartidos, Quantile Balancing) antes de escalar a modelos mayores.
- Reproducción de recetas de entrenamiento: el repositorio incluye manifiestos JSON con revisiones de fuentes, cuotas de tokens, hashes de schedule y configuración del optimizador, lo que permite reproducir el pipeline con Muon y AdamW.
- Pruebas de aislamiento de documentos: verificar el comportamiento de la máscara causal bloqueada por documento en MLA y el reinicio de estado en KDA en cada frontera de segmento, útil para estudiar fugas de contexto entre documentos.
- Benchmarking de infraestructura: al ser un modelo de ~1.000 millones de parámetros lógicos y 353 millones activos, sirve para medir throughput y latencia de implementaciones de inferencia con MoE disperso y atención híbrida.
- Docencia e investigación académica: como proxy pequeño de Kimi-K3, permite experimentar con arquitecturas híbridas sin los requisitos de cómputo del modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que es un checkpoint intermedio de preentrenamiento que aún no ha sido evaluado en tareas downstream; solo se registran NLL y perplejidad de desarrollo fijo en W&B y en las métricas JSONL del run.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 2,03 GB (1.016.780.524 parámetros × 2 bytes); el repositorio completo pesa 16,7 GB, presumiblemente por estados auxiliares y checkpoints, aunque el optimizador no se publica.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16 en fp32 de estado de control; una RTX 4090, A100 o H100 son suficientes y sobradas para el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (RTX 3060, RTX 4060, RTX 4090), asumiendo que la implementación de referencia `modeling_mini_k3.py` funcione con el layout standalone.
- Opciones de despliegue: el repositorio incluye `modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py` y `smoke_test.py` para uso local con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF, la cuantización no está disponible de serie.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Mini-K3-1H-attnres-block2-v1_B | 1.016.780.524 | 353.556.204 | 8.192 | no disponible | Checkpoint de investigación, sin evaluación downstream |
| nkkbr/Mini-K3-1H-v2 (Block-4 baseline) | no disponible en la información | no disponible | 8.192 (mismo schedule) | no disponible | Baseline del mismo estudio, misma inicialización y datos |
| Kimi-K3 (modelo completo) | no disponible | no disponible | no disponible | no disponible | Referencia de escala a la que se extrapola el estudio |

Las otras variantes del estudio (PreNorm, tres granularidades de bloque y AttnRes a nivel de subcapa) no se detallan con nombres de repositorio en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento: no sigue instrucciones y no debe usarse como asistente.
- No ha sido evaluado en tareas downstream; no hay evidencia de calidad en razonamiento, código o matemáticas.
- Las salidas pueden ser inexactas, sesgadas, inseguras o repetitivas, según advierte la propia model card.
- Los rankings de arquitectura a esta escala y con longitud de entrenamiento de 8K necesitan confirmación antes de extrapolarse a Kimi-K3 completo.
- Licencia no disponible: no se puede asumir permiso para uso comercial.
- Idiomas soportados no documentados; el vocabulario de 163.840 tokens sugiere cobertura multilingüe, pero no hay confirmación.
- Los datasets de origen conservan sus propias licencias y el repositorio no redistribuye su texto.
- El estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento.
- El repositorio pesa 16,7 GB frente a los ~2 GB de pesos BF16, lo que puede complicar el despliegue si se descarga completo.

## Enlaces

- Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-attnres-block2-v1_B
- Baseline Block-4: https://huggingface.co/nkkbr/Mini-K3-1H-v2
- Documentación incluida en el repo: `ARCHITECTURE_PACKAGE_README.md`, `ARCHITECTURE.md`, `VARIANT.md` (cuando esté presente), `modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py`, `smoke_test.py`
- Repositorio del experimento (diagnósticos downstream y de arquitectura): mencionado en la model card, sin URL disponible en la información proporcionada
- W&B y métricas JSONL del run: mencionados, sin URL disponible en la información proporcionada
