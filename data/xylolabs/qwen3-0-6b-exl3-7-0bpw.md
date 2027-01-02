# Xylolabs/Qwen3-0.6B-EXL3-7.0bpw

## Resumen
Qwen3-0.6B-EXL3-7.0bpw es una version cuantizada en formato EXL3 (ExLlamaV3) de Qwen/Qwen3-0.6B, publicada por Xylolabs en el Hub de Hugging Face. La cuantizacion emplea una precision media de 7,0 bits por peso (bpw) y esta empaquetada en un unico archivo `model.safetensors` de 0,815 GB, con el tokenizer original y la plantilla de chat de Qwen3 incluidas. Se distribuye bajo licencia Apache-2.0.

Qwen3-0.6B es el modelo mas pequeno de la familia Qwen3 y esta orientado a generacion de texto, conversacion y tareas sencillas de razonamiento y codigo en entornos con recursos muy limitados. El objetivo de la cuantizacion ExLlamaV3 es reducir la huella de memoria manteniendo una fidelidad de salida alta frente al modelo BF16 original; segun la model card, el autor reporta una divergencia KL media de 0,00317 y una coincidencia top-1 del 96,75 %.

La relevancia de esta ficha radica en su formato: EXL3 (ExLlamaV3) es un formato de cuantizacion pensado para GPU consumer, con kernels optimizados en CUDA. El repo esta orientado a ejecutatior mediante TabbyAPI u otros backends compatibles con ExLlamaV3, y no es una cuantizacion GGUF. Ademas, el modelo cuantizado conserva los metadatos de su modelo base (107.451.008 parametros de pesos en el Hub, aproximadamente 0,6B con embeddings), lo que permite usarlo como modelo de pruebas rapidas, demos locales o pipelines de evaluacion comparativa de tecnicas de cuantizacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Qwen3 del modelo base) |
| Parametros totales | 107.451.008 parametros de pesos (modelo base Qwen3-0.6B, aproximadamente 0,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), 7,0 bits por peso (bpw), empaquetado en un archivo safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (EXL3); libreria requerida: exllamav3 / ExLlamaV3 |
| Tamano en disco | 0,815 GB (tamano del repo: 0,8 GB) |
| Modelo base | Qwen/Qwen3-0.6B (commit c1899de289) |
| Pipeline | text-generation |
| Compatibilidad | TabbyAPI (ExLlamaV3), backends con soporte EXL3 |

## Arquitectura y entrenamiento
La arquitectura es la del modelo base Qwen3-0.6B: un transformer decoder-only denso, sin mezcla de expertos, con la arquitectura habitual de Qwen3 (atención estándar, tokenizer propio y plantilla de chat de Qwen3). El modelo original esta entrenado y postentrenado por el equipo de Qwen/Nombre de la organizacion, y esta etiquetado como "conversational" y "text-generation". Esta ficha sintetizada no aporta datos sobre token de entrenamiento, composicion del dataset ni sobre si hubo RLHF, DPO u otras fases de alineacion; esa informacion deberia consultarse en la model card del modelo base.

La innovacion de esta publicacion es la cuantizacion: Xylolabs ha aplicado la tecnica EXL3 de ExLlamaV3, que combina cuantizacion de pesos en formato empaquetado de 7,0 bits por peso con kernels CUDA de inferencia especificos. Segun la model card, la evaluacion se realizo en una NVIDIA H200 con ExLlamaV3 1.7.5, midiendo la divergencia KL y la coincidencia top-1 con el modelo BF16 de referencia sobre 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out. El resultado reportado es una KL media de 0,003171674 y una coincidencia top-1 media del 96,7505 %, con un archivo final de 0,815 GB.

## Capacidades
- Generacion de texto y conversacion multi-turno en el estilo de Qwen3, con la plantilla de chat original incluida.
- Razonamiento basico y resolución de problemas sencillos, tareas de matematicas y preguntas de cultura general compatibles con un modelo de aproximadamente 0,6B.
- Generacion y comprension de codigo de complejidad baja a media, adecuada para autocompletado, snippets y scripting.
- Uso en modo chat o modo base segun el prompt y la configuracion del plantilla de chat de Qwen3.
- Soporte de cuantizacion EXL3 con kernels rapidos en GPU, pensado para despliegues locales.
- Capacidades multilingues no confirmadas de forma especifica en la informacion de esta ficha.
- No se documentan capacidades de vision, audio, tool calling, function calling ni agentes en la informacion disponible; no se asume soporte de modo thinking explicito en esta cuantizacion aunque el modelo base Qwen3 pueda mencionar etiquetas think.

