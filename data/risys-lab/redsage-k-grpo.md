# RISys-Lab/RedSage-K-GRPO

## Resumen

RedSage-K-GRPO es un modelo de lenguaje de 8.190 millones de parametros desarrollado por RISys-Lab (Khalifa University) orientado a ciberseguridad, concretamente a la traduccion de peticiones en lenguaje natural a comandos de Kali Linux y Linux. Se construye mediante un ajuste fino con Group Relative Policy Optimization (GRPO) sobre RedSage-Qwen3-8B-Ins, sin pasar por una etapa previa de SFT sobre el benchmark objetivo. La arquitectura subyacente es Qwen3ForCausalLM con 36 capas, y el modelo se distribuye en safetensors BF16 con pesos LoRA fusionados.

Su relevancia radica en el enfoque de entrenamiento: utiliza recompensas verificables sin ejecucion (runtime-free verifiable rewards) calculadas a partir de la estructura del comando generado, lo que permite optimizar la seleccion de herramienta, los argumentos posicionales y opcionales y la coincidencia exacta sin necesidad de lanzar comandos en un entorno real. El modelo se evalua en KaliBench, un benchmark de 8.504 pares verificados de consulta-comando que cubre 1.642 sub-herramientas y 23 dimensiones de capacidad.

El modelo esta disenado para un unico idioma (ingles) y produce una salida estructurada con etiquetas think para el razonamiento seguida de una etiqueta output con el comando final. Su licencia Apache 2.0 facilita la integracion en herramientas de seguridad y automatizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM, 36 capas |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA fusionada, BF16) |

## Arquitectura y entrenamiento

El modelo parte de RedSage-Qwen3-8B-Ins, un modelo base de la familia Qwen3 con arquitectura transformer causal (Qwen3ForCausalLM) de 36 capas y 8.190.735.360 parametros. Sobre el se aplica un ajuste fino con LoRA (rank 64, alpha 128, dropout 0) dirigido a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, y posteriormente se fusionan los pesos en BF16.

El entrenamiento utiliza GRPO con recompensas verificables sin ejecucion sobre KaliBench. KaliBench contiene 8.504 pares verificados de consulta-comando que abarcan 1.642 sub-herramientas y 23 dimensiones de capacidad. Se emplean 3.504 pares de entrenamiento, cada uno presentado en tres modos (unrestricted, restricted y hinted), lo que da 10.512 prompts; los 5.000 pares restantes forman el split de test. Las recompensas cubren el formato de salida, la seleccion de herramienta, la F1 de argumentos opcionales, la F1 de argumentos posicionales y la coincidencia exacta del comando, calculadas a partir de la estructura del comando sin ejecutarlo.

Los hiperparametros reportados en el apendice G.2 son: 2 epocas, tamano de batch efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), optimizador AdamW de 8 bits con learning rate 5e-6, schedule lineal con 10% de warmup y weight decay 1e-3, precision BF16 con gradient checkpointing activado, 8 generaciones por prompt con batch de generacion 32, longitud maxima de prompt 5.549 tokens y de completado 6.739 tokens, GRPO estilo BNPO con clipping 0.2 y coeficiente KL 0.001, y escalado de recompensa basado en grupo. El entrenamiento se ejecuto en una NVIDIA H200 (141 GB) durante aproximadamente 28 horas. Los prompts solicitan razonamiento en etiquetas think antes del comando final.

## Capacidades

- Generacion de comandos de Kali Linux y Linux a partir de peticiones en lenguaje natural.
- Razonamiento explicito previo a la respuesta mediante etiquetas think, seguido de la emision del comando en etiquetas output.
- Seleccion de herramienta (tool use) y construccion de argumentos posicionales y opcionales.
- Funcionamiento en tres modos de entrada: unrestricted (solo consulta), restricted (consulta y herramientas candidatas) y hinted (consulta, herramienta objetivo y documentacion de uso).
- Soporte de conversacion multi-turno segun los tags del modelo (conversational).
- Capacidades de ciberseguridad orientadas a operaciones ofensivas y defensivas sobre el ecosistema Kali.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se dispone de informacion sobre capacidades de vision, audio, matematicas generales o codigo fuera del dominio de comandos.

## Casos de uso

