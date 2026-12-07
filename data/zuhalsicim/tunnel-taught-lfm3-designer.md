# ZuhalSicim/tunnel-taught-lfm3-designer

## Resumen

Tunnel-taught-lfm3-designer es un conjunto de dos adaptadores LoRA (SFT y GRPO) sobre el modelo base LiquidAI/LFM3-1.7B, publicado por el usuario ZuhalSicim. El objetivo es convertir un modelo de lenguaje de 1.700 millones de parametros en un disenador de carenados aerodinamicos: dado un problema de diseno de un carenado alrededor de una carga cilindrica, el modelo genera un contorno que se evalua en un tunel de viento bidimensional simulado mediante lattice Boltzmann. El modelo aprende exclusivamente de la retroalimentacion del simulador, sin datos textuales de aerodinamica ni formas dibujadas por humanos.

La relevancia del proyecto es metodologica: demuestra un pipeline completo de entrenamiento por refuerzo (GRPO con TRL) donde la unica senal de recompensa es la reduccion de resistencia aerodinamica medida por un juez automatico. Los adaptadores se entrenaron en una unica GPU A10 en unas cuatro horas, con rango LoRA 32 y alpha 64 aplicados a todas las capas lineales. El modelo base LFM3-1.7B es un transformer de LiquidAI con 1.700 millones de parametros.

Los resultados reportados muestran que el adaptador GRPO reduce la resistencia aerodinamica un 27 % en mediana respecto a la carga desnuda, igualando el mejor disenador hospedado de la comparativa (Claude Fable). Sin embargo, el autor advierte de limitaciones importantes: una sola tarea de examen, siete de las tareas de entrenamiento son la misma tarea a menor numero de Reynolds, y la recompensa de GRPO no mostro una tendencia creciente durante los 202 pasos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 64) sobre transformer LiquidAI LFM3-1.7B |
| Parametros totales | 1.700 millones (modelo base); adaptadores LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, un transformer de 1.700 millones de parametros de LiquidAI, cargado en la revision `f382538cba9c99c6706a608e91c567c7b530b751`. Sobre el se aplican dos adaptadores LoRA con rango 32, alpha 64 y aplicados a todas las capas lineales. El primero, `sft-adapter`, se entrena de forma supervisada sobre las mejores formas que encontro un optimizador CMA-ES sobre el juez de practica, con tareas generadas de forma similar al examen pero nunca la tarea exacta del examen; la mitad de las lecciones muestran primero intentos peores con la retroalimentacion del examen. El segundo, `grpo-adapter`, parte del modelo supervisado y se entrena con GRPO de la libreria TRL usando una unica recompensa: la proporcion de resistencia de la carga desnuda que el juez de practica mide como eliminada, con penalizaciones de -1 para respuestas que no son un contorno y -0.5 para formas rechazadas o inestables.

El entrenamiento se realizo en una unica GPU A10 en aproximadamente cuatro horas. La innovacion principal es el uso del simulador de lattice Boltzmann como unico profesor: no se emplearon textos de aerodinamica ni formas dibujadas por personas. El pipeline completo esta implementado en el repositorio Tunnel-Taught, con el detalle de decisiones en `DECISIONS.md` (entrada 20).

## Capacidades

- Generacion de contornos de carenado aerodinamico para una carga cilindrica en un tunel de viento 2D simulado con lattice Boltzmann.
- Razonamiento iterativo sobre la forma: el modelo recibe ocho intentos de practica con su retroalimentacion antes de producir la forma final.
- Aprendizaje por refuerzo con recompensa basada en simulacion fisica (reduccion de resistencia medida por un juez automatico).
- Generacion de texto estructurado como salida de un contorno geometrico (outline).
- Capacidad de rechazo o inestabilidad controlada: el modelo puede producir formas penalizadas, lo que el entrenamiento GRPO trata explicitamente.
- No se dispone de informacion sobre tool calling, function calling, agentes multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Optimizacion de formas aerodinamicas en fase de diseno conceptual: el modelo puede generar contornos candidatos de carenados para validacion rapida en un simulador CFD o lattice Boltzmann antes de pasar a simulaciones de mayor fidelidad. Es adecuado porque fue entrenado directamente contra ese tipo de juez.
- Generacion de formas iniciales para optimizadores numericos: las salidas del adaptador GRPO pueden servir como puntos de partida para CMA-ES u otros optimizadores, reduciendo el numero de evaluaciones necesarias del simulador costoso.
- Estudio de metodos de RL con recompensa simulada: el par de adaptadores SFT y GRPO sirve como caso de referencia reproducible para investigar entrenamiento por refuerzo donde la recompensa proviene de un simulador fisico y no de preferencias humanas.
- Docencia e investigacion en aerodinamica computacional: el pipeline Tunnel-Taught permite experimentar con diseno generativo y evaluacion automatica en un entorno controlado de bajo coste computacional (una A10, cuatro horas).
- Prueba de concepto de diseno generativo en dominios de ingenieria: el enfoque de "el simulador como unico profesor" es transferible a otros problemas de diseno donde existe un juez automatico, como optimizacion de perfiles de ala o de conductos.
- Evaluacion comparativa de disenadores generativos: el modelo sirve como referencia local (sin coste de API) frente a disenadores hospedados como Claude Fable en la tarea concreta del examen de Tunnel-Taught.
- Generacion de variantes de formas con retroalimentacion iterativa: el modelo puede producir multiples intentos con contexto de intentos previos, util en bucles de diseno donde se quiere explorar el espacio de formas de manera guiada.

