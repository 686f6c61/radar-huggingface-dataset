# TernaryNet/T-GLM-5.4-GGUF

## Resumen

T-GLM-5.4-GGUF es una cuantizacion ternaria del modelo GLM-5.4 de Z.AI (zai-org/GLM-5.4), publicada por TernaryNet el 1 de enero de 2027. El modelo original tiene 743.573.755.394 pesos (aproximadamente 744.000 millones) y una arquitectura de mezcla de expertos (MoE); esta version lo comprime a un unico archivo GGUF de 181,2 GB, lo que equivale a 1,95 bits por peso, con el 88,7 % de los pesos en valores ternarios. El problema que resuelve es hacer viable la inferencia de un modelo de casi 744.000 millones de parametros en hardware de gama alta para servidores (dos RTX PRO 6000), algo imposible con pesos en precision completa o en cuantizaciones convencionales de mayor tamano.

La relevancia de esta ficha radica en que la cuantizacion ternaria aplicada a un MoE de gran escala reduce el peso en disco y en VRAM de forma drastica sin renunciar por completo a la fidelidad respecto al modelo original: segun los datos del autor, la divergencia KL medida frente al original es de 0,138, inferior a la de otras cuantizaciones de tamano similar (IQ1_M de Xylolabs, 0,206; GSQ-RCO IQ1_M de AtomicChat, 0,219). Ademas, la cuantizacion incorpora optimizaciones en el runtime (fork propio de llama.cpp) que mejoran el throughput en escenarios de varios usuarios concurrentes.

La ficha cubre la version 1.0 (2 de enero de 2027), que es solo de texto: el modelo original GLM-5.4 admite imagenes, pero esta cuantizacion no. Requiere el fork TernaryNet de llama.cpp (release t-glm5.4-v1.0-558afb5); llama.cpp estandar, Ollama y LM Studio no pueden cargarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, cuantizada en ternario (88,7 % de pesos ternarios) |
| Parametros totales | 743.573.755.394 (744.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion documentada; el modelo base puede tener otra, no disponible) |
| Tipos de cuantizacion | TNQ2_0_S (ternario, 1,95 bits por peso) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | glm-5.4-license (other) |
| Formato de pesos | GGUF en 5 partes (T-GLM-5.4-TNQ2_0_S-00001-of-00005.gguf a 00005) |

## Arquitectura y entrenamiento

El modelo base es GLM-5.4 de Z.AI, con 744.000 millones de pesos y arquitectura MoE (el tag `moe` de la model card y el uso de `ffn_.*_exps=CPU` en los comandos de despliegue confirman expertos enrutados por capas feed-forward). No se detalla en la informacion disponible el numero de expertos, el numero de expertos activos por token, la dimension oculta ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). El modelo original admite entrada de imagenes; la cuantizacion publicada es solo de texto.

La innovacion tecnica destacable es la cuantizacion ternaria: TernaryNet transforma la mayoria de los pesos en valores ternarios (-1, 0, +1), alcanzando 1,95 bits por peso y comprimiendo el modelo a 181,2 GB. El autor afirma que es el archivo de 181-185 GB mas cercano al original de los tres medidos (KL 0,138 frente a 0,206 y 0,219). El despliegue requiere un fork especifico de llama.cpp (TernaryNet/llama.cpp, rama t-glm5.4-v1.0-558afb5) con kernels CUDA propios para pesos ternarios. Segun los datos comparativos, el prompt es aproximadamente el doble de rapido que un archivo de tamano similar en llama.cpp estandar (659 frente a 319 tokens/s con una peticion), y el decode es mas rapido con 4 o mas peticiones concurrentes pero un 10 % mas lento con una sola peticion.

## Capacidades

