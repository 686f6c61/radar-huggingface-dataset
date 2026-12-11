# TheMelonGod/Falcon3-1B-Base-exl3

## Resumen

Falcon3-1B-Base-exl3 es una cuantizacion del modelo base Falcon3-1B-Base, desarrollado originalmente por el Technology Innovation Institute (TII) de Abu Dabi y cuantizado por el usuario TheMelonGod mediante ExLlamaV3 (EXL3) en su version 1.4.4. El repositorio no contiene pesos en precision completa, sino un conjunto de variantes cuantizadas en formato EXL3 con distintos regimenes de bits por peso (bpw), desde 2,0 hasta 8,0 bpw, con configuraciones de 6 y 8 head-bits.

El modelo subyacente es un transformer decoder-only de aproximadamente 1.000 millones de parametros, entrenado desde cero por TII sobre un corpus de varios billones de tokens y disenado para cubrir tareas de generacion de texto en ingles, frances, espanol y portugues. La version cuantizada persiste el caracter base del original: no incorpora ajuste por instrucciones ni alineamiento conversacional, por lo que su uso previsto es la continuacion de texto y el ajuste fino posterior.

La relevancia de esta publicacion es practica: permite ejecutar un modelo multilingue de 1B parametros en GPU de consumo con un consumo de VRAM que, en las variantes de 4,0 bpw o inferiores, se situa en el entorno de 1 GB o menos para los pesos. El repositorio ocupa 16,0 GB en total porque aloja todas las variantes en ramas separadas, no porque una sola de ellas requiera ese espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Falcon3-1B-Base) |
| Parametros totales | aproximadamente 1.000 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) en 2,0, 2,25, 2,5, 3,0, 4,0, 5,0, 6,0, 7,0 y 8,0 bpw; variantes de 6 y 8 head-bits |
| Idiomas soportados | en, fr, es, pt |
| Licencia | falcon-llm-license (TII Falcon Terms and Conditions) |
| Formato de pesos | safetensors con cuantizacion EXL3 |
| Version de herramienta de cuantizacion | EXL3 1.4.4 |
| Tamano del repositorio | 16,0 GB (todas las ramas agregadas) |
| Pipeline | text-generation |
| Fecha de creacion | 2026-08-27 |

## Arquitectura y entrenamiento

El modelo original Falcon3-1B-Base es un transformer decoder-only denso de la familia Falcon3 de TII. La informacion disponible en esta ficha no detalla la composicion exacta del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO; al tratarse de una variante *base*, es esperable que no incluya alineamiento por preferencias, pero este extremo no se confirma en la documentacion consultada. Tampoco se especifican innovaciones de atencion (como atencion linear o decodificacion especulativa) para esta variante concreta.

La aportacion tecnica de este repositorio es la cuantizacion con ExLlamaV3, un esquema de cuantizacion de pesos con escalas por grupo y head-bits configurables que busca preservar la calidad del modelo original a regimenes bajos de bits. El autor publica una matriz de variantes que combina bpw (2,0 a 8,0) con 6 u 8 head-bits, lo que permite ajustar el compromiso entre fidelidad y huella de memoria. Las variantes de 8,0 y 7,0 bpw se ofrecen en ambas configuraciones de head-bits; el resto solo en 6 head-bits. No se documentan en la informacion disponible los pasos de calibracion, el dataset de calibracion ni las metricas de degradacion por variante.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo base, sin ajuste por instrucciones).
- Cobertura multilingue en ingles, frances, espanol y portugues.
- Base para ajuste fino supervisado y para tareas de *prompting* few-shot mediante completado.
- Inferencia de baja latencia en GPU de consumo gracias al regimen de cuantizacion EXL3.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo *thinking*, vision ni audio.
- No se documenta una ventana de contexto concreta; debe consultarse la model card del modelo base.

## Casos de uso

