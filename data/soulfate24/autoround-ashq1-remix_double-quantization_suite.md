# Soulfate24/AutoRound-ASHQ1-Remix_Double-Quantization_Suite

## Resumen

Paretrix Quantization Suite (v3.3.1) es un conjunto de herramientas y pesos GGUF publicados por el usuario Soulfate24 bajo el identificador AutoRound-ASHQ1-Remix_Double-Quantization_Suite. No se trata de un modelo de lenguaje nuevo, sino de una suite de cuantización empírica y *activation-aware* construida sobre el modelo base wepiqx/ASHQ1, del que no se dispone de documentación adicional en la información proporcionada. La suite genera múltiples escalones de cuantización (denominados "rungs") planificados mediante un enfoque de mochila exacta (*knapsack*) sobre mediciones de divergencia KL frente a los logits BF16 de referencia.

La propuesta técnica central es el reemplazo de la cuantización uniforme por una planificación por clases de tensores: cada clase se mueve individualmente a cada tipo de cuantización y se mide su impacto, para después asignar el presupuesto de bits donde la relación coste/beneficio es mejor. El resultado es una "escalera Mod-3" de ocho niveles (Fidelity al 48 %, Precision al 42 %, Quality al 36 %, Compact al 33 %, Mini al 30 %, Nano al 27 %, Pico al 24 % y Femto al 21 % del peso BF16 original), cada uno con su métrica KLD asociada.

La relevancia actual reside en que aborda dos problemas prácticos de despliegue: la selección no trivial de mezclas de cuantización heterogéneas para llama.cpp y la transferencia de conocimiento entre modelos de la misma familia mediante priors en unidades de sensibilidad σ. La licencia es Apache 2.0 y el formato de salida es GGUF, lo que lo hace directamente consumible por llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base wepiqx/ASHQ1 no documenta arquitectura en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens en el regimen de veredicto usado para los duelos de cuantizacion (no es necesariamente el contexto nativo del modelo) |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure como bases; mezclas hibridas por clase de tensor planificadas por mochila exacta; ocho escalones del 21 % al 48 % del peso BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, build 12420 segun la model card) |

## Arquitectura y entrenamiento

La suite no entrena un modelo desde cero: parte del checkpoint base wepiqx/ASHQ1 en BF16 y genera pesos cuantizados. El motor mide, para cada clase de tensor, la divergencia KL frente a los logits BF16 al mover esa clase a cada tipo de cuantizacion candidato, partiendo de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure). Con esas celdas de sensibilidad, un algoritmo de mochila exacta planifica cada escalon dentro de una banda de peso objetivo, y un duelo a contexto 4096 con ocho muestras decide si el plan sustituye al campeon vigente. Un campeon que se mantiene recibe una pasada local (cada clase un paso arriba y abajo) antes de cerrar contra la linea estándar.

La innovación destacable es el sistema de transferencia de conocimiento en tres niveles: caché de modelo (`model-paretrix.json`), línea de familia (`arch-paretrix/<arch>-paretrix.json`) y prior universal (`arch-paretrix/generic-paretrix.json`). Las celdas se normalizan en unidades de sensibilidad σ = KLD(IQ4_XS-imx) − KLD(Q8_0), de modo que checkpoints de distinto tamano comparten escala. Segun la model card, las celdas de FFN transfieren entre familias dentro del 10-20 %, mientras que las de atención divergen entre ×3 y ×5, lo que obliga a tratar la atención como ley de familia. La suite también cubre módulos de decodificación especulativa (drafts), modelos de decisión, visión y audio.

## Capacidades

- Generación de pesos GGUF cuantizados en ocho escalones de peso con métricas KLD asociadas por escalon.
- Planificación automática de mezclas híbridas por clase de tensor mediante mochila exacta sobre mediciones de sensibilidad.
- Medición de divergencia KL frente a logits BF16 y cálculo de top-p sobre 16 384 tokens para el veredicto de calidad.
- Duelos de cuantización a contexto 4096×8 con pasada local de refinamiento del campeón.
- Transferencia de priors entre checkpoints de la misma familia y entre familias mediante el prior universal.
- Soporte declarado para módulos de decodificación especulativa (drafts), modelos de decisión, visión y audio.
- Compatibilidad con llama.cpp (build 12420) y con `gguf-py`.
- Recomputación de estrellas de calidad para escaleras ya finalizadas mediante el subcomando `star`.

## Casos de uso

- Despliegue en GPU de consumo: seleccionar el escalon Mini (30 %) o Compact (33 %) para arquitecturas de 2B a 4B permite ajustar el peso del modelo al presupuesto de VRAM de una RTX 4060 Ti o 4070 sin recurrir a cuantizaciones uniformes sobredimensionadas.
- Archivo de alta fidelidad: el escalon Fidelity (48 %, KLD 0.0025 en la referencia de 0.8B) sirve para conservar una copia cuantizada con pérdida mínima frente a BF16 cuando el almacenamiento es la restricción y no el compute.
- Producción con razonamiento y código: el escalon Precision (42 %) está declarado específicamente para código, matemáticas y razonamiento de alta entropía, donde la sensibilidad de las clases de atención y FFN es mayor.
- Servicio en el borde: los escalones Pico (24 %) y Femto (21 %) están pensados para presupuestos de memoria muy ajustados, con KLD creciente (0.1702 y 0.2947 en la referencia) que debe validarse contra la tarea concreta.
- Integración en pipelines de CI: el comando `ladder` automatiza bases, matrices, planes, duelos, pulido, frontera y fold, lo que permite regenerar la escalera completa ante cada actualización del checkpoint base.
- Reutilización de mediciones entre finetunes: una caché de modelo copiada actúa como prior para un finetune del mismo modelo, remidiendo solo las celdas sobre las que se apoyan los planes, lo que reduce el coste de planificación.
- Decodificación especulativa: la suite incluye soporte para módulos draft, útil para emparejar un draft cuantizado con el modelo objetivo en despliegues con llama.cpp.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las KLD de la escalera sobre OvisOCR3 (0.8B), no sobre el modelo base de esta ficha. Se reproducen tal cual:

