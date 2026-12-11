# rohitkalyan619/reinforce-Pixelcopter-PLE-v0

## Resumen

Este repositorio contiene una política de aprendizaje por refuerzo (REINFORCE) entrenada para resolver el entorno `Pixelcopter-PLE-v0`, un minijuego de la PyGame Learning Environment (PLE) en el que un helicóptero debe mantenerse en vuelo esquivando obstáculos. No es un modelo de lenguaje: es un agente de control con una red neuronal muy pequeña que mapea observaciones de 7 dimensiones a dos logits de acción (ascender o no ascender), seleccionando la acción mediante argmax (política greedy).

El modelo fue entrenado originalmente por Chen-Yu Chu (cuenta `poplolioi11` en Hugging Face) y este repositorio, publicado por `rohitkalyan619`, es una copia atribuida de esos pesos en la revisión `d0a4620ddaa520b71e31b36068cc98e2f1cf2edd`. El autor de esta copia declara explícitamente que no entrenó los pesos. Se trata de un artefacto educativo vinculado a un curso de deep reinforcement learning (etiqueta `deep-rl-course`), no de un modelo listo para producción.

Su relevancia es limitada y de carácter didáctico: sirve como ejemplo reproducible de un pipeline completo de RL (entrenamiento con REINFORCE, selección de checkpoint por validación, evaluación con semillas fijas y publicación de pesos en formato de state dict de PyTorch). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward (capas Linear + ReLU) según `architecture.json`; agente de política REINFORCE |
| Parametros totales | no disponible (red muy pequeña; el repositorio no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de observación de 7 dimensiones) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict tensor-only (`policy_state_dict.pt`), cargable con `torch.load(..., weights_only=True)`; metadatos en `architecture.json` |

## Arquitectura y entrenamiento

La política es una red feedforward definida capa a capa en `architecture.json`, que especifica cada capa Linear/ReLU, el prefijo exacto de su clave en el state dict, la forma de entrada y la semántica de salida. La observación cruda tiene forma 7 y no se reescala. La salida son dos logits; en Pixelcopter se toma el argmax para decidir la acción. El artefacto excluye el código de entrenamiento y la información de depuración de TorchScript.

El entrenamiento se realizó localmente desde inicialización aleatoria con el algoritmo REINFORCE, durante un presupuesto fijo de 50.000 episodios. El modelo seleccionado es el snapshot EMA en el episodio 45.000, con decaimiento EMA de 0,999 por episodio, elegido mediante validación A (100 episodios) y validación B independiente (300 episodios). El modelo y la inferencia greedy se congelaron antes de las semillas finales 80.000–80.099. El entorno conserva la recompensa nativa de PLE (pérdida terminal de −5), su física y su condición de fin de partida; se adaptó explícitamente la antigua API de cuatro tuplas de Gym y no se describe como entorno Gymnasium.

## Capacidades

- Control de política en el entorno `Pixelcopter-PLE-v0`: decide en cada paso si asciende o no, a partir de observaciones de 7 dimensiones.
- Inferencia greedy determinista (argmax de dos logits), con la política congelada antes de la evaluación final.
- Entrenamiento por refuerzo con REINFORCE sobre recompensa nativa del entorno.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente más allá del bucle episódico del juego.
- No tiene capacidades multilingües ni procesamiento de texto.
- No dispone de modo thinking, visión, audio ni ninguna modalidad adicional.

## Casos de uso

- Material didáctico de RL: usar el repositorio como ejemplo completo y reproducible de un pipeline REINFORCE, desde el entrenamiento hasta la publicación de pesos y la evaluación con semillas fijas.
- Reproducción de experimentos: cargar `policy_state_dict.pt` con `torch.load(..., weights_only=True)` y `architecture.json` para replicar la inferencia greedy sobre las semillas de evaluación documentadas en `evaluation.csv`.
- Línea base en investigación de RL: comparar algoritmos más modernos (PPO, A2C, SAC) contra esta política REINFORCE en el mismo entorno PLE con el mismo presupuesto de episodios.
- Docencia sobre selección de checkpoints: ilustrar el uso de EMA y de conjuntos de validación separados (A y B) para congelar el modelo antes del test final.
- Auditoría de artefactos de RL: estudiar el formato de publicación (state dict tensor-only, `architecture.json`, `evaluation.csv`) como plantilla para empaquetar políticas de forma verificable.
- Pruebas de integración de entornos: validar adaptadores de la API antigua de Gym a PLE usando esta política como consumidor de referencia de observaciones de 7 dimensiones.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo original (no verificados de forma independiente para esta copia):

