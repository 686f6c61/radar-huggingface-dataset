# ZuhalSicim/tunnel-taught-qwen3.5-designer

## Resumen

Tunnel-taught-qwen3.5-designer es un adaptador LoRA de tipo PEFT publicado por ZuhalSicim sobre el modelo base Qwen/Qwen3.5-4B, orientado al diseno aerodinamico de carenados (fairings) alrededor de cargas redondas. El modelo genera el contorno de una forma aerodinamica y un tunel de viento 2D basado en lattice Boltzmann evalua la resistencia (drag) resultante. Se trata de un experimento de aprendizaje por refuerzo aplicado a ingenieria, no de un modelo de proposito general.

El repositorio contiene dos adaptadores: uno de ajuste supervisado (SFT) entrenado sobre las mejores formas que encontro un optimizador CMA-ES en las tareas de entrenamiento, y otro de GRPO entrenado sobre el anterior usando el drag medido por el tunel de viento como unica recompensa. El modelo base es un transformer de 4.000 millones de parametros con capacidades de generacion de texto; el adaptador solo modifica el comportamiento del modelo para la tarea de diseno.

La relevancia de esta ficha es metodologica: documenta un ciclo completo de SFT + RL con recompensa fisica (simulacion de lattice Boltzmann) sobre un modelo pequeno, entrenado en una unica GPU T4 de Kaggle. El propio autor advierte de que el examen final aun no se ha realizado y que las cifras publicadas corresponden al entrenamiento, no a una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-4B) con adaptadores LoRA |
| Parametros totales | 4.000 millones (modelo base); adaptadores LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se entrenaron en float16/float32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); el modelo base no se incluye |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B en su parte de texto (AutoModelForCausalLM), sobre el que se aplican dos adaptadores LoRA de rango 32, alpha 64 y dropout 0 en todas las capas lineales. El entrenamiento se realizo en una sola NVIDIA T4 en Kaggle, sin soporte de bfloat16: pesos en float16 y adaptadores en float32 bajo precision mixta automatica. Para ajustar 15 GB de memoria se uso una respuesta por pasada hacia delante, recomputacion de activaciones y generacion de respuestas en grupos de 8.

La primera etapa (SFT) duro 2 epocas y 63 minutos, entrenando sobre las mejores formas encontradas por CMA-ES en las tareas de entrenamiento. La segunda etapa (GRPO) partio del modelo con el adaptador SFT fusionado y uso el drag medido por el tunel de viento de lattice Boltzmann como unica recompensa; se detuvo por limite de tiempo a las 8,8 horas tras 57 pasos. La innovacion principal es el uso de un simulador fisico (lattice Boltzmann 2D) como juez de recompensa, sin datos etiquetados de formas optimas. Las 64 tareas de entrenamiento contienen dos o tres cargas redondas cada una, y ninguna incluye la configuracion del examen (una unica carga circular en el origen), de modo que el modelo no ha visto el layout de evaluacion durante el entrenamiento.

## Capacidades

- Generacion de texto orientada a la produccion de contornos de carenados aerodinamicos alrededor de una o varias cargas redondas.
- Razonamiento de diseno de ingenieria: propone formas que un simulador de lattice Boltzmann puede evaluar directamente.
- Aprendizaje por refuerzo con recompensa fisica: el adaptador GRPO optimiza el drag medido por el tunel de viento.
- Generacion de codigo o estructuras interpretables como contornos (formato de salida no detallado en la informacion disponible).
- Capacidades multilingues: solo ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Optimizacion de carenados en diseno conceptual: el modelo propone contornos de fairing alrededor de cargas cilindricas y el ingeniero los evalua con un solver de lattice Boltzmann o CFD, acelerando la exploracion inicial del espacio de formas.
- Generacion de candidatos para optimizacion posterior: las formas generadas pueden servir como puntos de partida para CMA-ES u otros optimizadores, reduciendo el numero de evaluaciones costosas necesarias.
- Investigacion en RL con recompensa fisica: el par SFT + GRPO con un simulador como juez es un caso de estudio reproducible para experimentos de reinforcement learning aplicado a ingenieria.
- Docencia y divulgacion: ejemplo completo de pipeline de entrenamiento (SFT, GRPO, TRL, PEFT) en una sola GPU T4, util para cursos de IA aplicada.
- Prototipado de diseno aerodinamico en 2D: evaluacion rapida de configuraciones con multiples cargas redondas, donde el modelo ha sido entrenado especificamente.
- Benchmark de metodos de RL sobre modelos pequenos: permite comparar estrategias de recompensa y de entrenamiento con recursos limitados.

## Benchmarks y rendimiento

Resultados de entrenamiento sobre ocho tareas no vistas, ocho respuestas cada una, con el juez de practica (drag medido por el tunel de lattice Boltzmann):

| Etapa | Respuestas leidas como contorno | Respuestas que se ejecutaron | Reduccion media de drag | Mejor respuesta de una tarea (mediana) |
|---|---|---|---|---|
| Tal cual (modelo base) | 75 % | 17 % | muy inferior a la carga desnuda | ninguna |
| Supervisado (SFT) | 98 % | 84 % | 5,0 % | 12,9 % |
| Reforzado (GRPO) | 98 % | 97 % | 8,6 % | 13,6 % |

El autor indica que el examen final aun no se ha realizado y que estas cifras provienen del entrenamiento, no de una evaluacion independiente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4.000 millones de parametros requiere aproximadamente 8 GB en float16; los adaptadores LoRA anaden una fraccion minima (repo de 0,5 GB). Con cuantizacion de 4 bits podria caber en GPUs consumer de 6-8 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4 (15 GB) en Kaggle; para inferencia son adecuadas T4, RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM en float16 (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4090).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base; los adaptadores PEFT se cargan con la libreria peft o se fusionan con el modelo base antes de servir.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tunnel-taught-qwen3.5-designer | 4.000 M (base) + LoRA | no disponible | Diseno aerodinamico con RL | Apache 2.0 | Hugging Face |
| tunnel-taught-lfm3-designer | no disponible | no disponible | Diseno aerodinamico con RL (primer estudiante) | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B | 4.000 M | no disponible | Modelo base de proposito general | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El examen final no se ha realizado; las cifras publicadas son de entrenamiento y pueden no generalizar al layout de evaluacion (una unica carga circular en el origen).
- El modelo solo ha sido entrenado con tareas de dos o tres cargas redondas; su comportamiento con otras configuraciones geometricas es incierto.
- Solo soporta ingles; no se documentan capacidades multilingues.
- El adaptador GRPO solo funciona sobre el modelo con el adaptador SFT fusionado; no es autonomo.
- Riesgo de alucinacion en la generacion de contornos: no todas las respuestas son ejecutables como formas validas (el 98 % se leen como contorno, pero la validez fisica depende del simulador).
- Entrenamiento limitado por tiempo (57 pasos de GRPO frente a 202 del primer estudiante), lo que puede limitar la convergencia.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias de idoneidad para produccion; es un experimento de investigacion.
- No se documentan sesgos especificos, pero al ser un modelo de proposito general ajustado, puede heredar sesgos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ZuhalSicim/tunnel-taught-qwen3.5-designer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Primer estudiante: https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-designer
- Repositorio del proyecto: https://github.com/zuhalsicim/tunnel-taught
