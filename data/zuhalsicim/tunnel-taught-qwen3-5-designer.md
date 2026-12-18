# ZuhalSicim/tunnel-taught-qwen3.5-designer

## Resumen

Tunnel-Taught Qwen3.5-4B Designer es un adaptador LoRA (dos, en realidad: uno de SFT y otro de GRPO) sobre el modelo base Qwen/Qwen3.5-4B, publicado por ZuhalSicim dentro del proyecto Tunnel-Taught. El adaptador especializa al modelo en una tarea muy concreta de diseno aerodinamico: escribir el contorno (outline) de un carenado o fairing alrededor de una o varias cargas circulares, de modo que un tunel de viento 2D basado en lattice Boltzmann mida la resistencia (drag) resultante. La recompensa del entrenamiento por refuerzo es exclusivamente la resistencia medida por ese simulador, lo que lo convierte en un ejemplo de RL con recompensas verificables aplicado a IA para ciencia e ingenieria.

El interes del experimento es metodologico: el adaptador se entrena con 64 tareas en las que nunca aparece la configuracion del examen (un unico circulo en el origen), de forma que se evalua la generalizacion a una geometria no vista. Sobre el examen a Reynolds 100, el modelo pasa de una mediana de drag de 2.021 sin ajuste a 1.127 tras SFT y 1.119 tras GRPO, lo que supone eliminar aproximadamente un 25-26 % de la resistencia respecto a la carga desnuda (1.509). El adaptador ocupa 0.5 GB en el repositorio y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptadores LoRA acoplados; rango 32, alpha 64, dropout 0, en todas las capas lineales |
| Parametros totales | No disponible (el modelo base Qwen3.5-4B tiene 4B; el adaptador LoRA no reporta su recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3.5-4B) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA, dos carpetas: `sft-adapter` y `grpo-adapter`) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen/Qwen3.5-4B en la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, usando solo la parte de texto (`AutoModelForCausalLM`). Se publican dos adaptadores: `sft-adapter`, entrenado con supervisado sobre las mejores formas que encontro un optimizador CMA-ES en las tareas de entrenamiento, y `grpo-adapter`, entrenado con GRPO sobre el modelo con el adaptador SFT ya fusionado, usando como unica recompensa la resistencia medida por el juez de practica (el tunel de lattice Boltzmann). Por tanto, el adaptador GRPO solo funciona apilado sobre el SFT. La configuracion LoRA es rango 32, alpha 64 y dropout 0 en todas las capas lineales.

El entrenamiento se realizo en una unica NVIDIA T4 de Kaggle, sin bfloat16: pesos en float16 y adaptadores en float32 bajo precision mixta automatica. Cada paso del SFT procesa 16 lecciones; cada paso de GRPO, 64 respuestas (8 prompts con 8 respuestas cada uno). Para caber en 15 GB se uso una respuesta por pasada forward, recomputacion de activaciones y generacion de respuestas en grupos de 8. El SFT duro 2 epocas (63 minutos con su medicion) y el GRPO se detuvo por limite de tiempo de 8.8 horas tras 57 pasos. La innovacion principal no esta en la arquitectura sino en el bucle de entrenamiento: recompensas verificables calculadas por un simulador fisico (lattice Boltzmann 2D) en lugar de juicios humanos o heuristicas.

## Capacidades

- Generacion de texto en ingles orientada a la escritura de contornos geometricos (outlines) de carenados alrededor de una o varias cargas circulares.
- Razonamiento de diseno aerodinamico guiado por simulacion: el modelo produce geometrias que un tunel de viento 2D de lattice Boltzmann evalua y puntua por resistencia.
- Aprendizaje por refuerzo con recompensa verificable (GRPO) sobre la resistencia medida por el juez de practica.
- Capacidad de generalizacion a configuraciones de carga no vistas durante el entrenamiento (el examen con un solo circulo en el origen no aparece en las 64 tareas de entrenamiento).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Optimizacion de formas aerodinamicas en diseno conceptual: el modelo genera contornos de carenado para una o varias cargas circulares y el simulador mide la resistencia, lo que permite iterar rapidamente sobre geometrias antes de pasar a CFD de alta fidelidad. Es adecuado porque el adaptador fue entrenado directamente contra ese juez.
- Generacion de candidatos iniciales para optimizadores clasicos: las formas producidas por el modelo (mediana de drag 1.119 en el examen) pueden servir como semillas para CMA-ES o para un solver D3Q19 3D, reduciendo el numero de evaluaciones necesarias.
- Estudio de generalizacion en IA para ciencia: el montaje sin fuga de datos (el examen no aparece en entrenamiento) permite usar el adaptador como banco de pruebas para medir si el RL con recompensas fisicas generaliza a geometrias no vistas.
- Docencia e investigacion en RL con recompensas verificables: el par de adaptadores SFT + GRPO y el juez de lattice Boltzmann constituyen un ejemplo reproducible de pipeline TRL/GRPO con recompensa calculada por simulacion.
- Prototipado de agentes de diseno asistido: el modelo puede integrarse en un bucle donde propone un contorno, el simulador lo evalua y el resultado se realimenta, como en el agente defendido descrito en el proyecto (auditoria Break-In con 0/17 inyecciones de prompt superadas).
- Evaluacion comparativa de modelos en tareas de fisica 2D: el examen a Reynolds 100 con drag de referencia 1.509 permite ordenar modelos base sin ajustar (Qwen3.5-4B en 2.021, LFM3-1.7B en 1.523) frente a modelos especializados.

