# sKT-Ai-Labs/Speed-2-Decider

## Resumen

Speed 2 Decider es un modelo de lenguaje ligero de tipo Mixture-of-Experts (MoE) desarrollado por sKT-Ai-Labs y entrenado desde cero para una tarea muy concreta: tomar decisiones tipadas (typed decisions). Dado un estado actual y un conjunto de opciones etiquetadas, el modelo selecciona la opcion optima y devuelve probabilidades calibradas sobre todas las alternativas. Con 880.507.392 parametros de pesos completos y un repositorio de 3,5 GB, se posiciona como un modelo pequeno orientado a inferencia rapida y a la integracion en pipelines de decision automatizada.

A diferencia de un modelo conversacional generalista, Speed 2 Decider esta disenado para clasificar y elegir entre alternativas discretas con una interfaz de prompt estructurada (`### User:` / `Options:` / `### Assistant:`). Esto lo hace relevante para sistemas de enrutamiento, triaje y automatizacion de decisiones donde se requiere tanto la opcion elegida como una distribucion de probabilidad interpretable.

El modelo se publica bajo licencia Apache 2.0, se distribuye en formato safetensors con libreria transformers y requiere `trust_remote_code=True` por su arquitectura personalizada. Los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de arquitectura personalizada (custom-architecture) |
| Parametros totales | 880.507.392 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan cuantizaciones precomputadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers (requiere trust_remote_code=True) |
| Tamano del repositorio | 3,5 GB |
| Pipeline | text-generation |
| Descargas / likes | 311 descargas, 2 likes |

## Arquitectura y entrenamiento

Speed 2 Decider es un modelo MoE entrenado desde cero, segun la model card, especificamente para decisiones tipadas. La arquitectura es personalizada (tag `custom-architecture`), lo que implica que la carga del modelo depende de codigo remoto del repositorio y no de una implementacion estandar de transformers. No se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento, el numero de capas, la dimension de los embeddings ni el mecanismo de atencion empleado.

Tampoco se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La model card unicamente describe el formato de prompt y el procedimiento de calculo de probabilidades calibradas, que consiste en evaluar la log-probabilidad de cada opcion candidata bajo el mismo prefijo y normalizar con softmax sobre las opciones. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Seleccion de decisiones tipadas: dado un estado y una lista de opciones etiquetadas, devuelve la opcion optima y probabilidades normalizadas sobre todas las alternativas.
- Calculo de probabilidades calibradas: la model card proporciona una funcion auxiliar que evalua la log-probabilidad de cada opcion y aplica softmax para obtener una distribucion interpretable.
- Generacion de texto estructurada: el modelo sigue el formato de prompt `### User:` / `Options:` / `### Assistant:` y genera la etiqueta de la opcion elegida.
- Enrutamiento y clasificacion: adecuado para tareas de asignacion de categoria, departamento o accion entre un conjunto cerrado de opciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas soportados).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el mensaje del cliente como estado y una lista de departamentos (billing, shipping, technical) como opciones, y devuelve el departamento asignado junto con la probabilidad de cada uno. Es adecuado porque el formato de prompt y la salida probabilistica encajan directamente con el flujo de enrutamiento.
- Enrutamiento de consultas en un chatbot: ante una pregunta del usuario, el modelo elige entre opciones como "responder con FAQ", "escalar a humano" o "solicitar mas informacion", usando las probabilidades para aplicar umbrales de confianza.
- Clasificacion de intenciones en pipelines de automatizacion: el modelo puede actuar como clasificador de intencion entre un conjunto cerrado de acciones, sustituyendo a un modelo generativo mayor cuando la tarea es puramente de seleccion.
- Decisiones binarias en logica de negocio: con opciones `true`/`false`, el modelo puede evaluar condiciones como "should we refund?" y devolver la decision con su probabilidad asociada, integrable en reglas de negocio.
- Moderacion y politicas de contenido: dado un texto y un conjunto de categorias de politica, el modelo selecciona la categoria aplicable y ofrece una distribucion de probabilidad para revision humana.
- Sistemas de recomendacion de accion siguiente: en un flujo de atencion al cliente, el modelo elige la siguiente accion entre opciones predefinidas (reenviar pedido, emitir reembolso, escalar), aprovechando su bajo coste computacional para ejecutarse en linea.
- Evaluacion de alternativas en entornos de simulacion: el modelo puede seleccionar entre acciones discretas en un entorno controlado, siempre que las opciones se presenten en el formato esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 880.507.392 parametros en bfloat16, el peso del modelo ocupa aproximadamente 1,76 GB; sumando overhead de activaciones y contexto, se estima un rango de 2 a 4 GB de VRAM para inferencia en bfloat16. No se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es compatible con GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y con GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en bfloat16, aunque no hay datos oficiales de requisitos.
- Opciones de despliegue: transformers con `trust_remote_code=True` es el unico metodo documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada puede limitar su compatibilidad con esos runtimes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (modelos MoE ligeros para decisiones tipadas) en la informacion proporcionada. La comparativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; al ser un modelo entrenado desde cero sin datos publicos de entrenamiento, no es posible evaluar su comportamiento fuera del dominio previsto.
- Riesgo de alucinacion: el modelo esta disenado para elegir entre opciones cerradas, pero no se documenta su comportamiento cuando la opcion correcta no esta en la lista ni cuando el estado es ambiguo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible y los idiomas soportados no estan declarados; no se recomienda asumir soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con las obligaciones habituales de atribucion y aviso de cambios.
- Caveats para produccion: el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio; es necesario auditar ese codigo antes de desplegarlo en produccion. La arquitectura personalizada puede no ser compatible con runtimes de inferencia estandar como vLLM o llama.cpp. El modelo es muy reciente (creado en diciembre de 2026) y cuenta con pocas descargas (311) y likes (2), por lo que no hay evidencia amplia de robustez en produccion. No se han publicado benchmarks que permitan validar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Banner del modelo: https://cdn-uploads.huggingface.co/production/uploads/6970b3cd48a639796bf613ac/ZpfUFLChp7grUM07AUuro.png
