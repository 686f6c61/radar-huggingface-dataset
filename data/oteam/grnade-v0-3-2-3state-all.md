# oteam/grnade-v0.3.2-3state-all

## Resumen

gRNAde es un conjunto de modelos preentrenados para diseño inverso de ARN (*RNA inverse folding*): dada una o varias conformaciones tridimensionales de un esqueleto de ARN y su estructura secundaria, predice una secuencia de nucleótidos compatible con esa geometría. El modelo original fue desarrollado por Chaitanya K. Joshi y colaboradores (Universidad de Cambridge y colaboradores académicos asociados) y descrito en el artículo arXiv 2305.14749; esta ficha corresponde a una implementación **no oficial** mantenida por el equipo OFoldX/OTeam en la librería `ofoldx`, publicada bajo el identificador `oteam/grnade-v0.3.2-3state-all`.

La variante recogida aquí es `v0.3.2` con 3 estados (`3state-all`), lo que indica que el codificador puede condicionarse sobre hasta tres conformaciones alineadas de la misma molécula de ARN para producir una única secuencia. El modelo encodera cada conformación con un *Geometric Vector Perceptron* (GVP) y decodifica los nucleótidos de forma autorregresiva. Todo el modelo tiene 2.157 millones de parámetros según los metadatos del Hub, es decir, 2,157 M, y un tamaño de repositorio de 0,0 GB (pesos repartidos en archivos safetensors de pequeño tamaño).

Su relevancia es doble. Por un lado, ilustra el uso de aprendizaje geométrico profundo sobre grafos de ARN (nodos con rasgos escalares y vectoriales) en un modelo pequeño y desplegable en CPU. Por otro, la licencia AGPL-3.0 y su disponibilidad en un paquete específico de dominio (`ofoldx`) lo hacen apropiado para investigación y publicación abierta, con las obligaciones copyleft que implica, pero no para integración propietaria cerrada sin revisar la licencia con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder GVP (Geometric Vector Perceptron) multicoder con decoder autorregresivo de nucleótidos |
| Parametros totales | 2,157 M (2.157.052 pesos según metadatos del Hub) |
| Parametros activos | No aplica: no es MoE |
| Longitud de contexto | No disponible (depende de la longitud y del número de residuos de la estructura de entrada; la model card no indica un límite explícito) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica: el modelo predice secuencias de ARN, no texto natural |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, librería `ofoldx` |
| Pipeline | `other` (diseño de secuencias de ARN) |
| Entrada | Estructura CIF/PDB (contenido `.cif`) y cadena *dot-bracket* de estructura secundaria |
| Variante | v0.3.2, 3 estados (`all`) |
| Bloque encoders / decoders | 4 / 4 |
| Node scalar / vector size | 128 / 16 |
| Edge scalar / vector size | 64 / 4 |
| Input edge channels | 131 |
| FLOPs (forward único) | No disponible |
| MACs (forward único) | No disponible |
| Tamaño del repo | 0.0 GB |
| Fecha de creación | 2026-12-11 |
| Última actualización | 2026-12-28 |

## Arquitectura y entrenamiento

gRNAde codifica cada conformación de ARN con un grafo sobre tres nodos por nucleótido: P, C4' y N1/N9 (representación de esqueleto de tres esferas). Sobre ese grafo aplica bloques GVP, que separan rasgos escalares (128 dimensiones) y vectoriales (16 dimensiones) y aplican transformaciones geométricas equivariantes SO(3). La variante `v1` construye aristas a partir de la cadena de esqueleto (1D), pares base y pseudoknots (2D) y aristas espaciales 3D opcionales; la variante `v0.3.2`, que corresponde a este checkpoint, usa vecindarios 3D más cercanos con codificaciones posicionales de distancia y de desplazamiento a lo largo del esqueleto, sin aristas explícitas de pares base. El tracker de canales de entrada de aristas también cambia: 131 canales en v0.3.2 frente a 132 en v1. El decoder es autorregresivo y emite una secuencia de nucleótidos condicionada a la representación geométrica agregada de la estructura.

La novedad clave de esta familia es la **condicionalización multiestado**: el codificador combina tres conformaciones alineadas de la misma molécula en una única representación, y el decoder predice una secuencia que debe ser compatible con las tres simultáneamente. Los detalles del proceso de entrenamiento (número de estructuras de entrenamiento, número de tokens/pasos, composición del conjunto de datos, si hubo RLHF o DPO, pesos de la función de pérdida) no están disponibles en la model card: la sección *Training Details* aparece truncada en el texto proporcionado. La librería `ofoldx` y la implementación de referencia original en `chaitjo/geometric-rna-design` deberían inspeccionarse para confirmar la receta exacta. Tampoco se documentan técnicas de decodificación especulativa, *beam search* concreto ni *sampling* por defecto más allá del ejemplo de la model card, que invoca `num_candidates=4` y `temperature=0.2`.

