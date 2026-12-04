# patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.5660.5660

## Resumen

cookingworld_Llama-3.2-3B_IL_bs16_IL.5660.5660 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el autor patrickamadeus sobre el benchmark CookingWorld, un entorno de simulacion de cocina en el que un agente debe ejecutar secuencias de acciones para preparar recetas. El modelo se entrena mediante imitation learning (IL) sobre trayectorias expertas (pares estado-accion) extraidas de 1.000 partidas de entrenamiento, con el objetivo de que el modelo aprenda a generar la siguiente accion correcta dado el historial de observaciones.

Se trata de un modelo de investigacion, no de un asistente generalista: su proposito es servir como baseline reproducible dentro del proyecto "imagined-experience", que estudia el uso de experiencia imaginada frente a experiencia directa en agentes. El checkpoint publicado corresponde al paso 5.660 de 5.660 (2,00 epocas sobre 45.278 filas expertas), es decir, un entrenamiento completado segun la convencion de nombres del autor.

La relevancia es acotada: con 21 descargas y sin likes, es una pieza de un pipeline experimental. Aun asi, documenta un caso interesante de adaptacion de un LLM de 3B a un dominio de planificacion secuencial mediante SFT puro, con una mejora medible frente al modelo base (exito 0,4 frente a 0,0 en las primeras 500 partidas de test).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 (3,21B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento; contexto nativo de Llama 3.2 3B: 131.072 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16/fp32) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 12,9 GB |
| Metodo de entrenamiento | SFT completo (LlamaFactory), imitation learning |
| Datos de entrenamiento | 45.278 filas expertas de 1.000 partidas de CookingWorld |
| Epocas | 2,00 (paso 5.660 de 5.660) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama 3.2 3B Instruct: transformer decoder-only denso con atencion por grupos (GQA), RoPE y las innovaciones habituales de la familia Llama 3 (tokenizer ampliado, atencion con escalado ajustado). No se modifica la arquitectura; el ajuste es un full fine-tune de todos los parametros.

El entrenamiento se realizo con LlamaFactory en modo SFT, learning rate 1e-5, schedule coseno con 3% de warmup, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El dataset consiste en 45.278 filas de tipo (estado, accion) provenientes de caminos dorados de 1.000 partidas de CookingWorld. Dos epocas completas sobre ese conjunto con batch efectivo de 16 filas por paso (un paso = una actualizacion del optimizador). No se menciona RLHF, DPO ni decodificacion especulativa.

El autor documenta explicitamente un defecto de diseno en el prompt: se mantienen solo 2 observaciones pasadas, de modo que la receta nunca es visible en el momento de preparar la comida. Las filas de entrenamiento comparten esta limitacion, lo que condiciona el techo de rendimiento del modelo.

## Capacidades

- Generacion de la siguiente accion en el entorno CookingWorld a partir del historial de observaciones y del estado actual.
- Planificacion secuencial de corto alcance (hasta 100 pasos por partida en el protocolo de evaluacion).
- Razonamiento implicito sobre estados del mundo simulado (ingredientes, utensilios, ubicaciones).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes genericos ni multi-step reasoning fuera del entorno CookingWorld.
- Capacidades multilingues: no evaluadas; hereda el comportamiento del modelo base.
- Sin modo thinking, vision ni audio.
- Al ser un fine-tune de un modelo Instruct, conserva en teoria la capacidad conversacional del base, pero no se ha evaluado y el ajuste puede haberla degradado.

## Casos de uso

