# yiweinanzi/CAD

## Resumen

SpecCAD es una familia de modelos de generacion de codigo CAD orientada a la sintesis de programas CadQuery a partir de especificaciones en lenguaje natural, desarrollada por el autor yiweinanzi y publicada junto al paper "Compile the Specification, Not the Mesh: Clause-Level Verification for Multi-Turn CAD Program Synthesis". El repositorio contiene 65 checkpoints de parametros completos en tres escalas (27B, 8B y 4B), construidos sobre backbones Qwen (la variante de 27B usa Qwen3.8-27B) y entrenados con aprendizaje por refuerzo multi-turno con verificacion a nivel de clausula.

La propuesta tecnica central es un verificador de grafo de clausulas con dependencias categorizadas en cinco clases y proteccion anti-gaming (AST/B-rep), combinado con un entorno de ejecucion persistente sobre OpenCASCADE via CadQuery/OCP 7.9.3. El entrenamiento usa FSDP de parametros completos con vLLM en modo sleep colocado, y el objetivo declarado es que el modelo compile especificaciones verificables en lugar de ajustarse a metricas de malla, lo que mejora la fidelidad geometrica en tareas de edicion multi-turno.

Es relevante ahora porque ataca un cuello de botella concreto de los pipelines de diseno asistido por IA: la verificabilidad de codigo CAD generado, con evaluacion reproducible en FreeCAD 1.1.0 y suites como CADTestBench, BenchCAD 2.1, MakerBench HWE y LiveCodeBench v6. El repo ocupa 1349.5 GB por los pesos completos de 65 checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen; Qwen3.8-27B en la variante de 27B) con entrenamiento RL multi-turno |
| Parametros totales | Tres escalas: 27B, 8B y 4B (parametros completos, sin variante MoE declarada) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica pesos de parametros completos; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Los modelos son transformers de tipo decoder-only derivados de backbones Qwen. La variante insignia SpecCAD-27B se apoya en Qwen3.8-27B, y todas las escalas se entrenan con parametros completos mediante FSDP combinado con un worker de rollout vLLM en modo sleep colocado para el bucle de RL multi-turno. El pipeline de entrenamiento incluye SFT, ORM (reward models) y destilacion, ademas de un orquestador DAG que ejecuta 11 manifiestos de olas de entrenamiento (wave2a..wave8).

La innovacion tecnica principal es el verificador a nivel de clausula: un grafo de dependencias con cinco categorias y compuertas de dependencia, junto con guardas anti-gaming sobre AST y B-rep, que se ejecuta sobre un pool aislado de sandbox con OpenCASCADE persistente (CadQuery/OCP 7.9.3). El paper define un algoritmo con seis ecuaciones (Eq. 1-6) y una recompensa densa ponderada por dificultad (VeRPO) como linea base. Se reportan controles de presupuesto igualado (Binary-MT), recompensas densas de malla (Mesh-CD/IoU) y ablaciones de mecanismo (sin gating, sin branching, sin ventaja por turno, sin poda, sin no-op, sin cap, con lambda constante y retorno constante).

## Capacidades

- Generacion de codigo CAD en formato CadQuery/Python ejecutable sobre OpenCASCADE.
- Sintesis a partir de especificaciones en lenguaje natural con clausulas verificables y compuertas de dependencia.
- Razonamiento multi-turno para edicion de modelos CAD existentes (edicion de una sola clausula, edicion held-out).
- Capacidades de agente iterativo: el modelo opera dentro de un bucle de verificacion con feedback ejecutable del sandbox.
- Autocompilacion de clausulas en modo solo texto (variante `speccad_textonly_8b_s42`, sin esquema privilegiado).
- Checkers geometricos de cumplimiento en zero-shot (evaluacion de conformidad sin pasos de verificador).
- Destilacion auto-generada sin profesor en la escala 4B, con reduccion declarada del 65.6% de tokens frente a RL directo en 4B.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Idiomas: solo ingles declarado.

## Casos de uso

- Generacion de piezas parametricas en pipelines de diseno mecanico: el modelo traduce especificaciones textuales a scripts CadQuery que se ejecutan en OpenCASCADE, verificables clausula por clausula antes de exportar B-rep.
- Revision asistida de modelos CAD existentes: en tareas de edicion de una sola clausula (`Single-clause edit`, 67.3±0.9% en el reporte), el modelo aplica cambios quirurgicos sobre scripts existentes sin regenerar la geometria completa.
- Integracion en entornos de ingenieria con tolerancias fisicas: el repo incluye auditoria de tolerancia fisica y desacoplamiento del verificador, lo que permite validar cambios antes de llevarlos a produccion.
- Evaluacion comparativa de modelos CAD: las 9 suites de evaluacion unificada y 73 JSON de evaluacion permiten medir modelos sobre CADTestBench, BenchCAD 2.1, MakerBench HWE y LiveCodeBench v6 dentro de un mismo arnes.
- Agente de bucle cerrado para sintesis de programa con auto-critica: el bucle RL multi-turno y el pool de sandbox son directamente reutilizables como infraestructura para agentes que compilan, ejecutan y corrigen codigo geometrico.
- Investigacion en verificabilidad de codigo generado: el grafo de clausulas y las guardas AST/B-rep sirven de base para estudiar recompensas verificables en dominios donde la salida es ejecutable y costosa de evaluar.
- Validacion en FreeCAD: el scorer ejecutable sobre FreeCAD 1.1.0 permite comprobar de punta a punta que el codigo generado funciona en un entorno de escritorio real.
- Destilacion a modelos pequenos: los checkpoints 4B destilados sin profesor sirven como punto de partida para despliegue en entornos con menos memoria.

