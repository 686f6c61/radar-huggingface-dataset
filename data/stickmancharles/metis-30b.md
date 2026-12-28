# StickmanCharles/Metis-30B

## Resumen

Metis-30B es un adaptador LoRA de tipo PEFT publicado por el autor StickmanCharles (Charles Tao) sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Se trata de un ajuste fino orientado a la generacion de contratos inteligentes en Aiken, el lenguaje de smart contracts de la red Cardano, entrenado mediante GRPO (una variante de aprendizaje por refuerzo) durante 80 pasos a partir del adaptador de otro modelo del mismo autor, Athena-30B.

El modelo no es un lanzamiento de una organizacion consolidada, sino una publicacion de investigacion de un proyecto de estudiante. Su relevancia radica en documentar de forma transparente un experimento de RL con el compilador de Aiken como juez: la model card reconoce explicitamente que el refuerzo no mejoro los resultados frente a Athena y detalla que la recompensa solo comprueba la compilacion, no el comportamiento del codigo generado.

El repositorio ocupa 17,8 GB e incluye el adaptador LoRA en safetensors, su configuracion, una cuantizacion GGUF Q4_K_M, la curva de recompensa y la licencia. El modelo base tiene 30B de parametros segun su denominacion, aunque el recuento de parametros del adaptador no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-1.5-30B) con adaptador LoRA/PEFT |
| Parametros totales | 30B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (incluida en el repo); adaptador LoRA en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json), GGUF |

## Arquitectura y entrenamiento

Metis-30B es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre Muse-Glimmer-1.5-30B, que a su vez se entreno sobre la copia de 4 bits de Unsloth (unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit). El ajuste se realizo con GRPO durante 80 pasos partiendo del adaptador de Athena-30B. En cada paso el modelo generaba cuatro respuestas a un mismo prompt, cada una con su recompensa, y el paso hacia mas probables las mejores y menos probables las peores, con un termino adicional que mantenia el modelo cerca de Athena. Cuando las cuatro respuestas obtenian la misma recompensa no habia comparacion posible y el paso no modificaba el modelo, de modo que solo 47 de los 80 pasos produjeron cambios efectivos.

Los datos de entrenamiento fueron 80 prompts procedentes del conjunto de entrenamiento de Athena, sin sus respuestas, orientados a Aiken v1.1 con la libreria estandar v2.2.1 y sin otros paquetes. La recompensa se basaba mayoritariamente en si el codigo compilaba: -1 si no habia codigo o importaba uno de cinco paquetes de terceros conocidos, -0,8 si tenia menos lineas que el minimo del task, -0,5 si faltaba un validador solicitado, -0,4 si usaba un nombre incorrecto u omitia un handler, 0 si tenia las partes correctas pero no compilaba, y 1 (mas hasta 0,5 adicional) si compilaba. El extra de 0,5 premiaba estilo: palabras clave del codigo original, terminar el validador con `else(_) { fail }` y entregar un unico bloque de codigo. La model card advierte que la recompensa nunca ejecuta el codigo, por lo que no distingue un validador que protege los fondos de uno que permite a cualquiera retirarlos.

## Capacidades

- Generacion de codigo en Aiken para contratos inteligentes de Cardano (validadores, handlers, funciones).
- Razonamiento en modo thinking con dos niveles de esfuerzo declarados, low y medium, con etiquetas think.
- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Iteracion ante errores de compilacion: el modelo recibe el mensaje de error del compilador y responde de nuevo, hasta tres intentos por tarea.
- Soporte de cuantizacion GGUF Q4_K_M para despliegue local.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Generacion asistida de validadores Aiken: el modelo produce codigo de validadores con handlers y nombres correctos para tareas descritas en lenguaje natural, util como borrador inicial que despues revisa un desarrollador de Cardano.
- Reparacion iterativa de codigo que no compila: al pasarle el mensaje de error de Aiken v1.1, el modelo reescribe la respuesta; en las pruebas del autor compilaba en 18 de 30 tareas a esfuerzo low y 20 de 30 a medium dentro de tres intentos.
- Prototipado rapido de funciones Aiken de nivel basico: las tareas de nivel 1 (funciones simples) son donde el modelo rinde mejor, con 9 de 10 resueltas en tres intentos, por lo que sirve para explorar la libreria estandar v2.2.1.
- Material de investigacion sobre RL para generacion de codigo: el repositorio documenta la curva de recompensa y la metodologia GRPO, util para estudiar como una recompensa basada solo en compilacion afecta al comportamiento del modelo.
- Evaluacion comparativa de adaptadores: permite reproducir el examen privado de 30 tareas descrito en la model card frente a Athena-30B y Pallas-30B con las mismas reglas de decodificacion greedy y limites de tokens.
- Formacion y experimentacion academica: como publicacion de un proyecto de estudiante con licencia Apache 2.0, sirve de base para experimentos de ajuste fino sobre Muse-Glimmer-1.5-30B sin coste de licencia.

## Benchmarks y rendimiento

