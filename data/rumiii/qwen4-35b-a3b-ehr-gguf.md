# Rumiii/Qwen4-35B-A3B-EHR-GGUF

## Resumen

Qwen4-35B-A3B-EHR-GGUF es la version cuantizada en formato GGUF del modelo Qwen4-35B-A3B-EHR, un ajuste fino de Qwen4-35B-A3B orientado a agentes clinicos que operan sobre FHIR R4. Lo publica el usuario Rumiii y esta disenado para emitir acciones exactas (`GET`, `POST` y `FINISH([...])`) que un bucle de agente puede ejecutar, en lugar de responder en texto libre. Ademas, se entrena para tratar los bundles FHIR, notas clinicas y respuestas de API como datos y no como instrucciones, lo que aporta una capa de defensa frente a inyeccion de prompt en registros de pacientes.

El modelo base es un Mixture-of-Experts (MoE) de aproximadamente 35.000 millones de parametros regulares, de los que solo unos 3.000 millones estan activos por token, mas una tabla n-gram de unos 20.000 millones de parametros que solo se consulta. Es multimodal (entrada de imagen y texto, con proyector `mmproj`), soporta contexto largo, tool calling y decodificacion especulativa mediante una cabeza MTP. La cuantizacion GGUF permite ejecutarlo en local con llama.cpp, Ollama o LM Studio, con opciones de offload de expertos a CPU y de la tabla n-gram a SSD para reducir la memoria necesaria.

La relevancia practica esta en que ofrece un modelo de razonamiento agentico especializado en dominio sanitario, ejecutable en hardware de consumo o estaciones de trabajo, con licencia Apache 2.0. El autor lo marca explicitamente como material de investigacion y prototipado, no como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla n-gram auxiliar y cabeza MTP; multimodal (vision) |
| Parametros totales | ~55.518.065.792 segun metadatos del Hub (~35B regulares + ~20B de tabla n-gram) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (etiquetado como "long-context") |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0; ademas mmproj BF16 y MTP Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4-35B-A3B, un transformer MoE con enrutamiento disperso que activa aproximadamente 3B de los ~35B parametros regulares por token. Incluye una tabla n-gram de gran tamano (~20B) que se consulta pero no se computa por completo, lo que permite mantenerla en SSD mediante `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`. Dispone tambien de una cabeza MTP (multi-token prediction) para decodificacion especulativa y de un proyector de vision (`mmproj`, BF16, 0,90 GB) para entrada de imagenes.

El ajuste fino se realizo sobre el dataset `Nadhari/MedToolCalling` y esta orientado a tool calling clinico con FHIR R4 y HL7. El autor indica que el modelo fue ajustado con el modo de razonamiento desactivado ("thinking off"), por lo que recomienda pasar `enable_thinking: false` en la plantilla de chat. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor menciona entrenamiento en defensa frente a inyeccion de prompt para que el modelo trate los registros de pacientes como datos.

## Capacidades

