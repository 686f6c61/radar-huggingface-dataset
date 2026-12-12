# nouli-ai/nouli-clause

## Resumen

Nouli Clause es un modelo de decisión especializado en el análisis de acuerdos de confidencialidad (NDA) desarrollado por Nouli AI. Evalúa un checklist fijo de 17 hipótesis de NDA combinando dos componentes: un recuperador de evidencia basado en Ettin-150M que selecciona pasajes relevantes del contrato, y un encoder de decisión basado en Ettin-1B que devuelve probabilidades de implicación (entailment), contradicción (contradiction) o no mencionado (not-mentioned) para cada hipótesis.

El modelo aborda un problema concreto del ámbito legal: determinar automáticamente si un NDA cubre o no determinadas cláusulas estándar, una tarea de inferencia en lenguaje natural sobre documentos largos. Frente a aproximaciones que pasan el contrato completo a un LLM, Nouli Clause utiliza recuperación de evidencia entrenada, lo que según el autor mejora la precisión en casos donde el contexto completo diluye la señal relevante.

Con 1.178 mil millones de parámetros en su componente de decisión, ventanas de evidencia de 512 tokens y una entrada de decisión de 1.280 tokens, el modelo se distribuye con licencia Apache-2.0 y está pensado para ejecutarse en local mediante la CLI de Nouli, sin depender de una API alojada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: recuperador de evidencia (Ettin-150M) + encoder de decisión (Ettin-1B), ambos transformers encoder-only |
| Parametros totales | 1.178 mil millones (componente de decisión); el recuperador Ettin-150M se suma aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de evidencia de 512 tokens; entrada de decisión de 1.280 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0, con avisos upstream y atribución del dataset |
| Formato de pesos | PyTorch (repo de 4,7 GB); no se especifican otros formatos |
| Pipeline | text-classification |
| Modelo base | jhu-clsp/ettin-encoder-1b y jhu-clsp/ettin-encoder-150m |
| Dataset de entrenamiento | reuben256/contract-nli (Stanford ContractNLI) |
| Runtime probado | macOS ARM64 / CPU; Linux ARM64 / CUDA |

## Arquitectura y entrenamiento

Nouli Clause es un sistema de dos etapas. La primera etapa es un recuperador de evidencia basado en Ettin-150M que selecciona pasajes candidatos del NDA. La segunda etapa es un encoder de decisión basado en Ettin-1B que recibe esos pasajes (hasta 1.280 tokens de entrada de decisión) y produce, para cada una de las 17 hipótesis del checklist, una distribución de probabilidad sobre tres clases: entailment, contradiction y not-mentioned.

El entrenamiento se realizó sobre el dataset ContractNLI (reuben256/contract-nli), con 337 contratos de entrenamiento y 5.729 decisiones de hipótesis. El modelo se ajustó tanto sobre las etiquetas de decisión como sobre los spans de evidencia anotados por humanos, lo que entrena al recuperador para localizar los pasajes relevantes. La fuente oficial es Stanford ContractNLI, con atribución CC-BY-4.0. No se detalla en la información disponible el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables de forma típica a un encoder de clasificación).

## Capacidades

- Clasificación de implicación en lenguaje natural (NLI) sobre texto de contratos: devuelve entailment, contradiction o not-mentioned para cada hipótesis.
- Evaluación de un checklist fijo de 17 hipótesis específicas de NDA.
- Recuperación de evidencia: selecciona pasajes del contrato relevantes para cada hipótesis antes de decidir.
- Salida estructurada en JSON con las decisiones por hipótesis (por ejemplo, `{"answers": {"hyp_02": {"choice": "entailment"}}}`).
- Ejecución local mediante CLI de Nouli, sin API alojada ni clave de servicio.
- Soporte de CPU y CUDA según el host configurado.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre.
- Solo inglés.

## Casos de uso

