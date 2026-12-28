# PAIANDYOONALIMSUWAN/AGI-ONE

## Resumen

AGI-ONE es un repositorio de Hugging Face publicado por el desarrollador PAI (Yoon A Limsuwan, MSPS NETWORK) que documenta una arquitectura de tipo AGI basada en PyTorch, denominada "ONE Ecosystem". El proyecto se distribuye no como pesos entrenados, sino como dos módulos de código Python: `agi_one_v3_8.py`, que contiene el motor principal (percepción, lenguaje, modelo del mundo, planificación, orquestador y entrenamiento curricular), y `agi_one_psyche_plus_v33.py`, una capa de evolución de axiomas especulativos con conjeturación multi-LLM opcional.

El objetivo declarado es unificar en un único motor cognitivo la percepción multimodal, el modelado del mundo estilo DreamerV3, la planificación MPPI y una red distribuida de modelos sustitutos científicos (plegamiento de proteínas, evolución tumoral, psiquiatría computacional, dinámica de fluidos, física de partículas y conjeturas matemáticas). Su propuesta técnica relevante es el tratamiento del "gradient interference" o transferencia negativa entre dominios heterogéneos mediante entrenamiento curricular en tres fases, cirugía de gradientes PCGrad y alineamiento contrastivo InfoNCE.

El repositorio tiene 0 descargas y 1 like en el momento de la consulta, no publica pesos ni resultados de benchmarks, y no especifica parámetros totales, longitud de contexto ni idiomas soportados. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida modular: transformer causal estilo GPT con RoPE (lenguaje), encoder ViT de parches (visión), Conformer-lite (audio), modelo del mundo DreamerV3 (latentes categóricos, symlog, two-hot), Global Workspace estilo GWT, planificador MPPI |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene código Python, no pesos preentrenados) |

## Arquitectura y entrenamiento

El motor `agi_one_v3_8.py` se organiza en 20 secciones numeradas e integra percepción multimodal (encoder de visión tipo ViT, encoder de audio Conformer-lite, propiocepción y series temporales fusionados mediante atención cross-modal), un transformer causal de lenguaje con RoPE, memoria de trabajo y episódica conectadas a un Global Workspace, un modelo del mundo DreamerV3 (codificación symlog, recompensa two-hot, free-bits KL y latentes categóricos con straight-through estimation) y un planificador MPPI que sustituye a un planificador CEM anterior. Sobre esa base añade metacognición (carga cognitiva e incertidumbre epistémica) con un controlador de cómputo CSOC que adapta la profundidad del modelo, y una capa ejecutiva Psyche (Id→Goal, Ego→Plan, Superego→Safety).

El entrenamiento se articula en tres fases con `CurriculumScheduler`: foundation (los sustitutos de física y matemáticas y el modelo del mundo se entrenan por separado y se congelan), alignment (se congela el backbone de física y se entrena un puente lenguaje↔física con InfoNCE, pérdida contrastiva simétrica estilo CLIP/SimCLR) y cognitive (se desbloquean el actor-crítico PPO, con surrogate recortado, GAE(λ) y bonus de entropía, y la capa Psyche). Durante la fase 3, `PCGradOptimizer` proyecta los gradientes en conflicto (donde el producto escalar es negativo) sobre el complemento ortogonal de cada uno, siguiendo Yu et al. 2020. Cada grupo de dominios dispone de su propio optimizador y tasa de aprendizaje: 1e-6 y 5e-7 para física y matemáticas, 1e-5 para lenguaje y 1e-4 a 3e-4 para modelo del mundo, cabezas de política y capa Psyche. El `EcosystemOrchestrator` expone adaptadores con contrato `.encode()` y un hook opcional `quality_fn` que permite a la capa Psyche Plus condicionar sus decisiones sobre la calidad real de simulación reportada por `quality_report()`. La versión 3.8 incorpora un Triadic Coherence Analyzer cuya descripción queda truncada en la model card.

## Capacidades

