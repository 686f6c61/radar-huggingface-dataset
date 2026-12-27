# Soulfate24/AutoRound-ASHQ1-Remix_Double-Quantization_Suite

## Resumen

Paretrix Quantization Suite v3.4.1 es un conjunto de cuantizaciones GGUF elaboradas de forma empírica y sensible a las activaciones, publicado por Soulfate24 sobre el modelo base wepiqx/ASHQ1. No es un modelo entrenado desde cero, sino una familia de ficheros cuantizados en distintos niveles de compresión (escalera Mod-3) pensados para ejecutarse en llama.cpp y herramientas compatibles con GGUF.

La propuesta central es sustituir la cuantización uniforme por una planificación por tensor: cada clase de tensor se mueve de forma aislada a cada tipo de cuantización y se mide frente a los logits en BF16, tras lo cual un problema de mochila (knapsack) exacto decide la asignación de bits por rung. El autor reporta 33 dominaciones estrictas de Pareto en su régimen de verificación (ctx 4096×8) y una escalera de niveles desde Fidelity (48 % del peso BF16) hasta Zepto (18 %).

Es relevante ahora porque documenta un método reproducible de cuantización híbrida con métricas de fidelidad (KLD frente a Q8_0, top-p a 16 384 tokens) y porque la matriz de sensibilidad medida en un modelo se hereda como prior para el siguiente de la misma familia, reduciendo el coste de planificar cuantizaciones de modelos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el material describe la cuantizacion, no la arquitectura del modelo base wepiqx/ASHQ1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el regimen de verificacion de la suite se evaluo a 4096 tokens × 8) |
| Tipos de cuantizacion | Q8_0, Q6_K (con imatrix, "Q6_K-imx"), IQ4_XS (con imatrix, "IQ4_XS-imx"), Q4_K ("Q4_K-pure") y mezclas hibridas planificadas por clase de tensor; niveles de la escalera: 48, 42, 36, 33, 30, 27, 24, 21, 19.5 y 18 % del peso BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el material menciona gguf-py como utilidad del ecosistema |

## Arquitectura y entrenamiento

La ficha corresponde a un artefacto de cuantizacion, no a un modelo entrenado. El pipeline descrito en la model card parte del modelo BF16 y de cuatro bases de referencia (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure). Alrededor de cada base, cada clase de tensor se desplaza individualmente a cada tipo de cuantizacion y se mide el efecto frente a los logits BF16, almacenando las celdas en unidades de la sensibilidad del modelo σ = KLD(IQ4_XS-imx) − KLD(Q8_0) para que checkpoints de distinto tamano y fidelidad compartan escala. Con esas mediciones, un knapsack exacto planifica cada rung y un "duelo" en el regimen de verificacion (ctx 4096×8) decide si el plan sustituye al campeon vigente; un campeon que se mantiene recibe una pasada local (cada clase un escalon arriba y abajo).

La escalera se organiza en niveles que aterrizan en multiplos de 3 % del peso GPU de la fuente BF16 (Fidelity 48 %, Precision 42 %, Quality 36 %, Compact 33 %, Mini 30 %, Nano 27 %, Pico 24 %, Femto 21 %, Atto 19.5 %, Zepto 18 %). Desde la version 3.4.0 el peso se mide como peso GPU en offload completo: llama.cpp mantiene las embeddings de entrada en CPU, por lo que la capa de salida del modelo se almacena en Q8_0 fuera del presupuesto de cada rung. Los niveles Femto, Atto y Zepto son "ganados": solo se planifican si el rung superior lee un KLD por debajo del techo de 0,045, medido con un margen del 18 % del KLD del propio rung. El rung recomendado (marcado con estrella en la documentacion original) es aquel cuyo KLD queda por debajo de 0,045 y cuyo top-p a 16 384 tokens se acerca al 91,5 %, con un empate resuelto a favor del que alcanza el objetivo. Para modelos de decision se usan dos estrellas: una equivale a conservar las respuestas del BF16 y la otra a conservar su calidad.

La matriz de conocimiento tiene tres niveles superpuestos: una cache por modelo (`model-paretrix.json`) con matrices, planes, leyes y campeones, que puede servir de prior a un finetune; y dos niveles de agregacion adicionales no detallados en el material disponible.

## Capacidades

