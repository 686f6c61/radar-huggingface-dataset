# omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF

## Resumen

MiniCPM5-15B-A2.5B-llama_cpp-GGUF es un conjunto de builds cuantizados en formato GGUF del modelo MiniCPM5-15B-A2.5B, un modelo de chat de tipo mixture-of-experts (MoE) con 15.000 millones de parametros totales y 2.500 millones activos por token, desarrollado originalmente por OpenBMB. Esta publicacion, mantenida por el usuario omko-ai, empaqueta el modelo para su ejecucion con llama.cpp en GPU o CPU, ofreciendo tres niveles de cuantizacion (IQ2_S, IQ3_XS e IQ4_XS) con tamanos de 5,3 GB, 7,0 GB y 8,6 GB respectivamente.

El interes principal de esta ficha es la eficiencia: al tratarse de un MoE con solo 2,5B de parametros activos, el modelo puede ejecutarse en hardware de consumo con una huella de memoria moderada, manteniendo una ventana de contexto de hasta 524.288 tokens. El autor publica ademas una comparativa frente a otros nueve builds GGUF publicos de terceros, midiendo la fidelidad respecto al modelo original en BF16 mediante la coincidencia del siguiente token y la divergencia KL media (KLD).

La relevancia actual radica en que permite desplegar localmente un modelo de 15B con contexto muy largo en equipos con 8-12 GB de VRAM, con una API compatible con OpenAI a traves de llama-server, lo que facilita su integracion en aplicaciones existentes sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles internos de capas no disponibles |
| Parametros totales | 15.002.556.640 (aproximadamente 15B) |
| Parametros activos | 2,5B por token |
| Longitud de contexto | Hasta 524.288 tokens (segun la model card); 32.768 configurados en el ejemplo de ejecucion |
| Tipos de cuantizacion | IQ2_S (5,3 GB), IQ3_XS (7,0 GB), IQ4_XS (8,6 GB) |
| Idiomas soportados | No disponible en los metadatos; la model card menciona evaluacion con prompts multilingues, pero no lista idiomas |
| Licencia | OOML (license_name: ooml, license: other) |
| Formato de pesos | GGUF (llama.cpp), con pesos completos originales en BF16 en el repo base |
| Entrada | Solo texto |
| Runtime recomendado | llama.cpp build b12969 o superior |
| Tamano del repo | 20,9 GB |
| Receta de cuantizacion | Omko Fit v1 |

## Arquitectura y entrenamiento

El modelo base es MiniCPM5-15B-A2.5B, un modelo de chat con arquitectura mixture-of-experts de 15B parametros totales y 2,5B activos por token. La informacion disponible no detalla el numero de expertos, el numero de capas, la dimension del modelo ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se describen innovaciones tecnicas especificas del modelo base mas alla de su naturaleza MoE.

Lo que si documenta esta publicacion es el proceso de cuantizacion: los builds se generaron con la receta Omko Fit v1 y se evaluaron frente al modelo original en BF16 sobre 1.163.438 tokens, usando las respuestas del propio modelo original a 600 prompts de dominios de chat, programacion, uso de herramientas, matematicas y multilingue. Las metricas empleadas son la coincidencia del siguiente token (same top token) y la divergencia KL media (KLD) sobre los 1.024 tokens mas probables del original. Todos los builds comparados se ejecutaron con el mismo texto, la misma version de llama.cpp y los mismos ajustes.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de conversacion incluida en el modelo base.
- Razonamiento y respuesta a prompts de chat, codigo, matematicas y uso de herramientas, segun los dominios empleados en la evaluacion del autor.
- Ventana de contexto muy larga: hasta 524.288 tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Compatibilidad con API OpenAI a traves de llama-server (`/v1`), lo que habilita integracion con agentes y aplicaciones existentes.
- Capacidad multilingue: la evaluacion incluye prompts multilingues, aunque no se especifican los idiomas soportados.
- Entrada solo texto: no hay soporte de vision ni audio documentado en esta publicacion.
- No se documenta soporte explicito de tool calling ni de modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 524.288 tokens, ejecutandose en un equipo con GPU de consumo gracias a los 2,5B de parametros activos y al build IQ2_S de 5,3 GB.
- Analisis de documentos largos: con la ventana de contexto extendida, es adecuado para resumir o responder preguntas sobre contratos, informes o bases de codigo completas sin trocear el texto.
- Generacion de codigo asistida en local: los prompts de programacion forman parte de la evaluacion del build, y el modelo puede servirse mediante la API compatible con OpenAI para integrarse en editores o pipelines de CI/CD.
- Prototipado de agentes: al exponer una API OpenAI-compatible en `http://localhost:8080/v1`, se puede conectar a frameworks de agentes sin adaptadores adicionales.
- Despliegue en entornos con recursos limitados: el build IQ2_S de 5,3 GB permite ejecutar un modelo de 15B en GPUs de 8 GB o incluso en CPU, con una perdida de fidelidad medida del 89,6% de coincidencia de siguiente token y KLD de 0,096.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye tablas de KLD y coincidencia de token frente a builds de bartowski, maternion y mudler, utiles para elegir el equilibrio entre tamano y calidad en produccion.
- Chatbot de atencion al cliente autoalojado: la combinacion de licencia OOML, ejecucion local y API estandar facilita desplegar un asistente sin enviar datos a terceros, siempre que se revise la licencia para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente al modelo original en BF16, medidas sobre 1.163.438 tokens:

| Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|
| Omko IQ2_S | 5,29 | 89,6% | 0,096 |
| bartowski IQ2_S | 5,29 | 84,3% | 0,205 |
| maternion IQ2_S-2.84bpw | 5,33 | 83,8% | 0,217 |
| mudler APEX-I-Nano | 5,33 | 76,7% | 0,430 |
| Omko IQ3_XS | 7,00 | 92,2% | 0,054 |
| bartowski Q3_K_S | 7,00 | 91,1% | 0,063 |
| bartowski IQ3_XS | 7,00 | 88,2% | 0,141 |
| maternion IQ3_S-3.75bpw | 7,04 | 90,1% | 0,080 |
| mudler APEX-I-Compact | 7,38 | 88,5% | 0,106 |
| Omko IQ4_XS | 8,63 | 94,3% | 0,027 |
| bartowski IQ4_XS | 8,63 | 93,4% | 0,036 |
| maternion IQ4_XS-4.60bpw | 8,63 | 94,3% | 0,026 |

KLD mas baja es mejor. El autor advierte que la KLD depende del texto evaluado y que solo deben compararse builds dentro de la misma columna.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para IQ2_S, 7,0 GB para IQ3_XS y 8,6 GB para IQ4_XS, mas el espacio de la cache KV, que crece con la longitud de contexto configurada (32.768 tokens en el ejemplo).
- GPU recomendadas: no se especifican modelos concretos; el autor indica que funciona en cualquier GPU o CPU soportada por llama.cpp, con builds Vulkan para Linux y Windows y pruebas realizadas en Linux con CUDA.
- Cabe en GPU de consumo: si, los tres builds caben en GPUs de 8 GB (IQ2_S e IQ3_XS con margen para cache KV moderada) y de 12-16 GB (IQ4_XS con contexto amplio).
- Opciones de despliegue: llama.cpp (build b12969 o superior), mediante `llama-server` con API OpenAI-compatible en el puerto 8080; el autor no menciona vLLM, Ollama ni TGI para estos builds GGUF.
- Latencia y throughput estimados: no disponibles. Como referencia estructural, al activar solo 2,5B parametros por token, el coste por token es inferior al de un modelo denso de 15B, pero no hay cifras publicadas.
- Parametros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --min-p 0`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada. La unica comparativa disponible es entre builds GGUF del mismo modelo base (ver seccion de benchmarks), donde los builds de Omko obtienen la mejor coincidencia de siguiente token y la menor KLD en los tres niveles de tamano frente a los de bartowski, maternion y mudler.

| Aspecto | Omko IQ2_S / IQ3_XS / IQ4_XS | bartowski (mismos niveles) | maternion (mismos niveles) | mudler APEX |
|---|---|---|---|---|
| Tamano | 5,29 / 7,00 / 8,63 GB | 5,29 / 7,00 / 8,63 GB | 5,33 / 7,04 / 8,63 GB | 5,33 / 7,38 GB |
| Same top token | 89,6% / 92,2% / 94,3% | 84,3% / 91,1% / 93,4% | 83,8% / 90,1% / 94,3% | 76,7% / 88,5% |
| Mean KLD | 0,096 / 0,054 / 0,027 | 0,205 / 0,063 / 0,036 | 0,217 / 0,080 / 0,026 | 0,430 / 0,106 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos del modelo base ni de los builds cuantizados.
- Riesgo de alucinacion: no hay evaluaciones publicadas de factualidad; como cualquier modelo generativo de chat, existe riesgo de alucinacion, especialmente con cuantizaciones agresivas como IQ2_S (KLD 0,096 frente a 0,027 en IQ4_XS).
- Limitaciones de contexto e idioma: aunque la ventana nominal es de 524.288 tokens, el ejemplo de ejecucion usa 32.768 y no hay datos sobre el rendimiento real en contextos muy largos. Los idiomas soportados no estan listados.
- Restricciones de licencia: la licencia es OOML (license: other), no una licencia estandar como Apache 2.0 o MIT; es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Caveat de produccion: los builds requieren llama.cpp build b12969 o superior; versiones anteriores pueden no cargar correctamente los formatos IQ. Las metricas de fidelidad se midieron con ajustes concretos de llama.cpp y no garantizan el mismo comportamiento con otras configuraciones.
- Entrada solo texto: no hay soporte multimodal en esta publicacion.
- El repositorio tiene solo 2 likes y 1.824 descargas en el momento de la consulta; es un proyecto de terceros, no oficial de OpenBMB, por lo que conviene validar los builds antes de usarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Receta de cuantizacion (Omko Fit v1): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Licencia OOML: archivo LICENSE en el repositorio de Hugging Face
