# nkkbr/Mini-K3-1H-decay-g16-v2_B

## Resumen

Mini-K3-1H-decay-g16-v2_B es un checkpoint de preentrenamiento de un modelo de lenguaje de aproximadamente mil millones de parámetros lógicos (1.015.220.140 reales según safetensors), desarrollado por el usuario nkkbr como parte de un experimento controlado de comparación de arquitecturas inspiradas en Kimi-K3. No es un modelo de propósito general, sino una ablación de investigación: reproduce los operadores KDA (atención lineal con decaimiento) y Gated MLA de Kimi-K3, junto con bloques de Attention Residuals, Stable LatentMoE, activaciones SiTU, puertas de salida y Quantile Balancing, a una escala que permita entrenar y comparar 20 variantes arquitectónicas con recursos acotados.

La variante concreta de este repositorio, `decay-g16-v2_B`, usa 13 capas decodificadoras (9 KDA y 4 Gated MLA), anchura oculta de 1024, 12 cabezas de atención y 16 grupos de decaimiento contiguos por cabeza en las capas KDA. El checkpoint final se alcanzó tras consumir exactamente 16.000 millones de tokens objetivo válidos en 24.415 pasos de optimizador, con longitud de secuencia de 8192 y precisión BF16 (con estado de control en FP32). Este run se recuperó tras un fallo de lanzamiento relacionado con el layout de serialización de `dt_bias`, reiniciándose desde cero tokens con el mismo orden de datos, semilla y receta de optimizador.

Su relevancia es metodológica más que práctica: permite estudiar cómo afectan decisiones de diseño (granularidad del decaimiento, proporción KDA/MLA, longitud de convolución, codificación posicional) al coste y al comportamiento de un transformer híbrido con MoE. No ha recibido post-entrenamiento ni evaluación downstream, por lo que no debe emplearse como asistente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido decoder-only: 9 capas KDA (atención lineal) + 4 capas Gated MLA, con MoE enrutado |
| Parámetros totales | 1.015.220.140 |
| Parámetros activos | 351.995.820 por token |
| Longitud de contexto | 8192 (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), con código propio `modeling_mini_k3.py` y `configuration_mini_k3.py` |

Otros datos técnicos: 13 capas decodificadoras; índices KDA `[1, 2, 3, 5, 6, 7, 9, 10, 11]`; índices Gated MLA `[4, 8, 12, 13]`; anchura oculta 1024; 12 cabezas; anchura de cabeza KDA 128; kernel de convolución depthwise causal KDA de 4; 16 grupos de decaimiento contiguos por cabeza; MLA en modo NoPE con puerta de salida activada; 1 capa densa antes del MoE; 64 expertos enrutados, 2 compartidos y top-k 4; anchura oculta de experto enrutado 512; tamaño de bloque de Attention Residual 4; vocabulario 163840, BOS 163584, EOS de generación 163586, PAD 163839.

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención en un mismo stack: capas KDA, una forma de atención lineal recurrente con decaimiento por cabeza y convolución depthwise causal corta, y capas Gated MLA, atención multi-cabeza con latentes comprimidos y puerta de salida, en este caso sin codificación posicional explícita (NoPE). El estado recurrente de KDA y el historial de la convolución corta Q/K/V se reinician en cada frontera de segmento, y MLA emplea una máscara causal bloqueada por documento, de modo que los documentos empaquetados quedan aislados. Los bloques de Attention Residual operan con tamaño 4, y la capa MoE usa 64 expertos enrutados más 2 compartidos con top-k 4, seleccionados mediante puntuaciones sesgadas y combinados con puntuaciones sigmoid sin sesgo renormalizadas.

El entrenamiento consumió 16.000 millones de tokens objetivo válidos en 24.415 pasos, con secuencia de 8192, receta de optimizador K3-style: Muon por cabeza para matrices Q/K/V expandidas, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza, decaimiento coseno, 1 % de warmup lineal y Quantile Balancing online con histograma de 1000 bins. La inicialización es canónica por nombre y forma con semilla base 20260914, de modo que los parámetros compartidos entre arquitecturas arrancan byte a byte idénticos; todas las variantes consumen el mismo schedule de mezcla inmutable y en el mismo orden. No se aplicó post-entrenamiento (ni RLHF ni DPO). Los manifiestos JSON del repositorio recogen revisiones de fuentes, cuotas de tokens, hashes de schedule y de splits de validación.

## Capacidades

