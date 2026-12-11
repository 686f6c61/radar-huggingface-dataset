# RainyBot/SeGo-WAM

## Resumen

SeGo-WAM (Semantics and Geometry World Action Model) es un modelo de acción para robótica que predice conjuntamente acciones de robot y "futuros" semánticos y de profundidad. Lo desarrolla el equipo RainyBot, con autores como Yu Liu, Jialiang Zhang, Haitao Lin y Zipei Fan, y se publica junto al artículo arXiv 2611.35609 titulado "Does Action Need Appearance? Semantics and Geometry Suffice". El modelo aborda el problema de la política visuomotora en manipulación robótica: en lugar de depender de la apariencia RGB de la escena, aprende representaciones semánticas y geométricas (profundidad) que resultan más robustas ante cambios de iluminación, texturas o dominio visual.

El checkpoint publicado se ha entrenado y evaluado sobre el benchmark RoboTwin 2.0 (50 tareas de manipulación bimanual), y reporta un 94,27 % de éxito global sobre 10.000 episodios de evaluación con semilla fija. El repositorio ocupa 58,4 GB e incluye pesos en formato safetensors, estadísticas de normalización y tokenizador. La arquitectura exacta, el número de parámetros y la longitud de contexto no se detallan en la información disponible; la model card solo describe el pipeline de entrada (tres cámaras RGB-D, estado articular de 14 dimensiones e instrucción en lenguaje natural) y la salida (32 × 14 acciones articulares).

Es relevante ahora porque propone un enfoque de "world model" para políticas robóticas que separa la información semántica de la geométrica, una línea de investigación activa para mejorar la generalización de robots manipuladores en entornos no estructurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de acción/world model con componentes DINOv3 y Wan2.2; VAE de profundidad de PrismWAM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (las instrucciones del benchmark están en inglés, pero no se declara soporte multilingüe) |
| Licencia | other (component-licenses); código MIT; componentes DINOv3 License y Wan2.2 Apache-2.0 |
| Formato de pesos | safetensors (con `statistics.json` y `tokenizer/`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que SeGo-WAM es un "world action model" que predice conjuntamente futuros semánticos y de profundidad junto con las acciones del robot. El modelo integra componentes conocidos: un backbone DINOv3 para características visuales semánticas, el modelo generativo Wan2.2 (probablemente como componente de difusión o generación de futuros) y un VAE de profundidad descargado por separado desde PrismWAM (THUSI-Lab). La entrada es multimodal: tres cámaras RGB-D, un estado articular de 14 dimensiones y una instrucción en lenguaje natural; la salida es una secuencia de 32 × 14 acciones articulares.

El entrenamiento se realizó sobre RoboTwin 2.0, con 50 tareas de manipulación y dos variantes de datos: demos limpias (Clean2Random, paquete `RoboTwin/`) y demos limpias más aleatorizadas (paquete `RoboTwin-Full/`). No se especifican el número de tokens, la composición exacta del dataset, ni si hubo etapas de RLHF/DPO; tampoco se describen innovaciones como decodificación especulativa o atención lineal. La tesis central del artículo es que la apariencia (RGB) no es necesaria para predecir acciones, y que semántica y geometría bastan, lo que constituye la principal aportación conceptual.

## Capacidades

- Predicción de acciones robóticas: genera secuencias de 32 × 14 acciones articulares a partir de observaciones RGB-D, estado articular e instrucción.
- Modelado de futuros semánticos y de profundidad: predice representaciones semánticas y mapas de profundidad futuros como señal auxiliar de entrenamiento e inferencia.
- Manipulación bimanual en 50 tareas del benchmark RoboTwin 2.0.
- Robustez ante cambios de apariencia: al basarse en semántica y geometría, está diseñado para generalizar mejor ante variaciones visuales.
- Seguimiento de instrucciones en lenguaje natural (en el contexto del benchmark).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en laboratorio: servir como política de referencia en el benchmark RoboTwin 2.0 para comparar nuevos métodos de imitación y world models, gracias a sus checkpoints y protocolo de evaluación reproducible.
- Investigación en world models para robótica: usar la predicción conjunta de semántica y profundidad como señal auxiliar para estudiar cómo influye la representación visual en la generalización de políticas.
- Despliegue en entornos con iluminación variable: al no depender de la apariencia RGB, el modelo es adecuado para escenarios donde la textura o la luz cambian respecto a los datos de entrenamiento.
- Tareas bimanuales de pick-and-place y ensamblaje: las 50 tareas de RoboTwin cubren manipulación bimanual; el modelo devuelve acciones articulares directamente utilizables por el simulador o el robot.
- Evaluación comparativa de políticas: integrar el servidor de inferencia (`serve_policy.py`) en pipelines de evaluación automatizada para medir tasas de éxito con semillas fijas.
- Base para ajuste fino en dominios propios: partir del checkpoint RoboTwin-Full y adaptarlo a nuevas tareas o robots, siempre que se respeten las licencias de los componentes.

## Benchmarks y rendimiento

| Benchmark | Escenas limpias | Escenas aleatorizadas | Global |
|---|---|---|---|
| RoboTwin 2.0 (50 tareas, 100 episodios/tarea, semilla fija) | 94,10 % | 94,44 % | 94,27 % |

Los resultados corresponden al checkpoint `RoboTwin-Full` sobre 10.000 episodios de evaluación. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 58,4 GB, lo que sugiere que los pesos en precisión completa no caben en GPUs de consumo sin cuantización o descarga parcial de componentes.
- GPU recomendadas: no disponible; por el tamaño del repo se recomienda al menos una GPU profesional (A100, H100 o similar) para cargar el modelo completo.
- ¿Cabe en GPU de consumo?: no disponible; probablemente no en su formato actual, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: servidor propio del repositorio (`scripts/serve_policy.py` con `uv`), que expone una API en `127.0.0.1:8000`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otras políticas robóticas (por ejemplo, modelos de imitación o world models alternativos) ni datos de parámetros, contexto o licencia de competidores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse solo con RoboTwin 2.0, el modelo puede sobreajustarse a la distribución de ese simulador y a sus 50 tareas.
- Riesgo de alucinación: no aplica en el sentido de texto generativo, pero sí existe riesgo de predicciones de acción incorrectas fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no se declara soporte multilingüe; las instrucciones del benchmark están en inglés y no se especifica la longitud máxima de instrucción.
- Restricciones de licencia: la licencia es "other" (component-licenses); el código es MIT, pero los componentes DINOv3 y Wan2.2 conservan sus propias licencias (DINOv3 License y Apache-2.0). Es imprescindible revisar el NOTICE antes de uso comercial.
- Dependencia externa: el VAE de profundidad debe descargarse por separado desde PrismWAM, lo que añade una dependencia y posibles restricciones adicionales.
- Para producción: no hay datos publicados de latencia, throughput ni robustez en hardware real; la validación se limita al simulador RoboTwin 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/RainyBot/SeGo-WAM
- Repositorio GitHub: https://github.com/RainyRobo/SeGo-WAM
- Artículo arXiv: https://arxiv.org/abs/2611.35609
- Guía de evaluación: https://github.com/RainyRobo/SeGo-WAM/blob/main/docs/evaluation.md
- NOTICE de licencias: https://github.com/RainyRobo/SeGo-WAM/blob/main/NOTICE
- VAE de profundidad (PrismWAM): https://huggingface.co/THUSI-Lab/PrismWAM
