# Soulfate24/Paretrix_Quantization_Suite

## Resumen

Paretrix Quantization Suite es una herramienta de cuantización empírica y sensible a las activaciones para modelos GGUF de lenguaje, modelos de decisión y módulos de decodificación especulativa. La desarrolla el autor independiente Soulfate24 y se distribuye bajo licencia Apache 2.0. No es un modelo de lenguaje en sí, sino una suite de scripts en Python que orquesta un pipeline completo de cuantización sobre el motor llama.cpp y la librería gguf-py.

El problema que aborda es el desperdicio inherente a la cuantización uniforme, que aplica una misma familia de anchos de bit a toda la red. Paretrix mide la respuesta del propio modelo a cada movimiento de cuantización tensor a tensor, construye una matriz de sensibilidad y resuelve un problema de mochila exacto para planificar cada nivel de compresión. El resultado son ficheros GGUF etiquetados por su banda de peso (del 48 % al 21 % del BF16 original), cada uno con una relación calidad/tamaño medida frente a los logits de referencia.

La versión documentada es la 3.3.1, construida sobre la build 12420 de llama.cpp, con un régimen de veredicto fijado en contexto 4096 por 8 y 27 dominaciones estrictas de Pareto reportadas. La relevancia actual reside en que propone un método reproducible y transferible entre modelos de una misma familia: lo que un modelo mide, el siguiente de su arquitectura lo hereda a través de un prior universal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (suite de cuantizacion, no un modelo) |
| Parametros totales | No disponible (depende del modelo de entrada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (regimen de veredicto a 4096 x 8) |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure como bases; niveles Paretrix del 48 % al 21 % |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (entrada y salida); motor llama.cpp y gguf-py |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una metodología de compresión. El núcleo es la construccion de una matriz de sensibilidad: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se mueve de forma aislada a cada tipo disponible y se mide contra los logits BF16. Las celdas se almacenan en unidades de la sensibilidad del modelo, definida como la diferencia de divergencia KL entre IQ4_XS-imx y Q8_0, de modo que checkpoints de distinto tamano comparten una escala.

Sobre esas celdas, un problema de mochila exacto planifica cada nivel, y un duelo en el regimen de veredicto (contexto 4096 por 8) decide si el plan sustituye al campeon vigente. La escalera Mod-3 fija cada nivel en un multiplo del 3 % del BF16 sin cuantizar, con una tolerancia de mas o menos 1,5 puntos porcentuales. Los niveles son Fidelity (48 %), Precision (42 %), Quality (36 %), Compact (33 %), Mini (30 %), Nano (27 %), Pico (24 %) y Femto (21 %). La seleccion del nivel recomendado se hace por un techo de divergencia KL que depende del tamano del modelo y por la cercania de la masa top-p a un objetivo.

La innovacion destacable es la transferencia de conocimiento entre modelos: existen tres capas de cache (cache del modelo, linea de familia por `model_type` y prior universal), y la suite `fold` compila las caches en esos ficheros. Segun la documentacion, las celdas de FFN se transfieren entre familias dentro del 10-20 %, mientras que la atencion difiere entre 3 y 5 veces y permanece como ley de familia.

## Capacidades

- Planificacion de cuantizacion por tensor con resolucion exacta de mochila sobre una matriz de sensibilidad medida.
- Medicion de divergencia KL frente a logits BF16 de referencia en cada nivel de la escalera.
- Gestion de niveles de compresion etiquetados por banda de peso con precision de mas o menos 1,5 puntos porcentuales.
- Soporte de modelos de decision, evaluados por sus respuestas con dos niveles de estrellas en lugar de por KLD.
- Soporte de modulos de decodificacion especulativa (borradores).
- Transferencia de conocimiento entre checkpoints de una misma familia y prior universal entre familias.
- Pipeline completo en un solo comando: bases, matrices, planes, duelos, pulido, frontera y fold.
- Compatibilidad con el ecosistema llama.cpp y gguf-py para lectura y escritura de GGUF.

## Casos de uso

- Archivado de alta fidelidad: el nivel Fidelity al 48 % conserva una divergencia KL de 0,0025 en el modelo de referencia de 0,8B, adecuado para custodiar una version comprimida que debe comportarse casi como el BF16 original.
- Despliegue de produccion general: el nivel Quality al 36 % ofrece un equilibrio medido entre peso y fidelidad, pensado como nivel por defecto para servicios de inferencia con presupuesto de VRAM acotado.
- Modelos de codigo y matematicas: el nivel Precision al 42 % se planifica desde Q8_0 y Q6_K-imx para preservar el razonamiento de alta entropia, donde los errores de cuantizacion se amplifican.
- Inferencia en GPU de consumo: el nivel Mini al 30 % esta disenado para modelos de 9B o mas en 8 GB de VRAM, y el nivel Compact al 33 % como opcion diaria para arquitecturas de 2B a 4B.
- Despliegue en el borde: los niveles Nano, Pico y Femto (27 %, 24 % y 21 %) cubren presupuestos de memoria muy reducidos, con divergencias KL crecientes que el usuario puede contrastar contra su umbral.
- Aceleracion con decodificacion especulativa: la suite planifica tambien los modulos borrador, lo que permite comprimir el modelo draft de forma independiente y mantener la tasa de aceptacion.
- Reutilizacion entre versiones de un modelo: al copiar la cache de un checkpoint como prior, un finetune posterior se planifica midiendo solo las celdas sobre las que se apoyan sus planes, lo que reduce el coste de recalibracion.

## Benchmarks y rendimiento

La model card reporta la divergencia KL de cada nivel de la escalera medida sobre OvisOCR3 (0,8B):

| Nivel | Ratio | Planificado desde | KLD (OvisOCR3) |
|---|---:|---|---:|
| Fidelity | 48 % | Q8_0 | 0,0025 |
| Precision | 42 % | Q8_0, Q6_K-imx | 0,0047 |
| Quality | 36 % | Q8_0, Q6_K-imx | 0,0139 |
| Compact | 33 % | Q8_0, IQ4_XS-imx | 0,0292 |
| Mini | 30 % | Q8_0, IQ4_XS-imx | 0,0527 |
| Nano | 27 % | Q8_0, IQ4_XS-imx | 0,0824 |
| Pico | 24 % | Q8_0 | 0,1702 |
| Femto | 21 % | Q8_0 | 0,2947 |

Techo de KLD y objetivo top-p por tamano de modelo:

| Tamano del modelo | KLD maximo | Objetivo top-p |
|---|---:|---:|
| 16B o mas | menos de 0,10 | 87 % |
| 8B a menos de 16B | menos de 0,08 | 88,5 % |
| 4B a menos de 8B | menos de 0,06 | 90 % |
| 2B a menos de 4B | menos de 0,04 | 91,5 % |
| Menos de 2B | menos de 0,02 | 93 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- La suite se ejecuta sobre llama.cpp (build 12420 en la version documentada) y gguf-py; requiere Python y acceso a los pesos BF16 de origen para medir los logits de referencia.
- La medicion de la matriz exige cargar el modelo sin cuantizar y ejecutar inferencia de calibracion; la VRAM necesaria depende del modelo de entrada y no esta cuantificada en la documentacion.
- El nivel Mini esta explicitamente disenado para modelos de 9B o mas en 8 GB de VRAM; el nivel Compact apunta a arquitecturas de 2B a 4B como opcion diaria.
- Opciones de despliegue de los GGUF resultantes: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (vLLM y TGI no se mencionan en la documentacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Herramienta | Enfoque | Niveles | Licencia | Medicion |
|---|---|---|---|---|
| Paretrix Quantization Suite | Mochila exacta sobre matriz de sensibilidad por tensor | 8 niveles del 48 % al 21 % | Apache 2.0 | KLD frente a BF16 y duelo a contexto 4096 x 8 |
| Cuantizacion uniforme estandar (llama.cpp) | Una familia de anchos de bit para toda la red | Tipos fijos (Q4_K, Q5_K, Q6_K, IQ4_XS) | MIT (llama.cpp) | No incorpora medicion por nivel |
| imatrix de llama.cpp | Importancia por activaciones aplicada al cuantizado | Tipos fijos con `-imatrix` | MIT (llama.cpp) | Sin planificacion por presupuesto |

No se dispone de datos de terceros que permitan comparar la calidad de los niveles Paretrix con variantes equivalentes de otras herramientas en los mismos modelos.

## Limitaciones y advertencias

- La suite no es un modelo: no genera texto ni responde consultas por si misma; su utilidad depende del modelo que se le entregue.
- El repositorio registra 0 descargas, lo que limita la validacion independiente de los resultados reportados.
- Las cifras de KLD y de dominaciones Pareto proceden de la propia model card y no se han verificado de forma externa.
- La seleccion del nivel recomendado depende de umbrales y margenes definidos por el autor (18 % de margen sobre el KLD del nivel, error estandar binomial sobre 16.384 tokens); cambios en esos criterios alteran la recomendacion.
- La transferencia de conocimiento entre familias solo esta documentada para FFN; las celdas de atencion difieren entre 3 y 5 veces y no deben reutilizarse entre arquitecturas distintas.
- La documentacion no detalla sesgos, comportamiento multilingue ni riesgos de alucinacion, que dependen del modelo cuantizado y no de la suite.
- La licencia Apache 2.0 cubre la suite; las licencias de los modelos de entrada y de los GGUF resultantes deben verificarse por separado.
- El regimen de veredicto esta fijado en contexto 4096 por 8; el comportamiento con ventanas de contexto muy superiores no esta cubierto por la medicion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Referencia arXiv 2604.18556: https://arxiv.org/abs/2604.18556
- Referencia arXiv 2605.00649: https://arxiv.org/abs/2605.00649
- Referencia arXiv 2503.01840: https://arxiv.org/abs/2503.01840
