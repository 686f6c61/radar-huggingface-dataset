# samar-ali/madar-qwen2.5-0.5b-lora

## Resumen

Madar Task 5 es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-0.5B-Instruct, desarrollado por Samar Ali en el contexto de la tarea Madar Dispatch AI (Task 5). Su funcion es actuar como un enrutador de despacho: recibe una queja de cliente en arabe y devuelve exclusivamente un objeto JSON con las claves `queue`, `priority` y `sla`, lo que permite clasificar y encaminar incidencias de forma automatica en un sistema de atencion al cliente.

Se trata de un ajuste fino muy acotado: solo 176 ejemplos en arabe, una epoca y 10 pasos de entrenamiento con QLoRA de 4 bits. El adaptador no pretende ser un modelo generalista, sino una pieza especializada dentro de un pipeline mayor de gestion de tickets. Su relevancia practica reside en el bajo coste de despliegue: al apoyarse en un modelo base de 0,5 mil millones de parametros y ocupar 0,1 GB el repositorio, puede ejecutarse en hardware modesto.

El modelo base Qwen2.5-0.5B-Instruct pertenece a la familia Qwen2.5 de Alibaba, con arquitectura transformer decoder-only y una ventana de contexto nativa de 32.768 tokens, aunque el entrenamiento del adaptador se realizo con contexto de 512 tokens. El adaptador esta publicado en formato PEFT/safetensors y etiquetado unicamente para el idioma arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador anade un subconjunto LoRA con r=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento; el modelo base soporta 32.768 tokens |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; el adaptador se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea Low-Rank Adaptation (LoRA) con rango 16, alpha 16 y dropout 0, insertado sobre las capas del modelo base Qwen2.5-0.5B-Instruct. El entrenamiento se realizo con QLoRA en 4 bits, una epoca, 10 pasos, tamano de lote efectivo de 16 (batch 2 x acumulacion de gradiente 8), tasa de aprendizaje 2e-4 con scheduler lineal y 3 pasos de warmup, contexto de 512 tokens y semilla 42. Solo se calcularon perdidas sobre las completaciones del asistente, lo que concentra el aprendizaje en el formato de salida JSON.

El conjunto de datos consta de 176 ejemplos en arabe para la tarea de enrutamiento de despacho. La perdida de entrenamiento media fue de 0,353 (de 1,347 a aproximadamente 0,20) y la perdida de evaluacion paso de 0,0715 a 0,0192, lo que indica un ajuste rapido al formato y a la distribucion de la tarea. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el interes esta en la especializacion y el bajo coste del ajuste.

## Capacidades

- Generacion de JSON estructurado con las claves `queue`, `priority` y `sla` a partir de una queja de cliente en arabe.
- Clasificacion y enrutamiento de incidencias hacia una cola de atencion concreta.
- Asignacion de prioridad y de nivel de servicio (SLA) segun el contenido de la queja.
- Comprension de texto en arabe dentro del dominio de atencion al cliente.
- Generacion de texto general heredada del modelo base Qwen2.5-0.5B-Instruct (fuera del proposito del adaptador).
- Soporte de tool calling y function calling: no documentado para el adaptador; el modelo base Qwen2.5-Instruct lo soporta de forma nativa.
- Capacidades de agente multi-paso: no documentadas para el adaptador.
- Capacidades multilingues: limitadas al arabe en el ajuste; el modelo base es multilingue.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Enrutamiento automatico de tickets de soporte: el adaptador recibe el texto de la queja en arabe y devuelve el JSON con cola, prioridad y SLA, que un backend puede consumir directamente para asignar el ticket al equipo adecuado.
- Triage en mesas de ayuda: integrado como primer paso de un pipeline, clasifica y prioriza las incidencias entrantes antes de que un agente humano las revise, reduciendo el tiempo de primera respuesta.
- Clasificacion de reclamaciones en comercio electronico: permite separar quejas de envio, facturacion o producto y aplicar el SLA correspondiente de forma consistente.
- Preprocesado para analitica: la salida JSON estructurada alimenta dashboards y metricas de volumen por cola y prioridad sin necesidad de postprocesado de lenguaje natural.
- Prototipado rapido de asistentes de despacho: al ocupar 0,1 GB y apoyarse en un modelo de 0,5B, permite validar la logica de enrutamiento en entornos de desarrollo o en CPU antes de escalar a un modelo mayor.
- Despliegue en entornos con recursos limitados: adecuado para servicios en el borde o contenedores pequenos donde no cabe un modelo de mayor tamano y la tarea esta bien acotada al formato JSON.
- Filtro previo en sistemas de atencion multicanal: normaliza quejas procedentes de chat, correo o formulario web hacia una estructura comun de cola y prioridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento: perdida media de entrenamiento de 0,353 (de 1,347 a aproximadamente 0,20) y perdida de evaluacion de 0,0715 a 0,0192.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en FP16 requiere aproximadamente 1 GB; en 4 bits, alrededor de 0,5 GB, mas el pequeno overhead del adaptador LoRA.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU para cargas moderadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar o convertir el adaptador), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Madar Qwen2.5-0.5B LoRA (este) | 0,5B base + LoRA r=16 | 512 (entrenamiento) | Adaptador especializado en enrutamiento JSON en arabe | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Modelo instruct generalista | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Modelo instruct generalista | Apache 2.0 | Hugging Face |

El adaptador se diferencia de los modelos generalistas en que su salida esta restringida al esquema JSON de despacho y en que el ajuste se hizo solo con datos en arabe. Frente a un modelo instruct sin ajustar, ofrece un formato de salida mas predecible para esta tarea concreta, a costa de una especializacion muy estrecha y de un contexto de entrenamiento reducido.

## Limitaciones y advertencias

- Entrenado con solo 176 ejemplos y 10 pasos: la cobertura de casos es muy limitada y puede fallar ante quejas fuera de la distribucion del conjunto de entrenamiento.
- Contexto de entrenamiento de 512 tokens: las quejas largas pueden truncarse o degradar la calidad de la salida.
- Idioma restringido al arabe; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion y de generar JSON malformado o con valores fuera del catalogo esperado de colas, prioridades o SLAs.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador; conviene verificar la licencia del modelo base (Apache 2.0 para Qwen2.5) y contactar con el autor.
- Sin datos de benchmarks ni evaluacion independiente: el rendimiento en produccion no esta validado mas alla de las perdidas de entrenamiento.
- Sin soporte documentado de tool calling ni de razonamiento multi-paso en el adaptador; estas capacidades, si se necesitan, dependen del modelo base.
- Posibles sesgos heredados del modelo base y de los 176 ejemplos de entrenamiento, no evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/samar-ali/madar-qwen2.5-0.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentacion de Qwen2.5: https://qwen.readthedocs.io/