- Generación de texto autoregresiva a nivel de preentrenamiento: continuación de secuencia, no instrucciones.
- Razonamiento y conocimiento factual limitados al preentrenamiento; sin ajuste instructivo.
- Capacidad multilingüe: no disponible (la model card no documenta composición lingüística).
- Tool calling / function calling: no soportado de forma nativa; no hay post-entrenamiento que lo habilite.
- Agentes y razonamiento multi-paso: no soportado como tal; el modelo no ha sido alineado para ello.
- Modo thinking: no disponible.
- Visión o audio: no soportado (checkpoint text-only).
- Valor como banco de pruebas arquitectónico: permite medir el efecto de la granularidad del decaimiento KDA (16 grupos), la proporción KDA/MLA y el uso de NoPE en MLA frente a otras variantes del mismo experimento.

## Casos de uso

- Investigación en arquitecturas híbridas de atención: comparar esta variante `decay-g16` con las otras 19 del mismo experimento para aislar el efecto de la granularidad del decaimiento en la perplejidad de desarrollo, usando los mismos datos y semilla.
- Estudio de atención lineal frente a MLA: analizar el coste computacional y la calidad de las 9 capas KDA frente a las 4 Gated MLA en tareas de modelado de lenguaje a escala de mil millones de parámetros.
- Reproducción de recetas de entrenamiento: servir de referencia para validar la receta Muon + AdamW + Quantile Balancing con QK-Clip en un entorno controlado y con manifiestos verificables.
- Evaluación de inicialización y comparabilidad: utilizar la inicialización canónica por nombre y forma para experimentos de ablación donde los parámetros compartidos deben partir idénticos.
- Generación de texto de dominio general como línea base: producir continuaciones para medir NLL y perplejidad en un split fijo antes de extrapolar conclusiones a modelos mayores.
- Estudio de empaquetado de documentos: aprovechar el aislamiento estricto por documento (máscara bloqueada en MLA y reinicio de estado en KDA) para experimentos sobre cómo afecta el empaquetado a la calidad del modelo.
- Formación y docencia: ejemplo práctico de implementación standalone de un transformer híbrido con MoE, cargable con el código incluido en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo en W&B y en las métricas JSONL del run.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,1 GB solo para pesos (1.015 millones de parámetros × 2 bytes), más overhead de activaciones, caché KV y estado recurrente KDA; en la práctica, entre 4 y 8 GB según longitud de secuencia y lote.
- Cuantización: no se publican pesos GGUF ni cuantizados; habría que convertir `model.safetensors` con herramientas propias, ya que la arquitectura requiere el código de `modeling_mini_k3.py`.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) debería bastar para inferencia en BF16 o FP16; para entrenamiento o evaluación por lotes a 8192 tokens se recomiendan A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB y superiores, dado el tamaño de pesos.
- Opciones de despliegue: al no ser una arquitectura estándar de Transformers, no es compatible directamente con vLLM, TGI o llama.cpp sin portar los operadores KDA y Gated MLA; el repositorio incluye `initialize_model.py` y `smoke_test.py` para uso local con PyTorch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no ofrece comparaciones con otros modelos y no se dispone de datos de rendimiento de esta variante frente a alternativas de tamaño comparable. Como referencia estructural, el propio experimento incluye 20 variantes de Mini-K3-1H (misma escala, distinta proporción KDA/MLA, granularidad de decaimiento, longitud de convolución o codificación posicional), pero no se han publicado sus resultados en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación preentrenado únicamente: no sigue instrucciones y no debe tratarse como asistente.
- No ha sido evaluado en tareas downstream; las conclusiones sobre calidad no están respaldadas por benchmarks publicados.
- Riesgo elevado de alucinación, repetición, sesgo y contenido inseguro, propio de un checkpoint intermedio sin alineación.
- Los rankings arquitectónicos a esta escala y con longitud de entrenamiento de 8192 tokens necesitan confirmación antes de extrapolarse a Kimi-K3 completo.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar el repositorio antes de cualquier despliegue productivo.
- Idiomas soportados no documentados; la composición del dataset de entrenamiento no se detalla más allá de los manifiestos JSON.
- Los datasets de origen conservan sus propias licencias y el repositorio no redistribuye su texto.
- El estado del optimizador no se publica, por lo que no es posible reanudar el entrenamiento desde este checkpoint.
- La recuperación del run tras el fallo de serialización de `dt_bias` implica que la reproducibilidad exacta depende de los hashes de código y manifiesto incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-decay-g16-v2_B
- Repositorio del experimento: no disponible en la información proporcionada
- Paper: no disponible
- Blog o demo: no disponible
