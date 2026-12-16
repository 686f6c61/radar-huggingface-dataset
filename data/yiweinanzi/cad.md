# yiweinanzi/CAD

## Resumen

SpecCAD es un conjunto de modelos de generacion de codigo especializados en sintesis de programas CAD (CadQuery) a partir de especificaciones en lenguaje natural, desarrollado por el autor yiweinanzi. El proyecto acompania al articulo "Compile the Specification, Not the Mesh: Clause-Level Verification for Multi-Turn CAD Program Synthesis" y se publica bajo licencia Apache 2.0 con el identificador `yiweinanzi/CAD`.

El modelo aborda un problema concreto: la generacion de codigo CAD verificable clausula por clausula en escenarios multi-turno, donde el usuario refina un diseno de forma iterativa. Para ello combina un backbone tipo Qwen (variantes de 4B, 8B y 27B parametros) con entrenamiento mediante aprendizaje por refuerzo multi-turno (RL), un sandbox persistente de OpenCASCADE/CadQuery y un verificador de clausulas con dependencias en cinco categorias.

Su relevancia radica en que publica tanto los pesos (36 checkpoints completos, 628,7 GiB en total) como el codigo de entrenamiento, evaluacion y el dataset asociado `yiweinanzi/CAD_data`, lo que permite reproducir el pipeline completo de RL multi-turno con verificacion geometrica. La model card reporta resultados en benchmarks propios y de terceros (CADTestBench, BenchCAD 2.1, MakerBench HWE, LiveCodeBench v6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.8-27B en la variante insignia; variantes de 4B y 8B no especificadas en detalle) |
| Parametros totales | 4B, 8B y 27B segun variante |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de transformers (formato exacto de fichero no disponible) |

## Arquitectura y entrenamiento

SpecCAD se construye sobre backbones de la familia Qwen (la variante insignia usa Qwen3.8-27B; tambien hay variantes de 4B y 8B). El entrenamiento combina SFT, ORM (reward model) y destilacion, seguido de un pipeline de RL multi-turno con FSDP y un worker de rollout vLLM en modo colocado (sleep-mode). El articulo describe las ecuaciones 1 a 6 y el algoritmo 1 del entrenamiento RL.

La innovacion tecnica central es la verificacion a nivel de clausula: un grafo de clausulas con dependencias en cinco categorias, un verificador anti-gaming basado en AST y B-rep, y un verificador de linea base ponderado por dificultad (VeRPO). El entorno de ejecucion usa un pool de workers aislados con OpenCASCADE persistente (CadQuery / OCP 7.9.3). Ademas, se incluyen checkers geometricos de cumplimiento zero-shot en tiempo de test. La model card menciona tambien un entrenamiento teacher-free self-distilled para la variante de 4B.

## Capacidades

- Generacion de codigo CadQuery a partir de especificaciones en lenguaje natural.
- Razonamiento multi-turno para refinamiento iterativo de disenos CAD.
- Verificacion clausula por clausula con dependencias entre clausulas.
- Edicion controlada: la model card reporta resultados en edicion held-out y edicion de clausula unica.
- Checkers geometricos zero-shot que mejoran la tasa de exito (82,6% en MakerBench HWE para SpecCAD-8B frente a 70,0% sin checkers).
- Generacion de codigo general evaluada en LiveCodeBench v6 (34,3% para SpecCAD-4B).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun el campo `language`.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion asistida de piezas CAD parametricas: el modelo traduce una descripcion textual de una pieza a codigo CadQuery ejecutable, validado en un sandbox de OpenCASCADE, lo que permite iterar sobre el diseno sin salir del entorno de codigo.
- Refinamiento multi-turno de disenos: en un flujo conversacional, el usuario solicita cambios sobre una pieza existente y el modelo edita el programa manteniendo las clausulas previas, gracias al entrenamiento RL multi-turno y al verificador de clausulas.
- Integracion en pipelines de diseno generativo: los checkpoints pueden desplegarse como endpoint de generacion de texto compatible con la API de transformers para alimentar herramientas de CAD industrial que consuman codigo CadQuery.
- Evaluacion y benchmarking de sintesis CAD: el repositorio incluye un evaluador unificado de 9 suites (`run_unified_evaluation.py`), util para investigadores que quieran comparar politicas de generacion CAD bajo condiciones controladas.
- Investigacion en RL con verificacion programatica: el codigo de entrenamiento (FSDP + vLLM colocado) y los manifiestos de experimentos sirven como referencia reproducible para entrenar agentes que generan codigo verificable.
- Auditoria de cumplimiento geometrico: los checkers zero-shot permiten validar en produccion que el codigo generado cumple restricciones geometricas antes de ejecutarlo en un CAD real.
- Destilacion y control de coste: la variante 4B teacher-free self-distilled reduce el numero de tokens generados en un 65,6% frente a RL directo de 4B, adecuada para entornos con presupuesto de inferencia limitado.

