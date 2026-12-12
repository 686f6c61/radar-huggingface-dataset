# ZR0Z/evr-router

## Resumen

EVR Router es un enrutador neuronal de prompts ("prompt router") publicado por el usuario ZR0Z en Hugging Face bajo el identificador `ZR0Z/evr-router`. Segun la model card, la version `v0.1.0` es un router neuronal de 2,0 millones de parametros distribuido como un fichero `router.npz` (formato NumPy), es decir, un modelo de muy pequeno tamano cuyo proposito no es generar texto, sino clasificar o dirigir peticiones hacia distintos modelos o rutas de inferencia dentro de un sistema mayor denominado EVR.

El modelo esta etiquetado para Apple Silicon y para la libreria MLX, lo que indica que su ejecucion esta pensada para hardware de Apple (chips de la serie M) mediante el framework MLX de Apple. El repositorio tiene un tamano de 0,0 GB y no registra descargas ni likes en el momento de la consulta, por lo que se trata de una publicacion muy reciente y practicamente sin adopcion publica.

La relevancia de este modelo es acotada: no es un LLM generalista ni compite en benchmarks de razonamiento o codigo, sino un componente de infraestructura (un clasificador de enrutamiento) dentro de un stack propietario. La informacion publica disponible es minima: la model card se limita a una linea descriptiva y no incluye arquitectura detallada, datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como "neural prompt router") |
| Parametros totales | 2,0 M (aproximadamente 2.000.000) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | evr-custom-attribution-royalty-1.0 (licencia personalizada con atribucion y regalias) |
| Formato de pesos | `router.npz` (NumPy); libreria MLX |
| Version | v0.1.0 |
| Hardware objetivo | Apple Silicon |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo. La model card unicamente lo describe como un "neural prompt router" de 2,0 M de parametros, lo que sugiere una red neuronal de pequeno tamano (probablemente un clasificador o una red de puntuacion) cuya funcion es decidir a que ruta, modelo o experto se deriva cada prompt de entrada. No se especifica si se trata de un transformer, un MLP, una red recurrente ni que funcion de perdida se empleo.

Tampoco hay datos sobre el conjunto de entrenamiento (numero de tokens, composicion, si se uso aprendizaje supervisado, RLHF o DPO) ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico detalle tecnico confirmado es el formato de distribucion (`router.npz`) y la integracion con MLX para Apple Silicon.

## Capacidades

- Enrutamiento de prompts: el modelo esta disenado para clasificar o dirigir peticiones hacia distintas rutas de inferencia dentro del ecosistema EVR.
- Inferencia en Apple Silicon mediante MLX.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documenta ningun modo especial (thinking mode, vision, audio).

## Casos de uso

- Enrutamiento de consultas en un sistema multi-modelo: el router puede recibir un prompt y decidir a que modelo de un pool (por ejemplo, un modelo pequeno para consultas simples y uno grande para consultas complejas) derivarlo, reduciendo coste de inferencia.
- Clasificacion de intencion en asistentes conversacionales: al ser un modelo de 2 M de parametros, puede ejecutarse en el dispositivo y clasificar la intencion de cada turno antes de invocar un LLM mayor.
- Enrutamiento local en Mac con Apple Silicon: al estar empaquetado para MLX, puede integrarse en aplicaciones nativas de macOS que necesiten decidir la ruta de procesamiento sin llamadas a la nube.
- Filtrado previo en pipelines RAG: el router puede decidir si una consulta requiere recuperacion de documentos, busqueda web o respuesta directa del modelo.
- Balanceo de carga entre backends: en un despliegue con varios endpoints de inferencia, el router puede asignar peticiones segun la naturaleza del prompt.
- Prototipado de arquitecturas de mezcla de expertos a nivel de sistema: sirve como componente de investigacion para experimentar con enrutamiento neuronal de prompts en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al tratarse de un modelo de 2,0 M de parametros, el peso en memoria es del orden de unos pocos megabytes (dependiendo de la precision de los pesos en el fichero `npz`), por lo que cabe holgadamente en cualquier dispositivo.
- GPU recomendadas: no aplica en el sentido habitual; el modelo esta orientado a Apple Silicon (chips M1, M2, M3, M4 y posteriores) mediante MLX.
- Cabe en GPU de consumo: si, por su tamano minimo cabria en cualquier GPU, aunque la integracion documentada es con MLX.
- Opciones de despliegue: MLX (libreria indicada en los tags). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de enrutamiento de prompts con los que establecer una comparacion fiable de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Informacion publica minima: la model card no documenta arquitectura, datos de entrenamiento, contexto ni evaluaciones, lo que impide validar su comportamiento.
- Licencia restrictiva: `evr-custom-attribution-royalty-1.0` implica obligaciones de atribucion y posible pago de regalias; es imprescindible revisar el fichero `LICENSE` antes de cualquier uso comercial.
- Dependencia de ecosistema: el modelo esta ligado a MLX y Apple Silicon, lo que limita su uso en otros entornos sin trabajo adicional de conversion.
- Sin adopcion publica: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por terceros.
- Riesgo de comportamiento no documentado: al no haber benchmarks ni descripcion del dataset, no puede evaluarse el sesgo ni la robustez del enrutamiento.
- Idiomas soportados no disponibles: no puede garantizarse un comportamiento correcto fuera del idioma o idiomas de entrenamiento, que se desconocen.
- No es un modelo generativo: no debe emplearse para tareas de generacion de texto, codigo o razonamiento; su funcion es exclusivamente de enrutamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ZR0Z/evr-router
- Licencia: fichero `LICENSE` dentro del repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