- Generacion de texto y conversacion en modelos GGUF compatibles con llama.cpp (dependen del modelo base wepiqx/ASHQ1, cuyas capacidades no se detallan en el material).
- Inferencia con pesos GGUF en CPU, GPU o split entre ambos via llama.cpp.
- Despliegue en el ecosistema GGUF (llama.cpp, gguf-py).
- Soporte de modulo de decodificacion especulativa: el autor etiqueta la suite con "speculative-decoding" y "draft" y produce rungs para modulos draft.
- Soporte de modulos de vision y audio en la planificacion (etiquetas "vision" y "audio").
- Evaluacion de modelos de decision ("decision-models"), con criterios de calidad especificos basados en respuestas y no en logits.
- Medicion y reproduccion de fidelidad mediante KLD frente a Q8_0 y distribucion top-p sobre 16 384 tokens.
- Herramienta `Paretrix.py` para recalcular estrellas y escribir resultados en caches de escaleras ya terminadas.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- **Despliegue en portatiles y equipos consumer:** elegir el rung Compact (33 %) o Mini (30 %) segun el presupuesto de VRAM, todos los rungs incluyen pesos planificados para cargarse en llama.cpp con un reparto controlado entre CPU y GPU.
- **Series de cuantizacion en un linaje de modelos:** reutilizar la cache `model-paretrix.json` como prior para planificar cuantizaciones de finetunes del mismo modelo, evitando repetir la medicion completa de clases de tensor.
- **Pipelines de evaluacion de cuantizaciones:** usar el regimen de duelo (ctx 4096×8, KLD frente a Q8_0 y top-p a 16 384 tokens) como suite de regresion al cambiar de version de llama.cpp (la documentacion cita build 12420).
- **Seleccion de rungs por caso de uso:** Precision (42 %) para codigo, matematicas y razonamiento de alta entropia; Fidelity (48 %) para archivos de alta fidelidad; Pico, Femto, Atto o Zepto para presupuestos de edge.
- **Decodificacion especulativa:** desplegar el rung del modelo base junto con un draft cuantizado de la misma suite para reducir latencia en generacion autoregresiva.
- **Cuantizacion de modelos multimodales:** el pipeline declara cubrir modulos de vision y audio, por lo que sirve para producir rungs de cuantizacion en modelos de ese tipo.
- **Archivado de alta fidelidad:** usar el rung Fidelity (48 %) cuando se requiere una copia GGUF que responda de forma muy proxima a la fuente BF16 (KLD de 0,0025 en el ejemplo documentado).

## Benchmarks y rendimiento

La model card documenta KLD frente a Q8_0 en un unico modelo de ejemplo (OvisOCR3, 0,8 B) evaluado a 4096 tokens × 8. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

| Rung | Ratio (% peso BF16) | Planificado desde | Proposito primario | KLD (OvisOCR3) |
|---|---|---|---|---|
| Fidelity | 48 % | Q8_0 | Archivo de alta fidelidad | 0,0025 |
| Precision | 42 % | Q8_0 · Q6_K-imx | Codigo, matematicas, razonamiento de alta entropia | 0,0047 |
| Quality | 36 % | Q8_0 · Q6_K-imx | Tier de produccion general | 0,0139 |
| Compact | 33 % | Q8_0 · IQ4_XS-imx | Uso diario en arquitecturas de 2B-4B | 0,0292 |
| Mini | 30 % | Q8_0 · IQ4_XS-imx | Tier de entrada para modelos ≥ 9B en 8 GB de VRAM | 0,0527 |
| Nano | 27 % | Q8_0 · IQ4_XS-imx | Despliegue compacto en edge, por debajo de IQ4_XS estandar | 0,0824 |
| Pico | 24 % | Q8_0 | Presupuesto de edge | 0,1702 |
| Femto | 21 % | Q8_0 | Ganado: Pico queda por debajo del techo de 0,045 | 0,2947 |
| Atto | 19,5 % | Q8_0 | Ganado: Femto queda por debajo del techo | no disponible |
| Zepto | 18 % | Q8_0 | Ganado: Atto queda por debajo del techo | no disponible |

