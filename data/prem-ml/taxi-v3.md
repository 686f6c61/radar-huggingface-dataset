# prem-ml/Taxi-v3

## Resumen

Taxi-v3 es un agente de aprendizaje por refuerzo que resuelve el entorno Taxi-v3 de Gymnasium, un mundo de rejilla de 5x5 en el que un taxi debe recoger a un pasajero y dejarlo en su destino. Lo desarrolla el usuario prem-ml y se publica como un artefacto de tipo reinforcement-learning en Hugging Face, con un unico fichero de pesos (`q-learning.pkl`) que contiene la tabla Q aprendida.

No es un modelo de lenguaje ni una red neuronal: se trata de una implementacion tabular de Q-Learning con politica epsilon-greedy, donde el conocimiento se almacena en una tabla de 500 estados (posicion del taxi, ubicacion del pasajero y destino) por 6 acciones (cuatro movimientos, recogida y entrega). El repositorio ocupa 0.0 GB y no declara licencia ni idiomas, lo que refleja su naturaleza de experimento academico o de aprendizaje mas que de componente listo para produccion.

Su relevancia es la de un ejemplo canonico de RL: sirve como referencia para entender el ciclo completo de entrenamiento, evaluacion y publicacion de un agente en Hugging Face, y como baseline trivial contra el que comparar metodos mas avanzados (DQN, PPO, etc.) en el mismo entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla estado-accion) |
| Parametros totales | 500 estados x 6 acciones = 3000 valores Q (no es un modelo neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entorno de un solo paso por decision) |
| Tipos de cuantizacion | no disponible (pesos en pickle de Python) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python) |

## Arquitectura y entrenamiento

El agente emplea Q-Learning tabular clasico. Mantiene una tabla con una fila por estado (500 en total, resultado de combinar 25 posiciones del taxi, 5 ubicaciones de pasajero y 4 destinos) y una columna por accion (6 acciones discretas). La exploracion se realiza con una politica epsilon-greedy y la actualizacion sigue la regla de Q-Learning: tras cada paso se actualiza el valor del par estado-accion a partir de la recompensa inmediata y del maximo valor Q del estado siguiente.

El entorno Taxi-v3 proporciona recompensas de -1 por paso, +20 por una entrega correcta y -10 por una recogida o entrega ilegal, de modo que el agente aprende rutas cortas para cada combinacion de recogida y destino. No se dispone de informacion sobre el numero de episodios, la tasa de aprendizaje, el factor de descuento ni la politica de decaimiento de epsilon empleados en el entrenamiento. La model card indica que se trata de la primera solucion del autor al problema y que planea probar otras tecnicas en el futuro.

## Capacidades

- Resolucion del entorno Taxi-v3: recoger al pasajero y dejarlo en el destino correcto dentro de una rejilla de 5x5.
- Politica determinista derivada de la tabla Q (seleccion de la accion de mayor valor en cada estado).
- Exploracion epsilon-greedy durante el entrenamiento (no en inferencia).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fuera del bucle del entorno.
- No tiene capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo minimo y reproducible para explicar Q-Learning tabular, la actualizacion de Bellman y la exploracion epsilon-greedy en un curso introductorio.
- Baseline de comparacion: servir como referencia trivial contra la que medir metodos mas complejos (DQN, PPO, A2C) en Taxi-v3, ya que su mean_reward de 7.56 establece un suelo razonable.
- Pruebas de integracion de Gymnasium: validar pipelines de evaluacion y entornos de simulacion usando un agente conocido que no requiere GPU ni dependencias pesadas.
- Reproduccion de experimentos: cargar `q-learning.pkl` con `pickle` y `hf_hub_download` para replicar el resultado declarado y comprobar la variabilidad del entorno.
- Prototipado de sistemas de planificacion discreta: adaptar la tabla Q como ejemplo de politica para problemas de rutas en rejillas pequenas antes de escalar a metodos neuronales.
- Analisis de robustez de politicas tabulares: estudiar como se degrada el rendimiento cuando se modifica la rejilla o las recompensas, dado que la tabla esta fijada a los 500 estados originales.

## Benchmarks y rendimiento

| Entorno | Metrica | Valor | Verificado |
|---|---|---|---|
| Taxi-v3 | mean_reward | 7.56 +/- 2.71 | No |

Los datos proceden del model-index declarado por el autor. No se dispone de resultados adicionales (tasa de exito, longitud media de episodio, comparacion con otros agentes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el agente es una tabla de 3000 valores almacenada en un pickle de Python y se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, incluidos entornos sin GPU.
- Opciones de despliegue: carga directa con `pickle` y `huggingface_hub`, dentro de un bucle de Gymnasium; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza tabular se espera una latencia de microsegundos por decision en CPU, aunque no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Mean reward | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prem-ml/Taxi-v3 | Q-Learning tabular | Taxi-v3 | 7.56 +/- 2.71 | no disponible | Hugging Face |
| Agente DQN tipico sobre Taxi-v3 | Red neuronal | Taxi-v3 | no disponible | variable | Implementaciones abiertas |
| Agente PPO tipico sobre Taxi-v3 | Policy gradient | Taxi-v3 | no disponible | variable | Implementaciones abiertas |

No se dispone de resultados publicados de los agentes DQN y PPO en la informacion proporcionada, por lo que la comparacion cuantitativa no puede completarse. Cualitativamente, el agente tabular es mas simple, no requiere GPU y converge con menos recursos, pero no generaliza fuera de los 500 estados del entorno original.

## Limitaciones y advertencias

- La tabla Q esta fijada a los 500 estados de Taxi-v3; cualquier cambio en el entorno (tamano de rejilla, numero de destinos, recompensas) invalida el agente.
- No generaliza a estados no vistos: al ser tabular, no hay interpolacion ni representacion latente.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- La metrica declarada (7.56 +/- 2.71) no esta verificada y presenta una desviacion estandar alta, lo que sugiere variabilidad considerable entre episodios.
- El formato pickle implica riesgos de seguridad al deserializar ficheros no confiables; conviene cargarlo solo desde fuentes de confianza.
- No apto para tareas de lenguaje, vision ni generacion; su uso fuera de Taxi-v3 carece de sentido.
- No se documentan hiperparametros de entrenamiento, lo que dificulta la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prem-ml/Taxi-v3
- Entorno Taxi-v3 en Gymnasium: https://gymnasium.farama.org/environments/toy_text/taxi/
