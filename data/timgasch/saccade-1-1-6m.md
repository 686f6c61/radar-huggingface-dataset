# TimGasch/saccade-1.1-6m

## Resumen

Saccade-1.1-6M es un modelo de grounding de interfaz grafica (GUI grounding) desarrollado por TimGasch, publicado como vista previa de investigacion bajo licencia Apache 2.0. Su tarea es predecir un punto de clic (coordenadas x, y) a partir de una captura de pantalla y una instruccion corta en lenguaje natural, como "Save" o "File > Open". El modelo forma parte de la serie Saccade, que el autor presenta como "los ojos para agentes de IA locales", y se distribuye junto al paquete de inferencia Fovea, que incluye la cabeza espacial necesaria para su funcionamiento.

Con 6.328.483 parametros, es un modelo muy compacto pensado para ejecutarse en CPU o en hardware de consumo, lo que lo hace adecuado para agentes locales que necesitan localizar elementos de interfaz sin depender de servicios en la nube. La revision 1.1 mejora a la version 1-6M en el benchmark publico FoveaBench-Real (59,6 % frente a 55,6 % de aciertos), aunque el propio autor advierte de que los resultados estan por debajo de sus objetivos de fiabilidad y que las predicciones deben revisarse antes de ejecutar acciones.

El modelo combina caracteristicas visuales, OCR y, de forma opcional, estructura de interfaz; un ranker puntua cinco puntos candidatos y una cabeza espacial resuelve relaciones explicitas. No es un modelo de lenguaje generativo, sino un localizador especializado que se integra como componente de percepcion en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal especializado en grounding de GUI: caracteristicas visuales + OCR + estructura de interfaz opcional, con ranker de 5 candidatos y cabeza espacial |
| Parametros totales | 6.328.483 (aproximadamente 6,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y ONNX) |
| Idiomas soportados | no disponible (las instrucciones de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La arquitectura combina tres fuentes de informacion: caracteristicas visuales extraidas de la captura de pantalla, texto obtenido mediante OCR y, de forma opcional, estructura de la interfaz (arbol de elementos). Sobre estas representaciones, un ranker puntua cinco puntos candidatos generados para la instruccion, y una cabeza espacial se encarga de resolver relaciones explicitas entre elementos. El autor indica que el campo interno de generacion identifica la implementacion concreta.

No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El dataset asociado es TimGasch/foveabench-real, utilizado como benchmark publico de desarrollo. El modelo se distribuye junto al paquete Fovea (Python 3.10+), que aporta la cabeza espacial requerida y el codigo de inferencia; el mismo cargador sirve para las variantes saccade-1-6m y saccade-1-29m.

## Capacidades

- Prediccion de un punto de clic (coordenadas x, y) a partir de una captura de pantalla y una instruccion corta en lenguaje natural.
- Localizacion de elementos de interfaz mediante vision, con OCR como fuente complementaria.
- Uso opcional de estructura de interfaz (arbol de elementos) para mejorar la precision: en el benchmark interno rb_dev, el modo con estructura obtuvo 368/619 aciertos frente a 347/619 solo con vision.
- Ranker de cinco candidatos con puntuacion tipo heatmap; la confianza devuelta no esta calibrada.
- Cabeza espacial para relaciones explicitas entre elementos.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, tool calling ni capacidades de agente multi-paso: es un componente de percepcion, no un modelo de lenguaje.
- Soporte multilingue: no disponible; los ejemplos de la model card estan en ingles.

## Casos de uso

- Automatizacion de escritorio local: un agente recibe una instruccion como "Save" y usa el modelo para obtener el punto de clic sobre la captura de pantalla, ejecutando la accion con un controlador de raton. Su tamano de 6,3 M permite ejecutarlo en CPU junto al resto del agente.
- RPA (automatizacion robotica de procesos) en entornos sin acceso a la nube: al ser un modelo Apache 2.0 y ejecutable en local, encaja en flujos corporativos donde las capturas de pantalla no pueden salir de la red interna.
- Testing de interfaces: localizar botones, campos o enlaces por su etiqueta textual para generar pruebas end-to-end que hagan clic en elementos identificados semanticamente en lugar de por coordenadas fijas.
- Asistentes de accesibilidad: traducir una instruccion verbal del usuario ("pulsa Guardar") en una coordenada concreta para controlar la interfaz mediante voz.
- Navegacion web automatizada: con el modo de estructura de interfaz activado, localizar elementos del DOM a partir de instrucciones cortas en pipelines de scraping o rellenado de formularios.
- Componente de percepcion en agentes multi-paso: combinado con un LLM planificador, el modelo actua como "los ojos" del agente, resolviendo cada paso de localizacion mientras el LLM decide la siguiente accion.
- Prototipado de investigacion en GUI grounding: al ser una vista previa con benchmark publico (FoveaBench-Real) y codigo abierto, sirve como linea base reproducible para comparar nuevas tecnicas de localizacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre FoveaBench-Real (split publico de desarrollo, modelos exportados, backend por defecto, 399 instrucciones en 42 capturas de pantalla, modo solo vision):

| Modelo | Aciertos | Precision |
|---|---:|---:|
| Saccade-1-6M | 222/399 | 55,6 % |
| Saccade-1-29M | 220/399 | 55,1 % |
| Saccade-1.1-6M | 238/399 | 59,6 % |

Desglose de Saccade-1.1-6M en el mismo run: 22,8 % en iconos (92 instrucciones), 32,3 % en prompts funcionales (62) y 27,0 % en prompts posicionales (37). En 91 de 399 casos ninguno de los cinco candidatos del top-5 contenia la respuesta correcta.

Benchmark interno rb_dev (619 instrucciones, 63 capturas): el modo con estructura obtuvo 368/619 y solo vision 347/619. El autor advierte de que este split se solapa con datos publicos de desarrollo y que las decisiones de desarrollo se tomaron sobre el mismo split, por lo que las cifras pueden ser optimistas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 6,3 M de parametros, los pesos en safetensors ocupan del orden de decenas de MB (el repositorio completo ocupa 0,1 GB), por lo que la inferencia cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente; tambien funciona en CPU, como muestra el ejemplo de la model card con `device="cpu"`.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual.
- Opciones de despliegue: el modelo no se carga con frameworks genericos de LLM; requiere el paquete Fovea (`pip install .` desde el checkout de la release), que incluye la cabeza espacial. Se distribuyen pesos en safetensors y ONNX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (FoveaBench-Real, solo vision) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saccade-1.1-6M | 6,3 M | no disponible | 59,6 % (238/399) | Apache 2.0 | Hugging Face + GitHub (Fovea) |
| Saccade-1-6M | 6 M (aprox.) | no disponible | 55,6 % (222/399) | Apache 2.0 | Hugging Face + GitHub (Fovea) |
| Saccade-1-29M | 29 M (aprox.) | no disponible | 55,1 % (220/399) | Apache 2.0 | Hugging Face + GitHub (Fovea) |

La comparativa se limita a las variantes de la propia serie Saccade, ya que no se han proporcionado datos de otros modelos de GUI grounding en la informacion disponible.

## Limitaciones y advertencias

- Estado de vista previa de investigacion: el propio autor indica que el modelo esta muy por debajo de sus objetivos de fiabilidad y recomienda revisar las predicciones antes de actuar sobre ellas.
- La confianza devuelta es una puntuacion de heatmap sin calibrar, por lo que no debe usarse como probabilidad fiable.
- Rendimiento bajo en categorias concretas: 22,8 % en iconos, 32,3 % en prompts funcionales y 27,0 % en prompts posicionales; en 91/399 casos el top-5 ni siquiera contenia el candidato correcto.
- Sesgo de evaluacion: las decisiones de desarrollo se tomaron sobre el mismo split publico de desarrollo, por lo que los resultados pueden ser optimistas; los cambios de backend pueden alterar las cifras.
- Dependencia del paquete Fovea: la cabeza espacial necesaria no forma parte del repositorio de pesos y debe instalarse desde el codigo fuente del proyecto.
- Idiomas soportados no documentados; los ejemplos estan en ingles y no hay evidencia de rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a LICENSE y NOTICE para los creditos de OCR de terceros, que pueden imponer condiciones adicionales.
- No es un modelo de proposito general: no genera texto ni razona; su unico uso previsto es la localizacion de puntos de clic.
- El autor planea cerrar la serie Saccade-1 con esta revision y explorar una nueva arquitectura para Saccade-2, lo que sugiere que no habra mas mejoras sobre esta linea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TimGasch/saccade-1.1-6m
- Coleccion Saccade en Hugging Face: https://huggingface.co/collections/TimGasch/saccade-1
- Codigo de inferencia (Fovea) en GitHub: https://github.com/TimGasch/fovea
- Dataset FoveaBench-Real: https://huggingface.co/datasets/TimGasch/foveabench-real
- Variante Saccade-1-6M: https://huggingface.co/TimGasch/saccade-1-6m
- Variante Saccade-1-29M: https://huggingface.co/TimGasch/saccade-1-29m
