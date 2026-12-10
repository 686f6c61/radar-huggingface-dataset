# patronus-studio/wolf-defender-prompt-injection-edge

## Resumen

Wolf Defender Edge es un modelo de clasificacion de texto disenado especificamente para detectar prompt injection (directa e indirecta) y jailbreaks en despliegues de LLM y agentes de IA. Lo desarrolla Patronus Studio y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones. Con aproximadamente 80 millones de parametros, 16 capas de transformer y un vocabulario de 128.000 tokens, esta pensado para ejecutarse en hardware modesto, incluido CPU, sin necesidad de GPU dedicada.

El modelo se posiciona como una capa de seguridad (guardrail) que filtra mensajes de usuario, documentos recuperados en pipelines RAG y salidas de herramientas antes de que lleguen al LLM principal. Su relevancia actual radica en el auge de los agentes autonomos que consumen contenido no confiable, donde los ataques de inyeccion de instrucciones representan un vector de riesgo critico. La version Edge prioriza eficiencia computacional frente a la variante Small de la que deriva.

La arquitectura se basa en ModernBERT (etiquetada como mmbert en los tags), con soporte para clasificacion binaria de secuencias y disponibilidad en formatos Transformers y ONNX cuantizado. Los idiomas declarados oficialmente son ingles y aleman, aunque el entrenamiento incorpora datasets multilingues que incluyen contenido en chino, ruso y malayo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), 16 capas |
| Parametros totales | 79.984.130 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (disponible en el repo) |
| Idiomas soportados | aleman, ingles (entrenamiento con datos multilingues adicionales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Vocabulario | 128.000 tokens |
| Tarea | clasificacion de secuencias binaria (text-classification) |
| Tamano del repo | 3,6 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ModernBERT, un encoder transformer optimizado para eficiencia en inferencia, con 16 capas y un vocabulario de 128.000 tokens. La salida es una clasificacion binaria que distingue entre contenido benigno y contenido malicioso (prompt injection o jailbreak). Deriva del modelo base `patronus-studio/wolf-defender-prompt-injection-small`, sobre el que se aplico un proceso de compresion y optimizacion para despliegue en el borde (edge).

El entrenamiento utiliza una composicion amplia de datasets que cubren multiples vectores de ataque: inyeccion directa e indirecta, jailbreaks, ataques de ingenieria social contra agentes, inyeccion en contenido RAG, prompts multilingues y datos de conversacion general (ultrachat, open-instruct) como ejemplos negativos. Entre las fuentes destacan `deepset/prompt-injections`, `Lakera/mosscap_prompt_injection`, `allenai/wildjailbreak`, `microsoft/llmail-inject-challenge`, `jackhhao/jailbreak-classification` y `imoxto/prompt_injection_cleaned_dataset-v2`, junto con datasets en chino, ruso y malayo. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO (no procede en un clasificador, pero no se detalla el proceso de ajuste).

## Capacidades

- Deteccion de prompt injection directa: identifica instrucciones maliciosas insertadas por el usuario para secuestrar el comportamiento del LLM.
- Deteccion de prompt injection indirecta: analiza contenido externo (documentos RAG, salidas de herramientas, correos) que puede contener instrucciones ocultas.
- Deteccion de jailbreaks: reconoce intentos de evadir las politicas de seguridad del modelo objetivo.
- Clasificacion binaria de secuencias con salida de probabilidad para umbral configurable.
- Soporte multilingue en ingles y aleman declarado oficialmente, con capacidad adicional derivada de datos de entrenamiento en otros idiomas.
- Integracion con frameworks de guardrails: LLM Guard, Apache Camel, TrustyAI, AI-Parrot, Delphi Security xaIDR, entre otros.
- Inferencia en CPU y en dispositivos de borde mediante ONNX Runtime.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.

## Casos de uso

- Filtrado de entrada en chatbots: el modelo se coloca como preprocesador de cada mensaje de usuario antes de enviarlo al LLM principal, bloqueando instrucciones maliciosas con una latencia minima gracias a sus 80M de parametros.
- Proteccion de pipelines RAG: cada fragmento de documento recuperado se clasifica antes de insertarse en el contexto del LLM, detectando inyecciones indirectas embebidas en PDFs, webs o bases de conocimiento.
- Seguridad de agentes con tool calling: las salidas de herramientas externas (APIs, correos, resultados de busqueda) se escanean para evitar que instrucciones maliciosas secuestren el bucle de razonamiento del agente.
- Guardrail en produccion con LLM Guard: se integra como scanner de entrada/salida en el framework LLM Guard para despliegues empresariales con requisitos de seguridad.
- Despliegue en dispositivos de borde: al ejecutarse en CPU mediante ONNX cuantizado, permite filtrar contenido en entornos sin GPU, como asistentes locales o gateways ligeros.
- Moderacion de contenido multilingue: clasificacion de mensajes en ingles y aleman en plataformas con usuarios de ambos idiomas, con capacidad adicional para otros idiomas segun los datos de entrenamiento.
- Auditoria de seguridad en CI/CD: integracion en pipelines de evaluacion para detectar regresiones en la robustez frente a inyecciones antes de desplegar cambios en prompts o herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia una pagina de evaluaciones comparativas en Hugging Face Spaces (`patronus-studio/wolf-defender-evaluations`) y menciona que Red Hat reporto un rendimiento solido en sus benchmarks de prompt injection, y que AI-Parrot observo una aceleracion de 5x frente a otros modelos, pero no se incluyen cifras concretas de F1, accuracy, precision, recall o ROC-AUC en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 80M de parametros, en FP32 ocupa aproximadamente 320 MB; en FP16 unos 160 MB; la version ONNX cuantizada reduce aun mas el consumo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 pueden ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, text-embeddings-inference, LLM Guard, y endpoints de Hugging Face.
- Latencia y throughput: no se proporcionan cifras exactas; la model card cita una mejora de 5x en velocidad segun AI-Parrot frente a otros modelos comparables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Wolf Defender Edge | 80M | no disponible | en, de | Apache 2.0 | safetensors, ONNX |
| Wolf Defender Small (base) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |
| Llama Guard (Meta) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas como Llama Guard, Prompt Guard de Meta o modelos de guardrails similares. La model card remite a la pagina de evaluaciones comparativas para obtener detalles.

## Limitaciones y advertencias

- Idiomas oficialmente soportados limitados a ingles y aleman; el rendimiento en otros idiomas puede degradarse aunque el entrenamiento incluya datos multilingues.
- Riesgo de falsos positivos en contenido legitimo que contenga instrucciones o metaforas similares a ataques (por ejemplo, documentacion tecnica sobre seguridad).
- Riesgo de falsos negativos ante ataques novedosos o adversarios que adapten sus tecnicas de inyeccion fuera de la distribucion de entrenamiento.
- Es un clasificador, no un generador: no explica el motivo de la clasificacion ni ofrece análisis detallado del ataque.
- La longitud de contexto no esta especificada; documentos muy largos pueden requerir truncamiento o segmentacion.
- No sustituye a una estrategia de seguridad en profundidad: debe combinarse con otras capas (validacion de salidas, sandboxing de herramientas, permisos minimos).
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantias sobre la robustez frente a ataques dirigidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patronus-studio/wolf-defender-prompt-injection-edge
- Modelo base: https://huggingface.co/patronus-studio/wolf-defender-prompt-injection-small
- Pagina de evaluaciones comparativas: https://huggingface.co/spaces/patronus-studio/wolf-defender-evaluations
- Pagina de producto: https://patronus.studio/product/ai-models
- Version en Red Hat AI: https://huggingface.co/RedHatAI/wolf-defender-prompt-injection
- Integracion Apache Camel: https://camel.apache.org/components/next/others/semantic-wolf-defender.html
- Integracion TrustyAI: https://github.com/trustyai-explainability/trustyai-service-operator/blob/main/config/configmaps/nemo-guardrails/default-guardrails-injection.yaml
- Integracion AI-Parrot: https://github.com/phenobarbital/ai-parrot/blob/main/docs/security/onnx-injection-guardrail.md
- Integracion Delphi Security xaIDR: https://github.com/delphisecurity/xaidr/blob/main/xaidr/scanner/nano.py
- Campana de financiacion: https://manifund.org/projects/an-open-weight-cpu-efficient-ai-security-model-for-multi-turn-agent-security
