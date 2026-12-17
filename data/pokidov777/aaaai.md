# pokidov777/AAAAI

## Resumen

AAAAI es una plataforma de IA accesible mediante API, publicada en Hugging Face bajo el identificador `pokidov777/AAAAI`. No se distribuye como un modelo de pesos abiertos, sino como un servicio remoto con endpoint compatible con la API de OpenAI (`https://web.aaaai.me/v1`) y un identificador de modelo para harnesses de evaluacion (`aaaai-platform`). La libreria declarada es `openai-api`, lo que confirma que el artefacto publicado es una integracion de cliente y no un checkpoint descargable.

El autor describe el sistema como un pipeline completo de inferencia y razonamiento que incluye recuperacion de memoria, enrutado de expertos, uso de herramientas y sintesis. Las evaluaciones publicadas miden el rendimiento de extremo a extremo del sistema, no el de un modelo base aislado, e incluyen la latencia de la plataforma (tipicamente entre 20 y 200 segundos por consulta).

Su relevancia actual es limitada pero ilustrativa: muestra un patron creciente de "modelos" en Hugging Face que en realidad son envoltorios de API para sistemas agente con razonamiento multi-paso, evaluados mediante Inspect AI. No hay informacion publica sobre arquitectura interna, parametros, contexto ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sistema propietario accesible via API; el autor menciona recuperacion de memoria, enrutado de expertos, uso de herramientas y sintesis) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | No disponible (servicio API compatible con OpenAI; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente. La model card describe unicamente el pipeline de extremo a extremo: recuperacion de memoria, enrutado de expertos, uso de herramientas y sintesis. No se especifica si el sistema emplea un transformer denso, una mezcla de expertos, un modelo hibrido o una orquestacion de varios modelos.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La evaluacion se realiza a traves del endpoint `/v1/chat/completions`, que internamente utiliza el mismo pipeline `/api/query` que el chat web, de modo que los resultados reflejan el comportamiento del sistema completo y no el de un modelo aislado.

## Capacidades

- Generacion de texto mediante una API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento multi-paso y modo agente, segun las etiquetas declaradas (`reasoning`, `agentic-ai`).
- Uso de herramientas (tool use) integrado en el pipeline, segun la descripcion del autor.
- Recuperacion de memoria y enrutado de expertos como componentes internos del pipeline.
- Respuesta a preguntas y evaluacion (`question-answering`, `evaluation`).
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluacion comparativa de sistemas agente: el endpoint se puede conectar a Inspect AI para ejecutar benchmarks como `mmlu_pro`, `gsm8k`, `gpqa_diamond`, `aime2024`, `humaneval` o `ifeval` contra el pipeline completo, lo que permite medir el rendimiento de extremo a extremo de un sistema con recuperacion y enrutado.
- Integracion en harnesses compatibles con OpenAI: al exponer una API estandar, puede sustituir a otros backends en herramientas que ya hablan el protocolo de OpenAI sin cambios de codigo en el cliente.
- Prototipado de asistentes con memoria: el componente de recuperacion de memoria del pipeline resulta adecuado para experimentar con conversaciones que requieren recordar informacion entre turnos.
- Orquestacion de herramientas en flujos agenticos: el soporte de tool use permite construir agentes que consulten APIs externas y sinteticen resultados.
- Pruebas de latencia y coste en pipelines de razonamiento: con latencias de 20 a 200 segundos por consulta, el sistema sirve para estudiar el compromiso entre profundidad de razonamiento y tiempo de respuesta.
- Evaluacion academica exploratoria: util para investigadores que quieran comparar un sistema comercial cerrado frente a modelos abiertos en subconjuntos pequenos de benchmarks, siempre que se tenga en cuenta que las muestras publicadas son muy reducidas.

## Benchmarks y rendimiento

Resultados preliminares autodeclarados por el autor, obtenidos con muestras muy pequenas a traves del pipeline de la plataforma. No son evaluaciones estandarizadas completas y no deben compararse con cifras de leaderboards.

| Benchmark | Muestras | Resultado |
|---|---|---|
| MMLU-Pro | 30 | 63,3 % |
| HellaSwag | 8 | 100 % |
| GSM8K | 8 | 100 % |
| AIME 2024 | 4 | 100 % |
| HumanEval | 6 | pass@1 100 % |
| IFEval-lite | 5 | 100 % |

Latencia media en la ejecucion de MMLU-Pro con 30 items: aproximadamente 63 segundos (mediana 53 s, rango 5-167 s).

## Requisitos de hardware

- VRAM para inferencia: no aplica, ya que el modelo se consume como servicio remoto via API; no se distribuyen pesos.
- GPU recomendadas: no aplica en el cliente; el computo se ejecuta en la infraestructura del proveedor.
- Ejecucion en GPU de consumo: no aplica; el unico requisito es conectividad de red y una clave de API (`AAAAI_EVAL_API_KEY`).
- Opciones de despliegue: cliente compatible con OpenAI (por ejemplo, Inspect AI con `--model openai-api/aaaai/aaaai-platform`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no existen pesos publicados.
- Latencia y throughput: latencia media de aproximadamente 63 segundos por consulta en la ejecucion de MMLU-Pro; el autor recomienda `--max-connections 1` en Inspect AI, lo que sugiere un throughput bajo y serializado.

## Comparativa con modelos similares

No disponible. No se han publicado datos suficientes sobre arquitectura, parametros o contexto para establecer una comparativa tecnica con modelos abiertos comparables. La unica comparacion posible es de tipo de despliegue: frente a modelos abiertos como Llama o Qwen, AAAAI no ofrece pesos descargables ni cuantizaciones, y su evaluacion mide un sistema completo en lugar de un modelo aislado.

## Limitaciones y advertencias

- Resultados preliminares con muestras minimas (entre 4 y 30 items): las cifras del 100 % en HellaSwag, GSM8K, AIME 2024, HumanEval e IFEval-lite no tienen validez estadistica.
- El autor advierte explicitamente de que los resultados no deben compararse con numeros de leaderboards.
- Latencia muy alta (20-200 s por consulta): el propio autor senala que una ejecucion completa de MMLU-Pro (12 000 items) en una sola GPU tardaria dias.
- Cobertura incompleta de benchmarks: SWE-bench, LiveCodeBench, ARC-AGI-2, HLE y BFCL requieren harnesses dedicados y no estan cubiertos.
- Licencia `other` sin terminos detallados en la informacion disponible: es necesario revisar las condiciones del servicio antes de cualquier uso comercial.
- Sin informacion sobre sesgos, idiomas soportados, alucinacion o limites de contexto.
- Dependencia total de un servicio externo: no hay garantia de disponibilidad, reproducibilidad ni versionado de pesos.
- El repositorio no registra descargas ni likes, lo que indica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pokidov777/AAAAI
- Plataforma: https://web.aaaai.me
- Endpoint compatible con OpenAI: https://web.aaaai.me/v1
