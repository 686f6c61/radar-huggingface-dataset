# RefalMachine/Qwen3-4B-RuLegal-Instruct

## Resumen

Qwen3-4B-RuLegal-Instruct es un ajuste fino del modelo Qwen3-4B-Instruct de Alibaba orientado a tareas juridicas en ruso. Lo desarrolla RefalMachine y se distribuye en Hugging Face bajo el identificador `RefalMachine/Qwen3-4B-RuLegal-Instruct`. El objetivo es mejorar el rendimiento en tareas de derecho ruso sin degradar las capacidades generales del modelo base, manteniendo intacta la tokenizacion original.

El modelo parte de la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parametros totales (aproximadamente 4 mil millones). El entrenamiento combina un preentrenamiento continuado sobre unos 4,17 millones de documentos web de tematica juridica extraidos de la parte rusa de FineWeb2, seguido de un ajuste supervisado (SFT) con 50.000 pares sinteticos juridicos y 50.000 pares generales del corpus `ruadapt_instruct_2507`.

La relevancia del modelo radica en su enfoque metodologico: en lugar de un SFT directo sobre el Instruct, los autores transfieren primero el conocimiento juridico al modelo base mediante LoRA en las capas MLP y despues trasladan esa actualizacion al Instruct. Segun la model card, esto eleva la puntuacion media en tareas juridicas de 63,9 a 66,4 sin perdida apreciable en tareas generales (53,6 frente a 53,5 del original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-4B, un transformer denso con atencion por cabezas y las innovaciones propias de la familia Qwen3. El proceso de adaptacion consta de tres fases. Primero, un preentrenamiento continuado sobre unos 4,17 millones de documentos web juridicos en ruso seleccionados de FineWeb2, aplicando LoRA en las capas MLP con rango y alfa de 128, contexto de 4096 tokens y 3 epocas. Segundo, la actualizacion MLP aprendida se transfiere al modelo Qwen3-4B-Instruct. Tercero, se realiza un SFT con LoRA sobre las capas de atencion y MLP durante 3 epocas con tasa de aprendizaje de 3 x 10^-4, usando 50.000 pares sinteticos de tipo instruccion-respuesta juridicos generados a partir de los documentos de FineWeb2 y 50.000 pares generales de `ruadapt_instruct_2507`.

La innovacion principal es la separacion entre la inyeccion de conocimiento de dominio (preentrenamiento con LoRA en MLP) y el alineamiento instruccional (SFT con LoRA en atencion y MLP), evitando la sustitucion de la tokenizacion y preservando las capacidades generales del modelo base. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y respuestas conversacionales en ruso, con enfasis en dominio juridico.
- Razonamiento sobre textos legales, incluyendo tareas de tipo closed (sin texto de la norma en el prompt) y grounded (con el texto de la norma incluido).
- Resolucion de preguntas de opcion multiple (MCQ) sobre derecho ruso.
- Capacidades generales heredadas de Qwen3-4B-Instruct, mantenidas segun la evaluacion en tareas generales.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: limitadas al ruso segun la etiqueta de idioma declarada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia juridica en ruso: el modelo puede responder consultas sobre normativa rusa y razonar sobre textos legales, aprovechando el preentrenamiento sobre 4,17 millones de documentos juridicos de FineWeb2.
- Analisis de documentos legales con contexto incluido: en tareas grounded, donde el texto de la norma se incorpora al prompt, el modelo alcanza puntuaciones de 87,8 en LegalBench-RU, lo que lo hace adecuado para resumir o interpretar contratos y sentencias.
- Clasificacion y respuesta a preguntas de opcion multiple en entornos de evaluacion o formacion juridica, con un rendimiento de 73,6 en LawMC en modo 5-shot.
- Generacion de borradores de escritos y respuestas administrativas en ruso, apoyandose en el SFT con 50.000 pares juridicos sinteticos.
- Sistemas de soporte a profesionales del derecho que necesiten un modelo ligero de 4 mil millones de parametros desplegable en infraestructura modesta.
- Investigacion academica sobre adaptacion de dominio en LLM: el modelo sirve como referencia reproducible del metodo descrito en el paper asociado, con experimentos en LLMTF.
- Filtrado y enriquecimiento de corpus juridicos: el modelo puede emplearse para etiquetar o resumir documentos legales en ruso en pipelines de procesamiento de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con LLMTF. La puntuacion juridica es la media de 14 configuraciones LLMTF-legal y la general la media de 36 configuraciones LLMTF para modelos instructivos.

| Modelo | Tareas juridicas | Tareas generales |
|---|---:|---:|
| Qwen3-4B-Instruct original | 63,9 | 53,5 |
| SFT directo sobre el Instruct original | 64,7 | 54,2 |
| Qwen3-4B-RuLegal-Instruct | 66,4 | 53,6 |

Desglose por tarea juridica:

| Tarea | Original 0-shot | Final 0-shot | Original 5-shot | Final 5-shot |
|---|---:|---:|---:|---:|
| LegalBench-RU closed | 47,3 | 54,2 | 53,5 | 57,8 |
| LegalBench-RU grounded | 87,3 | 87,8 | 88,8 | 89,8 |
| RuLaw-ProofBench closed | 44,9 | 46,7 | 44,1 | 51,3 |
| RuLaw-ProofBench grounded | 64,2 | 67,7 | 66,8 | 68,9 |
| RuLaw-ProofBench MCQ closed | 58,4 | 57,4 | 61,1 | 65,4 |
| RuLaw-ProofBench MCQ grounded | 67,3 | 66,6 | 72,9 | 73,5 |
| LawMC | 67,8 | 69,0 | 70,3 | 73,6 |

El mayor incremento es de 7,2 puntos en RuLaw-ProofBench en modo closed con 5-shot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo denso de 4 mil millones de parametros en safetensors (8,1 GB de repositorio) se requiere al menos el peso completo en FP16/BF16 (unos 8 GB) mas overhead de activaciones y cache KV.
- GPU recomendadas: no especificadas en la informacion proporcionada. Por tamano, cabria en GPU de consumo como RTX 3090 o RTX 4090 en precision reducida o cuantizacion.
- Cabe en GPU de consumo: previsiblemente si, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3-4B-RuLegal-Instruct | 4.022.468.096 | no disponible | no disponible | Juridico en ruso |
| Qwen3-4B-Instruct | no disponible | no disponible | no disponible | Generalista multilingue |
| SFT directo sobre Qwen3-4B-Instruct | no disponible | no disponible | no disponible | Juridico en ruso (linea base) |

La comparativa se limita a las variantes reportadas en la model card. No se dispone de datos de otros modelos juridicos en ruso en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse sobre documentos web de FineWeb2, puede heredar sesgos del corpus.
- Riesgo de alucinacion: no evaluado explicitamente en la informacion disponible; el uso en contextos juridicos reales requiere verificacion humana.
- Limitaciones de contexto o idioma: el idioma declarado es unicamente ruso; el entrenamiento uso contexto de 4096 tokens, aunque la ventana maxima del modelo base no se especifica.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion externa; los resultados se basan en la evaluacion propia de los autores con LLMTF.
- El modelo no sustituye asesoramiento juridico profesional y sus salidas deben tratarse como borradores.

## Enlaces

- Hugging Face: https://huggingface.co/RefalMachine/Qwen3-4B-RuLegal-Instruct
- Paper asociado: *Adapting Large Language Models to Russian Law* (referenciado como `./paper.pdf` en la model card, sin URL directa disponible)
- Repositorio de evaluacion LLMTF: https://github.com/RefalMachine/llmtf_open
