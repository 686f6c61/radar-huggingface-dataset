# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT es un modelo de lenguaje de 1.700 millones de parametros derivado de la familia Qwen3, publicado por el usuario reaperdoesntknow (con la etiqueta "convergentintel" asociada a Convergent Intelligence LLC: Research Division) bajo licencia Apache 2.0. El modelo se presenta como un ajuste supervisado (SFT) sobre Qwen3-1.7B-Distilled-30B-A3B, un modelo previamente destilado a partir del MoE Qwen3-30B-A3B-Instruct-2507, y su objetivo declarado es preservar y aplicar una columna vertebral de razonamiento STEM aprendida por destilacion mientras se anade conocimiento de dominio legal y capacidad de seguimiento de instrucciones.

La propuesta metodologica en dos etapas es el elemento diferenciador del proyecto: primero se ensena al modelo "como razonar" mediante destilacion de conocimiento sobre 6.122 muestras de chain-of-thought de STEM (fisica, algebra lineal, ecuaciones diferenciales, electromagnetismo, matematicas, ingenieria y otras disciplinas), y despues se le ensena "sobre que razonar" mediante SFT sobre datos de instrucciones legales (Alignment-Lab-AI/Lawyer-Instruct). El modelo base destilado utiliza una perdida mixta compuesta por cross-entropy ponderada por region de prueba (55%) y divergencia KL frente al profesor a temperatura 2.0 (45%).

Con 2.031.739.904 parametros segun los metadatos del Hub y un repositorio de 4,1 GB, es un modelo pensado para despliegues de borde y entornos con recursos limitados, donde un MoE de 30B no es viable. Su relevancia actual radica en ser un caso practico de destilacion MoE-a-denso orientada al razonamiento estructurado, aunque la informacion publicada sobre evaluacion final y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado por destilacion de un profesor MoE Qwen3-30B-A3B-Instruct-2507 |
| Parametros totales | 2.031.739.904 (segun metadatos del Hub; el autor lo describe como modelo de 1,7B) |
| Parametros activos | No aplica: el modelo desplegado es denso (el profesor MoE tiene unos 3B activos de 30B totales) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 4,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3, obtenido en dos etapas. En la etapa 1, destilacion de conocimiento, se tomo Qwen3-1.7B como estudiante y Qwen3-30B-A3B-Instruct-2507 como profesor, entrenando sobre 6.122 muestras de chain-of-thought de STEM procedentes de 12 datasets de 0xZee (Physics 2.254, Linear Algebra 667, Differential Equations 636, Electromagnetism 580, Mathematics 576, Engineering 574, Classical Mechanics 343, Theoretical Mechanics 307, Advanced Calculus 268, Modern Physics 177, Physiology 114, Molecular Biology 71), divididas 95/5 (5.815 entrenamiento / 307 evaluacion), con semilla de mezcla 42. El formato de entrenamiento fuerza la produccion de una derivacion bajo la etiqueta "Proof:" y una respuesta bajo "Final Answer:".

La perdida combina dos terminos: cross-entropy ponderada por region de prueba (55%), con peso inicial 2,5x que decae linealmente a 1,5x sobre los tokens de la derivacion, y divergencia KL entre las distribuciones softmax de estudiante y profesor a temperatura 2,0 escalada por T al cuadrado (45%). Los hiperparametros de la etapa 1 son: 1 epoca, batch efectivo 8 (1 x 8 acumulacion de gradiente), AdamW con weight decay 0,01, learning rate de 1,5e-5 a 1e-6 con schedule coseno y 30 pasos de warmup, grad clipping 1,0 y precision bf16. La salida de esta etapa es el checkpoint intermedio reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled.

La etapa 2 aplica SFT sobre Alignment-Lab-AI/Lawyer-Instruct (pares instruccion/respuesta de conceptos legales, analisis de casos, interpretacion estatutaria y razonamiento juridico), tambien con particion 95/5, formato "### Instruction:" / "### Response:" y TRL SFTTrainer. Los hiperparametros disponibles de esta etapa son 1 epoca y batch efectivo 8 (2 x 4 acumulacion); el resto de la configuracion no esta completa en la informacion disponible. No se documentan tecnicas de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles y seguimiento de instrucciones basicas.
- Razonamiento estructurado paso a paso en materias STEM: derivaciones de fisica, matematicas, algebra lineal, ecuaciones diferenciales, electromagnetismo e ingenieria.
- Produccion de cadenas de razonamiento con formato explicito de derivacion y respuesta final.
- Capacidad emergente de razonamiento juridico e instrucciones de dominio legal como resultado del SFT de la etapa 2.
- Aplicacion de patrones de razonamiento aprendidos en STEM a dominios nuevos (hipotesis declarada del proyecto).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes, uso de herramientas ni razonamiento multi-paso autonomo.
- No se documenta capacidad multimodal (vision, audio) ni modo de pensamiento explicito.
- No se documenta capacidad multilingue: solo ingles segun las etiquetas del Hub.

## Casos de uso

