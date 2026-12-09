# nkkbr/Mini-K3-1H-kda-kernel-32-v2_D

## Resumen

Mini-K3-1H-kda-kernel-32-v2_D es un checkpoint de preentrenamiento de texto desarrollado por el usuario nkkbr dentro de una comparación controlada de 20 arquitecturas. Se trata de un proxy de investigación a escala de aproximadamente mil millones de parámetros lógicos que reproduce los operadores de Kimi-K3: KDA (atención lineal con decaimiento), Gated MLA, Attention Residuals por bloques, Stable LatentMoE, activaciones SiTU, puertas de salida y Quantile Balancing. El modelo no es un asistente: es una ablación arquitectónica pensada para medir el efecto de variaciones concretas (proporción KDA/MLA, granularidad del decaimiento, longitud de convolución, codificación posicional) sobre la pérdida de preentrenamiento.

La variante concreta de este repositorio usa 13 capas decodificadoras (9 KDA y 4 Gated MLA), anchura oculta de 1024, 12 cabezas de atención, kernel de convolución causal depthwise de 32 en KDA, 128 grupos de decaimiento contiguos por cabeza y MLA en modo NoPE con puerta de salida activada. El MoE consta de 64 expertos enrutados más 2 compartidos, con top-4 y anchura oculta de experto de 512. Tiene 1.017.941.740 parámetros lógicos y 354.717.420 activados por token.

El checkpoint final corresponde a 16.000 millones de tokens válidos de objetivo de pérdida, 24.415 pasos de optimizador y longitud de secuencia de 8.192. Es relevante ahora porque permite a investigadores estudiar a pequeña escala decisiones de diseño de la familia Kimi-K3 antes de extrapolar a modelos mucho mayores, con inicialización canónica compartida entre las 20 variantes y un schedule de mezcla de datos idéntico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador híbrido: 13 capas (9 KDA de atención lineal + 4 Gated MLA), MoE con expertos enrutados y compartidos, Attention Residuals por bloques |
| Parametros totales | 1.017.941.740 lógicos |
| Parametros activos | 354.717.420 por token |
| Longitud de contexto | 8.192 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; estado KDA, convolución, normalización y router en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), con código standalone `modeling_mini_k3.py` y `configuration_mini_k3.py` |
| Capas decodificadoras | 13 (KDA en índices 1, 2, 3, 5, 6, 7, 9, 10, 11; Gated MLA en 4, 8, 12, 13) |
| Anchura oculta / cabezas / anchura de cabeza KDA | 1024 / 12 / 128 |
| Kernel de convolución causal KDA | 32 |
| Grupos de decaimiento KDA por cabeza | 128 (contiguos) |
| Modo posicional MLA / puerta de salida | NoPE / True |
| Capas densas antes del MoE | 1 |
| Expertos enrutados / compartidos / top-k | 64 / 2 / 4 |
| Anchura oculta del experto enrutado | 512 |
| Tamano de bloque de Attention Residual | 4 |
| Vocabulario / BOS / EOS de generación / PAD | 163840 / 163584 / 163586 / 163839 |
| Tokens de entrenamiento | 16.000.000.000 objetivos válidos |
| Pasos de optimizador | 24.415 |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención: capas KDA, una atención lineal con decaimiento por cabeza y convolución causal depthwise de kernel 32, y capas Gated MLA con codificación posicional NoPE y puerta de salida. La proporción es de 9 capas KDA frente a 4 Gated MLA, una de las variables que la ablación modifica deliberadamente. Sobre ellas se aplican Attention Residuals con tamaño de bloque 4, que agrupan conexiones residuales para estabilizar el flujo de gradiente en profundidad. La capa MoE usa Stable LatentMoE con 64 expertos enrutados y 2 compartidos, top-4, anchura de experto 512 y activaciones SiTU; el router selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoideas sin sesgo renormalizadas.

El entrenamiento usa Muon por cabeza para las matrices Q/K/V expandidas por cabeza, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza, decaimiento coseno, 1% de warmup lineal y Quantile Balancing en línea con histograma de 1.000 bins. Los documentos empaquetados están aislados de forma estricta: MLA usa máscara causal bloqueada por documento y KDA reinicia el estado recurrente y el historial de la convolución corta Q/K/V en cada frontera de segmento. Las 20 variantes comparten inicialización canónica por nombre y forma con semilla base 20260914, de modo que los parámetros con idéntico nombre y forma arrancan byte a byte iguales. No se realizó post-entrenamiento (sin RLHF ni DPO).

## Capacidades

