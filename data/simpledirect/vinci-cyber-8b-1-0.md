# simpledirect/Vinci-Cyber-8B-1.0

## Resumen

Vinci-Cyber-8B-1.0 es un ajuste fino de tipo LoRA (DoRA/rsLoRA) sobre IBM Granite 4.1 8B, desarrollado por SimpleDirect, un laboratorio de IA canadiense. Su especialización se centra en seguridad defensiva aplicada a infraestructura como código (IaC): el modelo recibe un hallazgo de un escáner de seguridad junto con la configuración que lo provocó y propone la edición mínima que resuelve el hallazgo sin alterar el resto del recurso. Está diseñado explícitamente para tres comportamientos: proponer reparaciones, dejar intactas las configuraciones ya correctas y recuperarse de intentos fallidos.

El modelo cuenta con 8.380.551.168 parámetros en formato safetensors y se distribuye bajo licencia Apache-2.0, lo que permite autoalojamiento, evaluación y adaptación sin depender de una API alojada. Su relevancia radica en que aborda un problema concreto del sector: los asistentes genéricos tienden a "hacer desaparecer" los hallazgos de seguridad mediante atajos (borrar el recurso, poner `count = 0`, ampliar políticas), mientras que este modelo está entrenado para evitarlos y para declinar cambios cuando no son necesarios.

La model card es inusualmente transparente sobre sus límites: los ejemplos mostrados no constituyen mediciones, las métricas publicadas son mixtas y el modelo puede extenderse más allá de lo pedido hasta agotar el límite de tokens. Es un modelo de nicho, pensado para flujos de trabajo defensivos con revisión humana, no para modificar infraestructura de producción de forma desatendida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: IBM Granite 4.1 8B), ajuste fino con LoRA/DoRA/rsLoRA |
| Parametros totales | 8.380.551.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de IBM Granite 4.1 8B, un transformer decoder-only de 8B parámetros, y se especializa mediante un ajuste fino con técnicas LoRA, DoRA y rsLoRA (según las etiquetas de la model card). No se trata de un modelo preentrenado desde cero: SimpleDirect desarrolló la especialización sobre una base abierta explícitamente acreditada. El repositorio ocupa 16,8 GB y contiene pesos en safetensors compatibles con la librería transformers.

El corpus de entrenamiento se organiza en torno a tres comportamientos de infraestructura como código: proponer reparaciones mínimas ante hallazgos de escáneres, mantener sin cambios las configuraciones correctas y recuperarse de intentos de reparación fallidos. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO; tampoco detalla hiperparámetros del ajuste. La instrucción de sistema utilizada en los ejemplos ("eres un asistente de seguridad defensiva; propone una corrección mínima o indica que no se necesita cambio") es la que habilita el comportamiento de declinar ediciones.

## Capacidades