- Prototipado rapido en estaciones de trabajo con GPU de consumo: las variantes de 2,0 a 4,0 bpw permiten cargar el modelo en tarjetas con 4-8 GB de VRAM y validar pipelines de generacion antes de escalar a modelos mayores.
- Generacion de texto en lote para enriquecimiento de datos: el modelo puede producir continuaciones y variaciones de textos en cuatro idiomas para tareas de aumento de dataset, con throughput alto al ser un 1B cuantizado.
- Ajuste fino especifico de dominio: al ser una variante *base*, sirve como punto de partida para SFT sobre corpus juridicos, medicos o tecnicos en espanol o portugues, donde el alineamiento conversacional no es requisito.
- Servicio de autocompletado y continuacion en editores o herramientas internas: la baja huella de memoria permite mantener la instancia residente y responder con latencia reducida en entornos de un solo usuario.
- Experimentacion con tecnicas de cuantizacion: el repositorio ofrece una matriz controlada de bpw y head-bits sobre el mismo modelo, util para estudiar la degradacion de calidad en funcion de la compresion.
- Evaluacion comparativa de modelos pequenos multilingues: sirve como linea base de 1B parametros en benchmarks de en/fr/es/pt antes de invertir en modelos de mayor tamano.
- Despliegue en entornos con restricciones de memoria (edge servers, contenedores limitados): las variantes de 2,0-2,5 bpw reducen los pesos a una fraccion de GB, facilitando su inclusion en imagenes de contenedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplejidad por variante de bpw, y tampoco se aportan datos del modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para pesos (aproximada, calculada a partir de bpw y 1B parametros, sin overhead de cache KV ni de contexto):
  - 2,0 bpw: en torno a 0,25-0,3 GB.
  - 2,5 bpw: en torno a 0,3-0,4 GB.
  - 3,0 bpw: en torno a 0,4 GB.
  - 4,0 bpw: en torno a 0,5 GB.
  - 5,0 bpw: en torno a 0,6-0,7 GB.
  - 6,0 bpw: en torno a 0,75-0,8 GB.
  - 7,0 bpw: en torno a 0,9 GB.
  - 8,0 bpw: en torno a 1,0-1,1 GB.
- El overhead real de VRAM incluye cache KV y buffers de ExLlamaV3; para contextos largos puede superar con holgura el tamano de los pesos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de ExLlamaV3. Las variantes de 4,0 bpw o inferiores caben en GTX 1660, RTX 3050, RTX 4060 y superiores; las de 8,0 bpw caben en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo: si, en toda la gama consumer reciente, incluidas tarjetas de 4-8 GB para las variantes de bits bajos.
- Opciones de despliegue: ExLlamaV3 (formato nativo), tabbyAPI y otros servidores compatibles con EXL3. No es compatible con llama.cpp, Ollama ni vLLM sin conversion previa a otro formato (GGUF o safetensors en precision completa).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Falcon3-1B-Base-exl3 (esta ficha) | ~1B | no disponible | en, fr, es, pt | falcon-llm-license | EXL3 safetensors |
| tiiuae/Falcon3-1B-Base | ~1B | no disponible | en, fr, es, pt | falcon-llm-license | safetensors (BF16) |
| Falcon3-1B-Instruct | ~1B | no disponible | en, fr, es, pt | falcon-llm-license | safetensors (BF16) |
| Llama 3.2 1B | ~1,2B | 128k (segun model card de Meta) | multilingue amplio | Llama 3.2 Community License | safetensors, GGUF |

La comparativa se limita a parametros, licencia y formato porque no hay datos de rendimiento publicados en la informacion disponible para esta variante. Frente al modelo base original, la diferencia es exclusivamente el formato cuantizado y la consiguiente reduccion de VRAM; frente a Falcon3-1B-Instruct, la ausencia de alineamiento conversacional en esta variante limita su uso directo en chat.

## Limitaciones y advertencias

- Al ser un modelo *base*, no esta alineado para seguir instrucciones ni para mantener conversaciones; su salida puede ser incoherente en formatos de chat sin ajuste previo.
- Riesgo de alucinacion y de perpetuacion de sesgos presente en el corpus de entrenamiento original; no se documentan evaluaciones de sesgo en la informacion disponible.
- No se especifica la longitud de contexto soportada; utilizar contextos largos sin confirmacion puede degradar la calidad o provocar errores.
- La cobertura linguistica declarada se limita a en, fr, es y pt; el rendimiento en otras lenguas no esta garantizado.
- La licencia falcon-llm-license impone condiciones de uso comercial que deben revisarse en los terminos de TII antes de cualquier despliegue en produccion; no es una licencia permisiva tipo Apache 2.0.
- El formato EXL3 solo es utilizable con ExLlamaV3 y servidores compatibles; no hay pesos GGUF en este repositorio, lo que excluye llama.cpp y Ollama sin conversion adicional.
- Las variantes de 2,0-2,5 bpw pueden presentar degradacion de calidad apreciable; no se aportan metricas de perplejidad que cuantifiquen esa perdida.
- El repositorio tiene un numero muy bajo de descargas y likes, y no cuenta con validacion de la comunidad; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- El autor ofrece variantes adicionales bajo peticion, lo que implica que la matriz publicada puede no ser definitiva.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/TheMelonGod/Falcon3-1B-Base-exl3
- Modelo base: https://huggingface.co/tiiuae/Falcon3-1B-Base
- Organizacion TII en Hugging Face: https://huggingface.co/tiiuae
- Licencia Falcon LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Perfil del autor de la cuantizacion: https://huggingface.co/TheMelonGod
- Herramienta de cuantizacion (ExLlamaV3), autor referenciado: https://huggingface.co/turboderp
