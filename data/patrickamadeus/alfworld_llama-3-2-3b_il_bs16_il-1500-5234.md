# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.1500.5234

## Resumen

alfworld_Llama-3.2-3B_IL_bs16_IL.1500.5234 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en ALFWorld, un entorno de texto con tareas de manipulacion de objetos en un hogar simulado. Lo desarrolla el usuario patrickamadeus y se enmarca en el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que entrena agentes a partir de trayectorias expertas antes de cualquier refinamiento con recompensa. El modelo resuelve el problema de dotar a un LLM pequeno de la capacidad de emitir acciones validas y encadenarlas de forma multi-paso dentro de ALFWorld.

Tecnicamente es un transformer decoder-only de 3.606.752.256 parametros (3,6 B), con contexto de entrenamiento de 4.096 tokens y pesos en safetensors. El checkpoint publicado corresponde a la actualizacion 1.500 de un calendario de 5.234, es decir, 1,12 epocas sobre 21.335 filas expertas; no incluye el estado del optimizador, por lo que solo sirve para inferencia o para continuar el entrenamiento desde cero del estado.

Su relevancia es doble: por un lado demuestra que un modelo de 3 B puede alcanzar un 76,6 % de exito en la validacion `valid_seen` de ALFWorld con imitacion pura sobre walkthroughs expertos; por otro, documenta de forma transparente el protocolo de evaluacion y advierte de que el mejor checkpoint se selecciona sobre el mismo conjunto de test, lo que hace la cifra optimista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | no disponible (hereda el perfil multilingue del modelo base, sin evaluacion publicada) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer denso con atencion causal estandar, y se somete a un ajuste fino supervisado de todos los parametros con LlamaFactory en bf16 y gradient checkpointing. El entrenamiento se ejecuto sobre 4 x A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, learning rate 1e-05, calendario coseno con 3 % de warmup y semilla 0. El lote es de 16 filas por actualizacion (4 por GPU) y la longitud maxima de secuencia es de 4.096 tokens.

Los datos son las filas expertas de los juegos de entrenamiento de ALFWorld publicados en osunlp/early-experience (directorio `alfworld/`), generadas a partir de los walkthroughs dorados integrados en los propios juegos: 21.335 filas en total. La perdida se calcula sobre cada turno del asistente, de modo que en las filas multi-turno todas las respuestas son objetivo. El checkpoint publicado corresponde a la actualizacion 1.500 de 5.234 (1,12 epocas); se guardaron checkpoints cada 500 actualizaciones y el ultimo, y todos se evaluaron con el mismo protocolo. No hay innovaciones arquitectonicas propias: el interes esta en el pipeline de imitacion sobre trayectorias expertas descrito en el paper de early experience.

## Capacidades

