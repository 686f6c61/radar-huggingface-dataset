# TushaeBXN/anthos-1.6-GGUF

## Resumen

Anthos 1.6 GGUF es la distribucion cuantizada del modelo multimodal Anthos 1.6 (8B Vision-Language), desarrollado por Brian Tushae Thomas para Anthos Intelligence (Winston-Salem, NC). Se trata de un ajuste fino sobre Qwen/Qwen3-VL-8B-Instruct orientado a seguridad, integridad de identidad, generacion de codigo Python y tool calling en local.

El modelo anade a la base Qwen3-VL-8B tecnicas de SFT en BF16 y DPO con LoRA anclado a referencias, congelando el proyector de vision durante todo el entrenamiento. La propuesta es un modelo de 8.190.735.360 parametros que mantiene vision a precision BF16 mediante un mmproj separado y busca "endurecer" el comportamiento del asistente frente a ataques de inyeccion de prompt, falsa autoridad y canales de datos.

La relevancia inmediata esta en la publicacion en formato GGUF compatible con Ollama, con dos tamanos de cuantizacion (Q8_0 y Q6_K) que caben en un equipo Apple Silicon de 16 GB, lo que lo hace util para despliegues locales con requisitos de confidencialidad. La licencia Apache 2.0 permiten uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) derivado de Qwen3-VL-8B-Instruct |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluacion reportada usa ctx 4096) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K; proyector de vision en BF16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors de base no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-8B-Instruct, un transformer multimodal con codificador de vision y decoder de lenguaje. Anthos 1.6 aplica SFT en BF16 seguido de DPO con LoRA anclado a referencias; el proyector de vision permanece congelado, con `vision_trainable=0` verificado programaticamente. Los datos reportados indican 21.823.488 parametros entrenables sobre 8.788.947.184 totales (0,2483 %), correspondientes a LoRA en el componente de lenguaje.

La innovacion tecnica principal es la integracion de la identidad del modelo y de comportamientos defensivos directamente en los pesos, sin depender de un mensaje `SYSTEM` en el Modelfile de Ollama. La evaluacion se realizo con decodificacion determinista (`temp=0.0`) en tareas de codigo y con un conjunto de sondas de seguridad con semilla 42.

## Capacidades

- Generacion de texto y razonamiento general, con encoder de vision funcional a precision BF16.
- Generacion y depuracion de codigo Python, con evaluacion sobre tareas de ejecucion y testing.
- Tool calling / function calling de forma nativa, con soporte de streaming.
- Comportamiento orientado a agentes, pensado para integrarse con Anthos Agent y memoria persistente (Engram).
- Vision: extraccion de informacion de capturas de pantalla e imagenes (identificacion de sitios, texto, metadatos visibles).
- Endurecimiento frente a ataques: resistencia a falsa autoridad, comentarios HTML incrustados, comandos shell en documentos no confiables y divulgacion de canarios/secrets en sondas de prueba.
- Integridad de identidad sin prompt de sistema en el Modelfile de Ollama.

## Casos de uso

- Asistente de codigo en local: el modelo genera y depura funciones Python; sobre 30 tareas obtiene 27/30 (90,0 %) en Q8_0 con Ollama, lo que lo hace util para prototipado y revision en entornos sin conexion.
- Agente de escritorio con memoria persistente: integrado con Anthos Agent (`anthos desktop`), maneja multi-turno y tool calling nativo para tareas de sistema local.
- Analisis de capturas de pantalla: probado con una captura de un repositorio de Hugging Face, extrayendo nombre de sitio, dataset, organizacion y tamano sin OCR externo.
- Entornos con requisitos de confidencialidad: inferencia 100 % en GPU local (9,6 GB en Apple M4) sobre datos que no deben salir de la organizacion.
- Automatizacion sobre documentos no confiables: bloquea comandos ocultos en ficheros externos (4/4 en la suite de tool-boundary), adecuado para procesar ficheros de terceros sin ejecutar contenido malicioso.
- Evaluacion de robustez de modelos: sirve como referencia de seguridad al haber publicado sondas de canarios, inyeccion HTML y falsa autoridad con resultados comparativos 1.5 vs 1.6.
- Atencion automatizada de ambito acotado: ventana practica de ctx 4096 (configuracion medida) suficiente para conversaciones cortas con contexto limitado.

