# Xylolabs/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por OpenBMB, del que Xylolabs publica una coleccion de cuantizaciones GGUF optimizadas para llama.cpp. El modelo combina 15.002.556.640 parametros totales con aproximadamente 2.500 millones de parametros activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 2.5B pese a disponer de la capacidad de representacion de una red mucho mayor.

Esta ficha cubre especificamente el repositorio Xylolabs/MiniCPM5-15B-A2.5B-GGUF, que ofrece 21 variantes de cuantizacion (desde BF16 de 30 GB hasta MIX-IQ1_M de 3.9 GB) junto con una matriz de imatrix para calibracion. El modelo base esta ajustado por instrucciones y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia practica del modelo radica en su relacion tamano/activos: al mantener solo 2.5B parametros activos, puede ejecutarse en GPUs de consumo con cuantizaciones de 4-5 bits (9-11 GB) manteniendo una fidelidad alta respecto al BF16 original segun las metricas KL y top-1 publicadas por el autor de las cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, segun nomenclatura A2.5B del modelo base |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.5B (indicado por el sufijo A2.5B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa -c 32768) |
| Tipos de cuantizacion | BF16, Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-Q4_K_M, MIX-Q4_K_S, MIX-IQ4_XS, MIX-IQ4_NL, MIX-Q3_K_L, MIX-Q3_K_M, MIX-Q3_K_S, MIX-IQ3_M, MIX-IQ3_S, MIX-IQ3_XS, MIX-IQ3_XXS, MIX-IQ2_M, MIX-IQ2_S, MIX-IQ2_XS, MIX-IQ2_XXS, MIX-IQ1_M |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, requiere build b12847 o superior) |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM5-15B-A2.5B es un transformer con arquitectura mixture-of-experts: 15.000 millones de parametros totales con aproximadamente 2.500 millones activos por token, lo que reduce el coste computacional de cada paso de decodificacion frente a un modelo denso del mismo tamano. La model card del repositorio GGUF no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion del dataset de entrenamiento, por lo que estos datos no estan disponibles en la informacion proporcionada.

El modelo base esta ajustado por instrucciones (instruction-tuned), segun se indica en la model card de Xylolabs. No se especifican en la informacion disponible detalles sobre RLHF, DPO, numero de tokens de entrenamiento ni innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.). El repositorio incluye dos referencias arXiv en los tags (arxiv:2506.07900 y arxiv:2602.09003) que probablemente documentan el modelo base, pero su contenido no se ha verificado en esta ficha.

La contribucion tecnica del repositorio Xylolabs es la produccion de cuantizaciones MIX (mezcla de tipos por tensor) calibradas con una imatrix propia, con metricas de divergencia KL y top-1 frente al BF16 publicadas por variante, lo que permite elegir el compromiso tamano/calidad con datos objetivos.

## Capacidades

- Generacion de texto conversacional en formato instruction-tuned, orientado a dialogos multi-turno.
- Razonamiento y respuesta a instrucciones en lenguaje natural (capacidad implicita del modelo base, sin benchmarks publicados en la informacion disponible).
- Integracion con llama.cpp y ecosistemas compatibles con GGUF (llama-cli, llama-server, endpoints compatibles segun tags).
- Ejecucion local en hardware de consumo gracias a las cuantizaciones de 4-5 bits de 9-11 GB.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: desplegar la variante MIX-Q4_K_M (9.6 GB) en una RTX 4090 o en una estacion de trabajo con 12 GB de VRAM para un chatbot de escritorio con contexto de 32K tokens, usando llama-server como backend compatible con API de endpoints.
- Prototipado de agentes en portatil: con la variante MIX-IQ3_XS (6.5 GB) se puede ejecutar el modelo en GPUs de 8 GB para iterar sobre prompts y flujos de agente antes de escalar a infraestructura mayor.
- Generacion de texto por lotes en CPU/GPU mixta: la variante MIX-Q5_K_M (11.3 GB) con KL bajo (0.0107 en WikiText-2) permite procesar volumenes moderados de documentos en servidores sin GPU dedicada usando llama.cpp con offload parcial.
- Evaluacion de calidad de cuantizaciones: el repositorio incluye metricas KL, top-1 y answer check por variante, util para investigar el impacto de la cuantizacion en modelos MoE y para seleccionar el punto de equilibrio tamano/calidad en produccion.
- Fine-tuning y destilacion sobre respuestas: usar la variante Q8_0 (16 GB) como generador de datos sinteticos de alta fidelidad (top-1 95.97% en WikiText-2) para entrenar modelos mas pequenos, ya que la divergencia respecto a BF16 es minima.
- Despliegue en entornos con VRAM limitada: la variante MIX-IQ2_M (5.6 GB) permite servir el modelo en GPUs de 8 GB con perdida controlada (KL 0.2166 en WikiText-2), adecuada para tareas de baja exigencia como clasificacion o resumen corto.
- Investigacion sobre eficiencia MoE: al tener 15B totales y 2.5B activos, sirve como banco de pruebas para estudiar el rendimiento de tecnicas de cuantizacion mixta en arquitecturas con enrutamiento disperso.

## Benchmarks y rendimiento

