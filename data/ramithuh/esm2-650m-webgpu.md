# ramithuh/esm2-650m-webgpu

## Resumen

ESM-2 650M (`esm2_t33_650M_UR50D`) es un modelo de lenguaje de proteinas desarrollado por Meta AI y publicado por el usuario `ramithuh` en Hugging Face como un conjunto de pesos INT8 troceados y listos para ejecutarse en el navegador mediante WebGPU. El repositorio no contiene un modelo nuevo, sino una redistribucion del checkpoint original de Meta adaptada para inferencia en cliente (browser-ml) dentro del proyecto denovo.run, concretamente para ports WebGPU como IDPFold2.

El modelo resuelve el problema de ejecutar un transformer de proteinas de 650 millones de parametros en un navegador sin depender de un servidor: los pesos se dividen en 33 shards de como maximo 19,0 MiB (622,5 MiB en total) con cuantizacion INT8 simetrica por fila en las matrices lineales 2D, manteniendo normas, sesgos y embeddings en FP32. Se omite la cabeza `lm_head`, por lo que el artefacto esta orientado a extraccion de representaciones (embeddings por residuo y por secuencia) y no a generacion autoregresiva de proteinas.

Su relevancia actual es practica: demuestra un patron de despliegue de modelos cientificos en el edge, con verificacion SHA-256 por shard y un manifiesto que permite carga incremental en el navegador. La arquitectura subyacente es la de ESM-2: transformer con 33 capas, dimension oculta de 1280, 20 cabezas de atencion y RoPE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (33 capas, d=1280, 20 cabezas, RoPE) |
| Parametros totales | 650 M (checkpoint `esm2_t33_650M_UR50D`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ESM-2 650M original admite hasta 1022 residuos) |
| Tipos de cuantizacion | INT8 simetrico por fila en pesos lineales 2D; FP32 en normas, sesgos y embeddings |
| Idiomas soportados | No aplica (secuencias de aminoacidos en alfabeto UR50D) |
| Licencia | MIT (Copyright Meta Platforms, Inc. and affiliates; `facebookresearch/esm`) |
| Formato de pesos | Shards binarios INT8 (`int8/`, 33 shards, <= 19,0 MiB cada uno) + `manifest.json` con SHA-256 |

## Arquitectura y entrenamiento

El modelo base es ESM-2 (`esm2_t33_650M_UR50D`), un transformer encoder de 33 capas con dimension oculta 1280, 20 cabezas de atencion y codificacion posicional rotatoria (RoPE), entrenado por Meta AI sobre secuencias de proteinas del alfabeto UR50D. El checkpoint original se distribuye como `esm2_t33_650M_UR50D.pt` con SHA-256 `ea9d0522b335a8778dea6535a65301f10208dece28cd5865482b0b1fc446168c`, y su referencia cientifica es Lin et al., *Evolutionary-scale prediction of atomic-level protein structure with a language model*, Science 379, 1123-1130 (2023).

Este repositorio concreto no reentrena el modelo ni modifica la arquitectura: aplica una cuantizacion INT8 simetrica por fila a las matrices lineales 2D, conserva en FP32 las normas, sesgos y embeddings, y elimina `lm_head`. El resultado se empaqueta en 33 shards de como maximo 19,0 MiB (622,5 MiB totales) acompanados de un `manifest.json` con hashes SHA-256, disenado para carga progresiva y verificable en un navegador con WebGPU. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO (en ESM-2 el entrenamiento es de tipo masked language modeling sobre secuencias de proteinas).

## Capacidades

- Extraccion de representaciones de proteinas: embeddings por residuo y por secuencia a partir de secuencias de aminoacidos en alfabeto UR50D.
- Modelado de lenguaje enmascarado sobre proteinas (prediccion de residuos enmascarados), heredado del checkpoint ESM-2 original.
- Inferencia en navegador mediante WebGPU, con carga por shards y verificacion de integridad SHA-256.
- Integracion en pipelines de plegamiento de proteinas en cliente, como el port IDPFold2 de denovo.run.
- No incluye cabeza `lm_head`, por lo que no esta orientado a generacion autoregresiva de secuencias.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision, audio o thinking mode).
- Capacidades multilingues: no aplica; el dominio es secuencial biologico, no lenguaje natural.

## Casos de uso

