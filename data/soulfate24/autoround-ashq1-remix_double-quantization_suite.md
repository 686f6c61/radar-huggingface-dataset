# Soulfate24/AutoRound-ASHQ1-Remix_Double-Quantization_Suite

## Resumen

Paretrix Quantization Suite (v3.4.0) es un conjunto de recetas de cuantización GGUF publicadas por Soulfate24 bajo el identificador `Soulfate24/AutoRound-ASHQ1-Remix_Double-Quantization_Suite`, derivado del modelo base `wepiqx/ASHQ1`. No se trata de un modelo de lenguaje en sentido estricto, sino de una escalera de ficheros GGUF cuantizados con una metodología propia de cuantización híbrida consciente de activaciones, orientada a `llama.cpp`, modelos de decisión y módulos de decodificación especulativa.

El enfoque combina planificación tipo mochila (knapsack) sobre medidas empíricas de sensibilidad por clase de tensor, con duelos de rendimiento a un régimen de veredicto fijo (contexto 4096×8) para decidir si un plan sustituye al campeón vigente. La escalera se organiza en niveles ("rungs") nombrados Fidelity, Precision, Quality, Compact, Mini, Nano, Pico, Femto, Atto y Zepto, cada uno anclado a un múltiplo del 3 % del peso GPU del modelo BF16 original, con presupuestos que van del 48 % al 18 %.

La relevancia actual radica en que propone un criterio reproducible y medido (KLD frente a los logits BF16, más una métrica de top-p) para elegir el nivel de cuantización recomendado, en lugar de aplicar un único ancho de bits a toda la red. La información disponible no incluye datos sobre el modelo base `wepiqx/ASHQ1` (arquitectura, parámetros, contexto o idiomas), por lo que la ficha se centra en la suite de cuantización y marca como no disponibles los datos del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la suite cuantiza modelos GGUF de `llama.cpp`; no se especifica la arquitectura del modelo base `wepiqx/ASHQ1`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el modelo base; el régimen de veredicto usado en los duelos de la suite es 4096×8 |
| Tipos de cuantizacion | Escalera Paretrix: Fidelity (48 %), Precision (42 %), Quality (36 %), Compact (33 %), Mini (30 %), Nano (27 %), Pico (24 %), Femto (21 %), Atto (19.5 %), Zepto (18 %) del peso GPU BF16; bases de planificación Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure; capa de salida en Q8_0 fuera de presupuesto |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con `llama.cpp` y `gguf-py`) |

## Arquitectura y entrenamiento

La suite no describe el entrenamiento del modelo base, sino el procedimiento de cuantización. Cada nivel de la escalera se planifica moviendo de forma aislada cada clase de tensor a cada tipo de cuantización disponible y midiendo la divergencia KL (KLD) frente a los logits BF16. Con esas celdas de sensibilidad se resuelve una mochila exacta que asigna presupuesto de bits por clase de tensor. Las medidas se normalizan en unidades de la sensibilidad del propio modelo, definida como σ = KLD(IQ4_XS-imx) − KLD(Q8_0), de modo que checkpoints de distinto tamaño y fidelidad comparten una misma escala.

El procedimiento incluye tres capas de conocimiento acumulativo: una caché por modelo (`model-paretrix.json`) con matrices, planes, leyes y campeones; una capa heredable entre modelos de la misma familia; y una capa global. Cada plan se enfrenta a un duelo contra el campeón del nivel a contexto 4096×8; si el campeón aguanta, se aplica una pasada local (cada clase un escalón arriba y abajo); la ejecución cierra sobre la línea estándar y cualquier cuantización estándar que domine al campeón o lo iguale con menor peso pasa por el mismo duelo.

Un detalle técnico relevante: desde la versión 3.4.0 el nivel se dimensiona por el peso que queda en GPU en una descarga completa, teniendo en cuenta que `llama.cpp` mantiene el embedding de entrada en CPU independientemente de `-ngl`, y que la capa de salida propia del modelo se cuantiza a Q8_0 fuera del presupuesto. Los niveles Femto, Atto y Zepto son "ganados": solo se planifican si el nivel inmediatamente superior lee una KLD por debajo del techo de 0.045.

## Capacidades