- Generacion de texto conversacional en ingles y chino (tags `conversational`, `text-generation`).
- Razonamiento de varios pasos: el autor indica que las respuestas en tareas de razonamiento complejas son largas y recomienda permitir al menos 64.000 tokens de salida.
- Gestion de conversaciones multi-turno con contexto largo: se ha probado con ocho conversaciones largas, procesadas de cuatro en cuatro, cada una con el contexto compartido de 65.536 tokens y cada una encontrando el numero oculto en su propio texto.
- Servicio multi-usuario mediante `-np 4 -kvu`, compartiendo la ventana de contexto entre conversaciones.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y plantillas de chat via `--jinja`.
- Capacidades de tool calling y de agentes: no disponible en la informacion proporcionada.
- Vision: no soportada en esta cuantizacion (el modelo base si lee imagenes).
- Generacion de codigo, matematicas: no documentadas especificamente en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: las 65.536 posiciones de contexto permiten mantener conversaciones multi-turno largas con historial extenso, y la configuracion `-np 4 -kvu` posibilita atender hasta cuatro conversaciones simultaneas con ventana compartida, lo que encaja en un backend de chatbot conversacional en ingles o chino.
- Procesamiento de documentos extensos en chino o ingles: la ventana de 64k tokens admite analisis de informes, contratos o articulos largos de una sola pasada, util para resumen y extraccion de entidades en mercados de habla china e inglesa.
- Razonamiento complejo por lotes: con una latencia de 30,9 tokens/s por peticion y hasta 146,4 tokens/s agregados con 16 peticiones concurrentes en dos RTX PRO 6000, es adecuado para ejecutar tareas de razonamiento offline (analisis financiero, revision tecnica) donde el throughput agregado importa mas que la latencia individual.
- Evaluacion e investigacion de cuantizacion ternaria: el repositorio documenta metodologia de fidelidad (KL divergence sobre 105.263 tokens) y scripts de `llama-batched-bench`, lo que lo convierte en una referencia para investigar compresion agresiva de MoE de gran escala.
- Despliegue de un modelo de ~744.000 millones de parametros en infraestructura de dos GPU de 96 GB: frente a pesos en precision completa, esta cuantizacion permite servir el modelo con 190 GB totales de VRAM (con 65.536 tokens de contexto), un ahorro de aproximadamente 7 veces en memoria respecto a FP16.
- Servidores con memoria del sistema abundante: la configuracion con expertos enrutados en RAM (166 GB en RAM con EPYC de 48 nucleos y 15 GB en GPU) permite servir el modelo con una sola RTX PRO 6000, aunque a 12,5 tokens/s de decode, valido para cargas no interactivas o de pruebas.
- Codigo y agentes: no documentado; no se recomienda asumir tool calling hasta verificar el comportamiento del modelo base GLM-5.4.

## Benchmarks y rendimiento

El autor declara explicitamente que no ha finalizado los benchmarks de esta cuantizacion, por lo que no hay resultados de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos publicados son de fidelidad respecto al original y de velocidad:

Metricas de fidelidad (105.263 tokens, respuestas escritas por el modelo original):

| Modelo | Tamano | KL divergence | Mismo token mas probable |
|---|---|---|---|
| T-GLM-5.4 | 181,2 GB | 0,138 (0,014) | 88,4 % |
| IQ1_M (Xylolabs) | 183,8 GB | 0,206 (0,017) | 84,8 % |
| GSQ-RCO IQ1_M (AtomicChat) | 185,0 GB | 0,219 (0,018) | 84,5 % |

Velocidad en 2 x NVIDIA RTX PRO 6000 Blackwell Server Edition (prompt de 512 tokens, 256 generados, `llama-batched-bench`, media de dos rondas):

| Metrica | T-GLM-5.4 | IQ1_M (Xylolabs) |
|---|---|---|
| Decode, 1 peticion | 30,9 tokens/s | 34,5 tokens/s |
| Decode, 4 peticiones | 91,3 tokens/s | 83,2 tokens/s |
| Decode, 8 peticiones | 134,5 tokens/s | 117,8 tokens/s |
| Decode, 16 peticiones | 146,4 tokens/s | 84,8 tokens/s |
| Prompt, 1 peticion | 659 tokens/s | 319 tokens/s |
| Prompt, 16 peticiones | 703 tokens/s | 333 tokens/s |

Velocidad con 1 x RTX PRO 6000 y expertos enrutados en RAM del sistema (AMD EPYC 9B45, 48 nucleos; prompt de 512 tokens, 128 generados):

| Metrica | T-GLM-5.4 | IQ1_M (Xylolabs) |
|---|---|---|
| Decode | 12,5 tokens/s | 14,5 tokens/s |
| Prompt | 57,2 tokens/s | 59,7 tokens/s |

Consumo de VRAM con 65.536 tokens de contexto y una conversacion, todo en dos GPU: 94,1 GB y 96,3 GB por tarjeta, 190 GB en total (incluye la cuota de otros programas). Con expertos enrutados en RAM: 166 GB en RAM y 15 GB en GPU, mas la memoria de contexto (el autor no midio el total en GPU en esta configuracion).

## Requisitos de hardware