- Baseline de investigacion en agentes de planificacion: sirve como referencia de imitation learning puro frente a variantes con experiencia imaginada dentro del proyecto imagined-experience. Es adecuado porque el checkpoint esta ligado a un protocolo de evaluacion reproducible (500 partidas, 100 pasos, temperatura 0,4).
- Reproduccion de experimentos de SFT sobre entornos simulados: el nombre del checkpoint y la convencion de nomenclatura permiten reconstruir exactamente el schedule (paso 5.660 de 5.660, 2 epocas, batch 16), lo que facilita replicar el entrenamiento con LlamaFactory.
- Estudio de imitation learning frente a RL: al estar entrenado solo con filas expertas, permite aislar el efecto del IL comparandolo con variantes entrenadas con refuerzo o con datos sinteticos.
- Analisis de fallos en prompts con contexto truncado: el defecto documentado (solo 2 observaciones pasadas, receta no visible) convierte al modelo en un caso de estudio util sobre como la informacion parcial degrada el rendimiento en tareas de planificacion.
- Punto de partida para ajustes posteriores en dominios de cocina o recetas: un investigador podria continuar el entrenamiento con datos corregidos (incluyendo la receta en el prompt) y medir la mejora respecto a este baseline.
- Evaluacion de modelos de 3B en tareas de accion secuencial: por su tamano, cabe en una sola GPU consumer y permite iterar rapidamente sobre protocolos de evaluacion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor en CookingWorld (primeras 500 partidas de test, 100 pasos, temperatura 0,4, protocolo propio):

| Metrica | Este modelo | Modelo base (Llama-3.2-3B-Instruct) |
|---|---|---|
| Tasa de exito | 0,4 | 0,0 |
| Puntuacion media | 31,2 | 18,1 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5-7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contexto de 4.096 tokens.
- En cuantizacion de 8 bits: unos 3,5-4 GB de pesos; en 4 bits: unos 2-2,5 GB. No se distribuyen pesos cuantizados en el repo, habria que generarlos.
- GPU recomendadas: RTX 4090, RTX 3090, A10G, L4 o superiores para bf16; cualquier GPU consumer con 8 GB o mas para cuantizacion 4 bits.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en bf16; en GPUs de 8 GB mediante cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), transformers con accelerate.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cookingworld_Llama-3.2-3B_IL | 3,21B | 4.096 (entrenamiento) | Imitation learning en CookingWorld | llama3.2 | Hugging Face, 21 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 131.072 | Asistente generalista | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Asistente generalista | Apache 2.0 | Hugging Face, ampliamente disponible |

La comparacion con modelos generalistas no es del todo justa: este checkpoint esta especializado en un unico entorno y no se ha evaluado en tareas generales. Frente al modelo base, la mejora en CookingWorld es sustancial (0,4 frente a 0,0 de exito), pero a costa de un posible deterioro de las capacidades generales, no medido.

## Limitaciones y advertencias

- Defecto de prompt documentado por el autor: solo se conservan 2 observaciones pasadas, por lo que la receta no es visible al preparar la comida; las filas de entrenamiento comparten el mismo defecto, lo que limita el techo de rendimiento.
- Tasa de exito de 0,4: el modelo falla en el 60% de las partidas de test bajo el protocolo del autor.
- Entrenado exclusivamente con imitation learning sobre caminos dorados; no ha visto estados de recuperacion de errores ni datos de refuerzo, por lo que probablemente no sabe corregir desviaciones.
- Especializado en un unico entorno (CookingWorld); no es un asistente general y su uso fuera de ese dominio no esta validado.
- Riesgo de alucinacion de acciones no validas en el entorno, no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; el entrenamiento parece haberse realizado en el idioma del entorno (presumiblemente ingles), sin evaluacion multilingue.
- Licencia llama3.2: permite uso comercial con las restricciones de la Llama 3.2 Community License (incluida la clausula de nombre y las limitaciones de uso aceptable); conviene revisar los terminos antes de cualquier despliegue.
- Sin resultados en benchmarks estandar; no se puede afirmar que conserve las capacidades del modelo base tras el fine-tune completo.
- Modelo de investigacion con 21 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.5660.5660
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama de reproduccion: https://github.com/patrickamadeus/imagined-experience/tree/repro/baseline
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
