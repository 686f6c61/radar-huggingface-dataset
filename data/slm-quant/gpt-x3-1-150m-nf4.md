# SLM-Quant/GPT-X3.1-150M-NF4

## Resumen
GPT-X3.1-150M-NF4 es un checkpoint cuantizado en 4 bits con el metodo NF4 de bitsandbytes del modelo base AxiomicLabs/GPT-X3.1-150M, publicado por SLM-Quant. El modelo original emplea una arquitectura hibrida personalizada GDN2/GQA y, segun la nomenclatura, tiene aproximadamente 150 millones de parametros. Esta version mantiene la implementacion original mediante codigo remoto y reduce el peso de los modulos lineales a NF4 con doble cuantizacion.

La relevancia practica del autor radica en la reduccion de huella de memoria: el checkpoint de pesos ocupa 127,71 MiB y el directorio completo 132,28 MiB, lo que facilita su almacenamiento y distribucion. Sin embargo, es un checkpoint de bitsandbytes para Transformers y no un GGUF, por lo que no es directamente compatible con llama.cpp, lo que limita sus vias de despliegue y su comportamiento en hardware de consumo.

La informacion publicada no incluye idiomas soportados, longitud de contexto, datos de entrenamiento ni resultados de calidad. El benchmark proporcionado mide un unico escenario de velocidad en una Tesla T4, con 3,16 tokens/s, y el propio autor advierte de que no establece equivalencia con el modelo en precision completa.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido GDN2/GQA personalizado (GPT-X3.1) con implementacion de codigo remoto |
| Parametros totales | Aproximadamente 150M segun la denominacion del modelo; recuento no verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 de 4 bits con doble cuantizacion activada; dtype de computo FP16; 276 modulos lineales cuantizados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con configuracion y modulos de bitsandbytes; compatible con transformers mediante `trust_remote_code` |

## Arquitectura y entrenamiento
El modelo base GPT-X3.1-150M utiliza una arquitectura hibrida GDN2/GQA personalizada. En esta version cuantizada se conserva esa arquitectura y la implementacion personalizada se distribuye junto con el checkpoint, de modo que la carga exige Transformers con soporte de codigo remoto y un entorno compatible con bitsandbytes.

La cuantizacion NF4 se aplica a las capas lineales compatibles: se cuantizaron 276 modulos lineales con doble cuantizacion y dtype de computo FP16. Otros parametros y componentes pueden conservar su representacion en coma flotante original. No se dispone de informacion sobre corpus de entrenamiento, numero de tokens, composicion de datos, tecnicas de alineamiento como RLHF o DPO ni innovaciones de decodificacion adicionales. Tampoco se han publicado resultados que cuantifiquen la perdida de calidad respecto al modelo original.

## Capacidades
- Generacion de texto autoregresiva mediante la libreria Transformers.
- Carga con codigo remoto conservando la implementacion personalizada GPT-X3.1.
- Inferencia en FP16 como dtype de computo tras la cuantizacion NF4 de las capas lineales.
- Carga mediante `AutoTokenizer` y `AutoModelForCausalLM` con `device_map="auto"`.
- Capacidades multilingues: no disponibles segun la informacion publicada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multipaso: no disponible.
- Vision, audio o modo de razonamiento explicito: no disponible.
- Compatibilidad con GGUF o llama.cpp: no disponible; el autor indica explicitamente que no se incluyen ficheros GGUF ni se afirma soporte para llama.cpp.

## Casos de uso
- Prototipado rapido de generacion de texto en entornos con Transformers y bitsandbytes: permite generar completaciones con `max_new_tokens` y `do_sample=False` sobre prompts cortos; es adecuado para validar la carga del checkpoint y la integracion del codigo remoto antes de pasar al modelo base.
- Evaluacion de cuantizacion de modelos pequenos: sirve para comparar el checkpoint NF4 con el modelo original en tareas acotadas de generacion y medir el efecto de la cuantizacion en memoria y salida.
- Experimentos academicos de arquitecturas hibridas GDN2/GQA: el checkpoint permite ejecutar la arquitectura personalizada sin depender del modelo completo, aunque debera validarse la calidad frente al original.
- Demos de bajo consumo de almacenamiento: el directorio de 132,28 MiB facilita su inclusion en repositorios de ejemplo o cuadernos de introduccion a la cuantizacion NF4.
- Integracion en pipelines de investigacion con Transformers: puede cargarse con `trust_remote_code=True` y `device_map="auto"` para pruebas de inferencia en scripts de Python.
- Formacion sobre cuantizacion con bitsandbytes: sirve como caso practico para explicar NF4, doble cuantizacion y la diferencia entre checkpoints de bitsandbytes y formatos GGUF.