La model card del repositorio GGUF no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de cuantizacion frente al BF16 original, que se reproducen a continuacion para las variantes mas relevantes:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 15.972 GB | 0.007007 | 95.971% | 0.006021 | 96.777% | 0.007679 | 95.221% | 6/6 |
| MIX-Q6_K | 12.680 GB | 0.008048 | 95.892% | 0.006247 | 96.630% | 0.008928 | 94.902% | 6/6 |
| MIX-Q5_K_M | 11.344 GB | 0.010731 | 95.343% | 0.007603 | 96.287% | 0.011200 | 94.105% | 6/6 |
| MIX-Q5_K_S | 10.876 GB | 0.011675 | 94.804% | 0.008740 | 96.275% | 0.013217 | 93.676% | 6/6 |
| MIX-Q4_K_M | 9.617 GB | 0.021845 | 93.029% | 0.013910 | 94.816% | 0.021136 | 92.623% | 6/6 |
| MIX-IQ4_NL | 9.617 GB | 0.023991 | 93.157% | 0.015185 | 94.963% | 0.023468 | 92.304% | 6/6 |
| MIX-Q4_K_S | 9.177 GB | 0.026359 | 92.608% | 0.018090 | 94.142% | 0.028794 | 91.311% | 4/6 |
| MIX-IQ4_XS | 8.752 GB | 0.029879 | 92.059% | 0.020034 | 93.909% | 0.032484 | 91.042% | 5/6 |
| MIX-Q3_K_L | 7.500 GB | 0.072477 | 87.902% | 0.044586 | 90.515% | 0.069455 | 87.047% | 6/6 |
| MIX-IQ3_M | 7.390 GB | 0.077382 | 87.755% | 0.046528 | 90.490% | 0.078238 | 86.887% | 5/6 |
| MIX-IQ2_M | 5.579 GB | 0.216634 | 79.696% | 0.138380 | 83.713% | 0.224433 | 77.451% | 5/6 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): BF16 ~30 GB; Q8_0 ~16 GB; MIX-Q6_K ~12.7 GB; MIX-Q5_K_M ~11.3 GB; MIX-Q4_K_M ~9.6 GB; MIX-IQ3_XS ~6.6 GB; MIX-IQ2_M ~5.6 GB. Anadir margen para KV cache segun longitud de contexto (con 32K tokens el overhead puede ser de varios GB adicionales).
- GPUs recomendadas: A100 40/80 GB o H100 para BF16 y contexto largo; RTX 4090 (24 GB) para Q8_0 y Q6_K con contexto amplio; RTX 3090/4080 (16-24 GB) para Q5_K_M y Q4_K_M; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_S y Q3_K_L.
- Cabe en GPU de consumo: si, desde la variante MIX-IQ3_XS (6.6 GB) en GPUs de 8 GB, hasta Q8_0 (16 GB) en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp (build b12847 o superior, segun la model card), llama-cli, llama-server (compatible con endpoints segun tags), y cualquier frontend que consuma GGUF (Ollama, LM Studio, text-generation-webui, entre otros, aunque no se confirman explicitamente en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada. Al tener ~2.5B parametros activos, el throughput esperado es sustancialmente mayor que el de un modelo denso de 15B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas que permitan una comparacion rigurosa con alternativas. A continuacion se comparan caracteristicas estructurales con modelos MoE de tamano similar, marcando como no disponible lo que no se ha verificado:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato GGUF |
|---|---:|---:|---|---|---|
| MiniCPM5-15B-A2.5B (Xylolabs GGUF) | 15.0B | ~2.5B | no disponible (ejemplo con -c 32768) | Apache 2.0 | Si (21 variantes) |
| Alternativa MoE de ~15B con ~2-3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos con datos verificables de parametros, contexto y rendimiento. Se recomienda consultar la model card del modelo base openbmb/MiniCPM5-15B-A2.5B para obtener benchmarks y comparativas oficiales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un modelo ajustado por instrucciones, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no se declara explicitamente en la model card (el ejemplo usa 32K); los idiomas soportados no estan disponibles, por lo que no se garantiza un rendimiento multilingue uniforme.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene conservar el aviso de licencia y verificar la licencia del modelo base openbmb/MiniCPM5-15B-A2.5B.
- Cuantizaciones agresivas: por debajo de Q3_K_L la fidelidad cae de forma notable (top-1 en WikiText-2 baja del 88% y el KL se multiplica por 3-10). Las variantes IQ2 e IQ1 no son recomendables para produccion con requisitos de calidad.
- Answer check: algunas variantes (Q4_K_S, IQ4_XS, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ2_M) fallan 1-2 de 6 comprobaciones, lo que sugiere degradacion en tareas de verificacion.
- Dependencia de version: requiere llama.cpp b12847 o superior; versiones anteriores pueden no cargar correctamente los tensores MIX.
- El repositorio ocupa 191.3 GB e incluye todas las variantes; descargar solo el archivo GGUF necesario.
- No se han publicado evaluaciones de seguridad, sesgo ni robustez adversarial en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Licencia: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF/blob/main/LICENSE
- Codigo llama.cpp (build b12847): https://github.com/ggml-org/llama.cpp/tree/b12847
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arXiv 2506.07900): https://arxiv.org/abs/2506.07900
- Paper referenciado (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
