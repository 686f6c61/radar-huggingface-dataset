# square-diff/gpt2-small-l6-sae

## Resumen

`square-diff/gpt2-small-l6-sae` es un sparse autoencoder (SAE) entrenado sobre las activaciones internas de GPT-2 small, concretamente sobre el residual stream tras el bloque 6 de 12 (`hidden_states[6]`). No es un modelo generativo: es una herramienta de interpretabilidad mecanística que descompone las activaciones de GPT-2 en un diccionario sobredimensionado de 12.288 características dispersas (L0 = 32), lo que permite leer qué conceptos representa el modelo en esa capa.

El repositorio incluye dos variantes entrenadas sobre los mismos datos: una SAE TopK estándar, reproducción a pequeña escala de la receta de Gao et al. (2024), y una variante Matryoshka (Bussmann et al., 2025) con grupos de 384, 1.152, 2.688, 5.760 y 12.288 latentes, de modo que los primeros latentes reconstruyen por sí solos. Todo el entrenamiento se hizo en aproximadamente una hora sobre un portátil Apple M1 con 16 GB de RAM, con 20 millones de tokens de OpenWebText en contextos de 128 tokens.

Su relevancia es práctica: demuestra que una SAE útil para ingeniería de interpretabilidad se puede entrenar con hardware de consumo en menos de 80 minutos, y publica los artefactos completos (pesos, configuración, log de entrenamiento, contextos de activación por característica y una demostración de steering sobre GPT-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK (encoder con top-k sobre ReLU + decoder lineal con columnas de norma unitaria) |
| Parametros totales | No disponible de forma explícita; con d_model 768 y d_sae 12.288, el diccionario tiene 12.288 latentes y matrices W_enc (12.288 x 768) y W_dec (768 x 12.288) |
| Parametros activos | No aplica (no es MoE). L0 = 32 latentes activos por token |
| Longitud de contexto | No aplica al SAE; se entrena sobre activaciones de GPT-2 en contextos de 128 tokens |
| Tipos de cuantizacion | No disponible; pesos publicados en safetensors en fp32 |
| Idiomas soportados | No disponibles (heredados de GPT-2 y OpenWebText; el modelo base es principalmente inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`topk/sae.safetensors` y `matryoshka/sae.safetensors`) |

## Arquitectura y entrenamiento

El SAE opera sobre `hidden_states[6]` de GPT-2 small (dimensión 768), excluyendo la posición 0 porque su norma es unas 40 veces mayor. El encoder aplica normalización a nivel de dataset con un vector `mean` y un escalar `scale` almacenados como buffers, y después `z = relu(topk(W_enc (x_n - b_pre) + b_enc, k=32))`. El decoder reconstruye `x_hat = (W_dec z + b_pre) * scale + mean` con columnas de norma unitaria, devolviendo la reconstrucción en el espacio de activaciones crudo de GPT-2. `b_pre` se inicializa en la mediana geométrica y hay inicialización atada (tied init).

El entrenamiento usó 20 millones de tokens de OpenWebText (10 millones cacheados por 2 épocas) en contextos de 128 tokens, con Adam, learning rate 4e-4, batch de 4.096 y pérdida AuxK (`k_aux` 512, alpha 1/32) para mitigar latentes muertos. La variante Matryoshka minimiza la media del error de reconstrucción usando solo los primeros 384, 1.152, 2.688, 5.760 y 12.288 latentes; se entrenó 78 minutos con los mismos datos y ajustes. Desviaciones respecto al paper de Gao et al.: capa 6 en lugar de 8, contextos de 128 en lugar de 64, 20M tokens en lugar de ~1e10, batch 4.096 en lugar de 131.072, ventana de latentes muertos de 1M en lugar de 10M, normalización a nivel de dataset en lugar de por token, sin EMA de pesos y fp32 sobre MPS. En la variante Matryoshka se usa TopK por token en lugar de BatchTopK y media sobre prefijos en lugar de suma.

## Capacidades

- Descomposición dispersa de activaciones de GPT-2 small en la capa 6 en 12.288 características interpretables, con 32 activas por token.
- Reconstrucción de activaciones con 0,865 de varianza explicada en datos de validación (variante plana) y 0,840 (Matryoshka).
- Extracción de características monosesemánticas: el repositorio documenta ejemplos como la característica 4382 (Seattle y "Washington"), 1905 (dispositivos móviles), 11088 (suficiencia, "enough to"), 2286 (daño) y 7352 (final de encabezado de sección de Wikipedia).
- Steering: sumar la dirección del decoder de una característica al residual de la capa 6 modifica la generación de GPT-2 (por ejemplo, cambiar "New York City" por "Seattle" y "NFL" por "Seahawks" con fuerza 0,5).
- Variante Matryoshka con reconstrucción parcial utilizable: los primeros 384 latentes explican 0,570 de varianza por sí solos y los primeros 2.688 explican 0,772.
- No es un modelo de generación de texto, código, visión ni tool calling; no tiene modo de razonamiento ni capacidades multilingües propias.

## Casos de uso

- Auditoría de representaciones internas de GPT-2: cargar `topk/sae.safetensors` con la clase `TopKSAE` del repositorio de GitHub e inspeccionar qué latentes se activan ante prompts concretos, para localizar conceptos como ciudades, dispositivos o relaciones de suficiencia antes de desplegar un modelo derivado.
- Interpretabilidad de circuitos y análisis de atribución: usar los latentes como base para estudiar qué características contribuyen a una predicción, aprovechando que la reconstrucción vuelve al espacio crudo de activaciones de GPT-2 y se puede empalmar (splice) en el forward pass.
- Steering controlado en experimentos de alineamiento: añadir la dirección del decoder de una característica al residual de la capa 6 con una fuerza calibrada (el repositorio valida 0,5 unidades latentes) para redirigir la generación sin reentrenar GPT-2.
- Investigación educativa y reproducción de papers: el log de entrenamiento (`train_log.jsonl`) con pérdida, NMSE, L0 y fracción de latentes muertos cada 50 pasos permite reproducir y comparar la receta TopK de Gao et al. en un portátil M1 de 16 GB en aproximadamente una hora.
- Evaluación de latentes muertos y escalado de diccionarios: el repositorio publica resultados a 3.072, 6.144 y 12.288 latentes (varianza explicada 0,816 / 0,845 / 0,865; incremento de CE 0,190 / 0,142 / 0,120), útil como referencia para decidir el tamaño de diccionario en SAEs propios.
- Análisis de características con la variante Matryoshka: usar los grupos de 384, 1.152, 2.688, 5.760 y 12.288 para obtener representaciones jerárquicas y comparar cuánta información captura un prefijo pequeño frente al diccionario completo.
- Detección de sesgos y conceptos sensibles en GPT-2: los ficheros `features.html` con los 20 contextos de activación principales de 300 características permiten revisar cualitativamente qué conceptos dispara el modelo en la capa 6.

## Benchmarks y rendimiento

Datos de validación publicados en la model card (variante plana, capa 6, 20M tokens):

| Metrica | Ours | Paper (aprox.) |
|---|---|---|
| Varianza explicada | 0,865 | ~0,83 con n=12.288, capa 8, convergido |
| Latentes muertos (ventana de 1M tokens) | 0,016 % (2 de 12.288) | ~0,01 % |
| CE loss limpio / empalmado / ablación a cero | 3,456 / 3,576 / 11,858 | no disponible |
| Incremento de CE al empalmar | 0,120 nats (1,4 % del aumento por ablación a cero) | ~0,073 con n=131.072 |
| L0 | 32 | 32 |

Escalado con el tamaño del diccionario (mismos datos, lr escalado como 1/sqrt(n)):

| Latentes | Varianza explicada | Incremento de CE |
|---|---|---|
| 3.072 | 0,816 | 0,190 |
| 6.144 | 0,845 | 0,142 |
| 12.288 | 0,865 | 0,120 |

Comparativa plana frente a Matryoshka:

| Metrica en validación | Plana (`topk/`) | Matryoshka (`matryoshka/`) |
|---|---|---|
| Varianza explicada, primeros 384 latentes | ninguna | 0,570 |
| Varianza explicada, primeros 2.688 | 0,203 | 0,772 |
| Varianza explicada, todos los 12.288 | 0,865 | 0,840 |
| Incremento de CE al empalmar | 0,120 | 0,154 |
| Latentes muertos (ventana de 1M) | 0,016 % | 0,024 % |

El NMSE ajusta como n^-0,22, cerca del -0,24 a -0,26 del paper en convergencia. La comparación con el paper es laxa porque este usa capa 8, contextos de 64 tokens y unos 500 veces más tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,2 GB; los pesos en fp32 de un SAE de 768 x 12.288 rondan las decenas de MB, por lo que cabe holgadamente en cualquier GPU con más de 1 GB.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento se hizo en un Apple M1 con 16 GB de RAM unificada usando MPS en fp32.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente; también en CPU.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y la clase `TopKSAE` del repositorio `github.com/square-diff/gpt2-sae`; no hay integración publicada con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles. El coste dominante es ejecutar GPT-2 small para obtener `hidden_states[6]`, no el propio SAE.

## Comparativa con modelos similares

| Modelo | Tipo | Diccionario | Capa / modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `square-diff/gpt2-small-l6-sae` (plana) | SAE TopK | 12.288 latentes, L0 32 | Capa 6 de GPT-2 small | MIT | Hugging Face, pesos safetensors |
| `square-diff/gpt2-small-l6-sae` (Matryoshka) | SAE TopK con grupos | 12.288 latentes, grupos 384/1.152/2.688/5.760/12.288 | Capa 6 de GPT-2 small | MIT | Hugging Face, pesos safetensors |
| SAE de Gao et al. (2024) | SAE TopK de referencia | Hasta 131.072 latentes | Capa 8, ~1e10 tokens | No disponible en la información proporcionada | Paper arXiv:2406.04093; pesos no enlazados en la información disponible |
| SAE Matryoshka de Bussmann et al. (2025) | SAE con pérdida multi-nivel | No disponible | No disponible | No disponible en la información proporcionada | Paper arXiv:2503.17547; pesos no enlazados en la información disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde prompts; solo transforma activaciones de GPT-2 small en la capa 6. No se puede usar como sustituto de GPT-2.
- Solo cubre la capa 6 de un GPT-2 small de 124M parámetros; los hallazgos no se transfieren directamente a modelos mayores ni a otras capas.
- Entrenado con 20M tokens, unas 500 veces menos que el paper de referencia, y con batch 4.096 frente a 131.072; los resultados son indicativos, no una reproducción fiel.
- Normalización a nivel de dataset en lugar de por token y sin EMA de pesos: puede afectar la comparabilidad con SAEs de referencia.
- No se midió absorción de características (feature absorption) en la variante Matryoshka, según indica la propia model card.
- La ventana de detección de latentes muertos es de 1M tokens frente a 10M del paper, por lo que la fracción de latentes muertos puede estar subestimada.
- El dataset es OpenWebText, principalmente inglés; los conceptos representados están sesgados hacia ese dominio y idioma.
- El steering con direcciones del decoder puede producir cambios no deseados en la generación; la fuerza debe calibrarse por característica.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base GPT-2 tiene su propia licencia que debe respetarse al redistribuir derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/square-diff/gpt2-small-l6-sae
- Repositorio de código, tests y write-up: https://github.com/square-diff/gpt2-sae
- Paper de referencia TopK SAE (Gao et al., 2024): https://arxiv.org/abs/2406.04093
- Paper de referencia Matryoshka SAE (Bussmann et al., 2025): https://arxiv.org/abs/2503.17547
- Modelo base: https://huggingface.co/openai-community/gpt2
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
