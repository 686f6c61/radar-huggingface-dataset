# Xylolabs/Aion-1.0-Instruct-2.3B-GGUF

## Resumen

Aion 1.0 Instruct 2.3B GGUF es la distribucion cuantizada en formato GGUF del modelo instructivo Aion 1.0 Instruct 2.3B desarrollado por Microsoft, publicada por Xylolabs. El modelo base cuenta con aproximadamente 2.289 millones de parametros (2,29 B) y esta disenado para generacion de texto conversacional multilingue. Esta version GGUF permite ejecutar el modelo en llama.cpp, lo que lo hace accesible en hardware de consumo sin necesidad de GPU de datacenter.

La relevancia de esta publicacion radica en que el modelo emplea una arquitectura propia denominada `aion` que el llama.cpp estandar no reconoce; por ello, Xylolabs distribuye un parche (`aion-llama.cpp.patch`) que anade soporte para dicha arquitectura. Ademas, el repositorio incluye un amplio abanico de cuantizaciones (desde F16 hasta IQ1_S) con metricas de divergencia KL frente a una referencia en f32, lo que permite evaluar con rigor el coste en calidad de cada nivel de compresion.

El modelo soporta ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones) y se distribuye bajo licencia MIT, lo que facilita su uso comercial. Con un contexto de 32.768 tokens segun la configuracion de ejemplo de llama.cpp, se posiciona como una opcion ligera para tareas de chat y generacion de texto en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura propietaria `aion`, no soportada por llama.cpp estandar sin parche) |
| Parametros totales | 2.288.831.488 (2,29 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q2_K, IQ4_NL, Q3_K_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es `microsoft/Aion-1.0-Instruct-2.3B`, un transformer de 2,29 mil millones de parametros con una arquitectura denominada `aion` que requiere un parche especifico para funcionar en llama.cpp. La model card de esta distribucion GGUF no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo base de Microsoft, que no se incluye en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion llevado a cabo por Xylolabs, que incluye una matriz de importancia (`Aion-1.0-Instruct-2.3B.imatrix.gguf`) para las cuantizaciones IQ, y la publicacion de metricas de divergencia KL y acuerdo top-1 frente a una referencia en f32 sobre pesos BF16, evaluadas en tres conjuntos (WikiText-2, Chat y Held-out). Esto permite seleccionar el nivel de cuantizacion en funcion del compromiso entre tamano y fidelidad. El repositorio tambien incluye cuantizaciones por debajo de 4,5 bits por peso (IQ3_XXS, IQ2_*, IQ1_*) orientadas a entornos con memoria muy limitada, marcadas como "pending".

## Capacidades

- Generacion de texto conversacional multi-turno en ocho idiomas (en, de, es, pt, it, fr, zh, ja).
- Razonamiento basico y respuesta a instrucciones en formato chat (modelo instructivo).
- Generacion de codigo y matematicas: capacidad esperable en un modelo instructivo de 2,3 B, aunque no se documentan resultados especificos en la informacion disponible.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp, lo que habilita el formato conversacional correcto.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con infraestructura de inferencia tipo API.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion proporcionada.

## Casos de uso

- Chat de atencion al cliente en varios idiomas: el modelo cubre ocho idiomas y un contexto de 32.768 tokens, suficiente para conversaciones multi-turno con historial extenso en un servidor ligero con llama.cpp.
- Asistente de escritorio o embebido: las cuantizaciones IQ2 e IQ3 (entre 0,68 y 1,18 GB) permiten ejecutar el modelo en dispositivos con poca RAM o en CPU, ideal para asistentes locales sin conexion.
- Generacion de texto en produccion con presupuesto de memoria ajustado: la cuantizacion Q4_K_M (1,57 GB) ofrece un KL de 0,00716 y un acuerdo top-1 del 95,24 % en WikiText-2, un equilibrio razonable para pipelines de generacion masiva.
- Prototipado rapido de aplicaciones conversacionales: al estar en GGUF y ser compatible con llama.cpp, se puede desplegar en minutos con `llama-server` y la flag `--jinja`, sin necesidad de infraestructura GPU dedicada.
- Traduccion y generacion multilingue: con soporte para espanol, aleman, portugues, italiano, frances, chino y japones, es util para tareas de generacion de contenido en varios idiomas desde una unica instancia.
- Educacion y tutoria automatizada: el modelo instructivo puede responder preguntas y mantener dialogos guiados; su tamano reducido permite desplegarlo en laboratorios docentes con GPUs de consumo.
- Filtrado y clasificacion de texto en local: su bajo coste de inferencia lo hace adecuado para tareas de preprocesamiento o generacion de resumenes en entornos con recursos limitados.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a referencia f32), no benchmarks de tareas como MMLU o HumanEval:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| F16 | 4,59 GB | 0,00027 | 98,92 % | 0,00019 | 99,25 % | 0,00025 | 98,96 % |
| Q8_0 | 2,44 GB | 0,00212 | 97,61 % | 0,00180 | 98,12 % | 0,00238 | 97,25 % |
| Q6_K | 2,03 GB | 0,00272 | 97,17 % | 0,00292 | 97,65 % | 0,00320 | 96,97 % |
| Q5_K_M | 1,77 GB | 0,00404 | 96,34 % | 0,00388 | 97,30 % | 0,00454 | 96,43 % |
| Q4_K_M | 1,57 GB | 0,00716 | 95,24 % | 0,00656 | 96,46 % | 0,00787 | 95,31 % |
| Q4_K_S | 1,40 GB | 0,01446 | 93,84 % | 0,01298 | 95,16 % | 0,01687 | 93,16 % |
| IQ4_XS | 1,28 GB | 0,02268 | 92,24 % | 0,02136 | 93,87 % | 0,02575 | 91,43 % |
| IQ3_M | 1,18 GB | 0,04580 | 89,40 % | 0,04892 | 90,67 % | 0,05419 | 87,92 % |
| Q2_K | 1,01 GB | 0,17564 | 79,48 % | 0,17004 | 83,64 % | 0,20950 | 77,38 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 0,7 GB (IQ1_S) hasta 4,6 GB (F16), segun la cuantizacion elegida.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones Q4 o inferiores; RTX 3060, RTX 4060 o superiores para Q8_0 y F16 con comodidad. En datacenter, A100 o H100 no son necesarias para este tamano, pero funcionarian.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones caben en GPUs consumer modernas (GTX 1060 6 GB en adelante para Q4_K_M; incluso integradas con suficiente RAM compartida para IQ2/IQ1).
- Opciones de despliegue: llama.cpp (con el parche `aion-llama.cpp.patch` y la flag `--jinja` obligatoria), `llama-server` para API compatible con endpoints. No se documenta soporte en vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El uso de `-ngl 99` en los ejemplos sugiere descarga completa de capas en GPU para maximo rendimiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar directamente con alternativas. A continuacion se comparan caracteristicas estructurales con modelos de tamano similar:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Aion 1.0 Instruct 2.3B (este) | 2,29 B | 32.768 | 8 | MIT | GGUF, safetensors |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 | multilingue | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-3B-Instruct | 3,21 B | 128.000 | 8 | Llama 3.2 Community | safetensors, GGUF |
| Phi-3.5-mini-instruct | 3,82 B | 128.000 | multilingue | MIT | safetensors, GGUF |

