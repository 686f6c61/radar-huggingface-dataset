# triagetrail/qwen3.5-9b-cloudrail-triage-lora-GGUF

## Resumen

`triagetrail/qwen3.5-9b-cloudrail-triage-lora-GGUF` es un conjunto de builds GGUF del adaptador LoRA `triagetrail/qwen3.5-9b-cloudtrail-triage-lora`, fusionado sobre el modelo base Qwen3.5-9B. El proyecto lo publica el usuario `triagetrail` y su objetivo es muy concreto: recibir un evento de AWS CloudTrail y devolver un veredicto de triaje (benign, suspicious o malicious), la señal que lo decide y el siguiente paso recomendado.

La relevancia practica esta en que convierte un modelo generalista de 9B en una herramienta de apoyo al triaje de alertas de seguridad en entornos cloud, con un formato de salida acotado y un prompt de sistema prefijado. El autor declara una precision de 178 de 190 prompts correctos sobre 150 eventos reservados, frente a 13 de 190 del modelo base sin adaptar.

El repositorio se publica bajo licencia Apache 2.0, solo en ingles, con dos cuantizaciones (Q4_K_M de 5,7 GB y Q8_0 de 9,5 GB) y plantillas de ejecucion para Ollama y llama.cpp. No hay resultados de benchmarks generales ni informacion de arquitectura detallada del checkpoint base mas alla de lo que indica el nombre del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers (checkpoint base Qwen3.5-9B) con adaptador LoRA fusionado; detalles de arquitectura no disponibles |
| Parametros totales | No disponible (el nombre indica 9B en el modelo base; el recuento no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (5,7 GB) y Q8_0 (9,5 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo es el resultado de fusionar el adaptador LoRA `qwen3.5-9b-cloudtrail-triage-lora` dentro de Qwen/Qwen3.5-9B y exportar el resultado a GGUF. La model card no detalla como se entreno el adaptador: no se indica el numero de tokens, la composicion del dataset ni si se empleo RLHF, DPO o fine-tuning supervisado clasico. Tampoco se especifica la arquitectura interna del checkpoint base mas alla de la nomenclatura Qwen3.5-9B.

El diseno funcional es de tarea unica: una entrada (un evento CloudTrail en formato JSON-like) produce una salida estructurada con veredicto, señal decisiva y siguiente accion. Para reproducir el comportamiento del adaptador es necesario usar el prompt de sistema y la plantilla de chat que el autor incluye en el `Modelfile`; sin ellos, la calidad de triaje no esta garantizada. El autor advierte de que las versiones cuantizadas presentan una deriva pequena en detalles finos frente al adaptador en 4 bits con el que se midieron los resultados reportados.

## Capacidades

- Triaje de eventos de AWS CloudTrail con salida de veredicto (benign, suspicious, malicious).
- Identificacion de la señal o evidencia que motiva el veredicto.
- Recomendacion de siguiente paso operativo para cada evento.
- Ejecucion local mediante llama.cpp y Ollama, con cuantizaciones de 5,7 GB y 9,5 GB.
- Conversacional, con plantilla de chat y prompt de sistema provistos por el autor.
- Soporte de function calling, agentes, vision, audio, modo razonamiento o multilingue: no disponible segun la informacion publicada.

## Casos de uso

- Triaje automatico de alertas de seguridad en AWS: el modelo recibe un evento CloudTrail y devuelve si es benigno, sospechoso o malicioso, lo que permite priorizar la cola de alertas del equipo SOC y reducir el tiempo de primera respuesta.
- Clasificacion de eventos de CloudTrail en pipelines de deteccion: el checkpoint se puede integrar en un flujo que lea eventos de CloudWatch Logs, invoque el modelo via Ollama y persista el veredicto en un sistema de ticketing o SIEM.
- Filtrado de ruido en auditorias de cuentas AWS: eventos frecuentes como consultas de API rutinarias se marcan como benignos, dejando al analista solo los casos marcados como sospechosos o maliciosos.
- Analisis de eventos concretos bajo demanda: un analista puede pasar un evento sospechoso a llama.cpp u Ollama con el prompt de sistema del autor y obtener una lectura estructurada de la evidencia antes de escalar.
- Despliegue en entornos aislados o air-gapped: al ser GGUF y Apache 2.0, el modelo puede ejecutarse en una maquina sin salida a internet donde el evento CloudTrail contiene informacion sensible que no debe salir de la red.
- Evaluacion comparativa de adaptadores: el repo sirve como referencia para medir, sobre un conjunto de eventos etiquetados, cuantas respuestas acierta una version cuantizada frente al adaptador original o al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada por el autor es de evaluacion de la tarea: 178 de 190 prompts correctos sobre 150 eventos reservados, frente a 13 de 190 del modelo base sin adaptar. Tambien se indica que el adaptador es mas debil en la clase suspicious (4 de 16 casos reservados).

## Requisitos de hardware

- VRAM estimada: alrededor de 6-7 GB para la build Q4_K_M (5,7 GB de peso) y alrededor de 10-11 GB para Q8_0 (9,5 GB de peso), incluyendo margen para el contexto y el overhead de la runtime.
- GPU recomendadas: A100, H100 o L4 para despliegue en servidor; RTX 3090 o RTX 4090 para estaciones de trabajo.
- Cabe en GPU de consumo: si, en Q4_K_M sobre GPU de 8 GB o mas; Q8_0 requiere aproximadamente 12 GB o mas de VRAM.
- Opciones de despliegue: Ollama (version 0.40.26 o superior segun el autor para la arquitectura Qwen3.5), llama.cpp (`llama-cli`) y cualquier runtime que consuma GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| triagetrail/qwen3.5-9b-cloudtrail-triage-lora-GGUF | 9B (segun nombre base) | No disponible | Triaje de CloudTrail (LoRA fusionado, GGUF) | Apache 2.0 | Hugging Face, GGUF |
| triagetrail/qwen3.5-9b-cloudtrail-triage-lora | 9B (segun nombre base) | No disponible | Adaptador LoRA original | Apache 2.0 (heredada del repo) | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |

No se han identificado en la informacion proporcionada otros modelos especializados en triaje de CloudTrail comparables. La unica comparacion numerica publicada es frente al modelo base: 178 de 190 aciertos frente a 13 de 190.

## Limitaciones y advertencias

- Es un modelo de triaje para un evento CloudTrail concreto, no un asistente de seguridad general.
- Rendimiento debil en la clase suspicious: 4 de 16 aciertos en el conjunto reservado.
- Solo ingles; cualquier evento o instruccion en otro idioma no esta soportado.
- Las cuantizaciones Q4_K_M y Q8_0 presentan deriva en detalles pequenos respecto al adaptador en 4 bits usado en las mediciones.
- Requiere usar el prompt de sistema y la plantilla de chat del `Modelfile`; sin ellos el comportamiento puede degradarse.
- Riesgo de alucinacion en la evidencia o el siguiente paso recomendado no esta cuantificado; el autor no aporta tasas de falsos positivos o falsos negativos.
- Requiere Ollama 0.40.26 o superior para la arquitectura Qwen3.5.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y aviso deben cumplirse.
- No hay resultados de benchmarks generales ni informacion sobre sesgos; el modelo no debe usarse como unico criterio para acciones de seguridad automaticas sin revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/triagetrail/qwen3.5-9b-cloudrail-triage-lora-GGUF
- Adaptador LoRA base: https://huggingface.co/triagetrail/qwen3.5-9b-cloudtrail-triage-lora
- Modelo base referenciado en la model card: https://huggingface.co/Qwen/Qwen3.5-9B
