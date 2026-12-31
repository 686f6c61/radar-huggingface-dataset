# Ultimatepritam/NeuralALU-Nano-E17

## Resumen

NeuralALU-Nano-E17 es una modificación experimental de un GPT-2 pequeno (11.998.556 parametros) creada por el usuario Ultimatepritam. Sobre los pesos de un modelo preentrenado de historias en ingles (rock-z/tiny_gpt2_tiny_stories) el autor inserta un circuito aritmetico fijo y una gramatica acotada mediante ingenieria de pesos, sin entrenamiento adicional. El modelo sigue generando mediante capas transformer ordinarias y responde ecuaciones de suma y resta de hasta cuatro digitos, ademas de historias breves de inventario con patrones controlados.

Su relevancia es de investigacion: demuestra que es posible programar en los pesos de un transformer pequeno un algoritmo aritmetico acotado (en la linea de RASP, Tracr y ALTA), en lugar de aprenderlo por descenso de gradiente. No obstante, el propio autor advierte que el alcance es muy limitado: 12.000 de 12.000 ecuaciones controladas se resuelven de forma exacta, pero 0 de 111 historias independientes en ingles y 5 de 533 preguntas elegibles de SVAMP.

El contexto es de 512 tokens, el tokenizador empaquetado tiene 15.000 tokens y la evaluacion de referencia se hizo en CPU en FP32 con decodificacion greedy. La licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) con circuito aritmetico fijo insertado en pesos |
| Parametros totales | 11.998.556 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible; el autor indica que convertir directamente a FP16 produce desbordamiento (100.896 pesos superan el mayor valor finito FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un GPT-2 de ~12M de parametros cuyo componente linguistico proviene del checkpoint preentrenado rock-z/tiny_gpt2_tiny_stories, con un vocabulario reducido de 15.000 tokens derivado del tokenizador de GPT-2 empleado en calum/tinystories-gpt2-3M. Sobre esa base, el autor inyecta en los pesos un circuito aritmetico de precision acotada (operandos sin signo de uno a cuatro digitos, suma y resta) y una gramatica restringida para historias de inventario, sin llevar a cabo un entrenamiento adicional. El mecanismo de generacion es el habitual de GPT-2, con decodificacion greedy y token de fin de secuencia canonico.

La innovacion tecnica es de ingenieria de pesos: el circuito se escribe directamente en las matrices del transformer, en el espiritu de propuestas como Tracr (compilacion de programas a transformers), RASP o ALTA. El proyecto se presenta como estudio de un circuito acotado de cuatro digitos junto a un modelo de historias preentrenado, y no reclama prioridad sobre trabajos previos. La evaluacion de referencia se realizo en CPU, en float32, con torch 2.8.0 y transformers 4.57.3, un prompt cada vez y sin padding.

## Capacidades

- Generacion de texto en ingles con las capas transformer estandar de GPT-2.
- Aritmetica exacta de suma y resta con operandos sin signo de uno a cuatro digitos cuando se presenta como ecuacion (12.000/12.000 en el conjunto de control).
- Historias cortas de inventario con patrones controlados (transferencias, comparaciones y dos eventos) en un conjunto de control de 144 casos.
- Consultas de un paso, dos pasos y de propietario dentro de la gramatica acotada.
- Reconocimiento de activacion aritmetica limitado: no distingue de forma fiable cuando debe activar el circuito (se activo indebidamente en 8 de 20 prompts dificiles disenados para no dispararlo).
- No dispone de tool calling, function calling, modo de razonamiento explicito, vision, audio ni capacidades de agente.

## Casos de uso

- Demostracion educativa de programacion de pesos: usar el modelo para ilustrar como un circuito logico puede escribirse en un transformer pequeno (referencia RASP/Tracr) sin reentrenamiento.
- Validacion de pipelines de ingenieria de pesos: verificar con este checkpoint que los pesos inyectados (SHA-256 `9549041f4a7cd9c446eaebf610370b13d3b0c9701787a2591a3a8bb61cfce193`) se cargan y producen salidas reproductibles en transformers + CPU float32.
- Experimentos de robustez sobre gramatica acotada: estudiar la sensibilidad del modelo a formato (un espacio final tras el signo de interrogacion hace fallar 12 de 12 prompts de prueba).
- Investigacion en interpretabilidad: analizar como se representan las operaciones aritmeticas en los pesos de un GPT-2 minimo y comparar con modelos mas grandes.
- Docencia de evaluacion critica: usar las cifras del proyecto (12.000/12.000 en ecuaciones frente a 0/111 en historias independientes y 5/533 en SVAMP) para discutir sobreajuste de evidencia y generalizacion.
- Pruebas de infraestructura de despliegue muy ligero: el modelo cabe en CPU y sirve para validar librerias de inferencia o endpoints compatibles con text-generation-inference con requisitos minimos.

## Benchmarks y rendimiento

Resultados publicados en la model card (checkpoint congelado, evaluacion en CPU FP32):

| Evaluacion | Respuestas exactas |
|---|--- 
| Aritmetica GPT-3 de dos a cuatro digitos expresada como ecuaciones | 12.000 / 12.000 |
| Mismos problemas en su envoltorio Q/A original | 0 / 12.000 |
| Consultas controladas de un paso, dos pasos y propietario | 144 / 144 |
| Historias independientes en ingles (fase 1) | 0 / 111 |
| Preguntas elegibles de SVAMP de una operacion | 5 / 533 |
| Preguntas elegibles de MAWPS AddSub | 5 / 193 |

Comportamiento adicional observado: en 12 de 12 prompts con un espacio final tras el signo de interrogacion se produjo fallo (una respuesta correcta 18 se convirtio en 8, seguida del token de fin). En 8 de 20 prompts dificiles disenados para no activar aritmetica, el modelo activo el circuito igualmente. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM muy reducida: con 11,998,556 parametros en FP32 los pesos ocupan aproximadamente 48 MB; en FP16 serian ~24 MB, aunque el autor advierte que la conversion directa a FP16 desborda (100.896 pesos exceden el maximo finito de FP16).
- Cabe holgadamente en CPU y en cualquier GPU consumer, incluidas GTX 10xx y superiores; no requiere cuantizacion.
- Evaluacion de referencia validada en CPU en float32; otros kernels, BF16, cuantizacion y padding estan sin verificar.
- Opciones de despliegue: transformers (referencia, torch 2.8.0 y transformers 4.57.3); el repositorio incluye etiquetas de text-generation-inference y endpoints compatibles, pero no hay otras comprobaciones publicadas (llama.cpp, Ollama, vLLM no verificados).
- Latencia y throughput estimados: no disponibles; al ser un modelo de ~12M de parametros y contexto de 512 tokens, la inferencia en CPU es de baja latencia, aunque no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralALU-Nano-E17 | 11.998.556 | 512 tokens | GPT-2 con circuito aritmetico inyectado en pesos | No disponible | Hugging Face (Ultimatepritam/NeuralALU-Nano-E17) |
| rock-z/tiny_gpt2_tiny_stories (modelo base) | No disponible | No disponible | GPT-2 pequeno de historias | No disponible | Hugging Face |
| calum/tinystories-gpt2-3M | ~3M | No disponible | GPT-2 pequeno de TinyStories | No disponible | Hugging Face |
| Modelos comparables de aritmetica programada (RASP/Tracr/ALTA) | Arquitecturas teoricas o compiladas | No disponible | Compilacion de algoritmos a transformers | No disponible | Publicaciones (arXiv) |

No se dispone de otros modelos directamente equivalentes con datos comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El autor recomienda explicitamente usar una calculadora para trabajo real: 0 de 111 historias independientes y 5 de 533 preguntas de SVAMP resultan correctas.
- Sensibilidad extrema al formato: un espacio final tras el signo de interrogacion provoca fallos; tambien se desaconsejan prefijos extra y prompts largos.
- Activaciones falsas del circuito aritmetico (8 de 20 prompts dificiles que no debian activarlo), por lo que la respuesta puede ser un numero plausible aun habiendo entendido mal el prompt.
- Riesgo de alucinacion: con redaccion no familiar puede producir texto de historia no relacionado o un entero incorrecto.
- Conversion directa a FP16 desborda (100.896 pesos por encima del maximo finito FP16); la evaluacion de referencia es CPU FP32.
- Otros kernels, BF16, cuantizacion y padding no estan verificados.
- La licencia no esta declarada; el autor indica que no hace afirmaciones adicionales sobre las licencias de los materiales de origen (rock-z, calum/tinystories-gpt2-3M), lo que supone una incertidumbre para uso comercial.
- Vocabulario reducido (15.000 tokens) y alcance linguistico limitado al ingles; el contexto de 512 tokens restringe conversaciones multi-turno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ultimatepritam/NeuralALU-Nano-E17
- Space interactivo: https://huggingface.co/spaces/Ultimatepritam/NeuralALU-Nano-E17
- Resultados de robustez de fase 1 (EXPERIMENT19.md): https://github.com/ultimatepritam/NeuralALU/blob/main/EXPERIMENT19.md
- Resultados de desafio (EXPERIMENT17.md): https://github.com/ultimatepritam/NeuralALU/blob/main/EXPERIMENT17.md
- Modelo base: https://huggingface.co/rock-z/tiny_gpt2_tiny_stories
- Tokenizador reducido derivado de: https://huggingface.co/calum/tinystories-gpt2-3M
- RASP: https://arxiv.org/abs/2106.06981
- Tracr: https://arxiv.org/abs/2301.05062
- ALTA: https://arxiv.org/abs/2410.18077
- Neural Comprehension: https://arxiv.org/abs/2304.01665
- Tracr-Injection: https://arxiv.org/abs/2505.10719v3
- IGC: https://arxiv.org/abs/2501.00684
- A CPU Inside an LLM: https://arxiv.org/abs/2611.26450
