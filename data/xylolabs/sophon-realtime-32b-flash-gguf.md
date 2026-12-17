# Xylolabs/Sophon-Realtime-32B-Flash-GGUF

## Resumen

Sophon-Realtime-32B-Flash-GGUF es la version cuantizada en formato GGUF del componente de texto (denominado "thinker") del modelo adventists-ai/Sophon-Realtime-32B-Flash, un modelo de 32.762.123.264 parametros (aproximadamente 32,8 mil millones) orientado a generacion de texto conversacional. La conversion y cuantizacion la ha realizado Xylolabs, y el repositorio esta pensado para su uso con llama.cpp en entornos de inferencia local.

El modelo original forma parte de un sistema multimodal de tiempo real que incluye un codificador de audio, un "talker" y voces; esta version GGUF incluye unicamente los pesos del modelo de texto, por lo que no soporta entrada ni salida de audio por si misma. El contexto de referencia indicado en los ejemplos de ejecucion es de 32768 tokens, ampliable segun la configuracion de llama.cpp.

Su relevancia radica en que ofrece una via practica de ejecutar un modelo de 32B en hardware de consumo o servidores modestos mediante cuantizacion GGUF con datos de calibracion imatrix, acompanada de una tabla detallada de degradacion de precision (divergencia KL y acuerdo top-1) frente al modelo BF16 original. La licencia declarada es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de texto tipo transformer, segun el pipeline text-generation; no se detalla en la informacion proporcionada) |
| Parametros totales | 32.762.123.264 (aproximadamente 32,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens en el ejemplo de ejecucion (`-c 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones, uso de MoE o tecnicas hibridas). Se sabe que el modelo original es un sistema multimodal de tiempo real compuesto por un "thinker" de texto, un codificador de audio, un "talker" y voces; esta version GGUF contiene exclusivamente los pesos del "thinker".

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se ha realizado con calibracion imatrix (archivo sidecar `Sophon-Realtime-32B-Flash.imatrix` de 30,60 MB) y se evalua la fidelidad frente al BF16 mediante divergencia KL media y acuerdo top-1 sobre fragmentos de 512 tokens (40 de WikiText-2, 20 de chat y 20 held-out). Requiere llama.cpp en el commit `cd959bae` o posterior.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Inferencia local mediante llama.cpp con soporte de plantillas Jinja (`--jinja`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Cuantizacion con datos imatrix para preservar la precision en rangos bajos de bits.
- No incluye capacidades de audio: el codificador de audio, el talker y las voces del sistema original no estan presentes en este repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en chino o ingles: el modelo puede gestionar dialogos multi-turno con un contexto de hasta 32768 tokens, adecuado para despliegues en estaciones de trabajo con GPU de consumo o servidores con VRAM limitada.
- Chatbot de atencion al cliente en produccion: gracias a la licencia Apache 2.0 y a la disponibilidad de cuantizaciones desde 15,97 GB (Q3_K_M), se puede desplegar en infraestructura propia sin coste de licencia.
- Generacion de texto integrada en aplicaciones de escritorio: mediante llama.cpp se puede embeber el modelo en herramientas locales que requieran privacidad de datos, evitando el envio de informacion a servicios externos.
- Prototipado de pipelines de texto en investigacion: la tabla de degradacion KL por cuantizacion permite elegir el compromiso precision/tamano adecuado (por ejemplo, Q6_K con 98,08% de acuerdo top-1 en WikiText-2 frente a Q4_K_M con 95,73%).
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye datos de referencia (BENCHMARKS.md) utiles para estudiar el impacto de imatrix y distintos esquemas de cuantizacion en modelos de 32B.
- Servidor de inferencia compatible con API de endpoints: el tag `endpoints_compatible` y el uso de `llama-server` permiten exponer el modelo como servicio HTTP para integrarlo en aplicaciones existentes.
- Uso como base para fine-tuning o destilacion en texto: al estar disponible en GGUF y derivar de un modelo BF16 con licencia Apache 2.0, sirve como punto de partida para experimentos posteriores (aunque el fine-tuning directo sobre GGUF no es el flujo habitual).

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados corresponden a la fidelidad de las cuantizaciones frente al modelo BF16 (divergencia KL media y acuerdo top-1 sobre fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 34,82 GB | 0,000685 | 98,81% | 0,000573 | 99,02% | 0,000611 | 98,41% |
| Q6_K | 26,88 GB | 0,002299 | 98,08% | 0,001711 | 98,31% | 0,001823 | 97,84% |
| Q5_K_M | 23,21 GB | 0,004594 | 97,50% | 0,003465 | 97,96% | 0,003409 | 97,31% |
| Q4_K_M | 19,76 GB | 0,013806 | 95,73% | 0,011394 | 96,18% | 0,009583 | 95,72% |
| Q4_K_S | 18,77 GB | 0,016686 | 95,29% | 0,012971 | 96,10% | 0,011656 | 95,14% |
| IQ4_XS | 17,69 GB | 0,020251 | 94,75% | 0,013146 | 96,16% | 0,014480 | 95,06% |
| Q3_K_M | 15,97 GB | 0,050523 | 91,61% | 0,033689 | 93,35% | 0,038118 | 91,82% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: 34,82 GB en Q8_0; 26,88 GB en Q6_K; 19,76 GB en Q4_K_M; 17,69 GB en IQ4_XS; 15,97 GB en Q3_K_M.
- Cache KV en f16: 262.144 bytes por token, es decir, 8,59 GB a 32K de contexto (segun la model card).
- VRAM total aproximada a 32K de contexto: unos 43,4 GB en Q8_0, 28,3 GB en Q4_K_M y 24,6 GB en Q3_K_M (pesos mas cache KV).
- GPU recomendadas: para Q8_0 a contexto completo se requiere hardware tipo A100 80GB, H100 o dos GPU de 24 GB; para Q4_K_M con contexto reducido son viables RTX 4090 (24 GB) o A6000 (48 GB).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4_K_M o inferiores y contexto moderado; en tarjetas de 16 GB solo con Q3_K_M y contexto reducido, o mediante offload parcial a CPU.
- Opciones de despliegue: llama.cpp (requiere commit `cd959bae` o posterior), `llama-server` con `--jinja -ngl 99 -c 32768`; Ollama y vLLM no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa de rendimiento. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-GGUF | 32,8B | 32768 (ejemplo de ejecucion) | Apache 2.0 | GGUF en Hugging Face |
| Modelo base Sophon-Realtime-32B-Flash (BF16) | 32,8B | no disponible | Apache 2.0 | BF16 en Hugging Face |
| Alternativas de ~32B en GGUF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo incluye el modelo de texto ("thinker"); no hay codificador de audio, talker ni voces, por lo que no puede usarse como sistema de voz sin los componentes adicionales del modelo original.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta documentado.
- Las cuantizaciones bajas (Q3_K_M, IQ4_XS) muestran una degradacion notable: Q3_K_M baja al 91,61% de acuerdo top-1 en WikiText-2 y presenta una KL de 0,050523, aproximadamente 74 veces mayor que Q8_0.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier modelo generativo de texto, puede producir contenido incorrecto.
- Sesgos conocidos: no disponibles.
- Requiere una version concreta de llama.cpp (`cd959bae` o posterior); versiones anteriores pueden no cargar correctamente el modelo.
- El contexto maximo nativo no esta documentado; el valor de 32768 proviene del ejemplo de ejecucion y no de una especificacion oficial.
- La licencia Apache 2.0 la declara adventists-ai para el modelo original; Xylolabs solo ha convertido y cuantizado los pesos. Conviene verificar los terminos del modelo base antes de uso comercial.
- El repositorio ocupa 157,1 GB, ya que contiene todas las cuantizaciones; descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-GGUF
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Model card del modelo original: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash/blob/c1707df90481566d21bf99afef5fbc2a39da0fc6/README.md
- Benchmarks detallados: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
