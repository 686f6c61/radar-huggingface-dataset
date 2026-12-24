# nielsr/Loyal-Puli-1.5-30B

## Resumen

Loyal Puli 1.5 30B es una variante ternaria del modelo Muse Glimmer 1.5 30B de Meta, desarrollada por Loyal AI y distribuida en el repositorio `nielsr/Loyal-Puli-1.5-30B` en Hugging Face. Se trata de un modelo de lenguaje de 27,85 mil millones de parametros en el que practicamente todos los pesos se almacenan como -1, 0 o +1, lo que reduce el peso del modelo, tokenizador y plantilla de chat a 6,9 GB, unas ocho veces menos que el mismo modelo en precision de 16 bits (55,7 GB). Es un modelo solo de texto, orientado a conversacion, uso de herramientas y razonamiento.

Resuelve el problema de desplegar un modelo de 30B en hardware local: con pesos ternarios empaquetados cabe en un Mac con Apple silicon o en una unica GPU CUDA, y mantiene entre el 81 % y el 99 % de las puntuaciones del modelo completo en las pruebas publicadas por el autor. Ademas incorpora contexto de 131 000 tokens, etiquetas think para razonar antes de responder con una intensidad configurable, y llamadas a herramientas a traves de la plantilla de chat. Es relevante ahora porque demuestra que un modelo de 30B con licencia Apache 2.0 puede ejecutarse en un portatil manteniendo prestaciones cercanas a las de la version completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (-1, 0, +1); arquitectura base no detallada |
| Parametros totales | 27,85B |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | 131K tokens |
| Tipos de cuantizacion | Ternaria empaquetada (2 bits por peso en memoria); GGUF TQ1_G (7,6 GB) y GGUF estandar (7,6 a 29,6 GB); desempaquetado a 16 bits para vLLM |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (6,9 GB empaquetado); GGUF en el repo `LoyalAI/Loyal-Puli-1.5-30B-GGUF` |

## Arquitectura y entrenamiento

Loyal Puli 1.5 se construye como una version ternaria del modelo Muse Glimmer 1.5 30B de Meta: casi todos los pesos se almacenan como -1, 0 o +1, con lo que el modelo empaquetado ocupa 6,9 GB frente a los 55,7 GB de la version en 16 bits. La primera version, Loyal Puli 30B, se baso en Muse Glimmer 30B; esta version 1.5 pasa al modelo base mas reciente (Muse Glimmer 1.5) manteniendo el mismo tamano. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El modelo esta disenado para trabajo de asistente: invoca herramientas mediante su plantilla de chat y razona antes de responder usando etiquetas think, con una intensidad de razonamiento configurable mediante el parametro `--strength`. Los pesos empaquetados permiten ejecutarlo sin expansion: en Apple silicon con MLX (`puli_mlx.py`, manteniendo los pesos ternarios a 2 bits en memoria) y en una GPU CUDA con `chat.py`, que requiere Python 3.11 o superior, PyTorch, safetensors, Triton y una version de Transformers con soporte de Muse. Para vLLM es necesario desempaquetar los pesos a un formato de numeros normales, lo que ocupa 56 GB adicionales en disco. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de 131 000 tokens.
- Razonamiento previo a la respuesta mediante etiquetas think, con intensidad ajustable.
- Llamadas a herramientas (tool calling) a traves de la plantilla de chat, incluyendo multiples llamadas simultaneas.
- Seguimiento de instrucciones (evaluado con IFEval).
- Generacion y resolucion de codigo (evaluado con HumanEval+).
- Razonamiento en tareas de varios pasos y resolucion de problemas de usuario (evaluado con tau2-bench y tau3-bench).
- Razonamiento a traves de historias largas (evaluado con MuSR).
- Solo texto: no soporta vision ni audio.
- Capacidades multilingues: no disponibles (no se indica el conjunto de idiomas soportados).

## Casos de uso

