# Raja526/TopoVision-2B

## Resumen

TopoVision-2B es un modelo de vision-lenguaje de 2.274 millones de parametros desarrollado por Raja526, especializado en la extraccion de grafos dirigidos estructurados a partir de diagramas de arquitectura de software, flowcharts y pipelines orientados a eventos. Convierte una imagen de diagrama en un JSON estricto con `direction`, `nodes` tipados y `edges` dirigidos con condiciones de rama, resolviendo un problema practico de ingenieria: digitalizar diagramas que de otro modo requieren transcripcion manual.

El modelo parte del backbone multimodal Qwen/Qwen3.5-2B y se post-entrena con un pipeline de dos etapas: Supervised Fine-Tuning (SFT) seguido de Reinforcement Learning with Verifiable Rewards mediante GRPO. El objetivo del RL es preservar etiquetas de ramas de decision, recuperar convergencias multi-rama (fan-in) y eliminar flechas descartadas. La arquitectura subyacente es un transformer multimodal con codificador de vision, aunque la model card no detalla la configuracion interna.

Es relevante por su huella reducida: segun el autor, funciona en 4 bits NF4 sobre una GPU de 4 GB de VRAM y en formato GGUF Q8_0 sobre una Quadro P1000, con latencias medias de unos 19,5 segundos por diagrama. La licencia Apache 2.0 y su naturaleza de modelo pequeno lo hacen desplegable en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.5-2B, vision-language) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (en benchmark se uso `-c 2048`) |
| Tipos de cuantizacion | 4-bit NF4 (BitsAndBytes), Q8_0 GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (release companion) |

## Arquitectura y entrenamiento

TopoVision-2B se construye sobre el backbone multimodal Qwen/Qwen3.5-2B, un modelo vision-lenguaje que combina un codificador de vision con un modelo de lenguaje. La model card no especifica el numero de capas, dimension oculta ni el numero de tokens de vision, pero el benchmark se ejecuto con 1024 tokens de vision.

El post-entrenamiento consta de dos etapas. Primero, un SFT supervisado para aprender el formato de salida JSON con `direction` (`LR`/`TB`), nodos tipados (`start_end`, `process`, `decision`) y aristas dirigidas (`source`, `target`, `condition`). Despues, un RLVR con GRPO cuyas recompensas verificables combinan Edge-F1 y validacion de JSON Schema, con supervision explicita de trazado de aristas mediante etiquetas think. Este segundo paso busca corregir fallos tipicos de los VLM en diagramas: flechas omitidas, ramas de decision sin etiqueta y convergencias fan-in perdidas. No se detalla el volumen de datos de entrenamiento ni la composicion del dataset.

## Capacidades

- Extraccion de grafos dirigidos desde imagenes de diagramas: emite JSON con `direction`, `nodes` (id, label, node_type) y `edges` (source, target, condition).
- Tipado de nodos: distingue `start_end`, `process` y `decision`.
- Etiquetado de condiciones de rama: conserva etiquetas como `Yes`, `No` o `Failover` en las aristas.
- Recuperacion de fan-in y ciclos: maneja convergencias multi-rama, bucles de reintento y ramas condicionales.
- Trazado de aristas con etiquetas think como parte del razonamiento interno antes de emitir el JSON.
- Salida en JSON estricto validable contra schema.
- Capacidad multilingue limitada: solo ingles declarado.
- No se documentan tool calling, function calling, agentes ni capacidades de audio.

## Casos de uso

- Digitalizacion de diagramas de arquitectura: convertir capturas de diagramas de pizarra o documentacion en grafos JSON consultables, aprovechando la validacion de schema para alimentar bases de datos de arquitectura.
- Migracion de flowcharts a Mermaid o Graphviz: el modelo produce `direction` y aristas dirigidas que se pueden transformar programaticamente al DSL de destino, reduciendo la transcripcion manual.
- Analisis de pipelines CI/CD: extraer la topologia de un diagrama de pipeline (etapas, decisiones, ramas de fallo) para auditar dependencias y puntos de fallo.
- Documentacion viva de procesos: generar grafos estructurados a partir de diagramas de negocio y versionarlos en repositorios como JSON, con validacion automatica en CI.
- Deteccion de ramas de error en arquitecturas: el etiquetado de condiciones permite identificar rutas de failover y bucles de reintento en diagramas de sistemas distribuidos.
- Despliegue en entornos con recursos limitados: al ejecutarse en 4 GB de VRAM en 4-bit NF4 o via GGUF en llama.cpp, sirve para herramientas de escritorio o servidores pequenos que procesan diagramas por lotes.
- Preprocesado para RAG sobre documentacion tecnica: convertir diagramas en grafos para indexar relaciones entre componentes y responder preguntas de topologia.

