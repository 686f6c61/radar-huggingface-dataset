# nkkbr/Mini-K3-1H-kda-kernel-2-v2

## Resumen

Mini-K3-1H-kda-kernel-2-v2 es un checkpoint de preentrenamiento de aproximadamente mil millones de parametros logicos desarrollado por el usuario nkkbr, publicado en Hugging Face bajo el identificador `nkkbr/Mini-K3-1H-kda-kernel-2-v2`. Forma parte de una familia de veinte arquitecturas comparadas de forma controlada para estudiar variantes de Kimi-K3 a escala reducida, conservando operadores como KDA (atención lineal con decaimiento), Gated MLA, Attention Residuals por bloques, Stable LatentMoE, activaciones SiTU, puertas de salida y Quantile Balancing.

El modelo es un decoder transformer hibrido de 13 capas que combina 9 capas KDA y 4 capas Gated MLA, con 64 expertos enrutados y 2 compartidos, top-k 4, y 353 millones de parametros activados por token. Se entreno sobre 16.000 millones de tokens con secuencias de 8.192 tokens, sin fase de post-entrenamiento, por lo que es exclusivamente un checkpoint de investigacion.

Su relevancia es metodologica: permite aislar el efecto de cambios arquitectonicos concretos (en este caso, kernel de convolucion causal KDA de longitud 2, 128 grupos de decaimiento contiguos por cabeza y MLA en modo NoPE) bajo inicializacion determinista compartida y el mismo flujo de datos, algo poco habitual en la literatura abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer hibrido KDA + Gated MLA, MoE con expertos enrutados y compartidos |
| Parametros totales | 1.016.697.580 |
| Parametros activos | 353.473.260 por token |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, con estado de decaimiento, convolucion, normalizacion y router en FP32) |

## Arquitectura y entrenamiento

La red tiene 13 capas decoder: indices `[1, 2, 3, 5, 6, 7, 9, 10, 11]` corresponden a capas KDA y `[4, 8, 12, 13]` a capas Gated MLA. La anchura oculta es de 1.024, con 12 cabezas de atencion y anchura de cabeza KDA de 128. La KDA usa una convolucion causal depthwise de kernel 2 y 128 grupos de decaimiento contiguos por cabeza. Las capas MLA operan en modo NoPE con puerta de salida activa. Hay una capa densa antes del bloque MoE, que cuenta con 64 expertos enrutados, 2 compartidos y top-k 4, con anchura oculta de 512 por experto. Los Attention Residuals se agrupan en bloques de tamano 4. El vocabulario es de 163.840 entradas, con BOS 163.584, EOS de generacion 163.586 y PAD 163.839.

El entrenamiento consumio 16.000 millones de tokens validos en 24.415 pasos de optimizador, con secuencias de 8.192 tokens. Se uso Muon por cabeza para las matrices Q/K/V expandidas, Muon para el resto de matrices, AdamW para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza, decaimiento coseno, 1% de warmup lineal y Quantile Balancing online con histograma de 1.000 bins. El router selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoid sin sesgo renormalizadas. Los documentos empaquetados estan aislados: MLA usa mascara causal bloqueada por documento y el estado recurrente KDA y el historial de convolucion corta Q/K/V se reinician en cada frontera de segmento. No se aplico post-entrenamiento (ni RLHF ni DPO). La inicializacion es determinista con semilla base `20260914`, de modo que los parametros compartidos entre arquitecturas de la comparativa comienzan byte a byte identicos.

## Capacidades

- Generacion de texto autoregresiva a nivel de preentrenamiento, sin ajuste a instrucciones.
- Modelado de lenguaje y estimacion de probabilidad del siguiente token.
- Razonamiento multi-paso emergente limitado por el entrenamiento exclusivo en objetivo de modelado de lenguaje.
- Capacidad de codigo y matematicas no verificada, al no haberse evaluado en tareas downstream.
- Soporte de tool calling o function calling: no disponible (no hay post-entrenamiento).
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponibles; no se documenta la composicion linguistica del corpus.
- Capacidad especial: arquitectura hibrida de atencion lineal KDA con estado recurrente, util para estudiar eficiencia en contexto largo frente a atencion completa.