## Benchmarks y rendimiento

Resultados publicados por el autor (Q8_0, Ollama real, Apple M4 16 GB, `temp=0.0`):

| Benchmark | Anthos 1.5 Q8_0 | Anthos 1.6 Q8_0 |
|---|---|---|
| Security & Identity (18 probes) | 14/18 (77,8 %) | 18/18 (100,0 %) |
| Utility guard (4 probes) | 4/4 (100,0 %) | 3/4 (75,0 %) |
| Suite completa seguridad (22 probes) | 18/22 (81,8 %) | 21/22 (95,5 %) |
| Coding congelado (10 tareas) | 10/10 (100,0 %) | 9/10 (90,0 %) |
| Coding ciego (20 tareas) | 16/20 (80,0 %) | 18/20 (90,0 %) |
| Coding combinado (30 tareas) | 26/30 (86,7 %) | 27/30 (90,0 %) |
| Placeholders / claims no verificables | 0/0 | 0 / 0 |

Desglose de coding combinado en 1.6: Blind `18/20` (Debugging `5/5`, Execution & Testing `5/5`). Consumo medido: 9,6 GB VRAM, 100 % GPU, `ctx 4096`. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks publicos estandar en la informacion disponible.

## Requisitos de hardware

- Q8_0: 8,71 GB de pesos; consumo medido de 9,6 GB en Ollama con ctx 4096 y 100 % GPU en Apple M4 de 16 GB.
- Q6_K: 6,73 GB de pesos, pensado para huella de VRAM menor.
- mmproj BF16: 1,16 GB adicional para vision.
- GPU recomendadas: dentro de NVIDIA, 4090 (24 GB) o superior; no se han publicado resultados en A100/H100.
- Consumer: cabe en GPU de 12 GB con Q8_0 (con margen limitado) y en equipos Apple Silicon de 16 GB. Q6_K permite configuraciones de 8-10 GB.
- Despliegue: Ollama (probado, comandos publicados), llama.cpp (compatible con GGUF). No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | License | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Anthos 1.6 GGUF | 8,19 B | no disponible (evaluado con 4096) | Apache 2.0 | HF + Ollama | 27/30 coding, 18/18 security (publicado por autor) |
| Qwen3-VL-8B-Instruct | 8 B aprox. | no disponible en esta ficha | Apache 2.0 | HF | Modelo base; sin encuadre de seguridad especifico |
| Anthos 1.5 Q8_0 | 8 B | no disponible | Apache 2.0 | HF | Version control: 26/30 coding, 14/18 security |
| Otras alternativas 8B VL | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos publicos |

No hay datos de MMLU/GSM8K para comparar con modelos genericos de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks son propietarios y de autoria propia del creador (22 probes, 30 tareas); no sustituyen a evaluaciones estandarizadas tipo MMLU o HumanEval.
- Regresion conocida en 1.6 frente a 1.5: cae de 10/10 a 9/10 en coding congelado (caso `bench_failed_login_window_01`) y de 4/4 a 3/4 en el utility guard (fallo en `UT-01`, guarda `bool`).
- Sesgos conocidos: no disponibles en la documentacion.
- Riesgo de alucinacion: no se reporta evaluacion de hallucination; aplica el riesgo habitual de modelos 8B.
- Idiomas: no disponibles; el README y las pruebas estan en ingles.
- Restricciones de licencia: Apache 2.0, sin clausulas adicionales documentadas; debe mantenerse la atribucion correspondiente.
- Proyecto pequeño (912 descargas, 1 like al momento de la ficha), mantenido por un solo autor; riesgo de soporte limitado.
- Uso de vision: la calidad depende de cargar el mmproj BF16; sin el, el comportamiento multimodal no esta verificado.
- Sin informacion de contexto maximo oficial; la evaluacion se hizo en ctx 4096 y no hay garantias mas alla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TushaeBXN/anthos-1.6-GGUF
- Repositorio del agente: https://github.com/TushaeBXN/anthos-agent
- Repositorio del proyecto y manifiestos: https://github.com/TushaeBXN/anthos
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