- Plegamiento de proteinas en el navegador: el modelo actua como extractor de embeddings para IDPFold2 en denovo.run, permitiendo predecir estructura sin enviar secuencias a un servidor y con verificacion SHA-256 de cada shard.
- Herramientas educativas de bioinformatica: un cuaderno o web interactiva puede cargar los shards INT8 en un portatil con GPU integrada y mostrar representaciones por residuo de una secuencia de hasta ~1000 aminoacidos.
- Anotacion de variantes en cliente: calculando la diferencia entre embeddings de secuencia wild-type y mutante se pueden priorizar variantes sin infraestructura de backend, util en entornos con requisitos de privacidad de datos genomicos.
- Clasificacion de familias de proteinas en el edge: usando el embedding de secuencia como entrada a un clasificador ligero (regresion logistica o MLP), ejecutable junto al modelo en el mismo navegador.
- Busqueda de similitud entre proteinas: indexando embeddings de secuencia generados localmente para recuperar homologos o candidatos funcionales en conjuntos pequenos (cientos o miles de secuencias).
- Prototipado rapido de pipelines de IA cientifica: al ser un artefacto pequeno (0,7 GB de repo) y con licencia MIT, sirve para validar arquitecturas WebGPU y flujos de carga por shards antes de portar modelos mayores.
- Filtrado previo en diseno de proteinas: descartar candidatos generados por modelos generativos evaluando su verosimilitud bajo el modelo enmascarado, siempre que se disponga de la cabeza o se implemente una sonda externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los shards INT8 suman 622,5 MiB; con activaciones, normas y embeddings en FP32 y buffers de WebGPU, es razonable esperar un pico en torno a 1-2 GB de memoria de GPU, aunque no se proporcionan mediciones oficiales.
- GPU recomendadas: no hay recomendaciones explicitas; el requisito tecnologico es un navegador con WebGPU habilitado (Chrome/Edge en escritorio, con soporte variable en otros navegadores).
- Cabe en GPU de consumo: si, siempre que el navegador exponga WebGPU; en GPUs integradas el rendimiento sera limitado y no se documenta.
- Opciones de despliegue: carga directa en navegador via WebGPU (diseno principal del repo); para servidor no se documentan formatos GGUF, safetensors ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ramithuh/esm2-650m-webgpu` | 650 M | No disponible (ESM-2 base: hasta 1022 residuos) | Shards INT8 + manifest SHA-256 | MIT | Hugging Face (0 descargas, 0 likes) |
| `facebookresearch/esm` (`esm2_t33_650M_UR50D`) | 650 M | Hasta 1022 residuos | PyTorch `.pt` | MIT | Repositorio oficial de Meta AI |
| ESM-2 150M (`esm2_t30_150M_UR50D`) | 150 M | Hasta 1022 residuos | PyTorch `.pt` | MIT | Repositorio oficial de Meta AI |
| ESM-2 3B (`esm2_t36_3B_UR50D`) | 3 B | Hasta 1022 residuos | PyTorch `.pt` | MIT | Repositorio oficial de Meta AI |

La diferencia clave de este repositorio frente al checkpoint oficial es el formato: pesos INT8 troceados y verificables pensados para WebGPU, frente a un unico `.pt` en FP32 para ejecucion en servidor con PyTorch. No se dispone de datos de rendimiento comparativo entre ambos formatos.

## Limitaciones y advertencias

- No es un modelo nuevo: es una redistribucion cuantizada del checkpoint de Meta; cualquier limitacion de ESM-2 650M se hereda.
- La cuantizacion INT8 introduce error numerico respecto al checkpoint FP32 original; no se documenta la degradacion en tareas downstream.
- Ausencia de `lm_head`: no se puede usar directamente para generacion de secuencias ni para calcular log-probabilidades de tokens sin anadir una cabeza.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright de Meta Platforms, Inc. y affiliates y citar el articulo de Science 2023.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia publica de uso ni de mantenimiento.
- La ejecucion depende de WebGPU, cuya disponibilidad y estabilidad varian entre navegadores, sistemas operativos y controladores.
- No se documentan sesgos especificos del dominio (por ejemplo, sesgo hacia proteinas bien representadas en las bases de datos de entrenamiento) ni evaluaciones de robustez.
- No hay informacion sobre longitud de contexto efectiva tras la cuantizacion ni sobre el comportamiento con secuencias que superen el limite del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ramithuh/esm2-650m-webgpu
- Port WebGPU relacionado (IDPFold2): https://huggingface.co/ramithuh/idpfold2-webgpu
- Proyecto denovo.run: https://denovo.run
- Codigo oficial de ESM (Meta AI): https://github.com/facebookresearch/esm
- Articulo de referencia: Lin, Z. et al., *Evolutionary-scale prediction of atomic-level protein structure with a language model*, Science 379, 1123-1130 (2023)