| Metrica | Entorno | Valor |
|---|---|---|
| mean_reward | Pixelcopter-PLE-v0 | 61,89 ± 51,86210466226761 |

La evaluación se realizó sobre 100 episodios finales con semillas independientes: media 61,89, desviación típica poblacional 51,86210466, media menos desviación 10,02789534, con una referencia local de 5. La política de inferencia fue greedy, fijada antes del test final, y la repetición usa la primera semilla predeclarada del test final, no el mejor episodio seleccionado. La desviación típica elevada indica una varianza muy alta entre episodios.

## Requisitos de hardware

- VRAM: no aplica; los pesos se cargan en CPU (`map_location="cpu"`) y la red es de tamaño mínimo.
- GPU recomendadas: ninguna necesaria; el entrenamiento original se ejecutó en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`); no requiere vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este artefacto.
- Latencia y throughput: no disponibles; al ser una red feedforward pequeña sobre observaciones de 7 dimensiones, la latencia por paso es del orden de microsegundos en CPU, aunque no se publican medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este modelo (copia de `poplolioi11/deep-rl-unit4-pixelcopter-20261105`) | REINFORCE, red feedforward | Pixelcopter-PLE-v0 | no disponible | no aplica | mean_reward 61,89 ± 51,86 | MIT | Hugging Face |
| `poplolioi11/deep-rl-unit4-pixelcopter-20261105` | REINFORCE, red feedforward | Pixelcopter-PLE-v0 | no disponible | no aplica | misma fuente original (61,89 ± 51,86) | MIT | Hugging Face |
| Otros agentes del curso `deep-rl-course` | REINFORCE / DQN según unidad | distintos entornos PLE | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks de alternativas independientes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo: no procesa texto, imágenes ni audio.
- Varianza muy alta: la desviación típica (51,86) es casi tan grande como la media (61,89), lo que implica un rendimiento muy inestable entre episodios.
- Los resultados son declarados por el autor original y no han sido reproducidos de forma independiente para esta copia, salvo donde se etiqueta explícitamente una evaluación local.
- La aceptación técnica por un servicio de certificación no implica que la reutilización de pesos preentrenados satisfaga las expectativas de autoría del curso.
- Dependencias externas: el mapeo nativo de acciones y las dependencias del entorno PLE deben aportarse por separado; el artefacto no las incluye.
- La licencia MIT cubre los pesos originales, los datos de evaluación y la documentación; las imágenes y marcas de terceros del juego siguen siendo de sus propietarios y no se redistribuyen ni relicencian.
- Uso comercial: la licencia MIT lo permitiría técnicamente, pero el modelo solo es funcional dentro de `Pixelcopter-PLE-v0` y no tiene aplicación productiva fuera del ámbito educativo o de investigación.
- Sesgos y alucinación: no aplican en el sentido habitual de modelos de lenguaje, pero la política puede sobreajustarse a la dinámica concreta del entorno y fallar ante cambios de física o de recompensa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rohitkalyan619/reinforce-Pixelcopter-PLE-v0
- Modelo original atribuido: https://huggingface.co/poplolioi11/deep-rl-unit4-pixelcopter-20261105
- Fuente del entorno PLE: https://github.com/ntasfi/PyGame-Learning-Environment/tree/3dbe79dc0c35559bb441b9359948aabf9bb3d331
- Adaptación gym-games: https://github.com/simoninithomas/gym-games/tree/f31695e4ba028400628dc054ee8a436f28193f0b
