# Zhuhan/MiraJudge

## Resumen

MiraJudge es un adaptador LoRA de rango 32 desarrollado por el usuario Zhuhan, orientado a la evaluacion automatica de ensayos (essay scoring) mediante un modelo de decision. En lugar de predecir una puntuacion escalar, el modelo formula cada rasgo de la rubrica como una pregunta tipo Score cuyas opciones de respuesta son los descriptores de nivel de la rubrica oficial, y predice la distribucion de probabilidad que asignaria un evaluador humano. Sobre esa distribucion se aplica en forma cerrada la regla de resolucion del benchmark (suma, maximo o media de dos evaluadores) para obtener la puntuacion final.

El adaptador se construye sobre dos modelos base de la familia vllm-sr: d3-mini (4B parametros) y d3.1-nano (2B parametros). Un unico adaptador cubre todos los prompts de ASAP, los rasgos de ASAP++ y los rasgos de ELLIPSE. El repositorio ocupa 0.4 GB y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que, segun la model card, el modelo de 4B alcanza un QWK promedio por rasgo de 0,744 en los cinco folds de ASAP, frente al 0,709 del mejor sistema publicado segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre modelos base vllm-sr/d3-mini y vllm-sr/d3.1-nano; incluye un code readout entrenado |
| Parametros totales | No disponible para el adaptador; modelos base de 4B (d3-mini) y 2B (d3.1-nano) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

MiraJudge no es un modelo completo, sino un adaptador LoRA de rango 32 acompanado de un code readout entrenado. Se apoya en los modelos base vllm-sr/d3-mini y vllm-sr/d3.1-nano, que requieren los ficheros de runtime d3 del modelo base para la inferencia. El adaptador se entrena sobre el fold 0 de ASAP/ASAP++ y sobre el conjunto de entrenamiento de ELLIPSE, utilizando como objetivo la distribucion de puntuaciones de los evaluadores (rater-distribution targets) en lugar de una etiqueta unica.

La innovacion principal es el planteamiento como modelo de decision: cada rasgo se codifica como una pregunta Score con las opciones de nivel de la rubrica oficial, y la salida es una distribucion sobre esos niveles. La regla de resolucion del benchmark (suma, maximo o media de dos evaluadores) se aplica de forma analitica sobre esa distribucion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Evaluacion automatica de ensayos por rasgo (trait-by-trait scoring) mediante preguntas tipo Score.
- Prediccion de la distribucion de puntuaciones de un evaluador humano, no solo de una puntuacion puntual.
- Aplicacion en forma cerrada de reglas de resolucion de benchmark (suma, maximo, media de dos evaluadores).
- Cobertura de todos los prompts de ASAP, los rasgos de ASAP++ y los rasgos de ELLIPSE con un unico adaptador.
- Soporte de dos variantes de modelo base: 4B (d3-mini) y 2B (d3.1-nano).
- Capacidad multilingue: solo ingles.
- Tool calling, agentes, vision, audio y modo de razonamiento extendido: no disponibles segun la informacion proporcionada.

## Casos de uso

- Evaluacion formativa en plataformas educativas: el modelo puntua ensayos por rasgos de rubrica y devuelve una distribucion de niveles, lo que permite mostrar al estudiante no solo la nota sino la incertidumbre del evaluador en cada rasgo.
- Calificacion a gran escala de examenes estandarizados: al cubrir todos los prompts de ASAP y ASAP++ con un unico adaptador, se puede desplegar un solo sistema para distintos tipos de consigna sin reentrenar por prompt.
- Moderacion de calidad en plataformas de escritura colaborativa: el modelo puede filtrar o priorizar ensayos segun su distribucion de puntuaciones por rasgo antes de la revision humana.
- Investigacion en evaluacion automatica: el adaptador sirve como linea base reproducible sobre ASAP, ASAP++ y ELLIPSE para comparar metodos de agregacion de evaluadores.
- Sistemas de feedback automatizado: al conocer la distribucion por rasgo, se pueden generar explicaciones dirigidas a los niveles mas probables de la rubrica.
- Despliegue en entornos con recursos limitados: la variante sobre d3.1-nano (2B) permite ejecutar la evaluacion en hardware mas modesto manteniendo un QWK de 0,736 en ASAP.
- Integracion en pipelines de correccion asistida: el code readout entrenado y el formato safetensors facilitan la carga del adaptador en scripts Python de evaluacion por lotes.

## Benchmarks y rendimiento

Los datos disponibles en la model card son los siguientes (QWK promedio por rasgo):

| Modelo | Base | ASAP/ASAP++ fold 0 | ELLIPSE test |
|---|---|---|---|
| MiraJudge d3-mini (4B) | vllm-sr/d3-mini | 0,748 | 0,689 |
| MiraJudge d3.1-nano (2B) | vllm-sr/d3.1-nano | 0,737 | 0,674 |

Segun el autor, sobre los cinco folds de ASAP el modelo de 4B alcanza 0,744 y el de 2B 0,736, frente al 0,709 del mejor sistema publicado. No se han publicado en la informacion disponible resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base (4B o 2B) y de la precision de carga.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; el modelo base de 2B (d3.1-nano) es el candidato mas ligero.
- Opciones de despliegue: la model card muestra un ejemplo de uso con `safetensors.torch.load_file` y un modulo `model.py` del repositorio que requiere los ficheros de runtime d3 del modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASAP (QWK) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiraJudge (d3-mini) | 4B (base) | No disponible | 0,744 (media 5 folds) | Apache 2.0 | Hugging Face |
| MiraJudge (d3.1-nano) | 2B (base) | No disponible | 0,736 (media 5 folds) | Apache 2.0 | Hugging Face |
| Mejor sistema publicado (segun autor) | No disponible | No disponible | 0,709 | No disponible | No disponible |

No se dispone de informacion sobre otros modelos comparables de evaluacion automatica de ensayos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no hay informacion sobre otros idiomas.
- Predice la distribucion de un evaluador humano; la puntuacion final depende de la regla de resolucion aplicada, por lo que los resultados pueden variar segun la agregacion elegida.
- Riesgo de alucinacion en la asignacion de niveles de rubrica no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador depende de los modelos base vllm-sr/d3-mini y vllm-sr/d3.1-nano, cuyas condiciones deben verificarse por separado.
- El uso requiere los ficheros de runtime d3 del modelo base y el modulo `model.py` del repositorio; no es un despliegue autonomo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion externa.
- No se han publicado datos de latencia, throughput ni requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Zhuhan/MiraJudge
- Modelo base d3-mini: https://huggingface.co/vllm-sr/d3-mini
- Modelo base d3.1-nano: https://huggingface.co/vllm-sr/d3.1-nano