Resultados en el examen privado de Aiken (30 tareas, compilador Aiken v1.1.24, stdlib v2.2.1, decodificacion greedy, una ejecucion por modelo, hasta 2.048 tokens nuevos a esfuerzo low y 3.072 a medium, thinking incluido):

| Modelo | Esfuerzo | Aciertos al primer intento (de 30) | Aciertos en tres intentos (de 30) | Nivel 1 / 2 / 3, tres intentos | Compila en tres intentos |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (sin ajustar) | low | 4 | 9 | 9 / 0 / 0 | 9 |
| Athena-30B | low | 13 | 18 | 10 / 5 / 3 | 19 |
| Metis-30B | low | 12 | 17 | 9 / 6 / 2 | 18 |
| Pallas-30B | low | 11 | 17 | 9 / 7 / 1 | 21 |
| Muse Glimmer 1.5 30B (sin ajustar) | medium | 5 | 9 | 9 / 0 / 0 | 9 |
| Athena-30B | medium | 14 | 22 | 10 / 7 / 5 | 23 |
| Metis-30B | medium | 11 | 17 | 9 / 6 / 2 | 20 |
| Pallas-30B | medium | 12 | 19 | 9 / 6 / 4 | 22 |

El autor interpreta que el aprendizaje por refuerzo no elevo la puntuacion: Metis acierta una tarea menos que Athena a esfuerzo low y cinco menos a medium, aunque cada puntuacion es una unica ejecucion y la lectura segura es "sin mejora" mas que "peor". A esfuerzo medium, el codigo de Metis compila en 20 tareas y falla un test oculto en 3 de ellas, frente a 1 de 23 en Athena. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del adaptador no esta verificado y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el. Como referencia, el modelo base se denomina 30B y el repo ocupa 17,8 GB.
- GPU recomendadas: no disponible. El modelo base se entreno sobre una copia de 4 bits de Unsloth, lo que sugiere despliegue con cuantizacion, pero no se documentan GPUs concretas.
- Cabe en GPU de consumo: no disponible; existe una cuantizacion GGUF Q4_K_M en el repositorio, pensada para inferencia local con llama.cpp, pero no se especifica el hardware minimo.
- Opciones de despliegue: llama.cpp u Ollama con el GGUF Q4_K_M; carga del adaptador PEFT sobre Muse-Glimmer-1.5-30B con la libreria peft. No se documentan vLLM ni TGI.
- Latencia y throughput: no disponible. Las evaluaciones se realizaron en Colab con greedy decoding y limites de 2.048 y 3.072 tokens nuevos por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en examen Aiken (medium, tres intentos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Metis-30B | 30B (base) | no disponible | 17 / 30 | apache-2.0 | Hugging Face, 0 descargas |
| Athena-30B | 30B (base) | no disponible | 22 / 30 | no disponible | Hugging Face |
| Pallas-30B | 30B (base) | no disponible | 19 / 30 | no disponible | Hugging Face |
| Muse Glimmer 1.5 30B | 30B | no disponible | 9 / 30 | no disponible | Hugging Face |

Los cuatro modelos comparten el mismo modelo base y las mismas reglas de evaluacion. Athena-30B supera a Metis-30B en el examen, y el propio autor recomienda usar Athena para escribir Aiken. No se dispone de comparativas con modelos de codigo generalistas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El aprendizaje por refuerzo no mejoro el rendimiento frente a Athena-30B; la model card recomienda usar Athena para escribir Aiken.
- La recompensa de entrenamiento solo comprueba compilacion, nunca el comportamiento del codigo, por lo que el modelo puede generar validadores que compilan pero no protegen los fondos.
- Publicacion de investigacion de un proyecto de estudiante: no desplegar el codigo generado en contratos con fondos reales sin revision y auditoria.
- Los resultados del examen son una unica ejecucion por modelo, con tamanos de muestra pequenos, por lo que las diferencias pueden deberse a azar.
- Superar los tests ocultos no prueba seguridad: los tests verifican el comportamiento descrito en cada tarea y no buscan todos los ataques posibles.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion en codigo: no cuantificado; la recompensa no ejecutaba el codigo.
- Limitaciones de contexto e idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 en el adaptador; las condiciones del modelo base Muse-Glimmer-1.5-30B no se detallan en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/StickmanCharles/Metis-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Copia de 4 bits de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit
- Athena-30B: https://huggingface.co/StickmanCharles/Athena-30B
- Pallas-30B: https://huggingface.co/StickmanCharles/Pallas-30B
- Dataset AmiBening/cardano-aiken-stdlib-v2-1: https://huggingface.co/datasets/AmiBening/cardano-aiken-stdlib-v2-1
- Dataset StickmanCharles/Athena-Aiken-Examples: https://huggingface.co/datasets/StickmanCharles/Athena-Aiken-Examples
- Aiken: https://aiken-lang.org
- Paper referenciado (arxiv 2402.03300): https://arxiv.org/abs/2402.03300
- Autor: https://stickmancharles.com
- Autor: https://echoforgeef.com
