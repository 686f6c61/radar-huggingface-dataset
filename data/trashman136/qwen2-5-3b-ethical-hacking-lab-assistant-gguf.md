# trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-GGUF

## Resumen

El modelo `trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-GGUF` es un ajuste fino de Qwen2.5-3B-Instruct orientado a asistencia educativa en ciberseguridad y hacking etico. Lo desarrolla el usuario trashman136 como recurso para estudiantes de cursos de CompTIA Ethical Hacker Pro y laboratorios de Cengage, y se distribuye unicamente en formato GGUF para inferencia local en LM Studio, Ollama, KoboldCpp y llama.cpp.

Se trata de un modelo denso de 3.085.938.688 parametros (aproximadamente 3,09 mil millones), derivado del transformer decoder-only de Qwen2.5-3B-Instruct, con una ventana de contexto heredada del modelo base (32.768 tokens en la familia Qwen2.5, aunque la model card no lo explicita). Su proposito es ofrecer explicaciones breves y comandos de laboratorio en un entorno controlado, no sustituir la guia fisica del curso.

Es relevante por su tamano reducido, que permite ejecucion en portatiles de estudiantes con cuantizaciones de 4 bits de unos 2 GB, y por su caracter de ajuste fino de dominio muy especifico. El autor mantiene una version V2 con dataset limpiado, menor repeticion multi-turno y pesos de la epoca 2 seleccionados por validacion (`eval_loss = 0.8746`), lo que indica iteracion activa sobre el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 3.085.938.688 (aprox. 3,09 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | Q4_K_M (4 bits, ~2,0 GB), Q8_0 (8 bits, ~3,3 GB), f16 (16 bits, ~6,2 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repositorio de 11,4 GB con las tres cuantizaciones) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso con atencion causal estandar y mecanismos de RoPE para posiciones, que en su version original incorpora ajuste por instrucciones y preferencias. Sobre esa base, el autor aplico un ajuste fino supervisado (SFT) con un dataset propio de contenido de ciberseguridad y laboratorios de hacking etico, y publico los pesos fusionados en formato GGUF. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO adicionales.

La innovacion tecnica principal es la especializacion de dominio: el modelo incorpora un system prompt recomendado que lo orienta a dar una explicacion breve seguida de puntos clave o comandos de laboratorio, y a recordar al estudiante verificar los pasos contra su guia fisica. El entrenamiento e inferencia se realizaron en una NVIDIA Tesla M10 (4×8 GB VRAM). La version V2 corrige problemas de repeticion multi-turno y selecciona los pesos de la epoca 2 por `eval_loss`, lo que sugiere un proceso de validacion con conjunto de evaluacion separado.

## Capacidades

- Generacion de texto conversacional en el dominio de ciberseguridad y hacking etico.
- Explicacion de conceptos de redes y seguridad (por ejemplo, diferencia entre filtro de paquetes con estado y firewall proxy).
- Sugerencia de comandos y flags de herramientas de laboratorio (escaneo, enumeracion, pruebas de seguridad) en entornos autorizados.
- Respuestas estructuradas: explicacion breve primero, seguida de puntos clave o comandos.
- Recordatorios de verificacion contra la guia de laboratorio oficial.
- Soporte multi-turno conversacional (con problemas de repeticion reconocidos en la V1 y mitigados en la V2).
- Capacidades generales heredadas de Qwen2.5-3B-Instruct (generacion de texto, razonamiento basico, codigo), aunque el ajuste fino las puede haber desplazado hacia el dominio de seguridad.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.

## Casos de uso

- Asistencia a estudiantes de certificaciones: el modelo responde dudas sobre conceptos de CompTIA Ethical Hacker Pro con explicaciones breves y comandos de ejemplo, adecuado por su tamano reducido para ejecutarse en el portatil del estudiante con Q4_K_M (~2 GB).
- Repaso de laboratorios de Cengage: sirve para recordar la sintaxis de comandos y flags vistos en clase, con el recordatorio integrado de verificar contra la guia fisica, lo que reduce el riesgo de seguir instrucciones erroneas.
- Entrenamiento en entornos aislados: al ejecutarse localmente con llama.cpp u Ollama, permite practicar tecnicas de escaneo y enumeracion sin depender de servicios en la nube ni exponer datos del laboratorio.
- Apoyo a instructores: genera borradores de explicaciones y puntos clave para material de clase, que el instructor revisa y ajusta antes de publicar.
- Despliegue en aulas con hardware modesto: la cuantizacion Q4_K_M cabe en portatiles con 8 GB de RAM y sin GPU dedicada, lo que facilita su distribucion masiva entre alumnos.
- Integracion en asistentes de documentacion interna: mediante llama.cpp o endpoints compatibles, se puede conectar a un chatbot de soporte para preguntas frecuentes de seguridad en un entorno formativo controlado.
- Prototipado de pipelines de evaluacion: sirve como modelo de referencia para medir calidad de respuestas de dominio en tareas de seguridad educativa antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es `eval_loss = 0.8746` para la epoca 2 de la version V2, que no es comparable directamente con benchmarks estandar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ~2,0 GB; Q8_0 ~3,3 GB; f16 ~6,2 GB (cifras de tamano de archivo de la model card).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M (por ejemplo, GTX 1650, RTX 3050, RTX 4060); para Q8_0 se recomienda 6-8 GB de VRAM (RTX 3060, RTX 4060 Ti). Para f16, GPU de 8 GB o mas (RTX 3070/4070, A10, A100).
- Cabe en GPU consumer: si, en todas las cuantizaciones; Q4_K_M funciona incluso en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`), LM Studio, Ollama, KoboldCpp y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor entreno e hizo inferencia en una NVIDIA Tesla M10 (4×8 GB VRAM), hardware de gama baja que sugiere que el modelo es ligero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-GGUF | 3,09 B | no disponible | no disponible | GGUF | Ajuste fino de dominio educativo en seguridad |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 (segun familia Qwen2.5) | Apache 2.0 (segun Qwen) | safetensors, GGUF | Modelo base generalista, sin especializacion en seguridad |
| trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF | 3,09 B | no disponible | no disponible | GGUF | Version V2 del mismo autor con dataset limpiado y menor repeticion |

La comparativa con alternativas de otros autores en el nicho de ciberseguridad educativa no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia principal es la especializacion de dominio y el formato GGUF ya empaquetado; frente a la V2, la V1 presenta mayor repeticion multi-turno segun el propio autor.

## Limitaciones y advertencias

- El propio autor advierte que los modelos ajustados pueden equivocarse en flags de CLI, sintaxis o instrucciones de laboratorio de varios pasos; siempre hay que verificar contra la guia oficial.
- Uso restringido a entornos autorizados de aula y laboratorio; no debe emplearse para pruebas sobre sistemas sin permiso explicito.
- Problemas de repeticion multi-turno reconocidos en la V1, mitigados en la V2; para uso en produccion se recomienda la V2.
- Licencia no disponible: no se puede confirmar si permite uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no disponibles; se desconoce el rendimiento fuera del ingles, idioma probable del dataset de entrenamiento.
- Riesgo de alucinacion en comandos y procedimientos tecnicos, agravado por el tamano reducido del modelo (3 B) y la especializacion estrecha.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Longitud de contexto no confirmada en la model card; se hereda del modelo base pero no se garantiza su preservacion tras el ajuste fino.
- El repositorio tiene 0 likes y 1564 descargas, lo que indica validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-GGUF
- Modelo fusionado (pesos originales): https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab
- Version V2 GGUF: https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF
- Adaptador LoRA (incluye carpeta `v2/`): https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora/tree/main/v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