## Benchmarks y rendimiento

Resultados declarados en la model card (informativa la fuente, no se ha verificado experimentalmente en esta ficha):

| Modelo / variante | Benchmark | Resultado |
|---|---|---|
| SpecCAD-27B (3 seeds) | CADTestBench | 46.7±1.4% / 76.2±0.9% |
| SpecCAD-27B | BenchCAD 2.1 | 54.9±1.1% |
| SpecCAD-27B | MakerBench HWE | 77.6±0.8% (86.4±0.8% con checkers zero-shot) |
| SpecCAD-27B | Held-out editing | 69.0±1.1% |
| SpecCAD-27B | Single-clause edit | 67.3±0.9% |
| SpecCAD-8B (3 seeds) | MakerBench HWE | 70.0±1.6% (82.6±1.5% con checkers zero-shot) |
| SpecCAD-8B | CADTestBench (recall) | 55.3±1.1% |
| SpecCAD-8B | ParamScore | 82.0 |
| SpecCAD-4B (3 seeds, destilado) | MakerBench HWE | 85.7±1.7% |
| SpecCAD-4B | LiveCodeBench v6 | 34.3±1.2% |
| Binary-MT-27B (control) | CADTestBench | 43.0±1.8% (p = 0.040) |
| VeRPO dense (27B, control) | no especificado | 44.0% |
| Mesh-CD/IoU dense (27B, control) | no especificado | 40.5% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para estos modelos.

## Requisitos de hardware

- VRAM orientativa para inferencia en bf16: 27B en torno a 54 GB de pesos mas overhead de KV cache; 8B en torno a 16 GB; 4B en torno a 8 GB (estimacion estándar por parametros, no publicada en la model card).
- GPU recomendadas: A100 80GB o H100 para 27B; A100 40GB, L40S o dos RTX 4090 para 8B con overhead; 4B cabe en RTX 4090 o RTX 3090 24GB.
- Consumer GPU: 4B es viable en GPUs de 24 GB; 8B requiere cuantizacion o mayor VRAM; 27B queda fuera de consumidor sin cuantizacion.
- Opciones de despliegue: `transformers` (libreria declarada), y por el stack de entrenamiento publicado, vLLM es la ruta natural para rollout e inferencia. No se listan GGUF, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponible.
- Entorno de evaluacion: OpenCASCADE/OCP 7.9.3 y FreeCAD 1.1.0 para la ejecucion del codigo generado; el sandbox requiere procesos aislados aparte de la GPU.
- Almacenamiento: el repositorio completo ocupa 1349.5 GB por los 65 checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque declarado | Rendimiento principal declarado |
|---|---|---|---|---|---|
| SpecCAD-27B | 27B | no disponible | Apache 2.0 | RL multi-turno con verificacion de clausulas | 77.6±0.8% MakerBench HWE |
| SpecCAD-8B | 8B | no disponible | Apache 2.0 | RL multi-turno con verificacion de clausulas | 70.0±1.6% MakerBench HWE |
| SpecCAD-4B | 4B | no disponible | Apache 2.0 | Destilacion auto-generada sin profesor | 85.7±1.7% MakerBench HWE |
| Binary-MT-27B (control del mismo repo) | 27B | no disponible | Apache 2.0 | RL multi-turno con recompensa binaria | 43.0±1.8% CADTestBench |

Alternativas externas de la misma categoria (generacion de codigo CAD): no disponible en la informacion proporcionada. Los controles del propio repositorio (Binary-MT, VeRPO dense, Mesh-CD/IoU) aportan la comparacion directa frente a distintos esquemas de recompensa, pero no se dispone de comparativas con modelos de terceros.

## Limitaciones y advertencias

- Las cifras de benchmarks provienen de la model card del autor y no se han reproducido de forma independiente en esta ficha; tratarlas como resultados declarados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion comunitaria.
- Idiomas: solo ingles declarado; no hay soporte multilingue documentado.
- El dominio esta restringido a codigo CAD/CadQuery y no a codigo general; el rendimiento en LiveCodeBench v6 (34.3% en 4B) indica transferencia limitada a generacion de codigo generica.
- La ejecucion del codigo generado depende de OpenCASCADE/OCP 7.9.3 o FreeCAD 1.1.0; incompatibilidades de version o de entorno pueden causar fallos de compilacion.
- El sandbox y los verificadores se publican como codigo experimental de investigacion; su uso en produccion requiere endurecimiento de aislamiento.
- Riesgo de alucinacion en parametros numericos y en API de CadQuery no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el codigo del benchmark y las dependencias (OpenCASCADE, FreeCAD) pueden tener licencias propias que conviene revisar.
- Longitud de contexto no disponible: no se puede planificar el coste de prompts largos de especificacion sin medirlo.
- Los checkpoints de ablaciones y controles no estan pensados para uso directo en produccion, sino para reproducibilidad del paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yiweinanzi/CAD
- Dataset asociado: https://huggingface.co/datasets/yiweinanzi/CAD_data
- Paper: no disponible como URL externa; los activos del manuscrito (`SpecCAD_ACL2027_V7_1_Filled.md`, `acl2027_speccad.tex`, `references.bib`) se incluyen dentro del repositorio del modelo.
- Repositorio de codigo: incluido en la carpeta `code/` del mismo repositorio de Hugging Face.
- Demo: no disponible.