## Capacidades

- Diseño inverso de secuencia de ARN condicionado a una o varias conformaciones 3D alineadas del esqueleto (P, C4', N1/N9).
- Diseño condicionado a estructura secundaria en notación `dot-bracket` para la cadena de ARN seleccionada.
- Selección de instancia individual cuando el archivo estructural contiene varios ARN (parámetro `instance_id`).
- Generación de múltiples candidatos por diseño (`num_candidates`) con control de temperatura de muestreo.
- Puntuación de candidatos generados: cada candidato devuelve una secuencia diseñada y puntuaciones con nombre.
- Inspección de registros de diseño (`result.records`) para trazabilidad.
- Combinación de conformaciones (estados) para una única secuencia, incluida la variante de tres estados (`3state-all`) y otras configuraciones (`1state`, `2state`, `5state`; subvariantes `all`, `das`, `multi`).
- No es un modelo de texto: no genera lenguaje natural, no hace *tool calling* ni razonamiento textual.
- No soporta visión, audio ni código; su dominio es exclusivamente biología estructural de ARN.

## Casos de uso

- **Diseño de riboswitches sensibles a conformación**: el modelo `3state-all` permite condicionar una única secuencia a tres estados conformacionales alineados; se usaría pasando las tres estructuras al *pipeline* y seleccionando los candidatos mejor puntuados, lo que resulta adecuado para riboswitches que deben adoptar estados alternativos según el metabolito o la temperatura.
- **Diseño de aptámeros con restricciones estructurales**: se entrega la conformación experimental del aptámero en `.cif` y la estructura secundaria en `dot-bracket`, se piden *N* candidatos con temperatura baja y se evalúan las secuencias para confirmación experimental por *melting* y *binding*.
- **Rediseño de ARN funcional conservando pliegue**: a partir de una estructura resuelta por crio-EM o cristalografía, el modelo propone secuencias alternativas del mismo pliegue, útil para estudiar determinantes de estabilidad térmica o para escapar de restricciones de expresión.
- **Degeneración en librerías combinatorias de ARN**: el muestreo multi-candidato con temperatura moderada permite generar un conjunto de secuencias candidatas que cubran variantes de la misma estructura, como entrada de una librería para ensayos *high-throughput*.
- **Aumento de datos biológicos para entrenamiento**: las secuencias diseñadas con pliegue consistente pueden usarse para aumentar conjuntos de datos de estructura/secuencia en tareas descendentes (predicción de estructura secundaria o terciaria), siempre respetando la AGPL-3.0.
- **Aprendizaje e investigación docente en aprendizaje geométrico profundo**: con 2,157 M de parámetros y grafos de tres nodos por residuo, el modelo se ejecuta en CPU y sirve como ejemplo autocontenido de GVP sobre ARN para cursos de aprendizaje automático estructural.
- **Integración en *pipelines* de diseño de ARN con librerías propias**: la API `ofoldx.pipeline("design", model=...)` devuelve objetos con `records`, lo que permite encadenar el resultado con orquestadores de experimentos de laboratorio (por ejemplo, generación de placas o listas de oligonucleótidos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de validación (recuperación de secuencia nativa, error de *recovery* por residuo, comparación frente a *baselines* como ARDesigner o RNAinverse). Solo se documentan los datos de arquitectura (4 bloques de codificador, 4 de decodificador, 2.157 M de parámetros, 131 canales de arista de entrada para v0.3.2). Cualquier evaluación deberá ejecutarse desde la implementación de referencia o desde el repositorio original.

## Requisitos de hardware

- **VRAM para inferencia**: 2,157 M de parámetros. En `fp32` serían aproximadamente 8,6 GB de pesos, pero al tratarse de un modelo pequeño en un dominio estructurado, la ejecución en CPU es viable y el tamaño real de pesos por archivo no se detalla. En `fp16`/`bf16` rondaría los 4,3 GB de pesos, y en cuantizaciones de 8 bits alrededor de 2,2 GB. No se documentan cuantizaciones disponibles en el repo.
- **GPU recomendadas**: cualquier GPU con al menos 8 GB de VRAM (RTX 3060/4060, RTX 4090) es suficiente para los tamaños de grafo típicos; H100 o A100 solo tendrían sentido para procesar lotes grandes de estructuras en *batch*.
- **GPU de consumo**: sí; el modelo cabe ampliamente en RTX 3060 o superior, y probablemente se ejecute también solo en CPU sin penalizaciones apreciables del tiempo total si las estructuras no son muy grandes.
- **Opciones de despliegue**: la vía oficial es la librería `ofoldx` (`pip install ofoldx`), con `ofoldx.pipeline("design", model="oteam/grnade")`. No se documenta soporte en vLLM, llama.cpp, Ollama, TGI ni ONNX, porque no es un modelo de lenguaje. La implementación original está en `chaitjo/geometric-rna-design`.
- **Latencia y throughput**: no disponibles. La model card indica que los valores de FLOPs y MACs de v1 son de un *forward* único sobre una entrada sintética pequeña (0,009006 GFLOPs y 0,004482 GMACs), aunque no se publican números equivalentes para v0.3.2.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / estados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **gRNAde v0.3.2 (este)** | GVP + decoder autorregresivo | 2,157 M | Hasta 3 estados (`3state-all`) | AGPL-3.0 | Hugging Face (`oteam/grnade-v0.3.2-3state-all`) |
| **gRNAde v1** (`oteam/grnade`) | GVP + decoder autorregresivo | 2,157 M | 1 estado | AGPL-3.0 | Hugging Face (`oteam/grnade`) |
| **gRNAde v1 + ODesign** (`oteam/grnade-odesign`) | GVP + decoder autorregresivo | No disponible | 1 estado | AGPL-3.0 | Hugging Face (`oteam/grnade-odesign`) |
| **Otras variantes v0.3.2** (`1state`, `2state`, `5state`; `all`, `das`, `multi`) | GVP + decoder autorregresivo | 2,157 M en la variante documentada | 1, 2 o 5 estados | AGPL-3.0 | Hugging Face (enlaces en la model card) |

Las alternativas de la misma categoría (diseño inverso de ARN basado en estructura) no se listan en la información disponible con parámetros o licencias verificables; por tanto, la comparativa se limita a las variantes publicadas por el propio equipo. No se dispone de comparación numérica de calidad entre `v1`, `v0.3.2` y las variantes `all`/`das`/`multi`.

## Limitaciones y advertencias

- **Implementación no oficial**: la model card advierte explícitamente de que se trata de una implementación no oficial del artículo de gRNAde; el repositorio oficial es `chaitjo/geometric-rna-design`. Los resultados pueden diferir de los reportados en el artículo.
- **Formato de entrada sensible**: las conformaciones múltiples deben corresponder a la misma secuencia de ARN; la primera estructura es el objetivo de diseño y las siguientes aportan contexto. Si las entradas no están alineadas, el resultado no es válido.
- **Estructura secundaria obligatoria o útil**: el *pipeline* espera un `dot-bracket` que cubra la cadena seleccionada; sin él, o con una notación incompatible, el diseño puede degradarse. En estructuras con múltiples instancias debe especificarse `instance_id`.
- **Riesgo de alucinación biológica**: como todo generador autorregresivo, el modelo puede proponer secuencias plausibles que no plieguen como se espera; requiere validación mediante predicción de estructura secundaria, plegado *in silico* o experimentos de laboratorio.
- **Sesgos de dominio**: el modelo se apoya en un conjunto de entrenamiento de estructuras de ARN disponibles públicamente, con sesgo hacia motivos y familias sobrerrepresentadas y hacia secuencias naturales; las regiones escasas en el conjunto pueden producir secuencias peores.
- **Licencia AGPL-3.0**: impone obligaciones copyleft fuertes. El uso comercial directo es posible, pero la distribución de binarios o servicios web derivados exige liberar el código fuente bajo la misma licencia; conviene revisión legal antes de integrarlo en productos propietarios.
- **Sin idiomas ni texto**: no es un modelo lingüístico; no hay que confundirlo con modelos de texto ni esperar capacidades de *tool calling*, agentes o razonamiento textual.
- **Sin cuantizaciones oficiales**: no se documentan variantes GGUF/int4/int8; el despliegue en entornos con memoria limitada exige cuantizar por cuenta propia o ejecutar en CPU con `fp32`.
- **Caudal y contexto no documentados**: no hay números de latencia, throughput ni límite explícito de longitud de cadena; las cadenas muy largas pueden degradar la calidad y agotar memoria.
- **Sin métricas de calidad publicadas**: no existe tabla de benchmarks en la información disponible, por lo que la idoneidad en producción debe medirse con un conjunto de validación propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-3state-all
- Repositorio del código OFoldX (gRNAde): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Paquete `ofoldx`: https://ofoldx.valtech.ai/
- Repositorio oficial de gRNAde: https://github.com/chaitjo/geometric-rna-design
- Artículo original (arXiv:2305.14749): https://arxiv.org/abs/2305.14749
- Artículo bioRxiv 2025: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Variante v1: https://huggingface.co/oteam/grnade
- Variante v1 + ODesign: https://huggingface.co/oteam/grnade-odesign
- Ficha oficial de la librería (referencia): https://ofoldx.valtech.ai/
