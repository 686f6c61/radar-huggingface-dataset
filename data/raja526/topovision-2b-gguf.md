# Raja526/TopoVision-2B-GGUF

## Resumen

TopoVision-2B-GGUF es la distribucion cuantizada del modelo vision-lenguaje TopoVision-2B, desarrollado por el usuario Raja526. Se trata de un modelo especializado en la extraccion de grafos dirigidos a partir de diagramas de arquitectura de sistemas y diagramas de flujo (flowcharts), devolviendo JSON estructurado con nodos, aristas y condiciones. El modelo base parte de una arquitectura Qwen3.5 de aproximadamente 1.940 millones de parametros (1.942.653.248 en pesos safetensors) y ha sido afinado mediante RLVR (reinforcement learning with verifiable rewards) para la tarea de diagram-to-graph.

Esta version GGUF incluye dos ficheros: el backbone de lenguaje cuantizado a Q8_0 (2,08 GB) y el proyector multimodal de vision en F16 (668 MB, mmproj). El objetivo declarado es permitir la inferencia totalmente offline en GPUs de borde con 4 GB de VRAM o incluso en CPU mediante llama.cpp, lo que la hace relevante para pipelines de documentacion tecnica, ingenieria inversa de diagramas y automatizacion de la conversion de imagenes a estructuras de grafo consumibles por herramientas.

