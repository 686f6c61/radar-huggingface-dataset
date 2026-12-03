# vandffdd/zhujian-1.7b

## Resumen

ZhuJian-1.7B (朱笺) es un modelo de lenguaje de 1.720.574.976 parámetros derivado de Qwen3-1.7B mediante un proceso de preentrenamiento continuado y ajuste por instrucciones con LoRA. Lo desarrolla el usuario independiente vandffdd y está especializado en dos tareas concretas en chino: la redacción de documentos oficiales del ámbito administrativo chino (informes de gobierno, circulares, planes de trabajo) y la respuesta a preguntas sobre el temario político de la educación secundaria china (asignaturas de moral y derecho, pensamiento político, exámenes de acceso a bachillerato y universidad).

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B, conserva su ventana de contexto de 40.960 tokens y hereda la licencia Apache-2.0. Su relevancia radica en el nicho: un modelo pequeño que cabe en un portátil con 16 GB de RAM en cuantización GGUF Q4_K_M (aproximadamente 1,1 GB) y que alcanza entre 15 y 20 tokens por segundo en CPU, lo que lo hace desplegable en entornos con recursos muy limitados o sin GPU.

La especialización se apoya en un corpus de preentrenamiento continuado de 17,41 millones de caracteres chinos que cubre informes del Consejo de Estado desde 1954 hasta 2025, boletines oficiales, informes provinciales de 2024 y 2025, materiales didácticos y exámenes reales, más un conjunto de ajuste supervisado de 8.863 ejemplos. Es, por tanto, un modelo de dominio muy acotado, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 1,1 GB); pesos completos en safetensors |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1,7 mil millones de parámetros que hereda la arquitectura de Qwen3-1.7B, incluido su modo de razonamiento con etiquetas think, que el autor recomienda desactivar mediante la directiva `/no_think` en el mensaje de sistema para obtener directamente el texto del documento. El entrenamiento se realizó en dos fases con LLaMA-Factory: un preentrenamiento continuado con LoRA de rango 64 sobre un corpus de 17,41 millones de caracteres, y un ajuste por instrucciones con LoRA de rango 32 sobre 8.863 ejemplos.