## Casos de uso
- Demo local de Qwen3 en portatil o GPU consumer: al ocupar aproximadamente 0,8 GB en disco y una VRAM mínima en inferencia, se puede cargar en tarjetas como RTX 3060, RTX 4060 o incluso integradas con memoria compartida, siempre que el backend ExLlamaV3 sea compatible.
- Evaluacion de técnicas de cuantizacion: este checkpoint es util como referencia en estudios comparativos de KL y top-1 frente a otras cuantizaciones del mismo modelo base (bitsandbytes, GGUF Q4/Q6/Q8), gracias a que la model card publica metricas reproducibles.
- Chat de bajo coste en entornos con presupuesto de memoria muy estricto: integrado en TabbyAPI o en servicios compatibles con la API de ExLlamaV3, actua como endpoint conversacional para pruebas de integracion y prototipos.
- Autocompletado y asistencia de codigo en IDE local: por su tamano reducido y velocidad de inferencia, puede desplegarse como backend de extensiones tipo Continue o similares en equipos de desarrollo modestos, asumiendo que la calidad estara limitada por el tamano del modelo base.
- Generacion de plantillas, resumenes y reescritura de texto en batch pequeño en pipelines de datos: util cuando no se dispone de GPU grande y se necesita un modelo rapido para tareas repetitivas.
- Benchmark de infraestructura y pruebas de regresion: sirve como modelo "canario" para validar despliegues de ExLlamaV3, TabbyAPI, monitoreo y latencias en nuevas máquinas o configuraciones.
- Educacion y aprendizaje de cuantizacion: el repo permite estudiar la estructura de pesos EXL3, su empaquetado y su diferencia con otros formatos como GGUF o AWQ, con un modelo lo bastante pequeno para inspeccionar casi en su totalidad.

## Benchmarks y rendimiento
Segun la model card, la evaluacion se realizo con ExLlamaV3 1.7.5 sobre una NVIDIA H200, comparando el checkpoint cuantizado con el modelo BF16. La metrica reportada es la divergencia KL y la coincidencia top-1.

| Metrica | Valor |
|---|---|
| WikiText-2 KL | 0,001907826 |
| Chat KL | 0,003835094 |
| Held-out KL | 0,003772103 |
| Media KL | 0,003171674 |
| Coincidencia top-1 media | 96,7505 % |
| Tamano del archivo | 0,815000 GB |
| Precision efectiva | 7,0 bpw |
| Ventanas evaluadas | 80 WikiText-2, 40 chat, 40 held-out |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible para este checkpoint cuantizado. Para esos benchmarks habria que consultar la model card de Qwen/Qwen3-0.6B, que no esta incluida en el material proporcionado.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1-1,5 GB, correspondiente al peso de 0,815 GB mas reservas para cache KV y activaciones; la cifra exacta depende de la longitud de contexto configurada en el backend.
- GPU recomendadas para maxima velocidad: NVIDIA H200 (entorno de benchmarking reportado), H100, A100, L40S, RTX 6000 Ada o RTX 4090; todas ellas muy por encima de los requisitos reales del modelo.
- Cabe en GPU consumer: si, con holgura, en modelos como RTX 3060 (12 GB), RTX 3070/4060/4070, RTX 4090 (24 GB) e incluso en GPUs con 4 GB si el backend y el contexto lo permiten.
- No cabe o requiere streaming en GPU muy antiguas sin soporte CUDA adecuado para ExLlamaV3 (por ejemplo, tarjetas con compute capability inferior a 8.0 segun lo que exija el backend).
- Opciones de despliegue: ExLlamaV3 / TabbyAPI (ruta oficial de la model card), viseguro con ExLlamaV3, Posible integracion en text-generation-webui con el motor ExLlamaV3; no GGUF ni llama.cpp, y por tanto no soportado por Ollama ni TGI en su configuracion estandar.
- Latencia y throughput estimados: no disponibles; no se publican cifras de tokens/s. Dado el tamano del modelo, se espera latencia muy baja en GPU moderna, pero es una estimacion no verificada en la informacion disponible.
- CPU: la inferencia via ExLlamaV3 esta orientada a GPU; el uso exclusivo de CPU no esta documentado como soportado.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-EXL3-7.0bpw (este) | ~0,6B | No disponible | EXL3, 7,0 bpw, safetensors | Apache-2.0 | Hub de Hugging Face, via TabbyAPI/ExLlamaV3 |
| Qwen/Qwen3-0.6B (original) | ~0,6B | No disponible | BF16, safetensors | Apache-2.0 | Hub de Hugging Face |
| Qwen3-0.6B GGUF (cuantizaciones Q4/Q8 tipicas) | ~0,6B | No disponible | GGUF (varios bpw) | Apache-2.0 | Comunidad, llama.cpp/Ollama |
| Meta Llama 3.2 1B / 1B Instruct | ~1B | No disponible | Safetensors, GGUF, various | Llama 3.2 Community License | Hub de Hugging Face |