## Benchmarks y rendimiento

Examen: un circulo en el origen, Reynolds 100, drag de la carga desnuda 1.509; 10 intentos por etapa en una Kaggle T4, puntuados por el juez oficial (judge 2). El modelo ocupa el puesto 8 de 38 disenadores puntuados.

| Etapa | Puesto de 38 | Intentos puntuados | Mejor | Mediana | Peor | Drag eliminado (mediana) |
|---|---|---|---|---|---|---|
| Sin ajuste (base) | 36 | 5 de 10 | 1.509 | 2.021 | 3.839 | -34 % |
| Supervisado (sft-adapter) | 10 | 10 de 10 | 1.109 | 1.127 | 1.160 | 25 % |
| Reforzado (grpo-adapter) | 8 | 10 de 10 | 1.115 | 1.119 | 1.132 | 26 % |

Comparaciones reportadas en la model card: LFM3-1.7B entrenado del mismo modo alcanzo mediana 1.118 en ambas etapas (puestos 7 y 6 de 38); el primer estudiante, que si vio la carga del examen en entrenamiento, llego a 1.117 supervisado y 1.103 reforzado (puesto 1 de 38, 1.2 minutos por intento y 5.82 USD de computo). En 63 de 100 pares de intentos (supervisado frente a reforzado), el reforzado obtiene menor drag. Modelos frontera sin ajustar en el mismo examen: Claude Fable 1.105, Gemini 4 Neon 1.105, GPT-6.2 Astra 1.117; busqueda aleatoria ciega 1.237.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El entrenamiento cupo en 15 GB de una NVIDIA T4 (float16 en pesos, float32 en adaptadores, recomputacion de activaciones). Para inferencia, el modelo base Qwen3.5-4B en float16 requiere del orden de 8-9 GB mas el adaptador (0.5 GB en el repositorio), aunque la cifra exacta no se reporta.
- GPU recomendadas: NVIDIA T4 (usada en entrenamiento y evaluacion), A100, H100 para mayor throughput; cualquier GPU consumer con al menos 12-16 GB de VRAM deberia poder cargar el modelo base en float16.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 4090 o RTX 3090 en float16; en GPUs de 8 GB seria necesario cuantizar el modelo base.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3.5-4B, puede servirse con los runners habituales de transformers/PEFT, vLLM o TGI cargando el modelo base y el adaptador; no se documenta compatibilidad con llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponible. El proyecto reporta 1.2 minutos por intento para el estudiante LFM3-1.7B en el examen, pero no para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Drag mediano en el examen (Reynolds 100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tunnel-Taught Qwen3.5-4B Designer (este) | 4B + LoRA (adaptador 0.5 GB) | No disponible | 1.127 (SFT) / 1.119 (GRPO) | Apache 2.0 | Hugging Face (PEFT) |
| Tunnel-Taught LFM3-1.7B Fair Designer | 1.7B + LoRA | No disponible | 1.118 (ambas etapas) | No disponible en la informacion | Hugging Face |
| Primer estudiante Tunnel-Taught (LFM3-1.7B, con carga del examen en entrenamiento) | 1.7B + LoRA | No disponible | 1.117 (SFT) / 1.103 (GRPO) | No disponible en la informacion | Hugging Face |
| Qwen3.5-4B sin ajustar | 4B | No disponible | 2.021 | Apache 2.0 (modelo base) | Hugging Face |

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador solo esta entrenado para escribir contornos de carenados alrededor de cargas circulares en 2D; fuera de esa tarea su comportamiento no esta caracterizado.
- Idioma: solo ingles.
- Contexto: la longitud de contexto no se documenta; no debe asumirse la del modelo base sin verificarla.
- Rendimiento: el modelo base sin ajustar falla en el examen (mediana 2.021, peor que la carga desnuda, con 2 de 10 intentos agotando la memoria de la tarjeta y 3 contornos rechazados por el juez); el adaptador corrige esto pero su techo (1.119) queda por detras del primer estudiante (1.103) y de modelos frontera sin ajustar (1.105).
- El adaptador GRPO depende del SFT: debe cargarse sobre el modelo con `sft-adapter` fusionado; usarlo solo no es valido.
- Entrenamiento limitado: el GRPO se detuvo por tiempo tras 57 pasos, frente a 202 del primer estudiante en una tarjeta mas rapida, por lo que el margen de mejora por refuerzo no esta agotado.
- Riesgo de alucinacion: no se reportan tasas especificas; al ser un modelo de texto que genera geometrias, los contornos invalidos son posibles (el juez rechazo 3 de 10 intentos en el modelo base).
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen3.5-4B.
- Los resultados del examen provienen de 10 intentos por etapa en una unica configuracion (Reynolds 100, un circulo); la varianza entre intentos es apreciable (mejor 1.109 frente a peor 1.160 en SFT).

## Enlaces

- Hugging Face: https://huggingface.co/ZuhalSicim/tunnel-taught-qwen3.5-designer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Primer estudiante (LFM3): https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-designer
- Estudiante LFM3 sin ventaja en el examen: https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-fair-designer
- Repositorio GitHub (codigo, datos y PDF del paper): https://github.com/zuhalsicim/tunnel-taught
- Tunel de viento WebGPU interactivo: https://zuhalsicimkaradavut.com/tunnel-taught/
- Archivo Zenodo: https://doi.org/10.5281/zenodo.24893080