Segun la documentacion, en modelos de 1,5B a 15B las respuestas se sostienen hasta un KLD proximo a 0,045 y se pierden a partir de aproximadamente 0,075, con independencia del tamano. Se indica tambien que un Q8_0 con KLD superior a 0,003 (mediana del catalogo) arrastra ese exceso a todos los rungs; el ejemplo citado es Nanbeige4.3-3B con Q8_0 en 0,0340.

## Requisitos de hardware

- El peso a considerar es el peso GPU en offload completo: cada rung declara un porcentaje del peso BF16 de la fuente (48 % en Fidelity hasta 18 % en Zepto). Para traducirlo a VRAM hace falta conocer los parametros del modelo base wepiqx/ASHQ1, dato no disponible en el material.
- La documentacion indica que el rung Mini (30 %) esta pensado para modelos de 9B o mas en 8 GB de VRAM.
- llama.cpp mantiene la capa de embeddings de entrada en CPU independientemente de `-ngl`, de modo que un modelo con capa de salida propia la almacena en disco y RAM, en Q8_0 y fuera del presupuesto del rung.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (build 12420 citado en la documentacion) y gguf-py para manipulacion de ficheros GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible. Solo se menciona el uso de decodificacion especulativa con modulos draft cuantizados de la suite, sin cifras de rendimiento.

## Comparativa con modelos similares

| Alternativa | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Paretrix (este artefacto) | Suite de cuantizacion GGUF por clases de tensor | Heredado del modelo base (no disponible) | No disponible | 33 dominaciones estrictas de Pareto en el regimen de verificacion; KLD 0,0025-0,2947 en OvisOCR3 | apache-2.0 | Hugging Face (0 descargas, 5 likes) |
| IQ4_XS-imx (base de referencia) | Cuantizacion GGUF con imatrix | Heredado del base | No disponible | Se usa como base de planificacion y como unidad σ de sensibilidad | Segun el modelo base | Ecosistema llama.cpp |
| Q4_K-pure (base de referencia) | Cuantizacion GGUF uniforme de 4 bits | Heredado del base | No disponible | Base de planificacion del pipeline | Segun el modelo base | Ecosistema llama.cpp |
| Q8_0 (linea estandar) | Cuantizacion GGUF de 8 bits | Heredado del base | No disponible | Referencia de fidelidad (KLD de comparacion 0) | Segun el modelo base | Ecosistema llama.cpp |

No se dispone de datos comparativos frente a otros metodos de cuantizacion como AWQ o GPTQ en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de fidelidad publicados corresponden a un unico modelo de ejemplo (OvisOCR3, 0,8 B); las cifras de KLD no son extrapolables sin medir en cada modelo.
- La arquitectura, el numero de parametros, los idiomas y el contexto del modelo base wepiqx/ASHQ1 no se documentan en el material, por lo que no se pueden estimar requisitos de VRAM ni capacidades reales.
- Los rungs Minus 0 no son ganados: por debajo de 30 % el KLD ya supera el techo de 0,045 (Mini 0,0527, Nano 0,0824, Pico 0,1702, Femto 0,2947), con riesgo de perdida de calidad perceptible en modelos de decision.
- Los criterios de aceptacion (KLD < 0,045, top-p cercano a 91,5 % a 16 384 tokens) se validaron en modelos de 1,5B a 15B; no hay evidencia documentada fuera de ese rango.
- La licencia apache-2.0 del repositorio de cuantizacion no sustituye la licencia del modelo base; hay que verificar por separado las restricciones de wepiqx/ASHQ1 antes de uso comercial.
- El proyecto tiene escasa traccion publica (0 descargas, 5 likes en el momento de la ficha) y la mayoria de sus cifras estan producidas por el propio autor sin validacion externa.
- Las referencias a arXiv son etiquetas del repositorio; no se proporcionan los separados de los articulos en el material.
- Las versiones de llama.cpp y del propio pipeline cambian con rapidez (v3.4.1, build 12420); los resultados pueden no reproducirse con builds distintos.
- No se documentan sesgos del modelo base ni tasas de alucinacion.

## Enlaces

- Hugging Face: https://huggingface.co/Soulfate24/AutoRound-ASHQ1-Remix_Double-Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base: https://huggingface.co/wepiqx/ASHQ1
- Referencias arXiv etiquetadas en el repositorio (sin URL verificada en el material): arxiv:2604.18556, arxiv:2605.00649, arxiv:2503.01840
