# sjg80/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio contiene un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. No es un modelo de lenguaje: es una política neuronal entrenada para jugar a un escenario concreto de Doom, donde el agente debe recoger frascos de salud mientras esquiva ataques. El autor es Simon Gant (bajo el identificador sjg80), y el modelo se creó como ejercicio del curso de Deep RL de Hugging Face (unidad 8, parte II).

El entrenamiento se realizó desde cero, sin checkpoints preentrenados, en la máquina gratuita de Kaggle (sin GPU, 4 CPUs) durante un máximo de 14.400 segundos y 10 millones de pasos de entorno. El resultado reportado es una recompensa media de 12,20 ± 6,19 sobre 10 episodios de evaluación.

Su relevancia es principalmente didáctica: demuestra que es posible entrenar y publicar un agente APPO funcional en infraestructura muy limitada usando Sample-Factory 2.x, y sirve como referencia reproducible para quienes siguen el curso de RL. No está pensado para uso en producción ni como base generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal (CNN + capas densas) entrenada con APPO (Asynchronous Proximal Policy Optimization) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | pesos de Sample-Factory (checkpoint del framework, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El agente emplea APPO, una variante asíncrona de PPO implementada en Sample-Factory, que combina workers de inferencia y de entrenamiento para desacoplar la recolección de experiencia del cálculo de gradientes. La política procesa observaciones visuales del entorno ViZDoom (frames del juego) y produce acciones discretas. No se dispone de detalles sobre el número exacto de capas, canales o unidades de la red, ya que la model card no los especifica.

El entrenamiento se ejecutó desde cero con 8 workers y 4 entornos por worker (32 entornos en paralelo), durante 10 millones de pasos de entorno o 14.400 segundos, en CPU. Las versiones declaradas son Sample-Factory 2.1.1, PyTorch 2.3.1, ViZDoom 1.2.4, Gymnasium 0.29.1 y NumPy 1.26.4. No se menciona uso de RLHF, DPO ni datos supervisados: es aprendizaje por refuerzo puro con recompensa del entorno. La métrica reportada la genera automáticamente `generate_model_card` de Sample-Factory a partir de 10 episodios jugados por el script `enjoy`.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme`: recoger objetos de salud y sobrevivir.
- Toma de decisiones en tiempo real a partir de observaciones visuales del juego.
- Política entrenada específicamente para un único escenario; no generaliza a otros entornos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso simbólico ni planificación explícita más allá de la política reactiva aprendida.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera del entorno de juego.
- Reentrenamiento posible: el checkpoint puede reanudarse con el script `train` de Sample-Factory.

## Casos de uso

- Reproducción didáctica del curso de Deep RL de Hugging Face: sirve como referencia de un agente APPO entrenado en CPU para comparar resultados con los propios.
- Punto de partida para reentrenamiento: el checkpoint permite reanudar el entrenamiento con `--restart_behavior=resume` y extender los pasos para estudiar curvas de aprendizaje.
- Experimentos de ajuste de hiperparámetros: útil para probar variaciones de workers, entornos por worker o tiempo de entrenamiento en un escenario acotado.
- Evaluación de infraestructura de RL: permite medir throughput y latencia de Sample-Factory en CPU frente a GPU en un entorno ligero.
- Docencia y talleres: ejemplo mínimo y reproducible de pipeline completo (entrenar, evaluar, publicar en el Hub) sin necesidad de GPU.
- Investigación sobre estabilidad de APPO: la varianza reportada (12,20 ± 6,19) es un caso de estudio sobre la alta varianza en recompensas con pocos episodios de evaluación.
- Integración en pipelines de CI para RL: sirve para validar que un flujo de entrenamiento y carga desde el Hub funciona de extremo a extremo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Métrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 12,20 ± 6,19 |

La métrica corresponde a la media y desviación típica de 10 episodios de evaluación ejecutados por el script `enjoy`. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Entrenamiento realizado en CPU (4 núcleos, sin GPU) en Kaggle; no se requirió VRAM.
- Inferencia: puede ejecutarse en CPU; no se especifica VRAM necesaria.
- GPU recomendadas: no disponible; el autor no reporta uso de GPU.
- Cabe en cualquier equipo consumer, dado que el entrenamiento se completó en CPU.
- Despliegue: mediante Sample-Factory (`sf_examples.vizdoom.enjoy_vizdoom`); no se contemplan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del hardware y de la configuración de workers.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sjg80/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | no aplica | no disponible | Hugging Face Hub |
| Agentes APPO de referencia de Sample-Factory | APPO | varios entornos ViZDoom | no aplica | según Sample-Factory (MIT) | GitHub / Hub |
| Políticas PPO estándar para ViZDoom | PPO | doom_health_gathering_supreme | no aplica | variable | Implementaciones en repos públicos |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política solo funciona en `doom_health_gathering_supreme`; no es transferible a otros entornos ni tareas.
- Alta varianza: la recompensa media de 12,20 ± 6,19 sobre 10 episodios indica una evaluación poco estable; el resultado no debe interpretarse como rendimiento robusto.
- Entrenamiento corto y en CPU: 10 millones de pasos y 4 horas en CPU es un presupuesto reducido; es probable que el agente esté lejos de la convergencia óptima.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial queda sin garantías legales explícitas.
- Sin vídeo de replay: el autor indica que no se guardó grabación, lo que dificulta la inspección cualitativa del comportamiento.
- Métrica no verificada: el model-index marca `verified: false`; los números provienen del propio autor.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas, ya que no es un modelo de lenguaje.
- Repositorio de 0,1 GB y sin descargas ni likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sjg80/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
- Curso de Deep RL de Hugging Face: https://huggingface.co/learn/deep-rl-course
