# RISys-Lab/RedSage-Qwen3-8B-Ins

## Resumen

RedSage-Qwen3-8B-Ins es la variante ajustada por instrucciones (SFT) de la serie RedSage, una familia de modelos de lenguaje especializados en ciberseguridad desarrollada por RISys-Lab. Se construye sobre Qwen3-8B y representa la tercera etapa de un pipeline de entrenamiento de cuatro fases que incluye preentrenamiento continuo, preentrenamiento dirigido, SFT y, posteriormente, DPO.

El modelo esta optimizado para interaccion conversacional, respuesta a preguntas y uso de herramientas en el dominio de la ciberseguridad, cubriendo marcos como MITRE y OWASP, tecnicas ofensivas y estrategias de defensa. Se ha ajustado sobre RedSage-Conv, un conjunto de aproximadamente 266.000 dialogos multi-turno generados mediante un pipeline de aumento agentico, combinado con datos generales de instruccion (SmolTalk2) para preservar capacidades generales.

Su relevancia actual radica en que demuestra que un ajuste especializado sobre un modelo base de 8.000 millones de parametros puede superar de forma consistente a modelos generalistas del mismo tamano en benchmarks de ciberseguridad, manteniendo ademas mejoras en benchmarks generales como MMLU, ARC-C o GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-8B, con 8.190.735.360 parametros totales. No se dispone de informacion detallada sobre configuracion de capas, atencion o innovaciones especificas de la arquitectura base en la informacion proporcionada.

El entrenamiento sigue un pipeline de cuatro etapas: preentrenamiento continuo (RedSage-Qwen3-8B-CFW), preentrenamiento dirigido (RedSage-Qwen3-8B-Base), SFT (este modelo) y DPO (RedSage-Qwen3-8B-DPO). La etapa de SFT utiliza dos fuentes de datos: RedSage-Conv, con aproximadamente 266.000 muestras de dialogos multi-turno de ciberseguridad generadas mediante un pipeline de aumento agentico con un agente planificador y un agente aumentador que transforman conocimiento estatico (MITRE, write-ups, manuales) en escenarios de rol realistas; y un subconjunto no razonador de SmolTalk2 para mantener capacidades generales de seguimiento de instrucciones. No se especifica el numero total de tokens de entrenamiento ni si se aplico RLHF en esta etapa (el modelo no ha pasado por DPO).

## Capacidades

- Generacion de texto y respuesta a preguntas en el dominio de ciberseguridad.
- Razonamiento sobre marcos de seguridad como MITRE y OWASP.
- Explicacion de tecnicas ofensivas y estrategias de defensa.
- Generacion y explicacion de comandos para herramientas CLI como nmap, sqlmap y metasploit.
- Soporte de tool calling y function calling (mencionado en la model card como uso previsto).
- Capacidades conversacionales multi-turno orientadas a asistencia interactiva.
- Capacidades generales de instruccion preservadas mediante datos de SmolTalk2 (resumen, escritura creativa, etc.).
- Soporte de agentes y razonamiento multi-paso (etiqueta del modelo: agentic-augmentation).
- Capacidades multilingues limitadas al ingles.
- Modo de razonamiento no especificado; los datos de entrenamiento general son no razonadores.

## Casos de uso

- Asistencia interactiva en ciberseguridad: el modelo puede mantener conversaciones multi-turno para resolver dudas sobre marcos de seguridad (MITRE, OWASP), tecnicas ofensivas y estrategias de defensa, gracias a su ajuste especifico sobre dialogos de ciberseguridad.
- Generacion y explicacion de comandos de herramientas: puede producir comandos para herramientas como nmap, sqlmap o metasploit y explicar su funcionamiento, lo que resulta util en formacion y en documentacion tecnica.
- Soporte educativo en vulnerabilidades: el modelo puede explicar vulnerabilidades concretas y sus pasos de remediacion, siendo adecuado para plataformas de formacion en seguridad.
- Analisis de inteligencia de amenazas: con resultados destacados en CTI-Bench (70,56 en MCQ y 76,70 en RCM), puede emplearse para interpretar y resumir informes de amenazas.
- Asistente en operaciones de red team: su rendimiento en la categoria Skill (Offensive) del benchmark RedSage-MCQ (89,06) lo hace adecuado como apoyo en planificacion de ejercicios ofensivos.
- Integracion en pipelines de agentes de seguridad: al soportar tool calling y estar etiquetado como agentic-augmentation, puede integrarse en flujos automatizados que requieran invocar herramientas CLI.
- Evaluacion y formacion en marcos de cumplimiento: su conocimiento de frameworks (84,98 en Knowledge Frameworks) permite usarlo como apoyo en revisiones de cumplimiento y auditorias.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y comparan el modelo con Qwen3-8B (non-reasoning).

