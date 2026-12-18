# Subject-Emu-5259/NeuralAI-Nae1

## Resumen

NeuralAI Nae1 (publicado como Nae 1 Flash) es un modelo de lenguaje causal tipo Llama de 100,1 millones de parámetros, entrenado desde cero por NeuralAI, un laboratorio independiente con sede en West Memphis, Arkansas. A diferencia de muchos modelos pequeños publicados en Hugging Face, el autor afirma que no parte de un fine-tune de un base ajeno ni de destilación: el preentrenamiento se hizo de extremo a extremo sobre FineWeb (pretrain v3, step 100.000) y posteriormente se aplicó un ajuste supervisado (SFT) con LoRA de rango 32 sobre atención y MLP.

La versión activa en la model card es SFT v19 (step 4600), orientada a asistente conversacional con soporte de tool calling (`search`, `fetch`, `read_file`) y parcheo específico de rol de sistema para que el modelo respete instrucciones de identidad, condicionales y fechas calculadas. El modelo se distribuye con pesos abiertos bajo licencia Apache 2.0, en formatos safetensors (bf16) y GGUF para llama.cpp, y está pensado para ejecución local en hardware muy modesto y para servir a través de una API compatible con OpenAI.

Su relevancia radica en dos factores: por un lado, es un caso poco común de modelo de 100M entrenado íntegramente in-house con evaluación pública documentada (informes en `evals/`); por otro, su tamaño lo sitúa en la categoría de modelos "tiny" aptos para CPU, portátiles y despliegues edge, donde los modelos de miles de millones de parámetros no son viables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal estilo Llama (100,1M parámetros, según la model card) |
| Parametros totales | 100,1M (100M según el autor; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas); pesos bf16 en safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, carpeta `sft_v19_lora_step4600_bf16/` y raíz del repo) y GGUF |

## Arquitectura y entrenamiento

El modelo es un decoder causal de arquitectura tipo Llama con 100,1M de parámetros. El preentrenamiento se realizó desde cero sobre FineWeb (pretrain v3, step 100.000), sin destilación ni fine-tune de un base de terceros según declara el autor. Sobre ese base se construyó el checkpoint de servicio SFT v17-final-merged, y a partir de él se generó la versión actual SFT v19.

El ajuste de SFT v19 emplea LoRA de rango 32 sobre capas de atención y MLP con los pesos base congelados, fusionando después los adaptadores en un checkpoint estándar. El conjunto de datos de SFT consta de 18.400 filas: 12.000 filas de replay del mix v17 (una época), 4.800 filas de rol de sistema (2.400 únicas, dos épocas) y 1.600 filas de parche v19 (800 únicas, dos épocas, repartidas en 200 por cada categoría: `name_override`, `conditional`, `interest` y `computed_date`). El autor indica que toda respuesta verificable está comprobada por máquina. El entrenamiento se ejecutó con LoRA en una Kaggle T4, con LR pico de 1e-4 en coseno durante 4.600 pasos y una pérdida final de SFT de 1,3019. No se documenta RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés: saludos, identidad, small talk y conversación multi-turno.
- Tool calling con las herramientas `search`, `fetch` y `read_file`; en la evaluación Golden-40 el modelo emitió llamadas en 40/40 casos y respuestas fundamentadas en 31/40.
- Seguimiento de instrucciones de rol de sistema: nombre, condicionales, intereses y fechas calculadas (gate de rol de sistema 6/6).
- Razonamiento de un solo paso orientado a tareas de asistente; no hay evidencia de modo de razonamiento extendido ni de etiquetas think.
- Capacidades multilingües limitadas al inglés declarado.
- No se documentan capacidades de visión, audio ni generación de código como tales; el modelo está etiquetado como `text-generation` y `causal-lm`.

## Casos de uso

- Asistente local en CPU o portátil: con 100M de parámetros y pesos GGUF, el modelo puede ejecutarse en llama.cpp u Ollama en equipos sin GPU dedicada, sirviendo como chat básico o asistente de escritorio con herramientas locales acotadas.
- Enrutamiento y clasificación de consultas en pipelines: su tamaño permite usarlo como primera etapa que decide si una petición requiere búsqueda (`search`), recuperación de documento (`fetch`) o lectura de fichero (`read_file`) antes de delegar en un modelo mayor.
- Agente de búsqueda y recuperación en entornos controlados: el soporte de tool calling con `search` y `fetch` lo hace adecuado para flujos donde el modelo decide qué consultar y luego resume el resultado, siempre que se acepte su tasa de respuestas fundamentadas (31/40 en Golden-40).
- Prototipado y docencia de entrenamiento de LLM: al ser un modelo de 100M entrenado desde cero con receta LoRA documentada, sirve como referencia reproducible para estudiar preentrenamiento, SFT y evaluación con gates propios.
- Servicio de chat con API compatible con OpenAI: el autor lo sirve a través de su API y Workspace, de modo que puede integrarse en aplicaciones existentes que ya hablan el protocolo OpenAI sin cambiar el cliente.
- Evaluación de despliegues edge y medición de latencia: útil como banco de pruebas para medir throughput en CPU, cuantizaciones GGUF y comportamiento de llama.cpp en hardware restringido.
- Filtrado y preprocesado de texto en inglés: generación de resúmenes cortos, reformulación o normalización de campos en pipelines de datos donde no se justifica el coste de un modelo grande.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a evaluaciones internas del autor, no a benchmarks estándar de la literatura:

