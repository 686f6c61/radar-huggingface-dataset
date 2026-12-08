# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit

## Resumen

Aion 1.0 Instruct 2.3B MLX 8-bit es una cuantizacion en formato MLX de 8 bits del modelo microsoft/Aion-1.0-Instruct-2.3B, publicada por Xylolabs. El modelo base es un transformer decoder-only de 2.288.831.488 parametros (2,3B) afinado para instrucciones y conversacion, con soporte para ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones). Esta version concreta esta pensada para ejecutarse en Apple Silicon mediante la libreria mlx-lm.

La relevancia de esta ficha reside en que ofrece una alternativa de pesos cuantizados a 8 bits con una fidelidad muy alta respecto a los pesos BF16 originales: segun la model card, la divergencia KL media es de 0,00047 y la coincidencia top-1 es del 98,96% frente a BF16, con un tamano de solo 2,43 GB. Esto permite desplegar un modelo de 2,3B en equipos con memoria unificada modesta sin renunciar practicamente a la calidad del modelo original.

El modelo esta liberado bajo licencia MIT, lo que facilita su uso comercial, y se distribuye con el codigo de modelado `aion_instruct.py` adaptado a MLX. La ficha se centra en las caracteristicas verificables a partir de la informacion disponible del repositorio y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Aion 1.0 Instruct) |
| Parametros totales | 2.288.831.488 (2,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 8-bit (esta version); existe tambien MLX 4-bit del mismo autor |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), requiere `--trust-remote-code` para cargar `aion_instruct.py` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 2,3B parametros afinado para instrucciones (Instruct). Esta version es una cuantizacion de los pesos a 8 bits en formato MLX, realizada por Xylolabs, que anade un puerto del codigo de modelado (`aion_instruct.py`) para que mlx-lm pueda cargarlo. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es la propia cuantizacion: segun la model card, la version 8-bit mantiene una divergencia KL media de 0,00047 y una coincidencia top-1 del 98,96% respecto a los pesos BF16 evaluados en float32 sobre chat y WikiText-2, con un tamano de 2,43 GB. La version 4-bit del mismo autor baja a 1,64 GB pero con una divergencia KL de 0,01738 y top-1 del 94,17%, lo que ilustra el compromiso entre tamano y fidelidad.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag chat/conversational).
- Afinado para instrucciones (Instruct), lo que permite seguir indicaciones en formato conversacional.
- Soporte multilingue en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Capacidad de razonamiento y generacion de codigo: no se detalla explicitamente en la informacion disponible; no disponible confirmacion especifica.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos Mac con memoria unificada, gracias a su reducido tamano de 2,43 GB y a la integracion con mlx-lm.
- Prototipado rapido en portatiles Mac: al caber en MacBook Pro de 14 pulgadas con chip M5 Max, permite iterar sobre prompts y flujos conversacionales sin depender de GPU dedicada ni de servicios en la nube.
- Atencion al cliente multilingue: con soporte para ocho idiomas, puede atender consultas en espanol, ingles, aleman, frances, italiano, portugues, chino y japones en un mismo despliegue.
- Generacion de texto asistida en aplicaciones de escritorio: integrable en apps nativas de macOS mediante mlx-lm para resumen, redaccion o reescritura de contenido.
- Educacion y tutoria: al ser un modelo Instruct de 2,3B, puede emplearse en entornos educativos para responder preguntas y explicar conceptos en varios idiomas, con requisitos de hardware muy bajos.
- Experimentacion e investigacion: util como modelo de referencia para estudiar el impacto de la cuantizacion 8-bit frente a 4-bit y BF16 en tareas de chat, dado que el autor publica metricas de divergencia KL y top-1.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo se ofrecen metricas de fidelidad de la cuantizacion frente a BF16:

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 2,43 GB | 1,639355661 GB |
| Divergencia KL media (texto mixto) | 0,00047 | 0,01738 |
| Coincidencia top-1 | 98,96% | 94,17% |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 2,43 GB para los pesos en 8-bit; el contexto de 32K anade memoria adicional para KV cache no cuantificada en la informacion disponible.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card lista Mac Studio M5 Max, MacBook Pro 14 pulgadas M5 Max (32 y 40 nucleos de GPU) y Mac Studio M5 Ultra, con configuraciones de 36 GB a 512 GB de memoria unificada.
- Cabe en consumer hardware: si, en equipos Apple Silicon con al menos 36 GB de memoria unificada segun la tabla del autor; no se especifica el minimo real de memoria necesaria.
- Opciones de despliegue: mlx-lm (version 0.32.2 en el ejemplo), con `--trust-remote-code` obligatorio para cargar `aion_instruct.py`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada. La unica comparacion disponible es interna, entre las variantes de cuantizacion del mismo modelo:

| Modelo | Parametros | Contexto | Licencia | Formato | Tamano |
|---|---|---:|---|---|---:|
| Aion 1.0 Instruct 2.3B MLX 8-bit | 2,3B | 32K | MIT | MLX safetensors | 2,43 GB |
| Aion 1.0 Instruct 2.3B MLX 4-bit | 2,3B | 32K | MIT | MLX safetensors | 1,64 GB |
| Aion 1.0 Instruct 2.3B (base, BF16) | 2,3B | no disponible | MIT | safetensors | no disponible |

Comparativa con modelos alternativos de otros autores: no disponible.

## Limitaciones y advertencias

- Requiere `--trust-remote-code` para cargar el codigo de modelado `aion_instruct.py`, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de usarlo en produccion.
- Solo es compatible con MLX y Apple Silicon; no esta pensado para GPU NVIDIA ni para otros runtimes sin conversion adicional.
- La cuantizacion 8-bit introduce una divergencia pequena pero no nula frente a BF16 (KL 0,00047, top-1 98,96%); para tareas muy sensibles a la precision puede ser preferible el modelo base.
- No se han publicado resultados de benchmarks estandar, por lo que el rendimiento real en tareas como codigo, matematicas o razonamiento no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se detallan mitigaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de idioma: aunque declara ocho idiomas, no se especifica el nivel de calidad por idioma.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de licencia y las atribuciones correspondientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Licencia: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit/blob/main/LICENSE
- Benchmarks: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
