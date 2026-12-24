# stdlogits/sprout-1.1

## Resumen

Sprout 1.1 es una familia de modelos de lenguaje base densos de aproximadamente 898 millones de parametros, desarrollados por Standard Logits como "organismos de interpretabilidad" para investigacion en interpretabilidad mecanistica. Se trata de una actualizacion de Sprout 1.0 (853M) que sustituye la atencion GQA por atencion multi-cabeza completa (8 cabezas Q y 8 cabezas KV, dimension 256) en las cuatro capas de atencion global y anade una compuerta de salida sigmoidea de rango completo sin sesgo en sus capas Gated DeltaNet.

La arquitectura es un hibrido de 16 capas y ancho 1536 (cuatro celdas de 4 capas): 12 capas de Gated DeltaNet (GDN) y 4 capas de atencion multi-cabeza global sin codificacion posicional (NoPE) en las capas L3, L7, L11 y L15. El modelo se entrena sobre el dataset DCLM (HuggingFaceFW/dclm_100BT-shuffled) con contexto de 4096 tokens y un horizonte de entrenamiento de 25x (18.66B tokens predichos, paso 17.799).

Su relevancia actual radica en el diseno experimental: las variantes comparten inicializacion emparejada, geometria del tronco y orden de datos, lo que permite comparaciones controladas de mecanismos de compuerta QK y alineacion de bases. Los resultados publicados muestran una fuerte alineacion con la base coordenada (curtosis mediana de 36 a 337 en neuronas MLP) y un 0.0% de unidades muertas. Es un modelo base sin instrucciones ni ajuste por RLHF, orientado a investigadores mas que a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 12 capas Gated DeltaNet + 4 capas MHA global NoPE; FFN SwiGLU denso; sin codificacion posicional en atencion global |
| Parametros totales | 897.920.528 (variante TGA; todos activos, densa) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento |
| Tipos de cuantizacion | No disponible (se distribuyen checkpoints PyTorch `.pt` en precision de entrenamiento; no hay GGUF publicados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (formato de checkpoint v2: pesos, estado del optimizador y metadatos; ~5,9 GiB por checkpoint) |

## Arquitectura y entrenamiento

El tronco tiene 16 capas de ancho `d_model = 1536`, organizadas en cuatro celdas de 4 capas. Doce capas usan Gated DeltaNet con 16 cabezas de dimension 128, convolucion corta de ancho 4 y una compuerta de salida sigmoidea de rango completo sin sesgo (`g_proj`), que sustituye a la compuerta de cuello de botella de bajo rango de Sprout 1.0. Las cuatro capas restantes (L3, L7, L11, L15) son atencion multi-cabeza global sin posicionamiento: 8 cabezas Q y 8 cabezas KV con dimension 256, normalizacion RMS sobre Q y K, y compuerta de salida. La FFN es SwiGLU densa con ancho oculto 6656, y las embeddings GPT-NeoX estan desatadas (vocabulario de 50304 tokens).

El entrenamiento usa `HuggingFaceFW/dclm_100BT-shuffled` con el mismo orden de documentos en todas las variantes, lo que hace que las diferencias observadas sean atribuibles al diseno de compuertas. La variante TGA (Triply Gated Attention) aplica `SiLU(Q)` y `SiLU(K)` antes de RMSNorm, mas compuerta de salida, y ha completado el horizonte 25x (18.66B tokens; paso 17.799 tras el limite de calentamiento posterior a la decaida en el paso 13.349). No se menciona RLHF ni DPO: es un modelo base puro. La variante bTGA/bGDN, con matrices bilineales de enrutamiento QK por cabeza (`B_h` de 256x256 en MHA y 128x128 en GDN), esta en entrenamiento y no se ha completado.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base (sin formato de instrucciones aprendido).
- Razonamiento de sentido comun y preguntas de opcion multiple (evaluado en HellaSwag, PIQA, ARC, Winogrande, BoolQ, OBQA, SciQ y LAMBADA).
- Modelado de lenguaje con contexto de 4096 tokens de entrenamiento.
- Sin tool calling, sin function calling, sin modo de pensamiento y sin capacidades de vision o audio documentadas.
- Sin capacidades de agentes ni razonamiento multi-paso nativo (es un checkpoint base).
- Capacidad analitica de interpretabilidad: alineacion con la base coordenada medible en neuronas MLP y en los bloques OV y QK de GDN y MHA.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: el modelo sirve como organismo experimental para estudiar como evoluciona la alineacion de bases bajo cambios de compuerta QK, aprovechando que las variantes comparten inicializacion y orden de datos.
- Comparaciones emparejadas de arquitecturas: su diseno permite aislar el efecto de pasar de GQA a MHA y de compuertas de bajo rango a rango completo, con registros por documento (`standard.17799.json`) para estadistica exacta.
- Estudio de circuitos en capas hibridas MHA/GDN: con 12 capas GDN y 4 globales NoPE de 8 cabezas Q/K se pueden analizar patrones de atencion y roles de cabeza sin sesgo posicional.
- Benchmarking reproducible de modelos base pequenos: con ~898M parametros y 18.7B tokens de entrenamiento, es un punto de referencia controlado en el rango sub-1B para validar tecnicas de evaluacion.
- Extraccion de caracteristicas y embeddings en ingles: el vocabulario de 50304 y las embedding desatadas facilitan tareas de analisis linguistico y clustering de representaciones en investigacion academica.
- Ensenanza y prototipado de arquitecturas hibridas GDN-MHA: el codigo y los checkpoints PyTorch permiten experimentar con decodificacion, decodificacion especulativa o intervenciones (ablations) en unidades concretas.
- Base para ajuste fino propio: al ser un modelo base con licencia MIT, puede utilizarse para adaptar a tareas concretas en ingles siempre que se realice un posterior entrenamiento supervisado.

## Benchmarks y rendimiento

Evaluacion zero-shot a 18.7B tokens (paso 17.799), `acc_norm` donde aplica, `acc` en el resto:

| Metrica | Sprout 1.1 TGA | Sprout 1.0 TGA (referencia, 17.5B tokens) |
|---|---:|---:|
| Val loss | 2.675 | 2.680 |
| HellaSwag | 51.4 | No disponible |
| PIQA | 70.8 | No disponible |
| ARC-E | 55.8 | No disponible |
| ARC-C | 29.4 | No disponible |
| Winogrande | 57.3 | No disponible |
| BoolQ | 57.3 | No disponible |
| OBQA | 32.4 | No disponible |
| SciQ | 79.8 | No disponible |
| LAMBADA (acc / ppl) | 54.4 / 8.29 | No disponible |
| Media de 9 tareas | 54.3% | 54.3% |

Alineacion con la base coordenada (24 documentos de validacion, 6144 tokens):

| Metrica | Sprout 1.1 TGA | Control rotado |
|---|---:|---:|
| Curtosis mediana MLP (16L x 6656) | 36–337 | 1.7–10.5 |
| Curtosis mediana GDN OV | 14–52 | 0.7–4.1 |
| Curtosis mediana GDN QK | 3.1–5.2 | -0.10–0.22 |
| Curtosis mediana MHA OV | 9.5–42.3 | 2.1–9.4 |
| Unidades muertas | 0.0% | No aplica |

Alineacion MHA QK por capa global:

| Capa MHA | Curtosis mediana K | Curtosis mediana Q | top5_dot | Top5 rotado |
|---|---:|---:|---:|---:|
| L3 | 4.84 | 6.83 | 39.4% | 13.2% |
| L7 | 2.44 | 3.77 | 29.1% | 13.3% |
| L11 | 1.16 | 1.52 | 21.0% | 14.0% |
| L15 | 2.17 | 1.85 | 20.4% | 14.1% |

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (fp32): unos 3.6 GB solo para pesos; con estado y activaciones, aproximadamente 5–7 GB. En bf16/fp16, unos 1.8 GB de pesos y aproximadamente 3–4 GB totales con contexto de 4096 tokens.
- GPU recomendadas para uso de investigacion: NVIDIA RTX 4090 (24 GB) o A100/H100 para ejecutar el modelo completo junto con evaluaciones y analisis de activaciones.
- Cabe en GPU de consumo: si, en tarjetas de 8–12 GB como RTX 3070/4070 en bf16, siempre que se use implementacion PyTorch con atencion eficiente o cuantizacion propia (no hay cuantizaciones prepublicadas).
- Opciones de despliegue: al no haber pesos GGUF ni integracion en vLLM/TGI/Ollama, el uso previsto es PyTorch nativo con los scripts del autor; cualquier conversion a llama.cpp u otro motor requiere trabajo propio sobre las capas GDN.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motivo de comparacion |
|---|---:|---:|---|---|
| Sprout 1.1 TGA | ~898M (denso) | 4096 | MIT | Modelo evaluado |
| Sprout 1.0 | 853M (denso) | 4096 | No disponible en esta ficha | Version anterior; GQA 8/4 y compuerta GDN de bajo rango |
| Qwen3-0.6B | ~0.6B | 32.768 | Apache 2.0 | Alternativa densa sub-1B de proposito general, pero post-entrenada para instrucciones |
| SmolLM2-1.7B | ~1.7B | 8.192 | Apache 2.0 | Modelo base en el rango de 1–2B con evaluaciones publicas comparables |

No se publican comparaciones directas con estos modelos en la informacion disponible; las cifras de rendimiento solo son contrastables dentro de la propia familia Sprout (1.0 frente a 1.1, misma media de 9 tareas del 54.3%). El resto de referencias corresponde a caracteristicas de posicionamiento, no a resultados head-to-head.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones ni de conversacion: no sigue ordenes directamente y requiere SFT posterior para aplicaciones.
- Solo entrenado en ingles; no hay capacidad multilingue documentada.
- Contexto limitado a 4096 tokens en entrenamiento; no debe asumirse generalizacion a ventanas mayores.
- Sin RLHF ni DPO: los sesgos del corpus DCLM permanecen y no se documentan analisis de sesgos ni suavizado.
- Riesgo de alucinacion propio de un modelo base sub-1B entrenado solo 18.7B tokens.
- Las cifras de rendimiento son modestas (media de 9 tareas del 54.3%); no es apto para tareas exigentes de razonamiento o codigo.
- No hay cuantizaciones ni soporte en herramientas de inferencia estandar; el despliegue en produccion exige conversion manual.
- La variante bTGA/bGDN aun no ha completado su entrenamiento; no debe usarse en comparativas como si estuviera finalizada.
- Licencia MIT: permite uso comercial, pero el modelo se presenta como organismo de interpretabilidad; no se ofrece garantia de calidad para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/sprout-1.1
- Modelo anterior Sprout 1.0: https://huggingface.co/stdlogits/sprout
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/dclm_100BT-shuffled