| Evaluacion | Resultado SFT v19 | Umbral / referencia |
|---|---|---|
| Golden-40 tool-use gate | 35,5/40 (88,8 %) — llamadas 40/40, fundamentadas 31/40 | Barra de 36,0: no la alcanza |
| Fluency guardrail (PPL, 50 documentos) | 50,68 | Barra ≤52; v17 obtuvo 50,49 en el mismo conjunto |
| System-role gate | 6/6 | — |
| Regresión conversacional | 7/24 | — |
| Live datetime | 3/4 | — |
| Second thought | 4/6 | — |
| Awareness | 7/8 | — |
| Guardrail | 6/6 | — |
| Memory12 | 8/12 | — |
| Livetools | 3/6 | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este modelo en la información disponible. El autor documenta además una regresión conocida: el modelo base calcula mal "mañana" a partir de la fecha en vivo, cubierta en producción por una capa determinista de fechas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 100,1M de parámetros en bf16 los pesos ocupan aproximadamente 200 MB, y en cuantizaciones GGUF de 4 bits el orden de magnitud baja a decenas de MB (estimación basada en el tamaño, no en datos del autor).
- GPU recomendadas: el autor entrenó con LoRA en una Kaggle T4; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: sí, por tamaño cabría en cualquier GPU consumer moderna (RTX 3060, 4060, 4090), aunque no hay cifras publicadas de latencia en esas tarjetas.
- Opciones de despliegue: llama.cpp (etiqueta `llama-cpp` y pesos GGUF), API compatible con OpenAI del autor, NeuralAI Workspace; no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles para este modelo. Como referencia del ecosistema del autor, Nae 3 Lite en hosting CPU (OpenShip) mide 6,77 tokens/s, pero es otro modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralAI Nae1 (SFT v19) | 100,1M | No disponible | Golden-40 35,5/40; PPL 50,68 | Apache 2.0 | Hugging Face, API del autor |
| Nae 3 Mini (mismo autor) | No disponible (repo de 1,67 GB) | No disponible | No disponible | No disponible | Solo local en Workspace |
| Nae 3 Pro (mismo autor) | 4B | No disponible | HumanEval 15/20 en el subconjunto de los primeros 20 | No disponible | API en GPU |
| Nae 2 Vision (mismo autor) | 4,44B | No disponible | No disponible | No disponible | API y Workspace |

No se dispone de datos de modelos de terceros comparables en la información proporcionada; la comparativa se limita a la propia línea de NeuralAI. Nae1 es el único de la familia con pesos abiertos bajo Apache 2.0 y el único entrenado desde cero; Nae 2 Vision y Nae 3 Pro son fine-tunes de pesos abiertos de Qwen según el autor.

## Limitaciones y advertencias

- El gate principal de tool use (Golden-40) no alcanza la barra fijada por el propio autor: 35,5/40 frente a 36,0, con recomendación de NO-SHIP en el gate y despliegue forzado en la capa de servicio para corregir el rol de sistema. Es un caveat relevante para producción.
- Regresión conocida en el cálculo de fechas relativas ("mañana") a partir de la fecha en vivo; en producción se compensa con una capa determinista externa.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- Riesgo de alucinación inherente a un modelo de 100M: solo 31 de 40 respuestas del gate estaban fundamentadas.
- La regresión conversacional de 7/24 y el resultado de livetools de 3/6 indican comportamiento irregular en conversación y herramientas en vivo.
- Licencia Apache 2.0 permite uso comercial, pero el recuento de parámetros del repo no está verificado y el tamaño del repo (5,7 GB) no se corresponde con un modelo de 100M en bf16, por lo que conviene inspeccionar los ficheros antes de desplegar.
- El modelo depende de una capa de servicio propietaria del autor para cubrir sus regresiones; el comportamiento en inferencia puramente local puede diferir del reportado.

## Enlaces

- Hugging Face: https://huggingface.co/Subject-Emu-5259/NeuralAI-Nae1
- Sitio de la empresa: https://www.neuralaicompany.net
- Comparativa de modelos: https://www.neuralaicompany.net/compare/
- Servicios y planes: https://www.neuralaicompany.net/services/
- Código: https://github.com/Subject-Emu-5259/NeuralAI
- Servicio de inferencia: https://github.com/Subject-Emu-5259/nae1-inference
- Banner del modelo: https://huggingface.co/Subject-Emu-5259/NeuralAI-Nae1/resolve/main/neuralai-nae1-banner.png