| Escalon | Ratio | Planificado desde | KLD (OvisOCR3 0.8B) |
|---|---:|---|---:|
| Fidelity | 48 % | Q8_0 | 0.0025 |
| Precision | 42 % | Q8_0 · Q6_K-imx | 0.0047 |
| Quality | 36 % | Q8_0 · Q6_K-imx | 0.0139 |
| Compact | 33 % | Q8_0 · IQ4_XS-imx | 0.0292 |
| Mini | 30 % | Q8_0 · IQ4_XS-imx | 0.0527 |
| Nano | 27 % | Q8_0 · IQ4_XS-imx | 0.0824 |
| Pico | 24 % | Q8_0 | 0.1702 |
| Femto | 21 % | Q8_0 | 0.2947 |

Umbrales de recomendación por tamano declarados en la model card:

| Tamano del modelo | Techo KLD | Objetivo top-p |
|---|---:|---:|
| 16B y superior | < 0.10 | 87 % |
| 8B a < 16B | < 0.08 | 88.5 % |
| 4B a < 8B | < 0.06 | 90 % |
| 2B a < 4B | < 0.04 | 91.5 % |
| Menos de 2B | < 0.02 | 93 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base, al desconocerse su numero de parámetros. Como referencia de la suite, el escalon Mini está declarado como "balanced entry tier for ≥ 9B models on 8 GB VRAM".
- GPU recomendadas: no disponible. La model card no especifica hardware objetivo más allá de la mención a 8 GB de VRAM para modelos de 9B o más en el escalon Mini.
- GPU de consumo: la suite declara explícitamente el objetivo de caber en 8 GB de VRAM con el escalon Mini para modelos de 9B o más; para arquitecturas de 2B a 4B el escalon recomendado es Compact.
- Despliegue: llama.cpp (build 12420 citado) y `gguf-py`. No se mencionan vLLM, TGI ni Ollama en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | Paretrix Quantization Suite (esta ficha) | Cuantización uniforme estándar (p. ej. Q4_K_M en llama.cpp) | AutoRound (INT4/INT8) |
|---|---|---|---|
| Enfoque | Mezcla híbrida por clase de tensor planificada por mochila exacta sobre KLD medido | Un único tipo de cuantización para todo el modelo | Cuantización con optimización de pesos por redondeo |
| Escalones | 8 niveles del 21 % al 48 % del peso BF16 | Niveles fijos por familia de tipo (Q2 a Q8) | Típicamente INT4 e INT8 |
| Métrica de selección | KLD frente a BF16 y top-p sobre 16 384 tokens | No estandarizada en el propio formato | Típicamente perplejidad o tareas downstream |
| Transferencia entre modelos | Priors por familia y universal en unidades σ | No aplica | No aplica |
| Formato | GGUF | GGUF | Múltiples (incluye GGUF en algunos casos) |
| Licencia | Apache 2.0 | Depende del modelo base | Depende del modelo base |

No se dispone de datos de rendimiento del modelo base que permitan una comparación cuantitativa de calidad con alternativas.

## Limitaciones y advertencias

- El modelo base wepiqx/ASHQ1 no está documentado en la información disponible: se desconocen arquitectura, parámetros, contexto nativo, idiomas y datos de entrenamiento.
- La ficha del repositorio mezcla la suite de cuantización con el modelo resultante; los pesos publicados no son un modelo entrenado, sino artefactos de cuantización.
- Los valores KLD de la escalera corresponden a OvisOCR3 (0.8B) y no son extrapolables sin validación al modelo base de esta ficha.
- El criterio de recomendación depende de umbrales de KLD y objetivos top-p definidos por el autor; no hay validación independiente publicada.
- El repositorio registra 0 descargas, lo que indica ausencia de uso y validación por parte de la comunidad.
- Riesgo de alucinación y sesgos: no evaluables sin datos del modelo base.
- La licencia Apache 2.0 se declara en los metadatos, pero debe verificarse que el checkpoint base wepiqx/ASHQ1 permita la redistribución derivada.
- La suite cita tres identificadores arXiv (2604.18556, 2605.00649, 2503.01840) que no han podido verificarse en la información proporcionada.
- El soporte declarado de visión, audio y modelos de decisión no viene acompanado de artefactos ni métricas específicas en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soulfate24/AutoRound-ASHQ1-Remix_Double-Quantization_Suite
- Modelo base: https://huggingface.co/wepiqx/ASHQ1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper citado (sin verificar): https://arxiv.org/abs/2604.18556
- Paper citado (sin verificar): https://arxiv.org/abs/2605.00649
- Paper citado (sin verificar): https://arxiv.org/abs/2503.01840