- VRAM estimada: 181,2 GB para el archivo completo de pesos; en la practica, 190 GB totales en dos GPU de 102,6 GB con contexto de 65.536 tokens y una conversacion.
- GPU recomendadas: 2 x NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB o 102,6 GB por tarjeta). Alternativa: 1 x RTX PRO 6000 con 166 GB o mas de RAM del sistema para los expertos enrutados.
- Consumer GPU: no cabe en ninguna GPU de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB). Ni con expertos en RAM es esperable un rendimiento aceptable sin verificar; no disponible.
- Opciones de despliegue: exclusivamente el fork TernaryNet/llama.cpp (rama t-glm5.4-v1.0-558afb5) con `llama-server` y CMAKE_CUDA activado. No es compatible con llama.cpp estandar, Ollama ni LM Studio.
- Parametros de despliegue recomendados: `-ngl 999 -c 65536 -np 1 --jinja --temp 1.0 --top-p 0.95`; para varios usuarios, `-np 4 -kvu`; el servidor escucha por defecto en el puerto 9931.
- Latencia y throughput: 30,9 tokens/s en decode de una peticion y 659 tokens/s de prompt con dos RTX PRO 6000; 146,4 tokens/s agregados con 16 peticiones; 12,5 tokens/s de decode con expertos en RAM y una RTX PRO 6000.
- Disco: cinco archivos GGUF que suman 181,2 GB, todos en una misma carpeta.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Licencia | Fidelidad (KL) | Velocidad 1 req (2 GPU) |
|---|---|---|---|---|---|---|
| T-GLM-5.4 (TernaryNet) | 743.573.755.394 | 181,2 GB (1,95 bits) | 65.536 | glm-5.4-license | 0,138 | 30,9 tokens/s |
| GLM-5.4 IQ1_M (Xylolabs) | mismos (mismo base) | 183,8 GB | no disponible | glm-5.4-license | 0,206 | 34,5 tokens/s |
| GLM-5.4 GSQ-RCO IQ1_M (AtomicChat) | mismos (mismo base) | 185,0 GB | no disponible | glm-5.4-license | 0,219 | no disponible |
| GLM-5.4 original (zai-org) | 743.573.755.394 | no disponible | no disponible | glm-5.4-license | 0 (referencia) | no disponible |

Los tres archivos cuantizados derivan del mismo modelo base, por lo que las diferencias son de metodo de cuantizacion, fidelidad y velocidad de inferencia. T-GLM-5.4 es el mas fiel de los tres medidos y el de mayor throughput con concurrencia alta y en prompt, pero el mas lento en decode de una sola peticion.

## Limitaciones y advertencias

- Solo texto: no soporta la entrada de imagenes que si ofrece GLM-5.4 original.
- Idiomas limitados a ingles y chino; no hay evidencia de calidad en castellano, aunque el modelo base podria tenerla sin documentar.
- Requiere un fork no estandar de llama.cpp; cualquier cambio de runtime (Ollama, LM Studio, vLLM, TGI) no es compatible con estos pesos. Riesgo de abandono del fork o de cambios de API.
- El modelo esta en cuantizacion de 1,95 bits por peso; las respuestas en tareas de razonamiento complejas pueden requerir al menos 64.000 tokens de salida, lo que compromete la ventana de 65.536 tokens si se combinan entradas largas y salidas extensas.
- La fidelidad se midio sobre un unico tipo de texto (respuestas escritas por el propio original), sesgo que el autor reconoce: la metrica puede favorecer a este archivo frente a otros. La KL divergence mide cambio respecto al original, no calidad de tarea.
- No hay benchmarks finalizados de tareas (MMLU, codigo, matematicas); no se debe asumir rendimiento a partir de la fidelidad.
- Licencia glm-5.4-license (other): hay que revisar el termino exacto en LICENSE del repositorio antes de uso comercial; no se detalla en la informacion disponible si permite uso comercial, modificacion o redistribucion.
- Despliegue en produccion exige al menos dos GPU de 96 GB o un servidor con 166 GB o mas de RAM libre mas una GPU de 96 GB; costo de infraestructura muy alto.
- Repository con 0 descargas y 0 likes en la fecha de consulta; autoria emergente (TernaryNet) sin historial publico verificado.
- El archivo consta de cinco partes; si se renombra o mueve la primera, el servidor no encuentra las demas.
- Riesgo de alucinacion: no evaluado en la informacion disponible para esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TernaryNet/T-GLM-5.4-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Fork de llama.cpp: https://github.com/TernaryNet/llama.cpp (rama t-glm5.4-v1.0-558afb5)
- Cuantizacion comparada IQ1_M (Xylolabs): https://huggingface.co/Xylolabs/GLM-5.4-GGUF/tree/660aab2e1f662098dad555826f1c47fa7f69236b
- Cuantizacion comparada GSQ-RCO IQ1_M (AtomicChat): https://huggingface.co/AtomicChat/GLM-5.4-GSQ-RCO-GGUF/tree/133bf83a6de53cf410ba13eab4dd86322381d176
