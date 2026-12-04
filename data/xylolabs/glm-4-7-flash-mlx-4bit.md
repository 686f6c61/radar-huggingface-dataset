# Xylolabs/GLM-4.7-Flash-MLX-4bit

## Resumen

GLM-4.7-Flash-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs para su ejecucion nativa en Apple Silicon. El modelo base es un transformer de tipo Mixture of Experts (la arquitectura declarada en los tags es `glm4_moe_lite`), y esta version cuantizada ocupa 18,4 GB en disco, lo que la hace desplegable en equipos Mac con memoria unificada desde 36 GB. La cuantizacion emplea una mezcla de precisiones (4, 6 y 8 bits) con calibracion Hessiana OBS y grupos de tamano 64, manteniendo normas, escalas y sesgos en BF16.

El resultado es una variante orientada a inferencia local en macOS, con una divergencia KL media de 0,058 frente a la referencia BF16 en WikiText-2 y una concordancia top-1 del 91,48 %. Frente a la version de 8 bits del mismo autor (31,82 GB), sacrifica algo de fidelidad a cambio de reducir el peso a casi la mitad, lo que abre la puerta a ejecutarlo en portatiles de gama alta.

La relevancia de esta ficha radica en que documenta una de las pocas rutas practicas para correr un modelo de ~30 mil millones de parametros totales en hardware de consumo Apple, con licencia MIT y soporte nativo de la libreria MLX. Los datos sobre el modelo base (idiomas, contexto nativo, entrenamiento) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer Mixture of Experts (`glm4_moe_lite`) |
| Parametros totales | 29.943.393.920 (~30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit, 6-bit y 8-bit mixtos (afin afin g=64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea una arquitectura de tipo Mixture of Experts segun el identificador `glm4_moe_lite` declarado en los tags. No se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento ni el numero de parametros activos por token. Tampoco hay datos publicados en la informacion disponible sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica documentada corresponde a la cuantizacion: Xylolabs aplica un esquema de precision mixta (4, 6 y 8 bits) con calibracion basada en el metodo Hessiano OBS (Optimal Brain Surgeon), agrupando pesos en bloques de 64 elementos y conservando en BF16 las normas, escalas y sesgos. Esta combinacion busca minimizar la perdida de calidad frente al modelo original en BF16, y el autor publica metricas de divergencia KL y concordancia top-1 para respaldar la eleccion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation` y `conversational`).
- Razonamiento y codigo: capacidades heredadas del modelo base GLM-4.7-Flash, aunque no se detallan en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Inferencia nativa en Apple Silicon mediante la libreria MLX.

## Casos de uso

- Asistente de desarrollo en local sobre Mac: el modelo puede ejecutarse con `mlx_lm.generate` en un MacBook Pro de 36 GB o superior, permitiendo autocompletado y generacion de codigo sin enviar datos a la nube, gracias a los 32K de contexto.
- Procesamiento de documentos largos en portatil: con 32K tokens de ventana, es viable resumir informes, contratos o articulos tecnicos en un Mac Studio de 64 GB, manteniendo la confidencialidad del contenido.
- Prototipado de agentes conversacionales: la licencia MIT y el tamano reducido (18,4 GB) facilitan iterar rapidamente en entornos de investigacion sin coste de API.
- Chatbot de atencion al cliente en despliegues on-premise: al caber en un Mac mini de 48 GB, se puede montar un servicio interno de bajo coste para respuestas multi-turno con contexto amplio.
- Generacion aumentada por recuperacion (RAG) local: combinado con una base vectorial, el modelo puede responder preguntas sobre corpus privados en un Mac Studio, aprovechando la ventana de 32K para inyectar varios fragmentos.
- Evaluacion comparativa de cuantizaciones: el par 4-bit/8-bit del mismo autor permite medir el impacto de la precision en tareas concretas antes de decidir el despliegue definitivo.
- Educacion e investigacion en eficiencia de modelos: util para estudiar el comportamiento de un MoE de ~30B bajo cuantizacion mixta OBS en hardware de consumo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afin g=64, BF16) | 31,82 GB | 0,030652 | 93,69 % | 0,051276 | 94,25 % |
| MLX 4-bit OBS (mixto 4/6/8, g=64, BF16) | 18,38 GB | 0,058462 | 91,48 % | 0,062533 | 92,36 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,4 GB de pesos; con overhead de contexto y cache, el autor indica que cabe desde 36 GB de memoria unificada.
- Equipos recomendados por el autor:
  - MacBook Pro con 36 GB: 32K de contexto.
  - MacBook Pro / Mac mini con 48 GB: 32K de contexto.
  - MacBook Pro / Mac Studio con 64 GB: 32K de contexto.
  - Mac Studio con 128 GB: 32K de contexto.
  - Mac Studio Ultra con 256 GB: 32K de contexto.
- GPU NVIDIA: no soportadas por esta variante, al estar en formato MLX.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GLM-4.7-Flash-MLX-4bit | ~30B totales | 32K | MLX safetensors | MIT | Hugging Face |
| Xylolabs/GLM-4.7-Flash-MLX-8bit | ~30B totales | 32K | MLX safetensors | MIT | Hugging Face |
| zai-org/GLM-4.7-Flash (BF16) | ~30B totales | no disponible | safetensors | MIT | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion disponible. No se dispone de datos de benchmarks de tareas para comparar con modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida medible de fidelidad: 0,058 de KL en WikiText-2 y 91,48 % de concordancia top-1, frente al 93,69 % de la variante de 8 bits.
- El contexto maximo documentado es de 32K tokens en todas las configuraciones de hardware listadas; no se confirma si el modelo base soporta ventanas mayores.
- Solo es ejecutable en Apple Silicon mediante MLX; no hay pesos GGUF ni soporte para CUDA en esta variante.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento multilingue del modelo base.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base zai-org/GLM-4.7-Flash antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de las metricas publicadas.
- No se documentan capacidades de tool calling, agentes ni modo thinking en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit
- Variante de 8 bits del mismo autor: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
