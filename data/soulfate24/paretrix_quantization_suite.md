# Soulfate24/Paretrix_Quantization_Suite

## Resumen

Paretrix Quantization Suite (v3.4.0) es un conjunto de herramientas de cuantización empírica y sensible a activaciones para modelos GGUF, publicado por el usuario Soulfate24 en Hugging Face. No es un modelo de lenguaje en sentido estricto, sino una suite que genera pesos cuantizados en formato GGUF para modelos de lenguaje, modelos de decisión y módulos de decodificación especulativa, pensada para ejecutarse en llama.cpp y gguf-py.

Su proposición técnica es sustituir la cuantización uniforme por una planificación por tensor: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se mueve de forma aislada a cada tipo y se mide frente a los logits del original en BF16. Con esas medidas, un problema exacto de mochila (knapsack) planifica cada escalón de la escalera y un duelo a régimen de veredicto (contexto 4096×8) decide si el plan sustituye al campeón vigente.

El interés actual radica en que modela la compresión como un compromiso Pareto medido, no como una elección fija de bitwidth: las matrices de sensibilidad se normalizan por la sensibilidad σ del modelo y se cachean (`model-paretrix.json`) para que un modelo herede lo medido por el anterior de su familia. La escalera Mod-3 publica escalones numerados por porcentaje de peso GPU del BF16 original (de Fidelity al 48 % hasta Zepto al 18 %), lo que permite elegir un punto de operación concreto según la restricción de VRAM disponible. El proyecto tiene 5 likes y 0 descargas en la fecha de consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es una suite de cuantización para modelos GGUF (llama.cpp / gguf-py) |
| Parámetros totales | No disponible (depende del modelo base cuantizado) |
| Parámetros activos | No aplica |
| Longitud de contexto | Veredicto medido a contexto 4096×8; el contexto operativo depende del modelo base |
| Tipos de cuantización | Escalera Mod-3 por peso GPU: Fidelity (48 %), Precision (42 %), Quality (36 %), Compact (33 %), Mini (30 %), Nano (27 %), Pico (24 %), Femto (21 %), Atto (19.5 %), Zepto (18 %). Bases de planificación: Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure; la capa de salida del modelo va en Q8_0 fuera de presupuesto |
| Idiomas soportados | No disponibles (heredados del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado para llama.cpp; engine declarado: llama.cpp y gguf-py) |

## Arquitectura y entrenamiento