- Tutoria STEM con explicacion paso a paso: el modelo genera derivaciones rigurosas bajo un formato de "Problem" / "Proof" / "Final Answer", adecuado para entornos educativos donde interesa ver el desarrollo y no solo el resultado.
- Asistente de resolucion de problemas para cursos de fisica y matematicas en despliegue de borde: con unos 2.000 millones de parametros y licencia Apache 2.0, puede ejecutarse en portatiles o dispositivos con GPU integrada sin dependencia de la nube.
- Preprocesamiento y enriquecimiento de corpus tecnicos: generar explicaciones estructuradas de problemas resueltos para poblar una base de conocimiento interna, aprovechando el formato de derivacion entrenado.
- Prototipado de asistentes juridicos de bajo coste: la etapa de SFT sobre Lawyer-Instruct le permite responder instrucciones sobre conceptos legales y analisis de casos, util como base para pruebas de concepto en un entorno acotado.
- Investigacion sobre metodologias de destilacion: el checkpoint y su pipeline documentado (perdida ponderada por prueba, KL a temperatura 2.0, secuencia destilacion-SFT) permiten reproducir y comparar experimentos sobre transferencia de razonamiento de MoE a denso.
- Agregacion o filtrado de datos de CoT: usar el modelo como evaluador barato que genera una derivacion de referencia para comparar con derivaciones candidatas en pipelines de curacion de datasets STEM.
- Generacion de ejercicios con solucion: crear problemas de asignaturas cientificas junto con su resolucion detallada para plataformas de aprendizaje adaptativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4-4,5 GB solo para los pesos (2.031.739.904 parametros), mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizaciones de 8 bits o 4 bits: aproximadamente 2-2,5 GB (8 bits) y 1,2-1,5 GB (4 bits), aunque la disponibilidad de pesos cuantizados no esta documentada en la informacion proporcionada.
- GPU recomendadas para produccion: cualquier GPU de 24 GB (RTX 3090, RTX 4090, L4) o superior (A100, H100) deja margen amplio para lotes grandes y contexto largo; el modelo es claramente sobredimensionado para GPUs de datacenter.
- GPU de consumo: cabe con holgura en RTX 3060 (12 GB), RTX 4060 Ti (16 GB) y cualquier tarjeta con 8 GB o mas en bf16 o cuantizacion; puede ser viable en 6-8 GB con cuantizacion 4 bits.
- Opciones de despliegue: al tratarse de pesos safetensors de un modelo qwen3, es compatible con vLLM, con el ecosistema Hugging Face Transformers y TGI, y con llama.cpp/Ollama si se convierte previamente a GGUF; no se publican pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT (este modelo) | ~2,03B (denso) | no disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (safetensors) |
| reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled | 1,7B (denso) | no disponible | Sin benchmarks publicados en la informacion | Apache 2.0 (heredada de Qwen3) | Hugging Face |
| Qwen/Qwen3-1.7B | 1,7B (denso) | no disponible en la informacion | Benchmarks publicados por el autor original | Apache 2.0 | Hugging Face, Ollama y otros |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30B totales / ~3B activos (MoE) | no disponible en la informacion | Benchmarks publicados por el autor original | Apache 2.0 | Hugging Face, vLLM, TGI |

La comparativa se limita a los modelos relacionados citados en la informacion disponible: el checkpoint intermedio de la misma familia de experimentos, el modelo base Qwen3-1.7B y el profesor MoE Qwen3-30B-A3B-Instruct-2507. No hay datos de benchmarks que permitan comparar el rendimiento efectivo de este ajuste frente a las alternativas.

## Limitaciones y advertencias

- Riesgo de alucinacion elevado en tareas de conocimiento: el entrenamiento de la etapa 1 se basa en destilacion sobre 6.122 muestras y el de la etapa 2 en un dataset de instrucciones legales; no se documentan evaluaciones de factualidad.
- Sesgos: no se documenta analisis de sesgos ni de seguridad; el dataset legal (Lawyer-Instruct) determina gran parte del comportamiento conversacional y puede introducir sesgos propios de la fuente.
- Idioma: solo ingles segun las etiquetas del Hub; el rendimiento en castellano u otros idiomas no esta garantizado y previsiblemente sera deficiente.
- Longitud de contexto: no disponible; el autor no documenta la ventana efectiva resultante del entrenamiento, lo que impide asumir un contexto largo sin verificar.
- Licencia: Apache 2.0 permisiva, pero los datasets de terceros (0xZee, KK04, Alignment-Lab-AI) pueden tener terminos propios que conviene revisar antes de un uso comercial del modelo resultante.
- Caveat de produccion: no se publican benchmarks; el modelo parece ser un experimento de investigacion con 839 descargas y 0 likes, y la model card describe una hipotesis metodologica pero no resultados cuantitativos.
- Ambiguedad de parametros: el autor lo describe como modelo de 1,7B, pero los metadatos del Hub registran 2.031.739.904 parametros (un valor habitual para Qwen3-1.7B contando embedding y lm_head); conviene verificar el conteo al planificar hardware.
- Uso legal: las respuestas en materia juridica no deben usarse como asesoramiento profesional; no se documenta entrenamiento de rechazo, filtros de seguridad ni RLHF.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Checkpoint intermedio de la etapa 1: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled
- Profesor MoE: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset de la etapa 2: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Documentacion de TRL SFTTrainer: https://huggingface.co/docs/trl/en/sft_trainer
- Datasets de la etapa 1 (autor 0xZee): https://huggingface.co/0xZee (referencia en la model card; no se incluyen enlaces individuales por dataset)
- Dataset LogicInference_OA: https://huggingface.co/datasets/KK04/LogicInference_OA (etiqueta del Hub; sin URL explicita en la model card)
