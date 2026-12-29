# ysf-p4/qwen35-2b-react-merged

## Resumen

Qwen3.5-2B RE&CT Incident-Response Assistant es un ajuste fino del modelo base Qwen/Qwen3.5-2B orientado a respuesta defensiva a incidentes de seguridad. Lo desarrollan Fatima Zahra Eljazouly y Youssef Mahni bajo la organizacion KNIGHTEYE, y se publica en Hugging Face bajo el identificador `ysf-p4/qwen35-2b-react-merged`. El modelo cubre el marco RE&CT: identificadores de Response Actions (RAxxxx), las fases de Preparation, Identification, Containment, Eradication, Recovery y Lessons Learned, y la seleccion de playbooks.

El ajuste se realizo con LoRA (r=16, alpha=16) en precision bf16 sobre 9.968 ejemplos conversacionales derivados de la base de conocimiento RE&CT, con 2 epocas y 4.984 pasos de optimizador. El repositorio incluye pesos fusionados en safetensors de 16 bits, cuantizaciones GGUF Q4_K_M y Q8_0, un Modelfile para Ollama y un proyector de vision opcional.

Su relevancia es practica: ofrece un asistente especializado y de baja huella de memoria (las cuantizaciones GGUF ocupan aproximadamente 1,3 GB y 2,0 GB) que puede ejecutarse en portatiles para consultas de procedimiento defensivo, clasificacion de fases y seleccion de acciones de respuesta. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5); no se detalla en la model card |
| Parametros totales | 2B nominales segun el nombre del modelo; el recuento no esta verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos fusionados), GGUF Q4_K_M y Q8_0; proyector mmproj BF16 opcional |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5. Sobre esa base se aplico un ajuste fino con LoRA de rango 16 y alpha 16 en bf16, usando Unsloth y TRL SFT. Los pesos resultantes se fusionaron con la base para producir `model.safetensors` en 16 bits. La model card no detalla innovaciones de arquitectura propias del modelo base, como mecanismos de atencion o decodificacion.

El conjunto de entrenamiento consta de 9.968 ejemplos conversacionales generados a partir de la base de conocimiento RE&CT, en formato de Q&A tipo ticket, clasificacion de fases, seleccion de playbooks y gestion de consultas fuera de alcance. Se entrenaron 2 epocas (4.984 pasos de optimizador) en una NVIDIA RTX 4090 en SaladCloud, con checkpointing resistente a interrupciones (101 checkpoints verificados). No se menciona el uso de RLHF ni DPO, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles orientada a respuesta defensiva a incidentes.
- Identificacion de Response Actions por identificador RE&CT (RAxxxx).
- Clasificacion de incidentes en las fases del marco RE&CT (Preparation, Identification, Containment, Eradication, Recovery, Lessons Learned).
- Seleccion y descripcion de playbooks de respuesta.
- Gestion de consultas fuera de alcance (out-of-scope handling).
- Formato conversacional con plantilla de chat aplicable mediante `apply_chat_template`.
- Repositorio con proyector de vision opcional (`Qwen3.5-2B.BF16-mmproj.gguf`); el uso solo texto lo ignora.
- Soporte de despliegue via transformers, llama.cpp y Ollama (Modelfile incluido).

## Casos de uso

- Triage de incidentes: el modelo clasifica una descripcion de incidente en la fase RE&CT correspondiente, lo que permite enrutar el caso al equipo o al procedimiento adecuado.
- Consulta de Response Actions: dado un escenario (por ejemplo, verificacion de un correo de phishing sospechoso), devuelve el identificador RAxxxx y el procedimiento asociado.
- Seleccion de playbooks: a partir de la naturaleza del incidente, sugiere el playbook defensivo aplicable y resume sus pasos.
- Formacion y soporte a analistas: sirve como asistente de consulta para equipos SOC que necesitan recordar la taxonomia RE&CT y sus identificadores.
- Generacion de borradores de documentacion post-incidente: redacta resumenes estructurados por fases para informes de Lessons Learned.
- Despliegue local en portatil para analisis de incidentes: las cuantizaciones Q4_K_M (~1,3 GB) y Q8_0 (~2,0 GB) permiten ejecutar el modelo con Ollama en equipos sin GPU dedicada.
- Filtrado de consultas fuera de alcance: el modelo esta entrenado para reconocer peticiones que no pertenecen al dominio de respuesta defensiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: no disponible de forma explicita; segun el tamano nominal de 2.000 millones de parametros y 2 bytes por peso, serian aproximadamente 4 GB de pesos, mas el margen para KV cache y activaciones.
- VRAM para cuantizaciones GGUF: aproximadamente 1,3 GB para Q4_K_M y 2,0 GB para Q8_0, segun la model card.
- GPU recomendadas: no disponibles en la informacion; el entrenamiento se realizo en una NVIDIA RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con al menos 2-4 GB de VRAM libres para las versiones cuantizadas; la model card describe la version Q4_K_M como "laptop-friendly".
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (Modelfile incluido).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B RE&CT (este) | 2B nominales | no disponible | sin benchmarks publicados | MIT | Hugging Face (safetensors, GGUF, Modelfile) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas especializadas en respuesta a incidentes | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible con los datos proporcionados es frente al modelo base Qwen/Qwen3.5-2B, del que este ajuste deriva. La model card no aporta datos de rendimiento para contrastar con modelos de tamano o tarea equivalente.

## Limitaciones y advertencias

- La model card advierte explicitamente de que las salidas deben verificarse antes de actuar en entornos de produccion.
- El modelo solo esta entrenado y etiquetado para ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- No se han publicado evaluaciones cuantitativas; el riesgo de alucinacion en identificadores RAxxxx y procedimientos concretos no esta medido.
- La longitud de contexto no se indica, lo que impide planificar conversaciones o documentos largos con garantias.
- El conjunto de entrenamiento son 9.968 ejemplos derivados de una base de conocimiento; la cobertura de escenarios no documentados en RE&CT no esta evaluada.
- El recuento de parametros no esta verificado y el tamano del repositorio (16,9 GB) incluye multiples formatos y checkpoints, no solo los pesos fusionados.
- Licencia MIT, sin restricciones de uso comercial conocidas, pero sujeta a los terminos del modelo base Qwen/Qwen3.5-2B, que no se detallan en la informacion disponible.
- Repositorio nuevo (0 descargas, 0 likes), sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ysf-p4/qwen35-2b-react-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
