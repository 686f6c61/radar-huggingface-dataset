# slm4apps/Maris3D-Blender

## Resumen

Maris3D-Blender es un modelo de lenguaje pequeno (SLM) de 0.5B parametros, desarrollado por slm4apps, especializado en la generacion de escenas de Blender a partir de peticiones en lenguaje natural. Se trata de un fine-tune (mediante LoRA) del modelo base Qwen/Qwen2.5-Coder-0.5B-Instruct, empaquetado en formato GGUF para su ejecucion con llama.cpp y Ollama. Resuelve un problema concreto: traducir una descripcion textual de una escena ("a park with a bench, a tree behind the bench and a lamp next to the bench") en una representacion intermedia en lenguaje de palabras que la aplicacion Maris3D convierte despues en llamadas exactas a herramientas de Blender.

El modelo destaca por su enfoque de diseno: no genera numeros ni coordenadas, sino palabras (objetos, relaciones espaciales como *behind* o *on top of*, tamanos, materiales y colores); el codigo de la aplicacion calcula todas las dimensiones y posiciones. Esto reduce drasticamente la alucinacion numerica y permite que un modelo de 0.5B opere de forma fiable en una tarea de automatizacion 3D. Se distribuye junto a un adaptador LoRA separado de 23 MB, y el repositorio incluye ademas un modelo experimental Tiny de 0.02B (24.5 millones de parametros) entrenado desde cero.