- Revisión automatizada de NDA en despachos legales: el modelo evalúa si un contrato cubre las 17 cláusulas estándar del checklist, reduciendo el tiempo de revisión manual de documentos repetitivos.
- Triaje de contratos en departamentos de compras: se procesan NDAs entrantes y se marcan automáticamente las cláusulas ausentes o contradictorias para revisión humana.
- Control de cumplimiento en plataformas de contratación: integración en un pipeline que valide que los NDAs firmados incluyen las protecciones mínimas exigidas por la política interna.
- Extracción de evidencia para auditoría: la etapa de recuperación permite señalar los pasajes concretos que sustentan cada decisión, facilitando la trazabilidad.
- Preprocesamiento para LLMs jurídicos: usar las decisiones de Nouli Clause como señal estructurada antes de pasar el contrato a un modelo generativo de mayor tamaño.
- Procesamiento por lotes en local: al ejecutarse sin API externa, permite procesar volúmenes de contratos en infraestructura propia con CPU o CUDA, útil cuando los documentos no pueden salir de la organización.
- Comparación de redacciones de NDA: evaluar dos versiones de un mismo acuerdo y detectar cambios en las cláusulas cubiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye una comparación ilustrativa con Jev 1.14.0 (fechada el 31 de octubre de 2026) en la que, para un ejemplo concreto, Nouli Clause selecciona "Supported" y Jev full-contract calibrado selecciona "Contradicted", siendo la etiqueta de referencia "Supported". El propio autor advierte que el ejemplo se seleccionó tras puntuar y no es una muestra representativa, por lo que no constituye evidencia de rendimiento agregado.

## Requisitos de hardware

- El repo ocupa 4,7 GB; el componente de decisión tiene 1.178 M de parámetros y el recuperador Ettin-150M añade carga adicional.
- VRAM estimada para inferencia en FP16: aproximadamente 2,4 GB solo para el encoder de 1B, más el recuperador de 150M y los buffers de activación; en CPU no requiere VRAM.
- Runtime probado oficialmente: macOS ARM64 / CPU y Linux ARM64 / CUDA. No se documentan GPU concretas recomendadas.
- Al ser un encoder de ~1B, cabe en GPU de consumo (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) en FP16, aunque no se confirma compatibilidad explícita.
- Opciones de despliegue: servidor Python propio incluido en el repo (`serve.py --device cpu` o `--device cuda`) orquestado por Nouli CLI 0.4.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nouli Clause | 1.178 M (decisión) + 150M (recuperador) | 512 tokens evidencia / 1.280 decisión | NLI sobre checklist NDA de 17 hipótesis | Apache-2.0 | Hugging Face, ejecución local |
| Jev 1.14.0 | No disponible | Contrato completo | Decisión sobre NDA | No disponible | Referenciado en la model card |
| Stanford ContractNLI (baseline) | No disponible | No disponible | NLI sobre ContractNLI | CC-BY-4.0 (dataset) | Dataset público |

No se dispone de datos de rendimiento comparativo entre estos sistemas más allá del ejemplo ilustrativo mencionado. No se identifican en la información proporcionada otros modelos especializados en NDA con los que comparar parámetros y contexto.

## Limitaciones y advertencias

- Solo responde al checklist fijo de 17 hipótesis de NDA; no admite preguntas arbitrarias sobre contratos.
- Los errores de recuperación afectan a las decisiones: un fallo del recuperador no implica que la cláusula esté ausente del contrato.
- Solo soporta inglés.
- Entrenado sobre un dataset limitado (337 contratos, 5.729 decisiones), lo que puede reducir la generalización a estilos contractuales no representados.
- Riesgo de alucinación bajo en la etapa de clasificación, pero las decisiones entailment/contradiction pueden ser erróneas si la evidencia recuperada es incompleta o ambigua.
- La comparación con Jev es un ejemplo seleccionado tras puntuar; no debe interpretarse como evidencia de superioridad general.
- Licencia Apache-2.0 permite uso comercial, pero se deben conservar los avisos upstream y la atribución del dataset ContractNLI (CC-BY-4.0).
- Requiere Python 3.12 y la CLI Nouli 0.4.2; el flujo de despliegue depende de herramientas propias del autor.
- No se documentan sesgos específicos; al operar solo sobre texto contractual en inglés, los sesgos lingüísticos y de dominio no están caracterizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nouli-ai/nouli-clause
- Sitio de Nouli AI: https://nouli.ai
- Modelo base Ettin-1B: https://huggingface.co/jhu-clsp/ettin-encoder-1b
- Modelo base Ettin-150M: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Dataset ContractNLI (reuben256): https://huggingface.co/datasets/reuben256/contract-nli
- Stanford ContractNLI (fuente oficial): https://github.com/stanfordnlp/contract-nli
- CLI de Nouli 0.4.2: https://github.com/standing-desks/nouli/releases/tag/v0.4.2
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Modelos relacionados: https://huggingface.co/nouli-ai/nouli-guard · https://huggingface.co/nouli-ai/nouli-route · https://huggingface.co/nouli-ai/nouli-push · https://huggingface.co/nouli-ai/nouli-doom
