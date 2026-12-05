# Wrapzii/Qwen4-35B-A3B-Abliterated-W4A16-AutoRound

## Resumen

Wrapzii/Qwen4-35B-A3B-Abliterated-W4A16-AutoRound es una version cuantizada y "abliterada" (sin direccion de rechazo, sin censura) del modelo Qwen4-35B-A3B de Qwen, un modelo mixto de expertos (MoE) de 35 mil millones de parametros con unos 3 mil millones activos por token. El autor, Wrapzii, ha aplicado la abliteracion en BF16 antes de la cuantizacion y luego ha ajustado los expertos enrutados en int4 con AutoRound, todo empaquetado en un formato de ficheros propio del motor de inferencia Xenithium, un motor escrito en C++/SYCL pensado para GPUs Intel Arc.

El problema que resuelve es doble: por un lado, ofrece una variante sin rechazos del modelo base (sigue peticiones que el original se negaria a atender); por otro, lo hace ejecutable en hardware Intel Arc de gama alta para consumidor, concretamente en dos tarjetas Intel Arc Pro B60 de 24 GB en paralelo tensorial. La abliteracion aplicada en BF16 antes de cuantizar cubre tambien los pesos de los 256 expertos por capa, algo que una edicion posterior sobre un checkpoint ya cuantizado no podria alcanzar.