- Asistentes de terminal para analistas de seguridad: el modelo traduce una peticion como "escanea los puertos abiertos de la maquina objetivo" a un comando concreto de Kali, con el razonamiento intermedio visible en etiquetas think para auditar la decision.
- Automatizacion de playbooks de pentesting: integrado en un orquestador que recibe una descripcion de tarea y devuelve el comando y la herramienta adecuada, reduciendo la necesidad de consultar manuales por cada sub-herramienta.
- Generacion asistida de documentacion operativa: a partir de un comando o de una peticion, el modelo puede producir la invocacion correcta con argumentos opcionales, util para construir guias internas de uso de herramientas de Kali.
- Formacion y laboratorios de ciberseguridad: el modo hinted, que aporta documentacion de uso, permite generar ejercicios guiados donde el alumno debe completar o interpretar comandos.
- Validacion de pipelines de seguridad: el modelo puede actuar como generador de comandos candidatos en pruebas de regresion de herramientas, comparando la salida con comandos de referencia del benchmark.
- Enrutado de herramientas en agentes: gracias a la seleccion de herramienta (tool accuracy del 93,3% en modo restricted y 93,1% en hinted), puede usarse como primer paso de un agente que decide que sub-herramienta invocar antes de delegar la ejecucion.
- Soporte a operaciones de respuesta a incidentes: traduccion rapida de solicitudes de diagnostico (por ejemplo, inspeccion de conexiones o procesos) a comandos de Linux, con el razonamiento explicito para revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en KaliBench (split test), con la metrica de exactitud de comando, exactitud de herramienta y F1 de argumentos:

| Metrica | Unrestricted | Restricted | Hinted |
|---|---|---|---|
| Exact command match (%) | 28,1 | 33,0 | 66,7 |
| Tool accuracy (%) | 76,5 | 93,3 | 93,1 |
| Optional-argument F1 (%) | 51,7 | 53,7 | 84,8 |
| Positional-argument F1 (%) | 73,9 | 77,0 | 88,4 |
| Total Score (%) | 67,4 | 74,6 | 88,8 |

Los resultados muestran que el modelo identifica correctamente la herramienta en la mayoria de los casos cuando se le proporcionan candidatas (restricted) o la herramienta objetivo con documentacion (hinted), mientras que la coincidencia exacta del comando completo es mas exigente en los modos sin pistas. No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia por tamano, un modelo de 8,19 B en BF16 requiere aproximadamente 16,4 GB solo para pesos, mas el overhead de KV cache y activaciones; en cuantizacion de 8 bits rondaria los 8-9 GB y en 4 bits los 4-5 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA H200 (141 GB). Para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no confirmado; por tamano, en BF16 no cabe en tarjetas de 24 GB sin cuantizacion, y en cuantizaciones de 4-8 bits podria caber en RTX 3090/4090, pero no hay datos oficiales.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explicita.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de la misma categoria. El modelo base declarado es RedSage-Qwen3-8B-Ins, sobre el que se aplica el ajuste GRPO, pero no se aportan metricas de ese modelo base ni de alternativas para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RedSage-K-GRPO | ~8,19 B | no disponible | Apache 2.0 | Hugging Face (RISys-Lab) |
| RedSage-Qwen3-8B-Ins (base) | no disponible | no disponible | no disponible | Hugging Face (RISys-Lab) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta ingles; las peticiones en otros idiomas no estan cubiertas oficialmente.
- La coincidencia exacta de comando es baja en los modos sin pistas (28,1% unrestricted, 33,0% restricted), por lo que no debe asumirse que el comando generado sea identico al de referencia sin revision.
- El modelo esta especializado en comandos de Kali/Linux; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en nombres de herramientas, opciones o argumentos, especialmente en modos unrestricted y restricted donde la F1 de argumentos opcionales es del 51,7% y 53,7% respectivamente.
- Las recompensas de entrenamiento se calculan sin ejecutar comandos, por lo que el modelo no ha sido optimizado contra el comportamiento real de las herramientas ni contra efectos secundarios de su ejecucion.
- Uso en produccion: los comandos generados deben validarse antes de ejecutarse, dado el potencial impacto de comandos de ciberseguridad mal formados o peligrosos.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales ni clausulas de uso responsable en la informacion disponible.
- No se dispone de informacion sobre sesgos, longitud de contexto efectiva ni comportamiento en conversaciones largas.
- El numero de descargas (34) y likes (1) indica una adopcion muy limitada en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/RedSage-K-GRPO
- Modelo base: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins
- Organizacion RISys-Lab en Hugging Face: https://huggingface.co/RISys-Lab
- Coleccion KaliBench (datasets y modelos): https://huggingface.co/collections/RISys-Lab/kalibench-datasets-and-models
- Paper en arXiv: https://arxiv.org/abs/2610.02206
- Pagina del proyecto KaliBench: https://risys-lab.github.io/KaliBench/
- Codigo en GitHub: https://github.com/RISys-Lab/KaliBench
- Dataset KaliBench: dataset:RISys-Lab/KaliBench (referenciado en los tags del modelo)