- Generacion de texto y razonamiento multi-paso dentro de entornos textuales tipo ALFWorld.
- Emision de acciones estructuradas del repertorio de ALFWorld (ir a, coger, examinar, abrir, calentar, limpiar, etc.) encadenadas hasta 50 pasos por episodio.
- Seguimiento de instrucciones en lenguaje natural para tareas de manipulacion de objetos en un hogar simulado.
- Razonamiento secuencial con estado implicito: el modelo infiere que objetos ha recogido y donde esta a partir del historial de la conversacion.
- Capacidad base de codigo, matematicas y conocimiento general heredada de Llama-3.2-3B-Instruct, aunque no evaluada en este checkpoint.
- Soporte de tool calling y function calling: no documentado especificamente para este ajuste; el modelo base lo soporta de forma nativa, pero el ajuste fino puede haber degradado ese comportamiento.
- Capacidades multilingues: no evaluadas; el ajuste se realizo sobre datos en ingles de ALFWorld.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en agentes LLM: servir como linea base de imitacion pura sobre ALFWorld para comparar con metodos de RL, tree search o reflexion. Su tasa de exito del 76,6 % en `valid_seen` permite medir la ganancia de tecnicas posteriores.
- Reproduccion de experimentos de early experience: el nombre del checkpoint codifica lote, etiqueta de datos y actualizacion, lo que facilita reconstruir curvas de aprendizaje y comparar brazos del mismo estudio.
- Evaluacion de generalizacion en entornos textuales: al estar entrenado solo con walkthroughs expertos, sirve para estudiar como se comporta un agente cuando la tarea requiere exploracion no vista en los datos.
- Prototipado de asistentes de tareas domesticas simuladas: el modelo puede integrarse en un bucle de agente que reciba observaciones del entorno y devuelva comandos, util para validar arquitecturas de orquestacion antes de invertir en modelos mayores.
- Destilacion y arranque en caliente: sus pesos pueden inicializar un ajuste posterior con RL o DPO sobre el mismo entorno, reduciendo el coste frente a partir del modelo base.
- Docencia y divulgacion: ejemplo compacto y reproducible de ajuste fino completo de un modelo de 3 B para una tarea agentica concreta, ejecutable en 4 x A100 de 40 GB.
- Generacion de trayectorias sinteticas: usar el modelo para producir rollouts que alimenten un buffer de entrenamiento por imitacion o filtrado por exito.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld `valid_seen` (128 episodios, max. 50 pasos, temperatura 0,4, top-p 1,0) | Tasa de exito | 76,6 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general para este checkpoint. La cifra de ALFWorld es optimista segun el propio autor, porque el checkpoint se selecciono comparando sobre el mismo conjunto de test y no existe un conjunto de validacion separado.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, mas activaciones y cache KV; en la practica unos 10-12 GB para secuencias de 4.096 tokens.
- VRAM en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, unos 2,5 GB (cuantizacion no publicada por el autor, requiere conversion propia).
- GPU recomendadas: A100 40 GB u 80 GB, H100, L40S para produccion; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, 4080 (16 GB) y en tarjetas de 12 GB con cuantizacion de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras convertir los pesos a GGUF; transformers con `AutoModelForCausalLM` para uso directo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld `valid_seen` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IL (este) | 3,6 B | 4.096 | 76,6 % | llama3.2 | Hugging Face, 40 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos agenticos de mayor tamano (p. ej. familia Llama-3.1-8B/70B ajustados para ALFWorld) | 8 B / 70 B | 128 K | no disponible en esta ficha | llama3.1 | Hugging Face |

La comparacion directa con otros ajustes para ALFWorld no puede completarse con los datos disponibles: no se han publicado en la informacion proporcionada resultados de modelos alternativos bajo el mismo protocolo de evaluacion (128 episodios, temperatura 0,4, maximo 50 pasos).

## Limitaciones y advertencias

- Evaluacion optimista: el checkpoint se eligio sobre el mismo conjunto de test (`valid_seen`), sin validacion separada; la tasa del 76,6 % no debe interpretarse como una estimacion insesgada.
- Dominio muy restringido: entrenado exclusivamente con walkthroughs expertos de ALFWorld; fuera de ese entorno el rendimiento cae drasticamente y el modelo puede emitir acciones invalidas.
- Sesgo de los datos expertos: al imitar solo trayectorias doradas, el agente puede no recuperarse bien de estados de error no presentes en el entrenamiento.
- Riesgo de alucinacion: puede inventar objetos, ubicaciones o acciones no disponibles en el entorno; el bucle del agente debe validar cada comando contra el estado real.
- Idioma: los datos de ajuste estan en ingles; el comportamiento en castellano no esta evaluado y probablemente sea deficiente para la tarea agentica.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial para entidades con mas de 700 millones de usuarios mensuales y obligaciones de atribucion ("Built with Llama"); revisar los terminos antes de desplegar en produccion.
- Checkpoint intermedio: corresponde a la actualizacion 1.500 de 5.234; no es el modelo final del calendario y no incluye el estado del optimizador, por lo que no se puede reanudar el entrenamiento tal cual.
- Sin cuantizaciones oficiales publicadas: cualquier version GGUF o AWQ debe generarse y validarse por cuenta propia.
- Trazabilidad limitada: 40 descargas y 0 likes en el momento de la consulta; no hay pipeline declarado ni evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.1500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento (osunlp/early-experience): https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (framework de ajuste fino): https://github.com/hiyouga/LLaMA-Factory