- Cuantización híbrida por clase de tensor con planificación exacta tipo knapsack sobre medidas empíricas de KLD.
- Generación de escaleras de niveles ancladas al 3 % del peso GPU BF16, con nombres que declaran su banda de peso (±1.5 pp).
- Soporte declarado para modelos de lenguaje, modelos de decisión y módulos de decodificación especulativa (drafts).
- Etiquetas que indican soporte para visión y audio en el ecosistema de modelos tratados, aunque no se detalla qué modelo base los implementa.
- Selección automática de nivel recomendado mediante dos criterios: KLD por debajo de 0.045 y top-p más cercano a 91.5 % (con empate resuelto por el nivel que alcanza el objetivo).
- Evaluación de modelos de decisión con dos estrellas: ⭐⭐ conserva las respuestas del BF16 y ⭐ conserva su calidad.
- Herramienta `Paretrix.py star` para recalcular estrellas en escaleras ya terminadas, con opción `--write`.
- Transferencia de conocimiento entre modelos de la misma familia mediante caché normalizada en unidades σ.
- Compatibilidad con `llama.cpp` (build 12420 citado) y `gguf-py`.

## Casos de uso

- Despliegue en GPU de consumo con presupuesto de VRAM ajustado: seleccionar el nivel Mini (30 %) para modelos de 9B o más en 8 GB de VRAM, o Compact (33 %) como nivel diario para arquitecturas de 2B a 4B, usando la tabla de niveles como guía de compromiso entre fidelidad y memoria.
- Archivado de alta fidelidad: usar el nivel Fidelity (48 %) cuando se necesita conservar el comportamiento del BF16 con una KLD de referencia muy baja (0.0025 en la escalera de OvisOCR3 de 0.8B) y el ahorro de peso es secundario.
- Servicio de código y matemáticas: elegir Precision (42 %), planificado desde Q8_0 y Q6_K-imx, para cargas de razonamiento de alta entropía donde la degradación de logits debe ser mínima (KLD 0.0047 en la referencia).
- Inferencia especulativa: cuantizar el modelo draft con la misma metodología para que el módulo especulativo mantenga coherencia con el modelo objetivo y no introduzca una tasa de aceptación degradada.
- Modelos de decisión en producción: aplicar la evaluación de dos estrellas para verificar que el nivel elegido conserva las respuestas del BF16 (⭐⭐) antes de sustituir el checkpoint original en un pipeline de clasificación o enrutamiento.
- Despliegue en el borde: usar Nano (27 %) o Pico (24 %) cuando el presupuesto de memoria es inferior al de un `IQ4_XS` estándar, aceptando KLD de 0.0824 y 0.1702 respectivamente en la escalera de referencia.
- Reutilización entre finetunes: partir de la caché `model-paretrix.json` de un modelo ya medido como prior para planificar niveles de un finetune de la misma familia sin repetir todo el barrido de sensibilidad.
- Auditoría de cuantizaciones existentes: emplear el duelo a contexto 4096×8 para comprobar si una cuantización estándar domina al campeón del nivel o lo iguala con menor peso.

## Benchmarks y rendimiento

Los únicos datos numéricos publicados corresponden a la escalera de OvisOCR3 (0.8B), planificada antes de la versión 3.4.0, medida como KLD frente a los logits BF16:

| Nivel | Ratio (% peso GPU BF16) | Planificado desde | KLD (OvisOCR3) |
|---|---|---|---|
| Fidelity | 48 % | Q8_0 | 0.0025 |
| Precision | 42 % | Q8_0 · Q6_K-imx | 0.0047 |
| Quality | 36 % | Q8_0 · Q6_K-imx | 0.0139 |
| Compact | 33 % | Q8_0 · IQ4_XS-imx | 0.0292 |
| Mini | 30 % | Q8_0 · IQ4_XS-imx | 0.0527 |
| Nano | 27 % | Q8_0 · IQ4_XS-imx | 0.0824 |
| Pico | 24 % | Q8_0 | 0.1702 |
| Femto | 21 % | Q8_0 | 0.2947 |
| Atto | 19.5 % | Q8_0 | no disponible |
| Zepto | 18 % | Q8_0 | no disponible |