Notas: la comparativa se limita a caracteristicas conocidas del modelo base y a alternativas de tamano y funcion equivalentes; no se dispone de datos de benchmarks comparativos en la informacion proporcionada. El formato EXL3 de este checkpoint lo hace directamente ejecutable en TabbyAPI y backends ExLlamaV3, mientras que el original Qwen3-0.6B y los GGUF son compatibles con mas herramientas pero con menores velocidades o mayores precisiones efectivas.

## Limitaciones y advertencias
- Tamano del modelo: con aproximadamente 0,6B de parametros, el conocimiento factual, el razonamiento complejo y la generacion de codigo avanzado son limitados comparados con modelos de 7B, 14B o mayores.
- Riesgo de alucinacion: alto en preguntas factuales y contextos largos, como es habitual en modelos pequenos; conviene añadir RAG o verificacion en tareas sensibles.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no figuran en la informacion disponible; no se deben asumir capacidades multilingues ni contextos largos sin verificar en el modelo base.
- Formato especifico: el checkpoint EXL3 solo funciona con backends compatibles con ExLlamaV3 (TabbyAPI, text-generation-webui con el motor correspondiente). No es convertible trivialmente a GGUF ni ejecutable en Ollama o llama.cpp.
- Requisitos CUDA: ExLlamaV3 depende de CUDA y de GPUs NVIDIA; no se documenta soporte para ROCm, Metal, CPU ni GPUs integradas.
- Licencia: Apache-2.0 permite uso comercial, pero se debe conservar el texto de la licencia y el NOTICE del modelo base y del repo; verificar las obligaciones de atribucion al redistribuir.
- Dependencia del modelo base: las limitaciones de seguridad, sesgos y alineacion de Qwen3-0.6B se heredan en este checkpoint; no se han documentado ajustes de alineacion adicionales en la cuantizacion.
- Datos de rendimiento limitados: solo se publican metricas de KL y top-1 frente al BF16; no hay evaluaciones de tareas downstream ni de latencia/throughput, por lo que no debe asumirse un rendimiento estandar en produccion sin medirlo.
- Madurez del repo: la publicacion es reciente (1 de enero de 2027) y registra 0 descargas y 0 likes en el momento de la ficha, por lo que la validacion comunitaria es nula.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-EXL3-7.0bpw
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B (commit c1899de289)
- TabbyAPI (backend recomendado por la model card): https://github.com/theroyallab/tabbyAPI
- Repositorio Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark citados en la model card: BENCHMARKS.md y accuracy-by-size.csv dentro del repositorio del modelo
- Licencia y NOTICE: LICENSE y NOTICE dentro del repositorio del modelo
- ExLlamaV3 (proyecto de cuantizacion e inferencia): https://github.com/turboderp-org/exllamav3 (no citado explicitamente en la informacion proporcionada, enlace general del proyecto)