- Generación de texto autoregresiva a nivel de preentrenamiento, sin ajuste de instrucciones.
- Modelado de lenguaje y estimación de verosimilitud (NLL y perplejidad) sobre texto plano.
- Razonamiento de siguiente token con ventana de 8.192 tokens.
- Soporte de tool calling: no disponible; el checkpoint no ha sido entrenado para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la model card no documenta composición idiomática.
- Capacidades especiales: estado recurrente KDA con reinicio por segmento y máscara causal bloqueada por documento en MLA, útiles para experimentos de arquitectura, no como funcionalidad de producto.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Ablación arquitectónica controlada: comparar esta variante (kernel KDA de 32, 128 grupos de decaimiento, NoPE en MLA) contra las otras 19 del mismo estudio usando la misma inicialización y el mismo schedule de datos, midiendo diferencias de NLL de desarrollo.
- Investigación sobre atención lineal frente a MLA: entrenar o evaluar recetas híbridas KDA/MLA a escala de mil millones de parámetros para decidir proporciones antes de escalar a modelos tipo Kimi-K3.
- Estudio de enrutamiento MoE: analizar el comportamiento de Quantile Balancing con 64 expertos enrutados y top-4, incluida la distribución de carga y el sesgo del router, a partir de los manifiestos y métricas JSONL del repositorio.
- Reproducibilidad de preentrenamiento: servir como referencia congelada (tag `checkpoint-tokens-016000000000-final`) para verificar pipelines de entrenamiento que consumen exactamente 16.000 millones de objetivos válidos.
- Evaluación de estabilidad numérica: probar QK-Clip, Attention Residuals por bloques y estado FP32 en decaimiento, convolución, normalización y router en un modelo pequeño antes de trasladar la configuración a escalas mayores.
- Base para experimentos de continuación de preentrenamiento: partir de los pesos BF16 y aplicar ajuste supervisado o DPO propios, sabiendo que el checkpoint original no incluye post-entrenamiento.
- Docencia y divulgación técnica: inspeccionar un transformer híbrido real de 1B con código standalone (`modeling_mini_k3.py`, `configuration_mini_k3.py`) sin depender del checkout original de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint es intermedio, que no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo en W&B y en las métricas JSONL de la ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,1 GB solo para pesos (1.017.941.740 parámetros × 2 bytes), más estado FP32 de decaimiento KDA, convolución, normalización y router, caché KV/MLA y estado recurrente; en la práctica, reservar entre 4 y 6 GB para secuencias de 8K.
- VRAM estimada en FP16: similar a BF16; en cuantización de 8 bits, alrededor de 1,1 GB de pesos; en 4 bits, alrededor de 0,6 GB, aunque la model card no documenta recetas de cuantización y el código standalone debe adaptarse.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a longitud completa de 8.192; RTX 4090, RTX 3090 o L40S suficientes para inferencia y evaluación de desarrollo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 3090 (24 GB) e incluso tarjetas de 8-12 GB si se cuantiza, siempre que se valide el soporte de los operadores KDA y MLA en el runtime elegido.
- Opciones de despliegue: el repositorio incluye `modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py` y `smoke_test.py` para uso local con PyTorch. vLLM, llama.cpp, Ollama y TGI no están documentados para esta arquitectura; requerirían kernels personalizados para KDA y Gated MLA.
- Latencia y throughput: no disponibles. El tamaño del repo (16,7 GB) incluye pesos y artefactos, no solo el safetensors BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-kda-kernel-32-v2_D | 1,02B lógicos / 355M activos | 8.192 | Híbrido KDA + Gated MLA, MoE 64+2 top-4 | no disponible | Hugging Face, 18 descargas |
| Otras variantes del estudio Mini-K3-1H v2 (19 restantes) | ~1B lógicos | 8.192 | Misma familia con ablaciones de proporción KDA/MLA, decaimiento, convolución o posicional | no disponible | Mismo autor, no detalladas aquí |
| Kimi-K3 (modelo de referencia) | no disponible en la información | no disponible | KDA, Gated MLA, Stable LatentMoE, SiTU | no disponible | No disponible en la información |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento sin post-entrenamiento: no sigue instrucciones y no debe tratarse como asistente.
- Puede producir salidas inexactas, sesgadas, inseguras o repetitivas; el riesgo de alucinación es alto por el estadio de entrenamiento.
- Solo se ha entrenado con longitud de secuencia de 8.192; no hay evidencia de generalización a contextos mayores.
- No hay información sobre composición idiomática ni sobre sesgos medidos.
- La licencia no está disponible, por lo que no puede asumirse uso comercial; los datasets de origen conservan sus propias licencias y el repositorio no redistribuye su texto.
- El estado del optimizador no se publica deliberadamente, lo que impide reanudar el entrenamiento exacto.
- Los rankings de arquitectura a esta escala y con 8K de longitud de entrenamiento necesitan confirmación antes de extrapolarse a Kimi-K3 completo.
- El soporte en runtimes de inferencia populares no está documentado; la integración requiere el código standalone incluido.

## Enlaces

- Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-kda-kernel-32-v2_D
- Repositorio del experimento: no disponible en la información proporcionada
- Paper: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
- W&B del entrenamiento: referenciado en la model card, sin URL pública en la información disponible
