# richardyoung/OLMo-2-0325-32B-Instruct-GMPOA-heretic-GGUF

## Resumen

OLMo-2-0325-32B-Instruct-GMPOA-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/OLMo-2-0325-32B-Instruct-GMPOA-heretic, a su vez derivado de OLMo-2-0325-32B-Instruct de AI2 (Allen Institute for AI). El modelo base pertenece a la familia OLMo 2, una serie de modelos de lenguaje abiertos disenados para investigacion reproducible, con pesos, codigo y datos de entrenamiento publicos. Esta variante concreta ha sido modificada mediante tecnicas de "abliteration" y "heretic" (eliminacion de mecanismos de rechazo) y ajuste con GMPOA, orientadas a producir un modelo sin censura ("uncensored") para investigacion sobre alineamiento y seguridad.

El modelo cuenta con 32.234.279.936 parametros (aproximadamente 32B) y esta empaquetado en GGUF con cuantizacion mediante imatrix, lo que permite su despliegue en llama.cpp y Ollama. El repositorio ocupa 26,4 GB y esta restringido (gated) en Hugging Face. La licencia declarada es Apache 2.0. El unico idioma soportado segun los metadatos es ingles.

La relevancia de esta ficha radica en documentar una variante experimental de un modelo abierto de 32B con fines de investigacion en robustez de alineamiento, evaluacion de sesgos y estudio de tecnicas de eliminacion de rechazo en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2; detalles especificos de la variante no disponibles) |
| Parametros totales | 32.234.279.936 (~32B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo base OLMo-2-0325-32B-Instruct es un transformer decoder-only de la familia OLMo 2 de AI2, entrenada con un pipeline abierto que incluye datos, codigo y recetas de entrenamiento publicos. Sobre esa base, el autor ha aplicado un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y ajuste adicional con GMPOA, segun indican los tags del repositorio ("heretic", "abliterated", "uncensored"). El resultado es una variante orientada a investigacion sobre comportamiento sin censura.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF, DPO u otras en esta variante concreta. La cuantizacion GGUF se ha realizado con imatrix, lo que suele mejorar la fidelidad de la cuantizacion frente a metodos sin matriz de importancia, aunque no se especifican los niveles de bits disponibles.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo heredados del modelo base OLMo 2 Instruct (capacidades especificas de esta variante no verificadas).
- Comportamiento "uncensored": el proceso de abliteration elimina mecanismos de rechazo, por lo que el modelo responde a solicitudes que el modelo base rechazaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta a la tasa de rechazo, la utilidad y la tendencia a generar contenido danino, comparando con el modelo base OLMo 2 Instruct.
- Evaluacion de sesgos y robustez: al carecer de mecanismos de rechazo, resulta util para medir la probabilidad de generar contenido sesgado o inapropiado en condiciones controladas de laboratorio.
- Despliegue local en entornos de investigacion: el formato GGUF con imatrix permite ejecutar el modelo en llama.cpp u Ollama en estaciones de trabajo con GPU consumer de gama alta o con CPU y RAM suficiente.
- Generacion de texto en ingles sin filtros para experimentos de red-teaming: permite probar defensas y clasificadores de contenido frente a un modelo deliberadamente sin censura.
- Estudio de cuantizacion: al estar disponible en GGUF, sirve para analizar el impacto de la cuantizacion en el comportamiento del modelo y en la persistencia de la abliteration tras comprimir los pesos.
- Comparativas de tecnicas de modificacion de pesos: util como referencia para comparar abliteration, GMPOA y otras tecnicas de ajuste sobre un mismo modelo base de 32B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 26,4 GB, por lo que se requiere al menos ~26-28 GB de VRAM o memoria unificada para cargar los pesos en el nivel de cuantizacion incluido; niveles mas agresivos (no especificados) reducirian este requisito.
- GPU recomendadas: A100 40GB/80GB, H100, o GPUs consumer de gama alta con 24 GB o mas (RTX 3090, RTX 4090) para cuantizaciones mas agresivas; con el tamano de repo indicado, una RTX 4090 de 24 GB puede quedarse justa y requerir offload a RAM.
- Cabe en GPU consumer: parcialmente, segun el nivel de cuantizacion; con 24 GB de VRAM puede ser necesario usar cuantizaciones de menor bit o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (segun los tags del repositorio); vLLM y TGI no estan indicados para este formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMo-2-0325-32B-Instruct-GMPOA-heretic-GGUF (este) | ~32B | no disponible | no disponible | Apache 2.0 | Gated en Hugging Face |
| OLMo-2-0325-32B-Instruct (base) | ~32B | no disponible | no disponible | Apache 2.0 | Publico en Hugging Face |
| Otras variantes abliterated de 32B (p. ej. Qwen2.5-32B abliterated) | ~32B | no disponible | no disponible | depende del modelo base | variable |

La comparativa se limita a la relacion con el modelo base, ya que no se dispone de datos de rendimiento ni de contexto para esta variante ni para alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para produccion sin filtros adicionales.
- Riesgo de alucinacion presente, como en cualquier modelo de 32B; la modificacion de pesos puede degradar la coherencia y la utilidad respecto al modelo base.
- Solo soporta ingles segun los metadatos; no hay evidencia de capacidades multilingues.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir politicas de uso aceptable en plataformas o jurisdicciones concretas.
- El repositorio esta restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- No se dispone de datos de benchmarks que permitan verificar el impacto de la abliteration en tareas estandar.
- La fecha de creacion y actualizacion del repositorio (diciembre de 2026) y la referencia arxiv:2611.17846 no han podido verificarse en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/OLMo-2-0325-32B-Instruct-GMPOA-heretic-GGUF
- Modelo base de la variante: https://huggingface.co/richardyoung/OLMo-2-0325-32B-Instruct-GMPOA-heretic
- Referencia arXiv citada en los tags: arxiv:2611.17846 (no verificada en la informacion disponible)
- Modelo OLMo 2 de AI2: no disponible en la informacion proporcionada.