- Generación de texto conversacional orientada a tareas de seguridad defensiva.
- Reparación de configuraciones de infraestructura como código (Terraform y otros formatos de IaC) a partir de hallazgos de escáneres como Checkov (identificadores CKV_AWS_*).
- Edición mínima: modifica únicamente los atributos necesarios y no elimina recursos ni amplía políticas para silenciar hallazgos.
- Detección de configuraciones ya correctas: responde "no se necesita cambio" cuando el recurso no presenta el problema reportado.
- Recuperación tras intentos fallidos de reparación (comportamiento entrenado explícitamente).
- Razonamiento sobre código de aplicación fuera de su especialidad: en el ejemplo de la model card identificó una inyección SQL por concatenación de cadenas y propuso una consulta parametrizada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Revisión de pull requests de Terraform en CI/CD: integrar el modelo como paso previo a la fusión para que, dado el hallazgo de Checkov y el bloque afectado, proponga el parche mínimo; un revisor humano valida el diff antes de aplicarlo.
- Triaje de hallazgos de escáneres de seguridad: procesar en lote los resultados de herramientas como Checkov o tfsec y generar borradores de corrección por hallazgo, reduciendo el trabajo manual de clasificación y priorización.
- Autoalojamiento en entornos regulados: al publicarse con pesos abiertos y Apache-2.0, puede desplegarse en infraestructura propia sin enviar configuraciones sensibles a una API externa, requisito habitual en banca, sanidad o sector público.
- Formación de equipos de infraestructura: usar sus propuestas como material didáctico para explicar por qué una edición concreta resuelve un hallazgo y por qué los atajos (borrar el recurso, `count = 0`) no son aceptables.
- Evaluación comparativa de asistentes de remediación: servir como referencia open-weight frente a modelos propietarios en paneles internos de casos de seguridad, con la ventaja de poder inspeccionar los pesos y el comportamiento.
- Detección temprana de configuraciones correctas: en pipelines que generan falsos positivos, el modelo puede filtrar recursos que ya cumplen la política, evitando cambios innecesarios en infraestructura estable.
- Asistencia en auditorías de cumplimiento (por ejemplo, DORA, según las etiquetas del modelo): generar justificaciones de por qué una configuración satisface o no un control, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las mediciones internas son "más mixtas" que los ejemplos ilustrativos, pero no incluye tablas con cifras de MMLU, HumanEval, GSM8K ni métricas específicas de remediación de IaC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 8,38B parámetros, en FP16 se requieren aproximadamente 16,8 GB de pesos más memoria para el contexto y el runtime.
- Cuantizaciones: la model card no publica versiones GGUF ni cuantizadas; sería necesario generarlas a partir de los safetensors.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un modelo de 8B en FP16 encaja en GPU profesionales (A100 40 GB, H100, L40S) y, con cuantización a 8 bits o 4 bits, en GPU de consumo con 12-24 GB de VRAM (RTX 3090, RTX 4090).
- ¿Cabe en GPU de consumo? Sí, previsiblemente con cuantización; sin datos oficiales de VRAM mínima.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama requerirían conversión o verificación de compatibilidad, no confirmada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vinci-Cyber-8B-1.0 | 8,38B | no disponible | Seguridad defensiva / IaC | Apache-2.0 | Pesos abiertos en Hugging Face |
| IBM Granite 4.1 8B (base) | 8B | no disponible | Propósito general | no disponible en la informacion proporcionada | Pesos abiertos en Hugging Face |
| Alternativas de seguridad especializadas de 7-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con modelos de la misma categoría no está disponible en la información proporcionada. El referente directo es su modelo base, IBM Granite 4.1 8B, del que hereda arquitectura y tamaño; Vinci añade la especialización en remediación de IaC mediante ajuste fino.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de un modelo base de propósito general, puede heredar sesgos de este.
- Riesgo de alucinación: la model card no cuantifica la tasa de error; los ejemplos mostrados no son mediciones y el autor advierte que las métricas internas son mixtas.
- Verborrea: en el ejemplo de código Python, el modelo siguió generando variantes más allá de la respuesta hasta agotar el límite de 320 tokens, truncándose a mitad de palabra. Requiere control de longitud de salida.
- Alcance limitado: está entrenado para seguridad defensiva de infraestructura; su rendimiento en código de aplicación u otros dominios no está validado.
- Contexto e idiomas: no se especifican la ventana de contexto ni los idiomas soportados, lo que dificulta planificar su uso en conversaciones largas o entornos multilingües.
- Uso en producción: el propio autor indica que está pensado para flujos con revisión humana, no para cambios desatendidos en infraestructura de producción.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base IBM Granite 4.1 8B, cuyos términos no se detallan en la información disponible.
- Madurez: 153 descargas y 0 likes en el momento de la consulta; ecosistema y validación externa muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simpledirect/Vinci-Cyber-8B-1.0
- Modelo base IBM Granite 4.1 8B: https://huggingface.co/ibm-granite/granite-4.1-8b
- SimpleDirect (organización en Hugging Face): https://huggingface.co/simpledirect
- Checkov (escáner de IaC referenciado en los ejemplos): https://www.checkov.io/
- Documentación de IBM Granite: https://www.ibm.com/granite
