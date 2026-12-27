# Soulfate24/AutoRound-ASHQ1_Double-Quantization_Suite

## Resumen

AutoRound-ASHQ1_Double-Quantization_Suite es un repositorio de Hugging Face publicado por el usuario Soulfate24 que empaqueta la Paretrix Quantization Suite (version 3.4.1), una metodologia empirica de cuantizacion activation-aware para modelos GGUF orientada a llama.cpp. No es un modelo de lenguaje en sentido estricto, sino un conjunto de artefactos cuantizados y las herramientas de planificacion asociadas (matrices de sensibilidad, escaleras de niveles, modulos de decodificacion especulativa) construidas sobre el modelo base `wepiqx/ASHQ1`.

El enfoque combina planificacion tipo Pareto con un problema de knapsack exacto: en lugar de aplicar una unica familia de bitwidth a toda la red, se mide la respuesta de cada clase de tensor ante cada tipo de cuantizacion frente a los logits BF16, y el presupuesto de bits se reparte donde las mediciones muestran mayor retorno. Cada nivel ("rung") de la escalera se expresa como un porcentaje del peso GPU del modelo BF16 original, en multiplos de 3 puntos porcentuales, con nombres que van de Fidelity (48 %) a Zepto (18 %).

La relevancia actual del repositorio es practica: publica artefactos listos para ejecutar en llama.cpp con cuantizacion hibrida, modulo de decodificacion especulativa (draft), soporte declarado de vision y audio y modelos de decision, todo bajo licencia Apache 2.0. Sin embargo, el repositorio no declara parametros, contexto ni idiomas del modelo subyacente, y no incluye resultados de benchmarks comparativos con otros modelos, por lo que la evaluacion debe apoyarse en los datos citados en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio describe el esquema de cuantizacion, no la arquitectura del modelo base `wepiqx/ASHQ1`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (el regimen de evaluacion se mide a ctx 4096 x 8, pero no se declara como contexto maximo del modelo) |
| Tipos de cuantizacion | Escalera Paretrix en multiplos de 3 pp del peso GPU BF16: Fidelity 48 %, Precision 42 %, Quality 36 %, Compact 33 %, Mini 30 %, Nano 27 %, Pico 24 %, Femto 21 %, Atto 19.5 %, Zepto 18 %. Bases de planificacion: Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure; mezcla hibrida por clase de tensor (imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (engine llama.cpp, build 12420), con `model-paretrix.json` como cache de matrices y planes |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura del modelo base `wepiqx/ASHQ1` (transformer, MoE, hibrido u otra). Lo que documenta es el procedimiento de cuantizacion. Se parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure); alrededor de cada una, cada clase de tensor se mueve de forma aislada a cada tipo de cuantizacion y se mide la divergencia de logits frente a la fuente BF16. Esas mediciones se almacenan en unidades de la sensibilidad del modelo, definida como σ = KLD(IQ4_XS-imx) − KLD(Q8_0), de modo que checkpoints de distinto tamano comparten una misma escala.

Con esas celdas se resuelve un knapsack exacto que planifica cada nivel, y el plan se enfrenta a un duelo contra el campeon del nivel a ctx 4096 x 8; si el campeon aguanta, se ejecuta un pase local de una muesca arriba y abajo por clase, y la linea se cierra contra los cuantizados stock. La cache `model-paretrix.json` almacena matrices, planes, leyes y campeones, y puede heredarse entre modelos de la misma familia o servir como prior para un finetune.

La seleccion del nivel recomendado (marcado con estrella en la card) se define como el nivel con KLD por debajo de 0.045 cuyo top-p este mas cerca de 91.5 %, con margen del 18 % sobre el KLD del propio nivel y tratamiento del error estandar binomial sobre 16.384 tokens. Los niveles Femto, Atto y Zepto son "ganados": solo se planifican cuando el nivel superior lee un KLD bajo el techo. La card cita los articulos arXiv:2604.18556, arXiv:2605.00649 y arXiv:2503.01840 como referencias metodologicas.