- Generación de lenguaje mediante transformer causal con RoPE.
- Percepción multimodal: visión por parches (ViT), audio (Conformer-lite) y series temporales.
- Modelado del mundo y planificación a largo plazo mediante DreamerV3 y planificador MPPI.
- Memoria de trabajo y episódica con cuello de botella atencional tipo Global Workspace.
- Metacognición y adaptación dinámica de cómputo mediante control CSOC.
- Capa de seguridad y razonamiento Psyche (Id/Ego/Superego) y módulo Psyche Plus con evolución de axiomas especulativos y conjeturación multi-LLM opcional.
- Orquestación de modelos sustitutos científicos externos (plegamiento de proteínas, evolución tumoral, psiquiatría computacional, turbulencia, física de partículas y conjeturas matemáticas) mediante adaptadores con contrato uniforme.
- No consta soporte declarado de tool calling, function calling, agentes multi-paso en sentido convencional ni capacidades multilingües.

## Casos de uso

- Investigación de entrenamiento multi-tarea sin interferencia de gradientes: el repositorio sirve como implementación de referencia de entrenamiento curricular en tres fases combinado con PCGrad e InfoNCE, utilizable como base para estudios de transferencia negativa entre dominios.
- Prototipado de agentes con modelo del mundo: la combinación DreamerV3 más MPPI permite diseñar bucle de planificación sobre latentes en tareas de control y robótica simulada.
- Orquestación de pipelines científicos: el `EcosystemOrchestrator` con adaptadores `.encode()` y hooks `quality_fn` sirve para agregar salidas de distintos simuladores y condicionar una capa de decisión sobre la calidad real de cada simulación.
- Experimentación en seguridad y alineamiento: la capa Psyche y Psyche Plus ofrecen un mecanismo de conjeturación de axiomas y filtrado de seguridad auditable, útil para estudiar dinámicas de auto-evolución.
- Arquitectura de referencia para investigaciones sobre Global Workspace y cómputo adaptativo: el controlador CSOC ajusta la profundidad del modelo según la carga cognitiva, un patrón aplicable a sistemas con presupuesto de cómputo variable.
- Docencia e investigación académica sobre arquitecturas AGI híbridas: al ser código MIT con licencia abierta, permite inspección de detalles como el alineamiento contrastivo cross-modal y las pérdidas compuestas con ponderación de incertidumbre de Kendall.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada: no disponible, ya que no se publican parámetros totales ni pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin datos de tamaño del modelo.
- Despliegue: el repositorio contiene código PyTorch, no formatos de inferencia optimizada; no consta soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables porque el proyecto no publica pesos, tamaño ni métricas evaluables frente a alternativas equivalentes.

## Limitaciones y advertencias

- Ausencia de pesos: el repositorio documenta código y no artefactos de modelo entrenado, por lo que no puede desplegarse directamente como modelo de inferencia.
- Cero descargas y un solo like: no hay evidencia pública de validación externa, réplica de resultados ni uso en producción.
- Datos técnicos esenciales no disponibles: parámetros totales, longitud de contexto, idiomas, cuantizaciones y benchmarks no aparecen en la model card.
- Riesgo de alucinación: inherente a cualquier sistema generativo basado en transformers; no se documentan mecanismos de mitigación evaluados.
- Sesgos: no se describen análisis de sesgo ni datos de entrenamiento (composición, número de tokens o uso de RLHF/DPO), lo que impide evaluar riesgo de sesgo.
- Restricciones de licencia: la licencia MIT permite uso comercial con atribución y cláusula de exención de garantías; conviene verificar la atribución requerida al autor y a los asistentes de IA acreditados en la documentación del proyecto.
- Madurez del proyecto: la documentación menciona versión 3.8, cambios frecuentes entre versiones, módulos externos del "ONE Ecosystem" y contenido truncado en la model card; no existe historial público de pruebas ni informes de reproducibilidad.
- Dependencias externas: los adaptadores de dominios científicos apuntan a módulos mantenidos fuera de este repositorio, cuya disponibilidad y contratos no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/PAIANDYOONALIMSUWAN/AGI-ONE
- GitHub del autor: https://github.com/yoonalimsuwan
- ORCID del autor: https://orcid.org/0009-0008-2374-0788
- DOI del repositorio: https://doi.org/10.57967/hf/12802