Criterios de selección declarados: techo de KLD de 0.045 (con margen del 18 % sobre la KLD del propio nivel, de modo que 0.0548 cumple y 0.0549 no), objetivo de top-p del 91.5 % con error estándar binomial de 0.31 puntos sobre 16 384 tokens, y suelo de KLD de Q8_0 de 0.003 (mediana del catálogo) que, si se supera, se resta de cada nivel antes de aplicar el techo (ejemplo citado: Nanbeige4.3-3B con Q8_0 en 0.0340). En modelos de 1.5B a 15B las respuestas se mantienen hasta KLD cercana a 0.045 y se pierden a partir de aproximadamente 0.075. La suite declara 33 dominaciones estrictas de Pareto. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: proporcional al peso GPU del modelo base; los niveles van del 48 % al 18 % del peso BF16. No se dispone del tamaño del modelo base `wepiqx/ASHQ1`, por lo que no puede calcularse una cifra absoluta de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada; la documentación solo menciona el objetivo de 8 GB de VRAM para modelos de 9B o más en el nivel Mini.
- GPU de consumo: el nivel Mini (30 %) está diseñado explícitamente para modelos de 9B o más en 8 GB de VRAM; Compact (33 %) para arquitecturas de 2B a 4B.
- Opciones de despliegue: `llama.cpp` (build 12420 citado en la model card) y `gguf-py`; no se mencionan vLLM, Ollama ni TGI.
- Nota de descarga: `llama.cpp` mantiene el embedding de entrada en CPU con independencia de `-ngl`, y la capa de salida propia del modelo se cuantiza a Q8_0 fuera del presupuesto, por lo que el peso en disco y en RAM es mayor que el peso en VRAM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Paretrix Suite (esta ficha) | Cuantización uniforme estándar (p. ej. Q4_K_M, IQ4_XS) | AutoRound / AWQ (cuantización consciente de activaciones) |
|---|---|---|---|
| Enfoque | Híbrida por clase de tensor, planificada por knapsack sobre KLD medida | Un único ancho de bits para toda la red | Cuantización de pesos y activaciones con calibración |
| Criterio de selección | KLD < 0.045 y top-p cercano a 91.5 % | Heurística de tamaño y perplejidad | Error de reconstrucción por capa |
| Niveles disponibles | 10 niveles del 48 % al 18 % del peso GPU | Pocos niveles fijos | Depende de la herramienta |
| Formato | GGUF | GGUF | Safetensors, GPTQ, GGUF según conversión |
| Licencia | Apache 2.0 | Variable según el modelo | Variable según la herramienta |
| Transferencia entre modelos | Caché normalizada en unidades σ heredable por familia | No | No documentada en la información disponible |

No se dispone de datos de modelos comparables concretos (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de datos del modelo base `wepiqx/ASHQ1`: arquitectura, número de parámetros, contexto nativo, idiomas y rendimiento en tareas son desconocidos, por lo que no puede evaluarse la calidad final de los GGUF publicados.
- Las cifras de KLD publicadas corresponden a una escalera distinta (OvisOCR3, 0.8B, planificada antes de la versión 3.4.0) y no necesariamente a los ficheros de este repositorio.
- Los niveles Femto, Atto y Zepto son condicionales: solo se planifican si el nivel superior lee por debajo del techo de KLD, y Atto y Zepto no tienen KLD publicada.
- El techo de KLD de 0.045 y el objetivo de top-p del 91.5 % son heurísticas empíricas derivadas de modelos de 1.5B a 15B; su validez fuera de ese rango de tamaño no está documentada.
- La métrica KLD frente a logits BF16 no mide directamente calidad en tareas; un nivel con KLD baja puede degradar capacidades específicas no capturadas por la divergencia.
- El repositorio registra 0 descargas y 5 likes en el momento de la consulta, sin pipeline declarado ni idiomas declarados; no hay evidencia pública de validación por terceros.
- La licencia Apache 2.0 cubre los artefactos publicados, pero las obligaciones de la licencia del modelo base `wepiqx/ASHQ1` deben verificarse por separado antes de uso comercial.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible, al no haber benchmarks de tareas ni caracterización del modelo base.
- Las referencias a arXiv incluidas en las etiquetas (2604.18556, 2605.00649, 2503.01840) no vienen acompañadas de descripción en la model card; su relación con la metodología no está detallada.

## Enlaces

- Hugging Face: https://huggingface.co/Soulfate24/AutoRound-ASHQ1-Remix_Double-Quantization_Suite
- Modelo base: https://huggingface.co/wepiqx/ASHQ1
- Repositorio de `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Referencia arXiv 2604.18556: https://arxiv.org/abs/2604.18556
- Referencia arXiv 2605.00649: https://arxiv.org/abs/2605.00649
- Referencia arXiv 2503.01840: https://arxiv.org/abs/2503.01840