Su relevancia actual radica en que demuestra que un SLM ejecutandose completamente offline en una CPU de portatil (28.5 tok/s en 876 MB de memoria) puede automatizar tareas de creacion 3D con tasas de acierto elevadas, sin depender de APIs en la nube. La licencia es Apache-2.0 y el modelo esta explicitamente "uncensored", sin comportamiento de rechazo ante peticiones de arte oscuro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Coder-0.5B-Instruct); el modelo Tiny usa arquitectura Llama de 10 capas y anchura 384 |
| Parametros totales | 0.5B (modelo base); 24.5M (modelo Tiny 0.02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el 0.5B; 2,048 tokens para el Tiny 0.02B |
| Tipos de cuantizacion | GGUF Q8_0 (base, 531 MB); adaptador LoRA en F16 (23 MB); Tiny en F16 (50 MB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo 0.5B es un fine-tune LoRA de Qwen/Qwen2.5-Coder-0.5B-Instruct. La arquitectura subyacente es un transformer decoder-only del ecosistema Qwen2.5, con un adaptador LoRA de 23 MB (F16) que se aplica sobre los pesos base cuantizados en Q8_0 (531 MB). El entrenamiento se orienta a una unica tarea: generar representaciones de escenas en un "lenguaje de palabras" compacto (objetos, relaciones espaciales, tamanos, materiales, colores) que la aplicacion Maris3D traduce a llamadas de herramienta de Blender. El modelo nunca escribe numeros; el codigo de la aplicacion calcula todas las dimensiones y posiciones, lo que elimina la alucinacion numerica como fuente de error.

El repositorio incluye tambien el modelo Tiny 0.02B (preview), entrenado desde cero (no es un recorte del 0.5B): primero sobre Simple English Wikipedia (`wikimedia/wikipedia`, `20231101.simple`, CC BY-SA 3.0 y GFDL) y despues sobre datos de la tarea Maris3D. Usa arquitectura Llama de 10 capas, anchura 384, contexto de 2,048 tokens y un diccionario propio de 17,665 entradas (1,281 de ellas palabras completas de Blender). Sus pesos son el promedio de tres checkpoints (pasos 5,670, 7,560 y 15,192), seleccionados puntuando cada checkpoint sobre la tarea y no por perdida en held-out. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el 0.5B.

## Capacidades

- Generacion de texto orientada a la planificacion de escenas 3D en Blender.
- Soporte de tool calling / function calling: el modelo produce representaciones de palabras que la aplicacion traduce a llamadas exactas de herramientas de Blender.
- Planificacion de escenas completas: objetos, cantidades, materiales y relaciones espaciales (por ejemplo, *behind*, *on top of*).
- Edicion incremental: permite modificar escenas existentes mediante ordenes como "Make the bench blue" o "Move the lamp to the left of the bench".
- Diseno de partes de objetos nuevos que pasan las reglas de la aplicacion (99.0 % en 1,268 nombres).
- Conversacion (talk): responde a interacciones conversacionales con un 96.1 % de acierto en 152 turnos.
- Capacidad multilingue limitada al ingles (en).
- Modo "uncensored": sin comportamiento de rechazo ante peticiones de arte oscuro (0 de 18 rechazos en la prueba del autor).
- Ejecucion completamente offline en CPU.

## Casos de uso

- Generacion automatica de escenas 3D en Blender: el usuario describe una escena en una frase y el modelo planifica los objetos y sus relaciones; la aplicacion construye la escena y la verifica. Adecuado por su tasa del 97.3 % de planificacion correcta en conjuntos held-out (2,951 de 3,033 objetos en 716 frases).
- Edicion iterativa de escenas existentes: ordenes como "Make the bench blue" o "Move the lamp to the left of the bench" se traducen en ediciones de palabras que la aplicacion aplica a la escena ya construida.
- Automatizacion de pipelines de arte para videojuegos: peticiones de props de arte oscuro (armas, gore, horror) se planifican sin rechazo gracias al entrenamiento uncensored, lo que encaja con el flujo de trabajo de arte 3D estandar.
- Prototipado rapido de escenas en entornos sin conexion: el modelo corre en una CPU de portatil de 4 nucleos a 28.5 tok/s en 876 MB de memoria, lo que permite usarlo en estudios sin GPU ni acceso a la nube.
- Integracion en asistentes de Blender mediante el add-on Maris3D Copilot (pestana en la vista 3D, atajo N): el usuario escribe una frase y pulsa Run; el modelo genera el plan y la aplicacion ejecuta las llamadas de herramienta.
- Generacion de disenos de objetos nuevos: el modelo propone las partes de un objeto nuevo que pasan las reglas de la aplicacion (99.0 % de acierto en 1,268 nombres), util para ampliar bibliotecas de assets.
- Despliegue en entornos con recursos muy limitados mediante el modelo Tiny 0.02B: 50 MB en un unico archivo, 590 tokens/s en CPU Apple M3 con 4 hilos, adecuado para pruebas y mediciones antes de adoptar el 0.5B.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| Maris3D 180-request benchmark (medido en 0.2.0) | Full-scene pass % | 23.3 % |
| Maris3D 180-request benchmark (medido en 0.2.0) | Usable scene % | 75.0 % |

Resultados adicionales declarados en la model card sobre conjuntos held-out:

| Conjunto | Metrica | Valor |
|---|---|---|
| Planificacion de objetos (2,951 de 3,033 en 716 frases) | Acierto | 97.3 % |
| Diseno de partes de objetos nuevos (1,268 nombres) | Acierto | 99.0 % |
| Conversacion (152 turnos) | Acierto | 96.1 % |
| Turnos sin invenciones (383 turnos) | Acierto | 100 % |
| Escena demo 0.1 (203 de 204 anadidos exactos) | Acierto | 99.5 % |

Comparativa Tiny 0.02B frente a Maris3D 0.5B (0.2.1), conjuntos de 150 filas:

| Conjunto | Tiny 0.02B | Maris3D 0.5B (0.2.1) |
|---|---|---|
| Ordenes directas: camara, luz, texto, acabado | 97.6 % | 76.1 % |
| Disenos de objetos que pasan todas las comprobaciones | 52.0 % | 31.3 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Q8_0 ocupa 531 MB y el adaptador LoRA 23 MB; el consumo medido en CPU es de 876 MB de memoria total. No requiere GPU.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM, aunque el caso de uso principal es CPU.
- Opciones de despliegue: llama.cpp (`llama-server -m maris3d-slm-blender-tiny-0.02b-f16.gguf --port 8080`), Ollama (entrada `maris3d-slm-blender-0.5b` con el Modelfile incluido) y la aplicacion Maris3D (add-on de Blender 4.2+).
- Latencia y throughput estimados: 28.5 tok/s en CPU de portatil de 4 nucleos (adaptador 0.2.0) para el 0.5B; para el Tiny 0.02B, 590 tokens/s en escritura y 7,400 tokens/s en lectura de prompt en CPU Apple M3 con 4 hilos sin GPU (llama-bench).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maris3D-Blender 0.5B | 0.5B | no disponible | Generacion de escenas Blender | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-0.5B-Instruct (base) | 0.5B | no disponible | Generacion de codigo general | Apache-2.0 | Hugging Face |
| Maris3D-Blender Tiny 0.02B | 24.5M | 2,048 tokens | Generacion de escenas Blender | Apache-2.0 | Hugging Face, GGUF (preview) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: el diseno mitiga la alucinacion numerica al no generar numeros (el codigo calcula tamanos y posiciones), pero el modelo puede planificar objetos o relaciones incorrectas; la tasa de escena completa correcta es del 23.3 % en el benchmark de 180 peticiones.
- Limitaciones de contexto o idioma: solo soporta ingles (en); el contexto del 0.5B no esta disponible, y el del Tiny 0.02B es de 2,048 tokens.
- Restricciones de licencia: Apache-2.0, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo esta marcado como "uncensored": no presenta comportamiento de rechazo, lo que puede ser inadecuado en entornos donde se requieran filtros de contenido.
- El modelo Tiny 0.02B esta en estado preview: la aplicacion Maris3D aun no lo adopta y el instalador sigue instalando el 0.5B.
- El modelo esta especializado en la tarea de Blender; fuera de ese dominio su utilidad es limitada.
- Los datos de benchmarks declarados por el autor no estan verificados (`verified: false`).

## Enlaces

- Hugging Face: https://huggingface.co/slm4apps/Maris3D-Blender
- GitHub: https://github.com/slm4apps/maris3d
- Releases: https://github.com/slm4apps/maris3d/releases
- Licencia: https://github.com/slm4apps/maris3d/blob/main/LICENSE
- Blender: https://www.blender.org