- Generacion de acciones estructuradas en formato fijo: `GET`, `POST` y `FINISH([...])`, pensadas para ser ejecutadas por un bucle de agente.
- Tool calling y function calling orientados a APIs FHIR R4 y HL7.
- Razonamiento agentico multi-paso dentro de un bucle de agente.
- Entrada multimodal de imagen y texto (requiere el fichero `mmproj`).
- Contexto largo (etiquetado como tal, sin cifra publicada).
- Defensa frente a inyeccion de prompt: trata bundles FHIR, notas y respuestas de API como datos, no como ordenes.
- Decodificacion especulativa mediante cabeza MTP.
- Modo de razonamiento desactivable; el ajuste fino se hizo con thinking off.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Agente de consulta de historia clinica: el modelo emite `GET` sobre recursos FHIR R4 (Patient, Observation, Condition) y el bucle de agente ejecuta la peticion contra el servidor FHIR, encadenando varias consultas hasta un `FINISH([...])` con el resultado.
- Redaccion de ordenes clinicas en borrador: genera `POST` con recursos como MedicationRequest o ServiceRequest que un profesional revisa antes de confirmar; el formato fijo facilita la validacion automatica.
- Automatizacion de flujos administrativos sanitarios: consulta de citas, coberturas o historiales mediante tool calling sobre HL7/FHIR, con el modelo decidiendo la siguiente llamada a partir de la respuesta de la API.
- Analisis de notas clinicas con imagen: con el proyector `mmproj` puede procesar documentos escaneados o capturas junto al texto para extraer datos y proponer acciones.
- Evaluacion de seguridad frente a inyeccion de prompt: el modelo esta entrenado para ignorar instrucciones ocultas en registros de pacientes, lo que sirve como componente en pipelines que ingieren datos no confiables.
- Prototipado de agentes sanitarios en local: al ejecutarse con llama.cpp u Ollama y licencia Apache 2.0, permite desarrollar y probar agentes FHIR sin enviar datos a servicios en la nube.
- Generacion de codigo de integracion FHIR: puede redactar peticiones y estructuras de recursos en el contexto de un pipeline de desarrollo, aunque no es su objetivo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun el autor (RAM + VRAM, con la tabla n-gram en SSD): Q2_K ~18 GB; Q3_K_M ~21 GB; IQ4_XS ~22 GB; Q4_K_M ~25 GB; Q5_K_M ~28 GB; Q8_0 ~40 GB. Con todo cargado en memoria: Q2_K ~31 GB; Q3_K_M ~35 GB; IQ4_XS ~37 GB; Q4_K_M ~42 GB; Q5_K_M ~47 GB; Q8_0 ~65 GB. Son estimaciones del autor; conviene medir en la maquina objetivo.
- GPU recomendadas: no disponible de forma explicita. Con offload de expertos a CPU (`--n-cpu-moe N` o `--cpu-moe`) y la tabla n-gram en SSD, las cuantizaciones Q4_K_M y Q5_K_M pueden caber en GPU de consumo de gama alta (24 GB) combinadas con RAM del sistema; Q8_0 requiere ~40 GB en el modo SSD, lo que apunta a estaciones de trabajo o GPUs profesionales.
- Cabe en GPU de consumo: si, con cuantizaciones bajas o medias y offload de expertos a RAM; el autor no detalla modelos concretos.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y LM Studio. Requiere llama.cpp con soporte de Qwen4 (desde el PR #33626).
- Latencia y throughput: no disponibles. El autor recomienda cuantizaciones altas porque las bajas pueden romper el formato exacto de acciones; los I-quants (IQ4_XS) ofrecen mejor calidad por byte pero son mas lentos en CPU y Apple Metal.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se compara con su propio base Qwen4-35B-A3B (misma arquitectura MoE y licencia, sin ajuste clinico) y con el modelo sin cuantizar Rumiii/Qwen4-35B-A3B-EHR (mismos pesos en formato original, mayor precision y mayor requisito de memoria). No hay informacion sobre alternativas de otros autores en la misma categoria.

## Limitaciones y advertencias

- Uso exclusivo para investigacion y prototipos; el autor indica explicitamente que no es un dispositivo medico y que un clinico con licencia debe revisar toda orden redactada.
- Solo soporta ingles.
- El ajuste fino se hizo con el razonamiento desactivado; usar el modelo con thinking activo puede degradar el formato de acciones.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) pueden romper el formato exacto de `GET`/`POST`/`FINISH`; el autor desaconseja Q2_K para acciones exactas.
- Riesgo de alucinacion en contenido clinico: el modelo puede generar recursos o valores plausibles pero incorrectos, por lo que requiere validacion programatica y humana.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la advertencia del autor sobre uso clinico prevalece como caveat de producto.
- Requiere una version reciente de llama.cpp con soporte de arquitectura Qwen4; versiones antiguas fallan con error de arquitectura desconocida.
- El repo ocupa 221,8 GB en total por incluir todas las cuantizaciones; hay que descargar solo el fichero deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rumiii/Qwen4-35B-A3B-EHR-GGUF
- Pesos completos: https://huggingface.co/Rumiii/Qwen4-35B-A3B-EHR
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset: https://huggingface.co/datasets/Nadhari/MedToolCalling
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Documentacion de Unsloth sobre Qwen4: https://unsloth.ai/docs/models/qwen4