## Capacidades

- Generacion de texto mediante llama.cpp en formato GGUF, con cuantizacion hibrida activada por imatrix.
- Cuantizacion por clase de tensor con planificacion knapsack y validacion por duelo de logits, en lugar de bitwidth uniforme.
- Decodificacion especulativa: el repositorio incluye modulos draft, con tags dedicados `speculative-decoding` y `draft`.
- Soporte declarado de vision y audio en los tags del repositorio (`vision`, `audio`).
- Modelos de decision (`decision-models`), evaluados con dos criterios: conservar las respuestas del BF16 y conservar su calidad.
- Evaluacion de fidelidad: medicion de KLD y top-p frente al BF16 a contexto fijo 4096 x 8.
- Herramienta `Paretrix.py star` para recalcular y registrar las marcas de los niveles ya cerrados.
- Compatibilidad con llama.cpp build 12420 y `gguf-py`.

## Casos de uso

- Despliegue de modelos GGUF en GPU de consumo: las escaleras Compact (33 %), Mini (30 %) y Nano (27 %) permiten servir modelos de un tamano dado en presupuestos de VRAM reducidos, eligiendo el nivel segun el KLD medido en lugar de asumir que un cuantizado uniforme es suficiente.
- Servicio de produccion con control de fidelidad: el nivel Quality (36 %) esta pensado como tier general de produccion, con KLD medido de 0.0139 en OvisOCR3, y permite justificar la eleccion del cuantizado con datos de divergencia frente a BF16.
- Codigo y matematicas: el nivel Precision (42 %), planificado desde Q8_0 y Q6_K-imx, orienta la carga de bits a las clases de tensor mas sensibles en tareas de alta entropia.
- Archivo reproducible: el nivel Fidelity (48 %) preserva la salida del BF16 con KLD 0.0025 sobre la referencia citada, util para lotes de evaluacion y comparaciones entre versiones de un modelo.
- Decodificacion especulativa en llama.cpp: los modulos draft incluidos permiten montar un par draft/target y medir el beneficio en throughput sin reentrenar el modelo.
- Evaluacion de modelos de vision y audio: los tags y el soporte declarado habilitan el despliegue de variantes multimodales cuantizadas en el mismo runtime, siempre que el modelo base concreto sea compatible.
- Automatizacion de la tuberia de cuantizacion: la cache `model-paretrix.json` y el esquema de matrices en unidades de σ permiten heredar las mediciones entre tamano de modelo de la misma familia y reducir el coste de exploracion.
- Investigacion en compresion: los datos de sensibilidad por clase de tensor y los duelos por nivel son material directo para estudiar la asignacion de bits en redes grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los unicos datos numericos disponibles son metricas de fidelidad de cuantizacion medidas sobre OvisOCR3 (0.8B):

| Nivel | Ratio | KLD (OvisOCR3) |
|---|---|---|
| Fidelity | 48 % | 0.0025 |
| Precision | 42 % | 0.0047 |
| Quality | 36 % | 0.0139 |
| Compact | 33 % | 0.0292 |
| Mini | 30 % | 0.0527 |
| Nano | 27 % | 0.0824 |
| Pico | 24 % | 0.1702 |
| Femto | 21 % | 0.2947 |
| Atto | 19.5 % | no disponible |
| Zepto | 18 % | no disponible |

Ademas, la card indica que en las escaleras medidas con el modo de niveles de la version 15, sobre modelos de 1.5B a 15B, las respuestas se mantienen hasta un KLD cercano a 0.045 y se pierden a partir de aproximadamente 0.075, con independencia del tamano.

## Requisitos de hardware