## Benchmarks y rendimiento

| Modelo | Benchmark | Resultado |
|---|---|---|
| SpecCAD-27B | CADTestBench | 47,5% / 77,5% |
| SpecCAD-27B | BenchCAD 2.1 | 56,0% |
| SpecCAD-27B | Held-out editing | 70,3% |
| SpecCAD-27B | Single-clause edit | 68,0% |
| SpecCAD-8B | MakerBench HWE | 70,0% |
| SpecCAD-8B (+ checkers zero-shot) | MakerBench HWE | 82,6% |
| SpecCAD-8B | CADTestBench (recall) | 55,3% |
| SpecCAD-8B | ParamScore | 82,0 |
| SpecCAD-4B | MakerBench HWE | 85,7% |
| SpecCAD-4B | LiveCodeBench v6 | 34,3% |

Los resultados corresponden a la model card del autor; no se dispone de comparativas con modelos externos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano, un modelo de 4B en fp16 requiere aproximadamente 8-10 GB, uno de 8B unos 16-18 GB y uno de 27B unos 54-56 GB, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible. Por tamano, la variante 27B requeriria GPU de clase A100/H100 o similar; las variantes 4B y 8B podrian caber en GPU consumer de gama alta (RTX 4090), aunque no hay confirmacion del autor.
- Cabe en GPU consumer: no disponible de forma explicita.
- Opciones de despliegue: el repositorio usa transformers y vLLM (worker de rollout); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card menciona una reduccion del 65,6% en tokens para la variante 4B destilada frente a RL directo de 4B, sin cifras absolutas.

## Comparativa con modelos similares

No se dispone de comparativas con modelos externos en la informacion proporcionada. El repositorio incluye controles internos con presupuesto emparejado (baselines binarios, mesh CD, SFT, ORM, RL directo y ablaciones) que sirven como referencia dentro del propio proyecto, pero no se han publicado resultados frente a otros modelos CAD de terceros en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma explicita; el pipeline mitiga errores mediante verificacion de clausulas y checkers geometricos, pero el codigo generado debe validarse antes de uso en produccion.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el backbone Qwen puede tener condiciones adicionales que deben revisarse.
- Caveats para produccion: los checkpoints suman 628,7 GiB en total, lo que exige infraestructura de almacenamiento considerable; el modelo esta orientado a CadQuery/OCP 7.9.3 y puede no generalizar a otros formatos CAD; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- Los benchmarks reportados son mayoritariamente propios del autor; conviene tratarlos con cautela hasta disponer de replicaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yiweinanzi/CAD
- Dataset asociado: https://huggingface.co/datasets/yiweinanzi/CAD_data
- Articulo y assets: incluidos en el repositorio del modelo (`paper_assets/SpecCAD_ACL2027_V7_1_Filled.md`, `acl2027_speccad.tex`)
- Codigo de entrenamiento y evaluacion: incluido en el repositorio del modelo (`code/`)
