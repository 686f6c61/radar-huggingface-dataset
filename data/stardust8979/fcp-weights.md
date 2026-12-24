# stardust8979/FCP-weights

## Resumen

FCP-weights es un repositorio de pesos en PyTorch publicado por el usuario stardust8979 que contiene los checkpoints del modelo Future-Context Planning (FCP), un sistema de planificacion basado en world models orientado a tareas de robotica y control. El repositorio incluye pesos para seis entornos: PushT, Cube, LIBERO Scene2, LIBERO Caddy, AntMaze D3 y FourRoom, cada uno con un generador de contexto futuro compartido, solvers de subobjetivos y priors de accion para las variantes FCP-True y FCP-Generated.

El paquete tambien distribuye los modelos LeWM reentrenados empleados para AntMaze D3 y FourRoom, ubicados en los directorios `antmaze/lower_model/` y `fourroom/lower_model/`, incluyendo en cada caso el checkpoint y su normalizador. El repositorio ocupa 3,8 GB y no registra descargas ni likes en el momento de la consulta.

La relevancia de este modelo radica en su enfoque de planificacion guiada por futuros generados en lugar de trayectorias unicas, una linea de trabajo creciente en robotica basada en aprendizaje. La informacion publica disponible es muy limitada: no se detallan la arquitectura, el numero de parametros, el contexto ni la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como world model con generador de contexto futuro, solvers de subobjetivos y priors de accion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos en PyTorch; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no aplicable / no disponible (modelo de robotica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints de PyTorch (libreria pytorch), con normalizadores asociados en AntMaze D3 y FourRoom |

## Arquitectura y entrenamiento

La model card describe FCP (Future-Context Planning) como un esquema en el que un generador de contexto futuro compartido produce representaciones de futuros y, a partir de ellas, solvers de subobjetivos y priors de accion resuelven la planificacion en cada entorno. Se proporcionan dos variantes, FCP-True y FCP-Generated, que corresponden presumiblemente a contextos futuros derivados de la dinamica real y de contextos generados por el modelo, respectivamente.

Los entornos cubiertos son PushT y Cube (manipulacion simulada), LIBERO Scene2 y LIBERO Caddy (tareas de manipulacion de la suite LIBERO), AntMaze D3 y FourRoom (navegacion en laberintos continuos y discretos). Para AntMaze D3 y FourRoom se incluyen modelos LeWM reentrenados con su normalizador. No se especifican detalles sobre datos de entrenamiento, numero de tokens o pasos, composicion del dataset, ni si se empleo RLHF, DPO u otra forma de ajuste. Tampoco consta informacion sobre innovaciones tecnicas concretas como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Planificacion a horizonte futuro en entornos de control continuo y discreto mediante generacion de contexto futuro y solvers de subobjetivos.
- Soporte de priors de accion para guiar la seleccion de acciones en cada entorno.
- Dos modos de planificacion: FCP-True, usando contextos futuros reales, y FCP-Generated, usando contextos generados por el modelo.
- Cobertura de seis entornos de referencia en robotica y navegacion (PushT, Cube, LIBERO Scene2, LIBERO Caddy, AntMaze D3, FourRoom).
- No consta soporte de generacion de texto, vision, tool calling ni razonamiento multi-paso en sentido general; el pipeline declarado es `robotics`.
- No se han documentado capacidades multilingues por no tratarse de un modelo de lenguaje.

## Casos de uso

- Planificacion en manipulacion simulada (PushT): usar los checkpoints de PushT para evaluar politicas de empuje de bloques en entornos 2D, aprovechando los solvers de subobjetivos para descomponer la tarea en metas intermedias.
- Control de robot para tareas de apilado (Cube): emplear los pesos de Cube y su prior de accion para generar trayectorias de agarre y colocacion en simulacion.
- Evaluacion de politicas en la suite LIBERO (Scene2 y Caddy): comparar FCP-True frente a FCP-Generated en tareas de manipulacion de objetos en escenas estructuradas, midiendo la brecha entre contextos futuros reales y generados.
- Navegacion en laberintos continuos (AntMaze D3): integrar el checkpoint LeWM y su normalizador del directorio `antmaze/lower_model/` para planificar rutas en un espacio de estados continuo.
- Navegacion en entornos discretos (FourRoom): reutilizar el modelo LeWM de `fourroom/lower_model/` como base para planificacion en un entorno de cuatro habitaciones.
- Investigacion en world models para robotica: servir como referencia reproducible para comparar enfoques de planificacion basados en generacion de futuros frente a metodos basados en modelos de dinamica clasicos.
- Prototipado de pipelines de planificacion jerarquica: combinar el generador de contexto futuro con los solvers de subobjetivos para construir un planificador de dos niveles en aplicaciones de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 3,8 GB en disco, lo que da una cota inferior aproximada para cargar todos los checkpoints, pero no se detalla el tamano individual de cada modelo ni el pico de memoria en inferencia.
- GPU recomendadas: no disponible. Al tratarse de modelos de robotica y world models de tamano moderado, es razonable esperar que puedan ejecutarse en GPUs de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en consumer GPU: no confirmado por el autor; no se especifican requisitos minimos.
- Opciones de despliegue: inferencia nativa con PyTorch; no se publican versiones GGUF ni configuraciones para llama.cpp, Ollama, vLLM o TGI, que ademas estan orientados a modelos de lenguaje y no a estos checkpoints de robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FCP-weights | no disponible | no disponible | no disponible | no disponible | Hugging Face, repo de 3,8 GB, 0 descargas |
| World models para robotica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se especifican terminos de uso, lo que impide confirmar si se permite el uso comercial.
- Documentacion muy escasa: falta informacion sobre arquitectura, parametros, datos de entrenamiento y contexto, lo que dificulta la reproducibilidad.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de mantenimiento ni soporte de la comunidad.
- Sin benchmarks publicados: no hay resultados que permitan evaluar el rendimiento frente a alternativas.
- Uso restringido a los seis entornos documentados: los checkpoints estan entrenados para tareas especificas (PushT, Cube, LIBERO Scene2, LIBERO Caddy, AntMaze D3, FourRoom) y no se garantiza su transferencia a otros dominios.
- Riesgo de alucinacion en contextos futuros generados: la variante FCP-Generated depende de futuros sintetizados por el modelo, cuya fidelidad a la dinamica real no esta cuantificada en la informacion disponible.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, codigo ni tareas conversacionales.
- Posible sesgo de simulacion: al entrenarse en entornos simulados, el comportamiento en robotica real no esta validado en la documentacion publicada.

## Enlaces

- Hugging Face: https://huggingface.co/stardust8979/FCP-weights
- Directorio de modelos LeWM para AntMaze D3: https://huggingface.co/stardust8979/FCP-weights/tree/main/antmaze/lower_model
- Directorio de modelos LeWM para FourRoom: https://huggingface.co/stardust8979/FCP-weights/tree/main/fourroom/lower_model
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
