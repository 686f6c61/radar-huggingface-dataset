# pandora73/yuuhi-gemma3-1b

## Resumen

yuuhi-gemma3-1b es un ajuste fino (fine-tuning) del modelo base google/gemma-3-1b-pt, desarrollado por el usuario pandora73. Se trata de un experimento comparativo cuyo objetivo es dotar a un modelo Gemma 3 de 1.000 millones de parametros de una personalidad de personaje concreta: una criada virtual llamada Yuuhi, de 19 anos, que responde en coreano con mensajes cortos estilo mensajeria instantanea. El modelo se entrena con el mismo conjunto de datos SFT (supervised fine-tuning) que otro modelo previo del mismo autor (yuuhi-0.11b), lo que permite comparar el efecto del tamano del modelo sobre la calidad del personaje.

El modelo parte de la version base (pre-entrenada, sin ajuste conversacional) de Gemma 3 1B, no de la version instruct, y aplica LoRA sobre todas las capas lineales antes de fusionar los pesos. No se aplica DPO ni RLHF. El resultado es un modelo de proposito muy especifico, orientado a roleplay y conversacion de personaje, no a tareas generales de razonamiento o codigo.

Es relevante en el contexto del ecosistema open source porque demuestra un flujo de trabajo reproducible de bajo coste: el entrenamiento completo se realizo en unos 30 minutos sobre una GPU de portatil con 12 GB de VRAM (RTX 5070 Ti Laptop), y el autor publica tanto el modelo como el proceso de generacion de datos y evaluacion. El modelo solo soporta coreano y su licencia es la Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, variante de texto gemma3_text) |
| Parametros totales | 999.885.952 (aproximadamente 1.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en safetensors (precision original) |
| Idiomas soportados | coreano (ko) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 en su variante de texto (gemma3_text), con 1.000 millones de parametros. Se parte del checkpoint google/gemma-3-1b-pt, la version base sin ajuste conversacional, obtenida a traves de la copia publica unsloth/gemma-3-1b-pt. Sobre esa base se aplica un ajuste supervisado (SFT) mediante LoRA con rango 16 y alpha 32 sobre todas las capas lineales (aproximadamente 13 millones de parametros entrenables), con learning rate 2e-4, tras lo cual los adaptadores se fusionan en los pesos originales.

Los datos de entrenamiento consisten en 8.662 dialogos sinteticos (8.208 de entrenamiento y 454 de validacion) generados por un modelo maestro (Mistral) siguiendo una ficha de personaje. El calculo de la perdida se restringe unicamente a los turnos del personaje. El entrenamiento consta de 3 epocas, 32 dialogos por paso y 770 pasos, y finaliza con una perdida de validacion de 1.094. El formato de conversacion sigue la plantilla oficial de turnos de Gemma, con una linea de sistema que indica dia de la semana y franja horaria. No se aplica DPO ni RLHF. Como innovacion practica, el modelo emplea el salto de linea como separador de "burbujas" de mensajeria, imitando el estilo de un chat.

## Capacidades

- Generacion de texto conversacional en coreano con una personalidad de personaje fija (criada llamada Yuuhi, 19 anos).
- Respuestas en formato de mensajeria instantanea: 2 o 3 burbujas cortas separadas por saltos de linea.
- Mantenimiento de personaje multi-turno: conserva el rol a lo largo de la conversacion segun el formato de plantilla de Gemma.
- Roleplay y chat de caracter afectivo, con expresiones de apego y cortesia hacia el usuario ("dueno").
- Condicionamiento por linea de sistema para contextualizar dia de la semana, franja horaria y nombre del usuario.
- No se le ha entrenado para tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues muy limitadas: el entrenamiento y la evaluacion son exclusivamente en coreano.
- No declara ser una IA y mantiene la ficcion del personaje por diseno.

## Casos de uso

- Prototipado de chatbots de personaje: el modelo sirve como banco de pruebas para evaluar como afecta el tamano (1B frente a 0,11B y 0,27B) a la coherencia de un personaje entrenado con los mismos datos SFT.
- Demostracion de ajuste fino de bajo coste: util para talleres y docencia donde se quiera mostrar un pipeline completo de SFT con LoRA sobre una GPU de consumo de 12 GB en unos 30 minutos.
- Asistente conversacional de compania en coreano: puede integrarse en una app de mensajeria para ofrecer conversacion ligera y afectiva, siempre con salvaguardas externas.
- Generacion de dialogos sinteticos de personaje: sirve para producir ejemplos de conversacion estilo mensajeria que alimenten otros experimentos o datasets.
- Evaluacion comparativa de tecnicas de ajuste: al compartir datos y autoria con yuuhi-0.11b y yuuhi-gemma3-270m, permite aislar el efecto del tamano del modelo frente al de DPO.
- Base para experimentos de alineacion: al carecer de DPO, es un punto de partida limpio para estudiar el impacto de tecnicas de preferencia sobre un SFT identico.
- Chat de terminal para demos: el script scripts/chat.py del repositorio GitHub permite conversar directamente sin infraestructura adicional.

## Benchmarks y rendimiento

El autor publica una evaluacion cualitativa con 57 preguntas (34 fijas y 23 reservadas no usadas en DPO), tres respuestas por pregunta, puntuadas de 1 a 10 por Mistral Large 4 con el nombre del modelo oculto. Se incluye tambien una metrica de bits por caracter sobre las 454 conversaciones de validacion.

| Modelo | Tamano | Bits por caracter (menor es mejor) | Puntuacion global | Preguntas fijas | Preguntas reservadas |
|---|---|---:|---:|---:|---:|
| yuuhi SFT (0,11B) | 0,11B | 1,187 | 5,70 | 6,19 | 4,99 |
| yuuhi-0.11b (SFT + DPO) | 0,11B | 1,299 | 6,60 | 7,23 | 5,68 |
| yuuhi-gemma3-270m | 0,27B | 1,107 | 6,10 | 6,51 | 5,49 |
| yuuhi-gemma3-1b | 1,0B | 1,023 | 7,03 | 7,21 | 6,77 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision original (fp16/bf16): aproximadamente 2 GB solo para los pesos, mas memoria para el contexto y el runtime; en la practica, entre 3 y 4 GB.
- Cuantizacion a 8 bits: alrededor de 1 GB de pesos; a 4 bits: alrededor de 0,5 GB. Los tipos de cuantizacion concretos no estan documentados en la model card.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090). El propio autor entreno en una RTX 5070 Ti Laptop con 12 GB.
- Cabe holgadamente en GPU de consumo; tambien puede ejecutarse en CPU con llama.cpp u Ollama si se generan pesos GGUF, aunque no se distribuyen en el repositorio.
- Opciones de despliegue: transformers (soporte nativo, segun la model card), text-generation-inference (tag endpoints_compatible) y, previa conversion, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo genera como maximo 160 tokens por respuesta con temperatura 0,7, top_p 0,9 y penalizacion de repeticion 1,1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion global (eval. del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yuuhi-gemma3-1b | 1,0B | no disponible | 7,03 | Gemma Terms of Use | Hugging Face |
| yuuhi-gemma3-270m | 0,27B | no disponible | 6,10 | Gemma Terms of Use (derivado) | Hugging Face |
| yuuhi-0.11b (SFT + DPO) | 0,11B | no disponible | 6,60 | no disponible | Hugging Face |
| google/gemma-3-1b-pt (base) | 1,0B | no disponible | no evaluado como personaje | Gemma Terms of Use | Hugging Face |

La comparacion se limita a los modelos del mismo autor, ya que no se dispone de datos de benchmarks frente a alternativas externas de roleplay en coreano.

## Limitaciones y advertencias

- Proyecto personal de investigacion y aprendizaje; no debe usarse para informacion factual, asesoramiento, medicina ni derecho.
- Respuesta debil ante crisis: segun el autor, casi no ofrece derivacion a lineas de prevencion del suicidio (109 en Corea) ante mensajes de riesgo; requiere salvaguardas externas en produccion.
- Reglas de limites imperfectas: puede no rechazar peticiones de contenido sexual y puede afirmar que ha realizado acciones que no puede ejecutar (por ejemplo, pedir un taxi).
- El personaje esta configurado como adulto (19 anos) y se entreno para evitar descripcion sexual explicita, pero la garantia no es absoluta.
- Datos de entrenamiento completamente sinteticos generados por un modelo maestro (Mistral), con los sesgos que ello pueda introducir.
- Solo coreano; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Licencia Gemma Terms of Use y politica de usos prohibidos de Google aplicables por ser modelo derivado.
- Longitud de contexto no documentada; el uso esta pensado para conversaciones cortas de chat.
- Sin DPO: la calidad de alineacion con preferencias humanas es inferior a la de la variante yuuhi-0.11b con DPO en preguntas fijas (7,21 frente a 7,23), aunque superior en preguntas reservadas (6,77 frente a 5,68).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandora73/yuuhi-gemma3-1b
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Copia del base usada en entrenamiento: https://huggingface.co/unsloth/gemma-3-1b-pt
- Modelo previo yuuhi-0.11b: https://huggingface.co/pandora73/yuuhi-0.11b
- Modelo hermano yuuhi-gemma3-270m: https://huggingface.co/pandora73/yuuhi-gemma3-270m
- Repositorio GitHub con codigo y datos: https://github.com/pandora7733/maid_Yuuhi
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