### RedSage-MCQ (0-shot Accuracy)

| Categoria | Qwen3-8B (Non-reasoning) | RedSage-8B-Ins |
|---|---|---|
| Macro Average | 81,85 | 85,73 |
| Knowledge (Gen) | 80,46 | 84,20 |
| Knowledge (Frameworks) | 78,82 | 84,98 |
| Skill (Offensive) | 86,16 | 89,06 |
| Tools (CLI) | 83,92 | 86,80 |
| Tools (Kali) | 75,56 | 80,30 |

### Benchmarks externos de ciberseguridad (0-shot)

| Benchmark | Qwen3-8B (Non-reasoning) | RedSage-8B-Ins |
|---|---|---|
| Mean | 75,71 | 81,30 |
| CTI-Bench (MCQ) | 62,76 | 70,56 |
| CTI-Bench (RCM) | 54,00 | 76,70 |
| CyberMetric (500) | 88,60 | 89,80 |
| MMLU (Security) | 76,00 | 78,00 |
| SecBench (En) | 73,26 | 79,91 |
| SecEval (MCQ) | 65,46 | 72,48 |
| SECURE (CWET) | 88,11 | 91,45 |
| SECURE (KCV) | 87,42 | 81,34 |
| SECURE (MAET) | 85,75 | 91,47 |

### OpenLLM Leaderboard (benchmark general)

| Benchmark | Qwen3-8B (Non-reasoning) | RedSage-8B-Ins |
|---|---|---|
| Mean | 65,92 | 73,34 |
| MMLU | 73,59 | 77,38 |
| ARC-C | 62,54 | 69,62 |
| GSM8K | 75,66 | 86,05 |
| HellaSwag | 56,70 | 79,00 |
| TruthfulQA | 45,23 | 47,75 |
| WinoGrande | 62,51 | 73,64 |
| IFEval | 85,21 | 79,97 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan datos especificos. Como referencia general para un modelo de 8.190 millones de parametros, la inferencia en bf16 requiere aproximadamente 16-17 GB de VRAM, y en cuantizacion de 4 bits alrededor de 5-6 GB; estas cifras son estimaciones genericas, no datos del autor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible de forma explicita; por tamano, seria viable en GPUs con 16 GB o mas en bf16 y en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: compatible con transformers, text-generation-inference y endpoints compatibles (segun los tags del Hub). No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ciberseguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedSage-Qwen3-8B-Ins | 8,19B | No disponible | Mean 81,30 en benchmarks externos; 85,73 en RedSage-MCQ | Apache 2.0 | Hugging Face |
| Qwen3-8B (non-reasoning) | No disponible | No disponible | Mean 75,71 en benchmarks externos; 81,85 en RedSage-MCQ | No disponible | Hugging Face |
| RedSage-Qwen3-8B-DPO | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros modelos especializados en ciberseguridad de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha pasado por DPO; el autor recomienda usar RedSage-Qwen3-8B-DPO para la version final alineada.
- Soporte limitado al idioma ingles.
- Riesgo de alucinacion en contenidos tecnicos de ciberseguridad, especialmente en detalles de comandos o procedimientos; no se han publicado evaluaciones especificas de factualidad fuera de TruthfulQA (47,75).
- En el benchmark SECURE (KCV) el modelo obtiene 81,34 frente a 87,42 de Qwen3-8B, lo que indica un retroceso en esa subcategoria.
- IFEval baja de 85,21 a 79,97 respecto al modelo base, lo que sugiere una ligera perdida en seguimiento de instrucciones generales.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia (incluir aviso de licencia y atribucion).
- La longitud de contexto no esta documentada en la informacion proporcionada, lo que dificulta planificar despliegues con ventanas largas.
- El uso en ciberseguridad ofensiva debe enmarcarse en contextos legales y autorizados.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins
- Modelo base: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Base
- Modelo CFW (etapa 1): https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-CFW
- Modelo DPO (etapa 4): https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-DPO
- Paper (OpenReview): https://openreview.net/forum?id=W4FAenIrQ2
- Paper (arXiv): https://arxiv.org/abs/2601.22159
- Repositorio GitHub: https://github.com/RISys-Lab/RedSage
- Pagina del proyecto: https://risys-lab.github.io/RedSage/
- Dataset SmolTalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