## Benchmarks y rendimiento

Evaluacion local del autor en formato Q8_0 GGUF sobre NVIDIA Quadro P1000 (4 GB VRAM), 1024 tokens de vision, `-c 2048 --temp 0`, sobre 30 diagramas no vistos (15 Graphviz in-distribution y 15 Mermaid zero-shot out-of-distribution):

| Split | Diagramas | JSON valido | Recall nodos | F1 nodos | Recall aristas | F1 aristas dirigidas | Latencia media |
|---|---|---|---|---|---|---|---|
| Graphviz (in-distribution) | 15 | 100,0% | 100,0% | 98,2% | 98,7% | 95,5% | 19,81 s |
| Mermaid (zero-shot OOD) | 15 | 100,0% | 100,0% | 95,7% | 95,8% | 90,8% | 19,30 s |
| Combinado | 30 | 100,0% | 100,0% | 97,0% | 97,3% | 93,2% | 19,56 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son internas del autor y no han sido replicadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB en cuantizacion 4-bit NF4 segun el autor; el repo completo pesa 4,6 GB en safetensors.
- GPU validadas por el autor: NVIDIA Quadro P1000 (4 GB) en Q8_0 GGUF.
- Cabe en GPU consumer: si, en tarjetas con al menos 4 GB de VRAM en 4-bit; en precision completa (fp16) se requeririan del orden de 5-6 GB solo para pesos, mas overhead.
- Opciones de despliegue: `transformers` con `BitsAndBytesConfig` (4-bit NF4), `llama.cpp` con el release GGUF companion (Raja526/TopoVision-2B-GGUF). No se documentan vLLM ni TGI.
- Latencia: aproximadamente 19,5 segundos por diagrama en Quadro P1000 con Q8_0 y 1024 tokens de vision. No se publica throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros modelos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A nivel cualitativo:

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| TopoVision-2B | 2,27 B | no disponible | Diagrama a grafo JSON | apache-2.0 |
| Qwen3.5-2B (base) | no disponible | no disponible | Vision-lenguaje general | no disponible |
| Alternativas especializadas en diagram-to-graph | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declara ingles; el prompt y las etiquetas de condicion estan orientados a ese idioma.
- Dominio estrecho: entrenado para diagramas de arquitectura, flowcharts y pipelines; el rendimiento en otros tipos de imagen no esta documentado.
- Benchmarks internos: las cifras de F1 y latencia provienen del autor, con 30 diagramas y sin replicacion independiente; el conjunto es pequeno.
- Rendimiento zero-shot inferior: el F1 de aristas dirigidas cae del 95,5% (Graphviz) al 90,8% (Mermaid), lo que sugiere degradacion fuera de la distribucion de entrenamiento.
- Riesgo de alucinacion: como VLM generativo, puede inventar nodos o aristas en diagramas ambiguos, borrosos o con solapamientos; la validacion de JSON Schema no garantiza correccion semantica.
- Formato de salida estricto: requiere prompts que exijan solo JSON valido; el ejemplo de la model card hace split sobre la etiqueta de cierre think, lo que implica que el modelo puede emitir razonamiento antes del JSON.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B, cuya licencia no se detalla en la informacion disponible.
- Sin datos de sesgos: la model card no documenta evaluaciones de sesgo ni de robustez.
- Contexto no especificado: aunque el benchmark usa `-c 2048`, no se declara la ventana de contexto oficial del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raja526/TopoVision-2B
- Release GGUF companion: https://huggingface.co/Raja526/TopoVision-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