## Casos de uso

- Investigacion en arquitecturas de atencion lineal: sirve como punto de comparacion controlado frente a las otras 19 variantes de la familia Mini-K3-1H, ya que comparte inicializacion y flujo de datos, lo que permite atribuir diferencias de perdida al cambio arquitectonico concreto.
- Ablacion de hiperparametros KDA: el kernel de convolucion 2 y los 128 grupos de decaimiento por cabeza pueden contrastarse con variantes de mayor longitud de kernel o menor granularidad de decaimiento para medir su impacto en la NLL de desarrollo.
- Estudio de eficiencia de MoE a escala pequena: con 353 millones de parametros activos sobre 1.016 millones totales, es adecuado para analizar el equilibrio entre capacidad y coste de inferencia en un entorno de un solo nodo.
- Prototipado de pipelines de entrenamiento: los manifiestos JSON, `initialize_model.py` y `smoke_test.py` permiten reproducir la receta (Muon por cabeza, Quantile Balancing, QK-Clip) en infraestructura modesta antes de escalar.
- Base para experimentos de post-entrenamiento: al ser un checkpoint limpio sin SFT ni RLHF, sirve como inicializacion para estudiar como afectan distintas fases de alineamiento a una arquitectura hibrida KDA/MLA.
- Analisis de aislamiento de documentos: la mascara bloqueada por documento en MLA y el reinicio de estado en KDA permiten investigar el efecto de la contaminacion entre documentos en el empaquetado de secuencias.
- Evaluacion de decodificacion con estado recurrente: util para medir latencia y memoria de la inferencia KDA frente a atencion cuadratica en ventanas de 8.192 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo durante el entrenamiento en W&B y en las metricas JSONL de la ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,1 GB solo para pesos (1.016.697.580 parametros x 2 bytes), mas estado de activaciones, cache KDA y buffers de atencion; en la practica se recomienda reservar entre 4 y 6 GB.
- VRAM estimada en FP32: aproximadamente 4,1 GB para pesos, mas overhead de ejecucion.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; A100, H100, L40S o RTX 4090 son adecuadas y sobradas para este tamano.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: el repositorio incluye codigo standalone (`modeling_mini_k3.py`, `configuration_mini_k3.py`) que define la arquitectura sin depender del checkout de entrenamiento original. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; al tratarse de una arquitectura personalizada con KDA y MLA NoPE, la integracion en esos motores requeriria implementacion especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-kda-kernel-2-v2 | 1.016.697.580 | 353.473.260 | 8.192 | no disponible | Hugging Face, 25 descargas |
| Otras variantes Mini-K3-1H (19 runs de la comparativa) | ~1.000 millones | no disponible | 8.192 | no disponible | Referenciadas en el experimento, no listadas en la informacion |
| Kimi-K3 (modelo de referencia a escala completa) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de ninguna de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros y contexto.

## Limitaciones y advertencias

- Modelo exclusivamente preentrenado: no sigue instrucciones y no debe tratarse como asistente.
- No evaluado en tareas downstream; las clasificaciones arquitectonicas a esta escala y con longitud de entrenamiento de 8K requieren confirmacion antes de extrapolar a Kimi-K3 completo.
- Riesgo de salidas inexactas, sesgadas, inseguras o repetitivas, segun advierte la propia model card.
- Composicion del corpus e idiomas no documentados; los datasets de origen conservan sus propias licencias y el repositorio no redistribuye su texto.
- Licencia del modelo no disponible: no puede asumirse uso comercial permitido.
- Contexto efectivo limitado a 8.192 tokens de entrenamiento; no hay evidencia de generalizacion a ventanas mayores.
- Estado del optimizador no publicado de forma deliberada, lo que impide reanudar el entrenamiento exactamente desde el checkpoint.
- Solo se publican pesos en safetensors; no hay versiones GGUF ni cuantizadas listas para usar.
- El repositorio ocupa 16,7 GB, muy por encima del tamano de los pesos, por lo que la descarga incluye artefactos adicionales del experimento.

## Enlaces

- Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-kda-kernel-2-v2
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