La licencia Apache 2.0 y el soporte de llama.cpp facilitan su integracion en entornos de produccion sin dependencias de servicios en la nube. La model card reporta resultados de evaluacion sobre 30 diagramas no vistos, con un F1 de nodos del 97,0% y un F1 de aristas dirigidas del 93,2% en formato Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5) con proyector multimodal; afinado con RLVR |
| Parametros totales | 1.942.653.248 (~1,94 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 2048 tokens en la configuracion de referencia (`-c 2048`); limite maximo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0 (backbone de lenguaje) y F16 (proyector mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone Qwen3.5 de aproximadamente 1,94 mil millones de parametros, combinado con un codificador de vision y un proyector multimodal que se distribuye en F16 (668 MB). La variante GGUF mantiene el backbone en Q8_0 (2,08 GB) y el proyector en F16, una configuracion pensada para preservar la calidad de la representacion visual mientras se reduce el peso del modelo de lenguaje. La tarea objetivo es la conversion de diagramas (Graphviz, Mermaid y otros) en grafos JSON con campos `direction`, `nodes` (id, label, node_type) y `edges` (source, target, condition).

El entrenamiento del modelo base emplea RLVR (reinforcement learning with verifiable rewards), una tecnica que optimiza el modelo frente a recompensas comprobables programaticamente, adecuada para tareas de extraccion estructurada donde la validez del JSON y la coincidencia de nodos y aristas pueden verificarse automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases adicionales de RLHF o DPO.

## Capacidades

- Extraccion de grafos dirigidos a partir de imagenes de diagramas, con salida JSON estructurada (nodos, aristas, condiciones y direccion).
- Procesamiento de diagramas de flujo y arquitecturas de sistemas en formatos Graphviz y Mermaid, incluyendo generalizacion zero-shot a Mermaid no visto en entrenamiento.
- Generacion de texto e image-text-to-text (pipeline `image-text-to-text`).
- Salida en formato JSON valido verificable, apto para consumo programatico.
- Inferencia offline en llama.cpp mediante `llama-mtmd-cli`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o modos de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Documentacion tecnica automatizada: convertir diagramas de arquitectura exportados como imagenes en grafos JSON que alimenten generadores de documentacion o visores interactivos, aprovechando el F1 de nodos del 97,0% reportado.
- Migracion entre herramientas de diagramacion: transformar diagramas Graphviz o Mermaid en representaciones estructuradas para reimportarlos en otras plataformas (draw.io, PlantUML) sin redibujado manual.
- Analisis de arquitecturas heredadas: extraer la topologia de servicios y dependencias a partir de capturas de diagramas para inventarios de sistemas o auditorias tecnicas.
- Automatizacion de pipelines de CI/CD de documentacion: integrar el modelo en un paso que valide que los diagramas del repositorio siguen siendo coherentes con el grafo extraido y detecte cambios no documentados.
- Despliegue en entornos de borde o air-gapped: al caber en 4 GB de VRAM (Quadro P1000) o ejecutarse en CPU, permite procesar diagramas en instalaciones sin conexion a internet ni GPUs de datacenter.
- Extraccion de condiciones de flujo en procesos de negocio: recuperar aristas condicionales (`condition`) de diagramas de flujo para generar especificaciones ejecutables o maquinas de estados.
- Preprocesado para agentes de codigo: suministrar el grafo JSON extraido como contexto estructurado a herramientas que generan codigo de orquestacion o infraestructura a partir de diagramas.

## Benchmarks y rendimiento

Evaluacion local en formato Q8_0 sobre una NVIDIA Quadro P1000 (4 GB VRAM), 1024 tokens de vision, `-c 2048 --temp 0`, sobre 30 diagramas de arquitectura no vistos (15 Graphviz in-distribution y 15 Mermaid zero-shot out-of-distribution):

| Split | Diagramas (N) | JSON valido | Recall de nodos | F1 de nodos | Recall de aristas | F1 de aristas dirigidas | Latencia media |
|---|---|---|---|---|---|---|---|
| Graphviz (in-distribution) | 15 | 100,0% | 100,0% | 98,2% | 98,7% | 95,5% | 19,81 s |
| Mermaid (zero-shot OOD) | 15 | 100,0% | 100,0% | 95,7% | 95,8% | 90,8% | 19,30 s |
| Combinado | 30 | 100,0% | 100,0% | 97,0% | 97,3% | 93,2% | 19,56 s |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,75 GB para los pesos (2,08 GB Q8_0 + 0,67 GB mmproj F16) mas overhead de contexto KV; la model card confirma funcionamiento en 4 GB de VRAM.
- GPU de referencia validada: NVIDIA Quadro P1000 (4 GB VRAM), con `-ngl 99` y `-c 2048`.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.); tambien puede ejecutarse parcial o totalmente en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` (comando documentado en la model card); otros runners compatibles con GGUF y mmproj no estan confirmados en la informacion disponible.
- Latencia y throughput: latencia media de 19,56 s por diagrama en Quadro P1000 con 1024 tokens de vision; no se dispone de datos de throughput en otras GPUs.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada. La model card no incluye comparaciones con alternativas de la misma categoria (extraccion de diagramas a grafos o modelos vision-lenguaje de ~2B). Por tanto, la comparativa se marca como no disponible.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TopoVision-2B-GGUF | ~1,94 B | 2048 (config. de referencia) | Diagram-to-graph | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La evaluacion se limita a 30 diagramas (15 Graphviz y 15 Mermaid); el rendimiento en otros formatos, estilos visuales o diagramas muy densos no esta documentado.
- El F1 de aristas dirigidas en Mermaid zero-shot (90,8%) es inferior al de Graphviz (95,5%), lo que sugiere degradacion en formatos fuera de distribucion.
- La configuracion de referencia usa `--temp 0` y 1024 tokens de vision fijos; desviarse de estos parametros puede alterar la validez del JSON.
- Contexto de 2048 tokens en la configuracion probada: diagramas con muchos nodos podrian superar la ventana y truncar la salida.
- Riesgo de alucinacion en etiquetas de nodos o condiciones de aristas no legibles en la imagen; no se han publicado tasas de error especificas.
- Idiomas soportados no documentados; la salida JSON esta en ingles en los ejemplos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Raja526/TopoVision-2B y de Qwen3.5 subyacente.
- El repositorio tiene 0 likes y 403 descargas, lo que indica validacion comunitaria limitada; conviene realizar pruebas propias antes de usarlo en produccion.

## Enlaces

- Modelo GGUF: https://huggingface.co/Raja526/TopoVision-2B-GGUF
- Modelo base: https://huggingface.co/Raja526/TopoVision-2B
- Repositorio llama.cpp (referencia de despliegue): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni repositorios adicionales del autor.
