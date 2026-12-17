# werr-lab/werr-system1-triage

## Resumen

WERR System-1 Triage (v3.0) es un motor de decisión y enrutamiento cognitivo de tipo "System-1" desarrollado por werr-lab, publicado en Hugging Face bajo el identificador `werr-lab/werr-system1-triage`. No es un modelo de lenguaje generativo al uso: se presenta como un clasificador determinista de etiqueta cero (zero-shot-classification) que opera mediante una "Universal Procedural Boundary Decision Map" y la técnica que el autor denomina Fractal Neural Synthesis. Su propósito es tomar decisiones categóricas (`choice`) y ordinales (`score`) en el borde (edge) con latencia inferior a 5 ms y sin consumo de VRAM, lo que lo sitúa en la categoría de motores de triaje y enrutamiento más que en la de LLM.

El modelo se distribuye a través de la librería propia `werrio` y se evalúa sobre 1.205 trayectorias de decisión abiertas del conjunto de datos `pCwOrM/werr_open_decisions`. La propuesta resulta relevante porque apunta a un nicho concreto: decisiones de enrutamiento rápidas, deterministas y auditables en entornos con recursos muy limitados, donde un LLM sería demasiado lento o costoso. Su licencia es BSL-1.1 (Business Source License), con restricciones de uso comercial que conviene revisar antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fractal Neural Synthesis; mapa de decisión procedural (System-1, determinista) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (ejecución en CPU sin VRAM) |
| Idiomas soportados | en, tr |
| Licencia | BSL-1.1 (Business Source License 1.1) |
| Formato de pesos | no disponible (binario `noul` de la librería `werrio`) |

## Arquitectura y entrenamiento

La model card describe el sistema como un motor de triaje cognitivo "System-1" determinista, construido sobre lo que el autor llama Fractal Neural Synthesis y una "Universal Procedural Boundary Decision Map" (WERR Map v3.0). El pipeline declarado es `zero-shot-classification`, con dos tipos de salida: `choice` (categórica) y `score` (ordinal), emitidas por un binario denominado `noul`. No se detallan en la información disponible el número de parámetros, la composición del dataset de entrenamiento ni si hubo etapas de ajuste como RLHF o DPO.

El sistema se evalúa sobre 1.205 trayectorias de decisión del dataset `pCwOrM/werr_open_decisions`, y la documentación asociada remite a un artículo en arXiv (2609.25498 v3) titulado "Universal Procedural Boundary Decision Map: Constant-Storage Real-Time Edge Triage Across Heterogeneous Domains". La innovación declarada es el almacenamiento constante y la ejecución determinista en CPU con latencias de milisegundos, orientada a entornos edge. No se dispone de más detalles técnicos sobre la arquitectura interna en la información proporcionada.

## Capacidades

- Clasificación zero-shot determinista con salidas categóricas (`choice`) y ordinales (`score`).
- Triaje y enrutamiento de decisiones en el borde (edge-triage) con latencia declarada inferior a 5 ms.
- Ejecución en CPU sin consumo de VRAM (etiqueta `zero-vram`).
- Adherencia a esquemas de herramientas (tool schema adherence) según la evaluación declarada en Sierra Tau-Bench.
- Resistencia a inyección de prompt declarada (0,0 % de bypass en JevBench).
- Soporte multilingüe limitado a inglés (en) y turco (tr).
- No se declaran capacidades de generación de texto libre, visión, audio ni razonamiento multi-paso conversacional.

## Casos de uso

- Enrutamiento de peticiones en el borde: el modelo puede clasificar solicitudes entrantes en categorías predefinidas en menos de 5 ms y sin GPU, lo que permite decidir a qué servicio o modelo mayor derivar cada petición en pasarelas de API o balanceadores.
- Triaje de incidencias en sistemas de monitorización: con salidas ordinales (`score`), puede priorizar alertas o tickets según severidad de forma determinista y auditable, sin coste de inferencia en GPU.
- Validación de esquemas de herramientas en agentes: la adherencia declarada del 100 % en Sierra Tau-Bench lo hace adecuado como capa de verificación previa a la ejecución de llamadas a herramientas en pipelines agénticos.
- Filtrado de seguridad frente a inyección de prompt: con un 0,0 % de bypass declarado en JevBench, puede actuar como primera barrera determinista antes de pasar entradas a un LLM generativo.
- Decisiones de control en dispositivos con recursos limitados: su ejecución en CPU sin VRAM encaja en entornos embebidos o gateways edge donde no hay GPU disponible.
- Clasificación zero-shot en inglés y turco: útil para etiquetar contenido o intenciones en esos dos idiomas sin entrenamiento específico por tarea.
- Evaluación reproducible de agentes: el dataset `pCwOrM/werr_open_decisions` y el motor asociado permiten construir benchmarks de decisión deterministas y repetibles.

## Benchmarks y rendimiento

| Benchmark | Resultado | Latencia / Huella |
|---|---|---|
| WindTunnel WebMCP | 100 % (49/49) | 3,35 ms, 0 VRAM |
| Sierra Tau-Bench | 100 % de adherencia a esquema de herramientas | 0,38 ms |
| JevBench (N=231) | 93,1 % de aprobados (100 % TypeSafe) | 0,0 % de bypass de inyección de prompt |
| Jevenator 2 | Aceleración de 38,0× | Ejecución determinista solo en CPU |

Estos resultados proceden exclusivamente de la model card del autor; no se dispone de verificaciones independientes en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 VRAM según la documentación del autor (ejecución en CPU).
- GPU recomendadas: no aplica; el sistema declara ejecución determinista solo en CPU.
- Cabe en GPU de consumo: sí, al no requerir GPU en absoluto.
- Opciones de despliegue: binario `noul` de la librería `werrio`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencias declaradas de 0,38 ms a 3,35 ms según el benchmark, y una aceleración de 38,0× en Jevenator 2 frente a la referencia no especificada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (motores de triaje deterministas en el borde) ni datos de terceros para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Licencia BSL-1.1: es una licencia de código fuente disponible con restricciones de uso comercial; es imprescindible revisar el texto en el repositorio antes de cualquier despliegue en producción.
- Idiomas limitados a inglés y turco; no hay soporte declarado para castellano ni otros idiomas.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno; su alcance es la clasificación y el enrutamiento.
- Los benchmarks son autoinformados por el autor y no se ha localizado validación independiente en la información disponible.
- No se detallan parámetros, contexto ni composición del entrenamiento, lo que dificulta evaluar sesgos y comportamiento fuera de distribución.
- El ecosistema es propietario (`werrio`, binario `noul`), lo que puede limitar la portabilidad y la integración con herramientas estándar.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea fuera de las trayectorias cubiertas por el dataset de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/werr-lab/werr-system1-triage
- Dataset: https://huggingface.co/datasets/pCwOrM/werr_open_decisions
- Repositorio: https://github.com/pCwOrM/werr
- Licencia: https://github.com/pCwOrM/werr/blob/main/LICENSE
- Paper arXiv: https://arxiv.org/abs/2609.25498
- HF Paper: https://huggingface.co/papers/2609.25498
- SSRN: https://dx.doi.org/10.2139/ssrn.7786198
- Zenodo v3.0: https://doi.org/10.5281/zenodo.24664572