El corpus de preentrenamiento continuado combina los informes anuales del Consejo de Estado chino desde 1954 hasta 2025, boletines y documentos departamentales, los informes de gobierno de las 31 provincias de 2024 y 2025, artículos teóricos, los manuales escolares de moral y derecho y de pensamiento político de los cursos 7 a 12, exámenes reales de acceso a bachillerato y universidad y resúmenes de actualidad política. Aproximadamente 2,34 millones de caracteres de datos generales se incluyen como repetición para mitigar el olvido catastrófico. El conjunto de ajuste supervisado incluye redacción completa y por secciones de documentos oficiales, preguntas sobre el temario y los manuales, resolución de exámenes completos y datos de lógica y sentido común de fuentes públicas como COIG-CQIA. No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Generación de texto en chino con registro administrativo y formal, orientado a documentos oficiales.
- Redacción completa o por secciones de informes, circulares, notificaciones y planes de trabajo.
- Respuesta a preguntas del temario político de secundaria y bachillerato chino, incluida la resolución de exámenes completos.
- Razonamiento básico y respuesta a preguntas de sentido común, apoyado en los datos de repetición general.
- Modo de razonamiento heredado de Qwen3 con etiquetas think, desactivable mediante la directiva `/no_think`.
- Conversación multi-turno mediante plantilla de chat de Qwen3.
- Soporte de tool calling y function calling: no disponible (no se documenta en la model card).
- Capacidades de agente y razonamiento multi-paso: no disponible (no se documenta).
- Multilingüismo: únicamente chino; no se declara soporte de otros idiomas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Redacción de borradores de documentos administrativos: el modelo puede generar la estructura y el texto de una circular, notificación o plan de trabajo a partir de un título y una indicación breve, aprovechando su entrenamiento sobre informes y boletines oficiales reales.
- Apoyo a la redacción de informes anuales de gobierno: dado el corpus de informes del Consejo de Estado y de las 31 provincias, puede producir secciones con el registro y la estructura habituales de este tipo de documento, siempre con revisión humana posterior.
- Preparación de oposiciones y exámenes de acceso: resolución de preguntas del temario político y de los manuales de moral y derecho y pensamiento político, útil como herramienta de estudio o de autoevaluación.
- Generación de material didáctico de apoyo: redacción de resúmenes, preguntas de repaso y explicaciones de conceptos del temario político para uso docente interno.
- Asistente local sin conexión en equipos modestos: al ejecutarse en CPU con llama.cpp a 15-20 tokens por segundo con 16 GB de RAM, puede desplegarse en portátiles de oficina o entornos aislados donde no hay GPU ni acceso a servicios en la nube.
- Prototipado y evaluación de ajuste fino: sirve como ejemplo reproducible de preentrenamiento continuado más LoRA sobre Qwen3-1.7B para equipos que quieran replicar la metodología en otros dominios documentales.
- Clasificación y reescritura de texto administrativo: normalización de estilo y registro de borradores existentes para acercarlos al formato de documento oficial, con verificación humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la sección de ejemplos comparativos entre el modelo ajustado y la base está pendiente de completar, y no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones específicas de redacción administrativa o del temario político.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,72 mil millones de parámetros, los pesos completos en fp16 ocupan aproximadamente 3,4 GB y en Q4_K_M alrededor de 1,1 GB.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con 8 GB o más de VRAM puede alojar los pesos completos en fp16, y con 4-6 GB en cuantizaciones de 4 bits.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU.
- Despliegue: llama.cpp (recomendado por el autor, con `llama-server` y la opción `--jinja`), transformers con `AutoModelForCausalLM`, y por compatibilidad de formato GGUF, Ollama y otros runners basados en llama.cpp. Compatible con endpoints según los tags del repositorio.
- Latencia y throughput: el autor reporta 15-20 tokens por segundo en CPU con llama.cpp y cuantización Q4_K_M. No se documentan cifras en GPU.
- Memoria del sistema: el autor indica que funciona en un portátil con 16 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Especializacion |
|---|---|---|---|---|---|
| ZhuJian-1.7B | 1,72 B | 40.960 | zh | Apache-2.0 | Documentos oficiales chinos y temario político |
| Qwen3-1.7B (base) | 1,72 B | 40.960 | multilingue | Apache-2.0 | Proposito general, razonamiento y codigo |
| Qwen3-0.6B | 0,6 B | 32.768 (no confirmado en la informacion disponible) | multilingue | Apache-2.0 | Proposito general en dispositivo |

La comparación directa con el modelo base Qwen3-1.7B es la más pertinente: ZhuJian conserva arquitectura, contexto y licencia, y difiere únicamente en el ajuste de dominio, por lo que la elección entre ambos depende de si se necesita redacción administrativa en chino o capacidades generalistas. No se dispone de datos de benchmarks que permitan cuantificar la mejora frente a la base ni frente a otros modelos especializados en documentos oficiales chinos.

## Limitaciones y advertencias

- Con 1,7 mil millones de parámetros, el razonamiento complejo y el manejo de documentos largos es inferior al de modelos de mayor tamaño; el autor advierte que las salidas pueden requerir verificación humana.
- Las salidas sobre documentos y políticas no constituyen opinión oficial ni documento legal; el usuario debe revisarlas y asume la responsabilidad de su uso.
- El contenido del temario político puede quedar desactualizado: el corpus de entrenamiento llega hasta 2026 según la model card.
- Riesgo de alucinación en la generación de documentos y en la resolución de exámenes; no se documentan evaluaciones de fidelidad factual.
- El modelo solo soporta chino; no se declara ni se garantiza el rendimiento en otros idiomas.
- El autor prohíbe explícitamente presentar las salidas como documentos gubernamentales reales.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías y no se documentan sesgos específicos más allá de los derivados del corpus oficial chino, que puede incorporar la perspectiva institucional de las fuentes.
- No se documenta soporte de tool calling ni de flujos de agente, por lo que no es adecuado para pipelines que dependan de esas capacidades.
- El repositorio tiene 559 descargas y 0 likes en el momento de la consulta, y la model card carece de evaluación comparativa publicada, lo que limita la validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vandffdd/zhujian-1.7b
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de Qwen: https://github.com/QwenLM
- Framework de entrenamiento LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- llama.cpp (cuantización GGUF e inferencia): https://github.com/ggml-org/llama.cpp