- Asistente personal local: el modelo empaquetado ocupa 6,9 GB y puede ejecutarse con MLX en un Mac con Apple silicon; en un M5 Max genero 54 tokens por segundo con 9,6 GB de memoria pico, lo que lo hace viable como asistente de escritorio sin conexion.
- Automatizacion de atencion al cliente: con 131K tokens de contexto y una puntuacion de 82,4 en tau2-bench (tareas de aerolineas, comercio minorista y telecomunicaciones), puede gestionar conversaciones largas y resolver problemas de usuario con llamadas a herramientas.
- Agentes con uso intensivo de herramientas: obtiene 91,0 en Underdog Tool Bench (100 casos de llamadas paralelas y paralelas multiples), por lo que es adecuado para flujos que requieren varias llamadas a herramientas en un solo turno.
- Generacion de codigo integrada en pipelines: con 82,9 en HumanEval+ (136 de 164 tareas resueltas) y soporte de tool calling, puede integrarse en herramientas de desarrollo que invocan funciones del entorno.
- Despliegue de API en servidor: los pesos pueden desempaquetarse para vLLM, lo que permite servir el modelo en una infraestructura GPU que soporte el modelo en 16 bits (56 GB de copia desempaquetada).
- Ejecucion en CPU o en aplicaciones compatibles con llama.cpp: mediante los GGUF del repositorio `LoyalAI/Loyal-Puli-1.5-30B-GGUF` (archivo TQ1_G de 7,6 GB con un parche para llama.cpp, o GGUF estandar de 7,6 a 29,6 GB).
- Tareas de seguimiento de instrucciones: con 88,2 en IFEval sobre 541 prompts, es util como modelo de proposito general respetando restricciones de formato.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan Muse Glimmer 1.5 30B en 16 bits, Loyal Puli (sobre Muse Glimmer 30B) y Loyal Puli 1.5 (sobre Muse Glimmer 1.5 30B), con las mismas consignas y semillas y respuestas de hasta 64K tokens. La columna "Kept" es la puntuacion de Puli 1.5 como porcentaje de la del modelo completo.

| Capacidad | Benchmark | Muse Glimmer 1.5 30B | Loyal Puli | Loyal Puli 1.5 | Kept |
|---|---|---:|---:|---:|---:|
| Muchas llamadas a herramientas a la vez | Underdog Tool Bench | 92,0 | 64,0 | 91,0 | 99 % |
| Llamadas a herramientas | Underdog Bench | 91,7 | 78,3 | 87,5 | 95 % |
| Seguimiento de instrucciones | IFEval | 93,7 | 84,3 | 88,2 | 94 % |
| Resolucion de problemas de usuario | tau2-bench | 91,0 | 80,6 | 82,4 | 91 % |
| Escritura de codigo | HumanEval+ | 93,9 | 76,2 | 82,9 | 88 % |
| Razonamiento en historias largas | MuSR | 79,4 | 61,8 | 65,5 | 83 % |
| Finalizacion de tareas | tau3-bench (con banca) | 81,8 | 62,0 | 66,3 | 81 % |

Notas de evaluacion publicadas: tau2-bench v0.2.0 con 278 tareas (Puli 1.5 resolvio 229, el modelo completo 253); tau3-bench v1.0.1 con banca, 374 tareas (248 frente a 306, excluyendo la tarea 5 de banca); Underdog Bench con 120 casos BFCL (105 frente a 110); Underdog Tool Bench con 100 casos BFCL (91 frente a 92); HumanEval+ con 164 tareas (136 frente a 154); una respuesta vacia cuenta como fallo. Los benchmarks Underdog Bench y Underdog Tool Bench son pruebas propias del autor, construidas a partir de tareas BFCL. El modelo conserva en promedio el 90 % de la puntuacion del modelo completo en las siete pruebas.

## Requisitos de hardware