No hay arquitectura de red que describir: Paretrix es un pipeline de cuantización. Su método parte de cuatro bases de referencia (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada una, mueve una clase de tensor de forma aislada a cada tipo disponible y mide la divergencia frente a los logits en BF16. Las celdas de la matriz se almacenan en unidades de la sensibilidad del modelo, definida como σ = KLD(IQ4_XS-imx) − KLD(Q8_0), de modo que checkpoints de distinto tamaño y fidelidad comparten una misma escala. La matriz tiene tres niveles superpuestos, siendo la caché por modelo (`model-paretrix.json`) la que guarda matrices, planes, leyes y campeones, y la que puede servir de prior para un finetune.

Con esas celdas, un knapsack exacto planifica cada escalón y un duelo a contexto 4096×8 decide si el plan reemplaza al campeón; un campeón que aguanta recibe una pasada local (cada clase un escalón arriba y abajo) y la ejecución cierra sobre la línea stock, compitiendo también contra cuantizaciones stock que dominen o igualen al campeón con menor peso. La atribución de presupuesto se mira por peso en GPU, no por tamaño de fichero: llama.cpp mantiene el embedding de entrada en CPU independientemente de `-ngl`, por lo que la capa de salida propia se lleva en disco y RAM y nunca en VRAM, y se codifica a Q8_0 fuera del presupuesto. Los escalones Femto, Atto y Zepto no se planifican siempre, sino que se ganan uno tras otro cuando el escalón superior lee un KLD por debajo del techo estrela (0.045). El régimen de veredicto se documenta con un build de llama.cpp 12420.

## Capacidades

- Generación de ficheros GGUF cuantizados para modelos de lenguaje, modelos de decisión y módulos de decodificación especulativa (drafts).
- Planificación por tensor mediante knapsack exacto sobre medidas de KLD frente a logits BF16.
- Cuantización híbrida con bases múltiples (Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure) y presupuesto definido por peso en GPU.
- Reutilización de conocimiento entre modelos de la misma familia a través de una caché (`model-paretrix.json`) que funciona como prior.
- Selección automática de escalón recomendado (estrella) por criterio de KLD bajo techo de 0.045 y top-p cercana al 91.5 %.
- Modo de juicio específico para modelos de decisión, con dos estrellas: doble estrella para conservar las respuestas del BF16 y estrella simple para conservar la calidad.
- Capacidades declaradas en las etiquetas del repositorio: visión, audio y modelos de decisión (aplicadas al modelo base cuantizado, no al propio suite).
- Soporte de decodificación especulativa mediante planes para módulos draft.
- Comandos auxiliares, como `Paretrix.py star`, para recalcular estrellas de escaleras ya terminadas, con `--write` para registrarlas.

## Casos de uso

- Despliegue de un modelo de 9B en GPU de 8 GB de VRAM: el escalón Mini (30 % del peso GPU del BF16) está diseñado explícitamente para modelos iguales o mayores de 9B con 8 GB de VRAM, de modo que el operador elige un punto de la escalera que quepa sin sacrificar el criterio de calidad documentado.
- Elección de escalón de producción para código y matemáticas: el escalón Precision (42 % del peso GPU, planificado desde Q8_0 y Q6_K-imx) está orientado a codificación, matemáticas y razonamiento de alta entropía, por lo que es la opción coherente cuando el trabajo principal es generación de código.
- Servicio de baja latencia en borde o dispositivo: los escalones Pico (24 %), Femto (21 %), Atto (19.5 %) y Zepto (18 %) ofrecen presupuestos por debajo de `IQ4_XS` stock, y su activación está condicionada a que el escalón superior mida KLD bajo el techo de 0.045, lo que evita degradaciones no justificadas.
- Archivo o auditoría de modelos: el escalón Fidelity (48 %, KLD 0.0025 en OvisOCR3) sirve para conservar una copia fiel de un modelo en un tamaño manejable cuando se necesita trazabilidad frente al original en BF16.
- Aceleración con decodificación especulativa: la suite incluye planes para módulos draft, de manera que un pipeline de servidor llama.cpp puede combinar un modelo principal y un draft planificados conjuntamente y comprobar su coste frente al campeón en un duelo reproducible a 4096×8.
- Evaluación de modelos de decisión: los modelos de esta categoría se juzgan por sus respuestas y no por KLD, con el criterio de doble estrella para conservarlas idénticas al BF16 y estrella simple para conservar la calidad; `Paretrix.py star` permite recalcular esas estrellas sobre una escalera ya cerrada.
- Estandarización por familia de modelos: la caché `model-paretrix.json` permite heredar las medidas de un modelo a un finetune de la misma familia, reduciendo el coste de repetir el barrido de cada clase de tensor frente a los logits BF16.
- Comparación frente a cuantizaciones stock en revisión técnica: la ejecución cierra sobre la línea stock y cualquier cuantización stock que domine o iguale al campeón debe pasar el mismo duelo, lo que proporciona un procedimiento auditable de sustitución.

## Benchmarks y rendimiento

Datos propios publicados en la model card: KLD frente al BF16 a lo largo de la escalera, medidos en OvisOCR3 (0.8B) y previos a la versión 3.4.0.

| Escalón | Ratio sobre peso GPU BF16 | Planificado desde | KLD (OvisOCR3) |
|---|---:|---|---:|
| Fidelity | 48 % | Q8_0 | 0.0025 |
| Precision | 42 % | Q8_0 · Q6_K-imx | 0.0047 |
| Quality | 36 % | Q8_0 · Q6_K-imx | 0.0139 |
| Compact | 33 % | Q8_0 · IQ4_XS-imx | 0.0292 |
| Mini | 30 % | Q8_0 · IQ4_XS-imx | 0.0527 |
| Nano | 27 % | Q8_0 · IQ4_XS-imx | 0.0824 |
| Pico | 24 % | Q8_0 | 0.1702 |
| Femto | 21 % | Q8_0 | 0.2947 |
| Atto | 19.5 % | Q8_0 | No disponible |
| Zepto | 18 % | Q8_0 | No disponible |

Datos de calibración del criterio de recomendación descritos por el autor: sobre escaleras de modelos de 1.5B a 15B leídas por el modo rungs `15`, las respuestas se mantienen hasta un KLD cercano a 0.045 y se degradan de forma apreciable a partir de aproximadamente 0.075, con independencia del tamaño. El techo se aplica con un margen del 18 % del KLD del propio escalón (0.0548 cumple 0.045; 0.0549 no cumple). El objetivo de top-p recomendado es 91.5 %, con errores binomiales estándar de √2 sobre 16,384 tokens; dos lecturas separadas en menos de 0.31 puntos se consideran empate y gana la que se acerca al objetivo. Control adicional de calibración: un modelo cuyo Q8_0 lea por encima de 0.003 (mediana del catálogo) arrastra ese exceso en todos los escalones, con el caso citado de Nanbeige4.3-3B y Q8_0 en 0.0340.

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras baterías estándar para los modelos cuantizados con esta suite. Los benchmarks comparativos disponibles serían los duelos a contexto 4096×8 frente a campeones y a cuantizaciones stock mencionados por el autor, sin cifras detalladas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra absoluta; el presupuesto de cada escalón se expresa como porcentaje del peso GPU del modelo base en BF16 (del 48 % en Fidelity al 18 % en Zepto), por lo que depende del modelo concreto.
- Menciones explícitas del autor: el escalón Mini está pensado para modelos de 9B o más en 8 GB de VRAM; los escalones Nano y Pico se orientan a despliegue compacto en borde, por debajo de `IQ4_XS` stock.
- Uso de memoria en llama.cpp: el embedding de entrada permanece en CPU independientemente de `-ngl`, y la capa de salida propia del modelo se transporta en Q8_0 fuera del presupuesto de GPU, de modo que cuenta como tamaño de fichero y RAM pero no como VRAM.
- GPU recomendadas: no disponible. La model card no especifica modelos de GPU concretos (A100, H100, RTX 4090 u otras).
- Opciones de despliegue: llama.cpp (build 12420 y gguf-py como engine declarado). No se mencionan vLLM, Ollama ni TGI.
- Latencia y rendimiento: no disponibles como cifras. El protocolo de veredicto se ejecuta a contexto 4096 por 8 y sirve de régimen comparativo reproducible, pero no publica tokens por segundo ni tiempos de respuesta.

## Comparativa con modelos similares

La información disponible no permite una comparativa con resultados numéricos frente a otras suites de cuantización, como `llama.cpp` con imatrix por defecto, `unsloth` o cuantizaciones stock como `IQ4_XS`. Sí se pueden contrastar los enfoques documentados.

| Aspecto | Paretrix Suite | Cuantización uniforme stock |
|---|---|---|
| Estrategia | Planificación por tensor con knapsack exacto sobre medidas de KLD frente a BF16; cuatro bases de referencia | Una familia de bitwidth aplicada a toda la red |
| Criterio de calidad | KLD con techo de 0.045 y top-p objetivo del 91.5 % sobre 16,384 tokens | No disponible en la información proporcionada |
| Selección de escalón | Escalera Mod-3 con escalones ganados condicionados al techo de KLD | Elección fija por tipo (Q8_0, Q6_K, IQ4_XS, Q4_K) |
| Validación | Duelo a contexto 4096×8 frente al campeón y competición contra la línea stock | No disponible |
| Reutilización | Caché por modelo (`model-paretrix.json`) heredable entre finetunes de la misma familia | No aplica |
| Licencia | Apache-2.0 | No disponible |

## Limitaciones y advertencias

- Los datos de KLD que sustentan la escalera se han medido en OvisOCR3 (0.8B) para los escalones publicados; las cifras de los escalones ganados (Femto, Atto, Zepto) dependen del comportamiento observado en modelos concretos y no se generalizan automáticamente a arquitecturas distintas.
- La mediana del catálogo como línea base de Q8_0 es 0.003: un modelo que lea por encima de ese valor arrastra el exceso en todos los escalones, lo que puede impedir que algunos escalones capten la región útil del rango.
- La cifra de ratio pondera el peso en GPU, no el tamaño de fichero: los porcentajes publicados en escaleras anteriores a 3.4.0 corresponden al peso de fichero y no son directamente comparables con los actuales.
- El protocolo de validación se reduce a una ventana de contexto 4096×8 y a top-p sobre 16,384 tokens; el autor no documenta evaluación en tareas agénticas, visión o audio para los modelos cuantizados.
- Los modelos de decisión se evalúan con un criterio distinto (estrellas sobre las respuestas y calidad), de modo que la escalera de KLD no describe fielmente su degradación.
- No hay muestras independientes en la información disponible que confirmen los resultados frente a cuantizaciones stock; la única referencia es el procedimiento de duelo descrito por el autor.
- Licencia Apache-2.0 para la suite; las restricciones de uso de los modelos base cuantizados dependen de la licencia de cada modelo y no de la suite.
- Repositorio con 0 descargas y 5 likes en la fecha de consulta: la base de usuarios que lo valida públicamente es muy reducida, por lo que conviene verificarlo en producción con el propio duelo a 4096×8 antes de adoptar un escalón.
- Se citan tres referencias arXiv (2604.18556, 2605.00649 y 2503.01840) que no están descritas en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp y gguf-py (engine declarado): https://github.com/ggml-org/llama.cpp
- arXiv 2604.18556: https://arxiv.org/abs/2604.18556
- arXiv 2605.00649: https://arxiv.org/abs/2605.00649
- arXiv 2503.01840: https://arxiv.org/abs/2503.01840