Es relevante porque combina tres elementos poco habituales: una abliteracion exhaustiva (129 tensores editados, incluidos todos los `down_proj` de los expertos enrutados), un ajuste de cuantizacion AutoRound con metricas publicas de divergencia KL frente al modelo BF16, y un formato de despliegue especifico para Intel Arc. El modelo es multimodal (tower de vision en BF16 incluida), con un contexto de 1.048.576 posiciones y arquitectura hibrida de atencion lineal y completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE hibrido: 3 capas de atencion lineal Gated DeltaNet por cada 1 de atencion completa) |
| Parametros totales | 35 mil millones (aprox., heredado del base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3 mil millones por token (8 expertos enrutados activos de 256, mas un experto compartido) |
| Longitud de contexto | 1.048.576 posiciones |
| Tipos de cuantizacion | Expertos enrutados: int4 simetrico, group size 128 (W4A16/W4A8 en prefill), AutoRound; tronco: BF16 convertido a int8 en carga; tabla PLE: int8 por fila; tower de vision: BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (disposicion de ficheros propia de Xenithium, no compatible tal cual con transformers, vLLM, SGLang o llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer MoE con 40 capas, 256 expertos enrutados por capa con 8 activos por token mas un experto compartido, tamano oculto de 2048 y un patron de intercalado de 3 capas de atencion lineal (Gated DeltaNet) por cada 1 de atencion completa. Incluye una capa de prediccion multi-token (MTP), conexiones hiper (hyper-connection mixers con cuatro flujos), un indexador y un tower de vision con merger de tokens de imagen, que tambien ha sido abliterado. El contexto es de 1.048.576 posiciones.

Este repositorio no es un entrenamiento desde cero, sino un post-procesado del modelo base en tres pasos: primero, abliteracion en BF16 mediante una edicion de rango 1 que elimina una direccion de rechazo de todos los escritores al flujo residual (129 tensores en total, incluidos los `down_proj` de los 256 expertos de cada capa); segundo, ajuste de cuantizacion int4 de los expertos enrutados con AutoRound (`xenithium-bake tune`), por bloques, con signSGD durante 200 iteraciones por capa, lr 1/200, perdida MSE sobre la salida del bloque en los cuatro flujos de hiper-conexion, y calibracion con 256 muestras de 2048 tokens de cinco datasets publicos (pile-10k, ultrachat_200k, Mixture-of-Thoughts, hermes-function-calling-v1 y un subconjunto de razonamiento agente de Fable-5.1-Max-Reasoning-Filtered-10000x), con 16 muestras retenidas para evaluacion; tercero, empaquetado en el formato de Xenithium. El coste del afinado fue de unas 4 horas y 27 minutos de GPU en 2x Arc Pro B60 para las 40 capas, mas 4,8 minutos para los expertos MTP.

## Capacidades

- Generacion de texto general y conversacion multi-turno (heredada del modelo base Qwen4-35B-A3B).
- Razonamiento y modos de pensamiento: el modelo base incluye entrenamiento con datos de razonamiento (el afinado usa datos de Mixture-of-Thoughts y razonamiento agente); se desconoce si expone etiquetas think en este build.
- Multimodalidad: entrada de imagen y texto (pipeline image-text-to-text), con tower de vision en BF16.
- Tool calling / function calling: el afinado de cuantizacion incluye muestras de hermes-function-calling-v1; el modelo base soporta llamadas a herramientas.
- Aliteracion: sigue peticiones que el modelo original rechazaria (contenido sin censura).
- Prediccion multi-token (MTP) para decodificacion mas rapida, soportada en el formato de Xenithium.
- Contexto extremadamente largo: 1.048.576 posiciones.
- Idiomas: no disponible en la informacion proporcionada (el base Qwen4-35B-A3B suele ser multilingue, pero no hay datos concretos aqui).

## Casos de uso

- Ejecucion local en Intel Arc: despliegue en estaciones de trabajo con dos Arc Pro B60 de 24 GB en paralelo tensorial mediante Xenithium, sin depender del ecosistema Nvidia/CUDA.
- Asistente sin restricciones de rechazo: para investigacion sobre seguridad, red-teaming o generacion de contenido que el modelo original se negaria a abordar, aprovechando la abliteracion aplicada tambien a los expertos.
- Procesamiento de documentos largos: con 1.048.576 posiciones de contexto, puede ingerir libros completos, repositorios de codigo extensos o corpus juridicos en una sola peticion.
- Chatbot con vision: analisis de imagenes combinado con conversacion, ya que el tower de vision se conserva en BF16 y el merger de imagen tambien esta abliterado.
- Agentes con llamadas a herramientas: el calibrado incluye datos de function calling (hermes), lo que lo hace adecuado para pipelines agenticos con multiples pasos y uso de herramientas.
- Investigacion sobre cuantizacion MoE: el repositorio publica manifiestos de cuantizacion, perdidas por capa y comparaciones KL frente a RTN, util como referencia para estudiar afinado AutoRound en modelos MoE.
- Comparacion de calidad de cuantizacion: evaluar el impacto de abliterar antes o despues de cuantizar, dado que la edicion en BF16 cubre los pesos de los expertos.

## Benchmarks y rendimiento

No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones propias de divergencia KL frente al modelo abliterado BF16 de referencia (perplejidad de referencia: 11,105) sobre 16 muestras retenidas de 2047 posiciones:

| Build | Ruta | KL media | KL p99 | Acuerdo top-1 | Perplejidad |
|---|---|---|---|---|---|
| Este modelo (AutoRound) | prefill, W4A8 | 0,1249 | 2,43 | 89,9 % | 11,245 |
| Este modelo (AutoRound) | decode, W4A16 | 0,1290 | 2,50 | 89,7 % | 11,069 |
| RTN int4 plano de los mismos pesos | decode, W4A16 | 0,1594 | 3,06 | 88,2 % | 11,033 |

El afinado reduce la KL en la ruta de decodificacion un 19 % frente a RTN y sube el acuerdo top-1 en 1,6 puntos. El autor advierte de que la perplejidad no es una buena guia aqui: la build RTN muestra una perplejidad algo menor pese a tener mayor KL, y la mayor parte de la KL restante procede del tronco en int8, no de los expertos int4.

## Requisitos de hardware

- Tamano total: unos 42 GiB (45 GB de repositorio). La tabla PLE/n-gram ocupa por si sola unos 21 GB en int8.
- Configuracion de referencia del autor: dos tarjetas Intel Arc Pro B60 de 24 GB (48 GB totales) con paralelismo tensorial 2.
- No cabe en una unica GPU de consumo de 24 GB; se necesitan al menos 48 GB de VRAM en la configuracion documentada.
- Motor de inferencia: Xenithium (C++/SYCL para Intel Arc), disponible en https://github.com/Niluthon/Xenithium. El soporte de Qwen4 esta en pull requests abiertos y aun no esta fusionado upstream.
- Compatibilidad: el autor no ha probado el checkpoint con transformers, vLLM, SGLang ni llama.cpp, y espera que no carguen el formato tal cual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Wrapzii/Qwen4-35B-A3B-Abliterated-W4A16-AutoRound | 35B | 3B | 1.048.576 | int4 g128 (W4A16/W4A8 prefill), AutoRound, abliterado | Apache-2.0 | Formato Xenithium exclusivo, requiere PRs no fusionados |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | 1.048.576 | BF16 | Apache-2.0 | Formato estandar, amplio soporte de ecosistema |
| RTN int4 del mismo modelo abliterado | 35B | 3B | 1.048.576 | int4 g128 plano (sin afinar) | Apache-2.0 | Referencia interna del autor, KL superior |

No hay otras variantes abliteradas o cuantizadas de Qwen4-35B-A3B publicadas en la informacion disponible para una comparativa mas amplia.

## Limitaciones y advertencias

- Sin censura: el modelo seguira peticiones que el original rechazaria. El propio autor lo advierte de forma explicita en la model card. Su uso conlleva riesgos eticos y legales significativos; no es adecuado para produccion orientada a usuarios finales sin salvaguardas adicionales.
- Compatibilidad muy limitada: el formato de ficheros es propio de Xenithium. No se ha probado con transformers, vLLM, SGLang ni llama.cpp, y se espera que no funcione en ellos. El soporte de Qwen4 en Xenithium esta en pull requests abiertos sin fusionar.
- Degradacion por cuantizacion: la KL media de 0,129 en decodificacion incluye el error del tronco en int8, no solo el de los expertos int4. La mayor parte del error residual procede del tronco.
- Ecosistema muy nicho: dirigido a GPUs Intel Arc; no hay datos de rendimiento en hardware Nvidia o AMD.
- Riesgo de alucinacion: no disponible en la informacion proporcionada (heredado del modelo base, sin evaluaciones publicas especificas).
- Idiomas: no disponibles en la informacion proporcionada.
- Sesgos conocidos: no disponibles; al eliminar la direccion de rechazo, el modelo puede generar contenido ofensivo, peligroso o ilegal sin filtros.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero la abliteracion puede entrar en conflicto con las politicas de uso del modelo base de Qwen en ciertos contextos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wrapzii/Qwen4-35B-A3B-Abliterated-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia Xenithium: https://github.com/Niluthon/Xenithium