- Inferencia compacta: 6,9 GB de disco; en Mac con Apple silicon el pico de memoria medida fue de 9,6 GB en un chat corto (M5 Max: 54 tokens por segundo, 0,5 s hasta el primer token); en una H200, 7,4 GB de memoria de GPU.
- GGUF: 7,6 GB (archivo TQ1_G con parche para llama.cpp) o entre 7,6 y 29,6 GB (GGUF estandar); se ejecuta en CPU o GPU.
- vLLM: requiere una configuracion de GPU capaz de alojar el modelo en 16 bits, mas 56 GB de disco para la copia desempaquetada.
- GPU recomendadas: no se publica una lista especifica; para MLX se indica Apple silicon y para CUDA una unica GPU con PyTorch, safetensors, Triton y Transformers con soporte de Muse. El modelo empaquetado cabe en consumer GPU por consumo de memoria (7,4 GB en H200), pero no se detalla compatibilidad con modelos concretos como RTX 4090.
- Opciones de despliegue: MLX (`puli_mlx.py`), script CUDA (`chat.py`), llama.cpp (con GGUF TQ1_G y parche), vLLM (con pesos desempaquetados) y aplicaciones construidas sobre llama.cpp.
- Latencia y rendimiento: en M5 Max, 54 tokens por segundo y 0,5 s hasta el primer token para una respuesta de 94 tokens ante una consigna de 163 tokens. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal Puli 1.5 30B | 27,85B (pesos ternarios) | 131K | 90 % de media del modelo base en 7 pruebas; 91,0 en Underdog Tool Bench | Apache 2.0 | Hugging Face |
| Muse Glimmer 1.5 30B | 30B aprox. | No disponible | 92,0 en Underdog Tool Bench; 93,9 en HumanEval+; 91,0 en tau2-bench | No disponible | Modelo base de Meta |
| Loyal Puli 30B | 30B aprox. | No disponible | 64,0 en Underdog Tool Bench; 76,2 en HumanEval+; 80,6 en tau2-bench | No disponible | Hugging Face (`LoyalAI/Loyal-Puli-30B`) |

No se ha identificado en la informacion disponible ningun otro modelo ternario comparable de 30B; los dos primeros comparadores son la version completa y la generacion anterior del mismo linaje, por lo que no constituyen alternativas independientes.

## Limitaciones y advertencias

- La cuantizacion ternaria degrada el rendimiento respecto al modelo base: conserva entre el 81 % y el 99 % de la puntuacion del modelo completo, con las mayores perdidas en tau3-bench (66,3 frente a 81,8), MuSR (65,5 frente a 79,4) y HumanEval+ (82,9 frente a 93,9).
- Los benchmarks Underdog Bench y Underdog Tool Bench son pruebas propias del autor, no evaluaciones independientes.
- Las puntuaciones de Loyal Puli proceden de su propia model card y se compararon con su base (Muse Glimmer 30B), no con Muse Glimmer 1.5.
- No se dispone de informacion sobre sesgos, datos de entrenamiento, idiomas soportados ni riesgos de alucinacion especificos. Al ser un modelo solo de texto, no admite entradas de imagen o audio.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas; no obstante, los pesos son una modificacion de Muse Glimmer 1.5 30B de Meta, por lo que conviene verificar la licencia y los terminos del modelo base antes de un despliegue comercial.
- El despliegue en vLLM exige desempaquetar los pesos (56 GB de disco adicionales) y una GPU que aloje el modelo en 16 bits, con lo que se pierde la ventaja de tamano de la cuantizacion ternaria.
- El grafico de la model card menciona "seis pruebas", mientras que la tabla de benchmarks recoge siete.
- No se han publicado resultados de benchmarks independientes ni latitudes de throughput mas alla del caso medido en un M5 Max.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nielsr/Loyal-Puli-1.5-30B
- Repositorio de pesos GGUF: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF
- Generacion anterior, Loyal Puli 30B: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Resumen del modelo en Loyal AI: https://loyal.ai/puli1.5
- Sitio de Loyal AI: https://loyal.ai/
- Tau2-bench (v0.2.0): https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- Tau3-bench (v1.0.1): https://github.com/sierra-research/tau2-bench/tree/v1.0.1
- EvalPlus (HumanEval+): https://github.com/evalplus/evalplus