La comparativa de rendimiento en tareas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un parche especifico de llama.cpp (`aion-llama.cpp.patch`) sobre un commit concreto (`e4b620af19f02960dea7a3a81de7c5805aa3a333`); el llama.cpp estandar no reconoce la arquitectura `aion`, lo que anade complejidad de despliegue y mantenimiento.
- La flag `--jinja` es obligatoria para el correcto funcionamiento del formato chat.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_XXS, IQ2_*, IQ1_*) estan marcadas como "pending" y degradan notablemente la fidelidad (Q2_K baja al 79,48 % de acuerdo top-1 en WikiText-2), por lo que no se recomiendan para produccion que requiera calidad.
- Riesgo de alucinacion: inherente a modelos de 2,3 B; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar sesgos derivados de los datos de entrenamiento del modelo base.
- Limitaciones de idioma: aunque soporta ocho idiomas, no se aportan metricas por idioma que permitan evaluar la calidad relativa en espanol u otros.
- Licencia MIT: permite uso comercial sin restricciones adicionales, si bien conviene verificar la licencia del modelo base de Microsoft.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Parche de llama.cpp: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/aion-llama.cpp.patch
- Matriz de importancia: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/Aion-1.0-Instruct-2.3B.imatrix.gguf
- Licencia: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