## Benchmarks y rendimiento

Los resultados reportados por el autor corresponden a la tarea del examen, con diez intentos por modelo, puntuados por el juez oficial y confirmados por una repeticion en local. La carga desnuda puntua 1,509; menor es mejor.

| Modelo | Intentos puntuados | Mejor | Mediana | Peor | Resistencia eliminada (mediana) |
|---|---|---|---|---|---|
| LFM3-1.7B sin adaptar | 3 de 10 | 1,509 | 1,523 | 4,910 | -1 % |
| `sft-adapter` | 10 de 10 | 1,109 | 1,117 | 1,129 | 26 % |
| `grpo-adapter` | 10 de 10 | 1,102 | 1,103 | 1,110 | 27 % |
| Claude Fable (mejor disenador hospedado) | 3 de 3 | 1,104 | 1,105 | 1,105 | 27 % |

El juez oficial puntua las formas de los modelos entrenados aproximadamente un 1,3 % por debajo del juez de practica sobre el que se entrenaron, la misma brecha que muestran formas de todo tipo, lo que sugiere que no aprendieron los puntos ciegos de la malla de practica. El autor indica que la recompensa de entrenamiento de GRPO no aumento durante sus 202 pasos, aunque el modelo reforzado supera al supervisado en 98 de 100 pares de intentos. Estos datos corresponden a una sola tarea y una sola ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 1.700 millones de parametros en bfloat16 requiere aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV. Los adaptadores LoRA anaden una cantidad marginal.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA A10; para inferencia es suficiente una GPU consumer con al menos 8 GB de VRAM en bfloat16, o menos con cuantizacion.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, aunque no se han publicado mediciones concretas.
- Opciones de despliegue: la model card muestra el uso con `transformers` y `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la condicion de adaptador LoRA sobre un modelo base concreto limita las opciones de despliegue directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea (mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tunnel-taught-lfm3-designer (`grpo-adapter`) | 1.700 M (base) + LoRA | no disponible | 1,103 | LFM Open License v1.0 | Hugging Face (adaptador) |
| LFM3-1.7B sin adaptar | 1.700 M | no disponible | 1,523 | LFM Open License v1.0 | Hugging Face |
| Claude Fable | no disponible | no disponible | 1,105 | propietaria | API hospedada |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (diseno generativo aerodinamico con LLM) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea: disenar carenados alrededor de una carga cilindrica en un tunel de lattice Boltzmann 2D. Fuera de ese dominio su utilidad es nula o impredecible.
- Siete de las tareas de entrenamiento son la misma tarea del examen a un numero de Reynolds menor, lo que puede inflar el rendimiento reportado respecto a una generalizacion real.
- Los resultados provienen de una sola tarea y una sola ejecucion; no hay validacion estadistica solida.
- La recompensa de GRPO no mostro una tendencia creciente durante los 202 pasos de entrenamiento, lo que sugiere que la mejora sobre el modelo supervisado puede no ser estable.
- El modelo base sin adaptar solo completo 3 de 10 intentos puntuados, lo que indica problemas de formato o estabilidad en la generacion de contornos.
- Riesgo de alucinacion y de generar formas no validas: el entrenamiento GRPO penaliza explicitamente respuestas que no son un contorno (-1) y formas rechazadas o inestables (-0.5), lo que confirma que estos fallos ocurren.
- La licencia LFM Open License v1.0 impone restricciones que deben revisarse antes de cualquier uso comercial; los adaptadores heredan la licencia del modelo base.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- La carga del modelo base requiere `trust_remote_code=False` con transformers 5.26, segun advierte el autor; el codigo que acompana a los pesos produce resultados incorrectos bajo esa version.
- El prompt debe ser el enunciado del examen en formato chat con el modo de razonamiento del template desactivado; la forma exacta y el muestreo estan en `school/designer.py` del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-designer
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Repositorio Tunnel-Taught: https://github.com/zuhalsicim/tunnel-taught
- Registro de decisiones: https://github.com/zuhalsicim/tunnel-taught/blob/main/DECISIONS.md