## Benchmarks y rendimiento
La model card incluye una medicion de velocidad de extremo a extremo, no de calidad:

| Medicion | Resultado |
|---|---:|
| GPU | Tesla T4 |
| Longitud del prompt | 15 tokens |
| Tokens generados por ejecucion | 64 |
| Repeticiones | 3 |
| Tiempo medio de generacion | 20,266 s |
| Velocidad media | 3,16 tokens/s |
| Metodo de medicion | Transformers y bitsandbytes |

No se han publicado resultados de benchmarks de calidad como MMLU, HumanEval o GSM8K en la informacion disponible. El autor indica que estas mediciones no establecen calidad ni equivalencia con el modelo en precision completa.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. El checkpoint de pesos ocupa 127,71 MiB y el directorio 132,28 MiB, pero la VRAM real depende de la carga de codigo remoto, el tokenizador, el contexto y las capas no cuantizadas.
- GPU recomendadas: la unica GPU documentada es la Tesla T4, con 3,16 tokens/s en el escenario de 15 tokens de prompt y 64 tokens generados.
- Cabe en GPU de consumo: no confirmado. Por tamano del checkpoint, es plausible en GPUs con suficiente memoria, pero la compatibilidad con bitsandbytes y la arquitectura personalizada deben validarse; no se proporciona lista de GPUs de consumo compatibles.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, aceleracion mediante `accelerate` y cuantizacion con bitsandbytes. No hay soporte GGUF ni llama.cpp; Ollama, vLLM o TGI no aparecen documentados.
- Latencia y throughput estimados: 20,266 s para 64 tokens generados en Tesla T4, equivalente a 3,16 tokens/s.
- Dependencias: `torch`, `transformers`, `accelerate`, `bitsandbytes` y `safetensors`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLM-Quant/GPT-X3.1-150M-NF4 | Aproximadamente 150M (no verificado) | No disponible | NF4 de bitsandbytes, safetensors, sin GGUF | Apache-2.0 | Hugging Face, Transformers con codigo remoto |
| AxiomicLabs/GPT-X3.1-150M | Aproximadamente 150M (no verificado) | No disponible | Precision original del modelo base | No disponible en la informacion proporcionada | Modelo base en Hugging Face |
| Alternativas comparables de modelos pequenos cuantizados | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de resultados comparativos de calidad ni de modelos alternativos concretos en la informacion proporcionada.

## Limitaciones y advertencias
- La conversacion o generacion en tareas generales no esta evaluada: no hay benchmarks de calidad publicados.
- La cuantizacion NF4 puede degradar la fidelidad de las salidas respecto al modelo base; el autor no demuestra equivalencia con el modelo en precision completa.
- Riesgo de alucinacion: no disponible; al no haber evaluacion de calidad, no puede acotarse.
- Idiomas soportados no disponibles; no debe asumirse una cobertura multilingue.
- Longitud de contexto no disponible; no debe asumirse una ventana larga.
- No es compatible con GGUF ni con llama.cpp; el despliegue depende de Transformers, codigo remoto y bitsandbytes.
- La carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio y revisar su procedencia antes de usarlo en produccion.
- El recuento de parametros de 150M no esta verificado; no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- Licencia Apache-2.0 declarada, pero la redistribucion esta sujeta a la licencia aplicable del modelo original y a los terminos del autor; conviene revisar ambos.
- La velocidad documentada (3,16 tokens/s en Tesla T4) es un unico escenario de prueba y depende del hardware y de la carga de trabajo; no debe generalizarse.
- No se proporcionan datos de sesgos, toxicidad ni seguridad.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Quant/GPT-X3.1-150M-NF4
- Modelo base: https://huggingface.co/AxiomicLabs/GPT-X3.1-150M
- Imagen de benchmark: size_vs_speed.png dentro del repositorio de Hugging Face
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