- VRAM estimada: no disponible de forma absoluta, ya que no se declaran los parametros del modelo base. El presupuesto se expresa como porcentaje del peso GPU del BF16: de 48 % (Fidelity) a 18 % (Zepto).
- Peso GPU frente a peso en disco: desde 3.4.0, el embedding de entrada permanece en CPU independientemente de `-ngl`, y la capa de salida del modelo se guarda a Q8_0 fuera del presupuesto; por tanto el archivo en disco y la RAM son mayores que la VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. La card menciona explicitamente un objetivo de modelos de 9B o mas en 8 GB de VRAM para el nivel Mini (30 %).
- Cabe en GPU de consumo: si, segun la propia card, para el caso de 9B o mas en 8 GB con el nivel Mini; el nivel Compact (33 %) se presenta como opcion diaria para arquitecturas de 2B a 4B.
- Opciones de despliegue: llama.cpp (build 12420) con `gguf-py`; la evaluacion se realiza a contexto 4096 x 8. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El repositorio incluye modulos de decodificacion especulativa orientados a mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento del modelo base `wepiqx/ASHQ1`, por lo que una comparativa con modelos de la misma categoria no puede construirse con rigor. La unica comparacion interna documentada es frente a los cuantizados stock de llama.cpp: cada plan se enfrenta en duelo a los cuantizados de referencia y a la linea stock, y un cuantizado stock que domine al campeon o lo iguale con menor peso toma el nivel. La card informa de 33 dominaciones estrictas de Pareto en el conjunto medido.

| Criterio | Paretrix (este repositorio) | Cuantizacion uniforme stock (llama.cpp) |
|---|---|---|
| Asignacion de bits | Hibrida por clase de tensor, planificada con knapsack exacto | Unica familia de bitwidth para toda la red |
| Criterio de seleccion | KLD y top-p frente a BF16, con techo de KLD 0.045 | No aplica |
| Presupuesto | Expresado como % del peso GPU BF16 (18 %-48 %) | Expresado por tipo nominal (Q4_K, IQ4_XS, etc.) |
| Herencia entre modelos | Cache `model-paretrix.json` reutilizable | No disponible |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 5 likes en el momento de la consulta; no hay evidencia publica de adopcion ni de validacion externa.
- No se declaran parametros, contexto maximo, idiomas ni datos de entrenamiento del modelo base, lo que impide estimar requisitos de hardware y cobertura linguistica.
- El techo de KLD 0.045 y el objetivo de top-p 91.5 % se derivan de mediciones propias del autor sobre su catalogo; no hay validacion independiente publicada.
- El autor advierte de que un modelo cuyo Q8_0 ya lee por encima de 0.003 arrastra ese exceso en todos los niveles (caso citado: Nanbeige4.3-3B con Q8_0 en 0.0340), de modo que las escaleras de modelos con Q8_0 degradado no son comparables con las del resto.
- Los niveles Femto, Atto y Zepto solo se planifican si el nivel superior pasa el techo; en modelos que no lo pasan, esos niveles sencillamente no existen y la escalera termina antes.
- El soporte de vision y audio depende de que el modelo base concreto sea multimodal; los tags del repositorio no garantizan esa capacidad para `wepiqx/ASHQ1`.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base `wepiqx/ASHQ1`, no detalladas en la informacion disponible.
- Al tratarse de un conjunto de artefactos de cuantizacion, cualquier degradacion de calidad respecto al BF16 es acumulativa con el nivel elegido; los KLD publicados corresponden a un unico modelo de referencia (OvisOCR3, 0.8B) y no deben extrapolarse sin medir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soulfate24/AutoRound-ASHQ1_Double-Quantization_Suite
- Modelo base: https://huggingface.co/wepiqx/ASHQ1
- Motor llama.cpp: https://github.com/ggml-org/llama.cpp
- Referencia arXiv:2604.18556 (citada en los tags)
- Referencia arXiv:2605.00649 (citada en los tags)
- Referencia arXiv:2503.01840 (citada en los tags)
