# sreenathsree1578/mivo-decision-model

## Resumen

Mivo decision model es un ajuste fino mediante LoRA de Qwen/Qwen3-1.7B orientado a la toma de decisiones en agentes web sobre Android. El modelo recibe una pagina web descrita como una lista numerada de elementos (por ejemplo, `1. button: Search`) y responde con una accion estructurada en JSON que referencia esos elementos por indice (por ejemplo, `{"act":"click","on":1}`). Se distribuye empaquetado como GGUF Q4_0 para su ejecucion con llama.cpp en dispositivos Android, lo que permite desplegar un agente web local sin depender de servicios en la nube.

El proyecto es un experimento personal del autor (sreenathsree1578) publicado el 25 de diciembre de 2026, sin descargas ni likes en el momento de la consulta, y con una model card muy breve que documenta unicamente el fichero GGUF y una tabla de resultados interna. La relevancia actual radica en su enfoque de formato de observacion y accion: reducir el espacio de salida a indices numericos sobre listas de elementos y limitar los tokens escritos por paso a 7, lo que disminuye la latencia en dispositivos con recursos limitados.

No hay informacion publicada sobre el idioma de entrenamiento, la composicion del dataset, la longitud de contexto efectiva ni los hiperparametros del LoRA. Todos esos datos se marcan como no disponibles a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen/Qwen3-1.7B) con adaptador LoRA fusionado |
| Parametros totales | No disponible (no verificado; el tamaño del repo es de 1,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (GGUF); tamano de fichero documentado de 1057 MB en la variante big-import |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`mivo-big-import-Q4_0.gguf`) para llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se ajusta con LoRA para una tarea concreta de agente web. El prompt se estructura como una enumeracion de elementos de la pagina (`1. button: Search`) y la salida esperada es un objeto JSON con la accion y el indice del elemento objetivo. Segun la model card, la variante big-import consume 150 tokens de lectura por paso y emite 7 tokens de escritura por paso, frente a los 44 tokens por paso de la variante small-untrained, lo que reduce el coste de generacion y la latencia.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset (dominios web, tipos de tareas, sitios vistos frente a no vistos), ni si se empleo RLHF, DPO o unicamente ajuste supervisado. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal. La cuantizacion Q4_0 se genera con llama.cpp e imatrix segun las etiquetas del repositorio.

## Capacidades

- Seleccion de acciones sobre paginas web: dado un listado numerado de elementos, emite la accion siguiente en formato JSON con la clave `act` y el indice `on`.
- Seguimiento de objetivos y extraccion de campos: la model card reporta metricas de acierto en campos (`fields right %`) y de respuestas (`answers right %`).
- Reduccion de acciones nocivas: incluye una metrica especifica de acciones perjudiciales (`harmful acts`), orientada a filtrar comportamiento destructivo en navegacion autonoma.
- Generacion de salidas cortas y estructuradas: 7 tokens escritos por paso en la variante big-import.
- Inferencia local en Android mediante llama.cpp y GGUF.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y orientada a conversacion (etiqueta `conversational`).
- No se documentan capacidades de vision, audio, tool calling generico, razonamiento multi-paso fuera de la bucle de agente web ni multilingueismo.

## Casos de uso

- Automatizacion de tareas web en movil: el modelo permite que un asistente en Android interprete una lista numerada del DOM y seleccione el boton o campo correcto, con 7 tokens de salida por paso en la variante big-import, lo que se traduce en 0,81 segundos por paso en el procesador del autor.
- Rellenado de formularios: la metrica de campos (`fields right %`) y de campos inventados (`made-up fields %`) indica un diseno para completar formularios sin fabricar datos, una funcion habitual en agentes de compras o administracion publica.
- Navegacion guiada en entornos corporativos: la metrica de acciones perjudiciales permite usar el modelo como capa de control en flujos con riesgo de pulsar acciones destructivas (borrar, pagar, enviar), evaluando antes de ejecutar.
- Investigacion en agentes web pequenos: sirve como linea base reproducible para comparar formats de representacion de paginas (lista numerada frente a HTML o accesibilidad) con modelos de 1,7B parametros cuantizados a Q4_0.
- Demos offline en dispositivos sin conectividad: al ejecutarse con llama.cpp sobre Android, el agente puede operar en entornos con datos sensibles o sin red externa, evitando enviar contenido de paginas a terceros.
- Evaluacion de robustez ante sitios no vistos: la model card reporta resultados separados para sitios no vistos (99,5% de acierto en la accion siguiente en big-import), lo que interesa a quien quiera medir generalizacion a dominios nuevos antes de desplegar.
- Prototipado de asistentes de accesibilidad: la representacion numerada de elementos encaja con interfaces de voz o mandos reducidos, donde el usuario indica un numero y el modelo traduce a la accion correspondiente.

## Benchmarks y rendimiento

Los datos provienen de la tabla interna de la model card del autor. La columna `small-untrained` actua como linea base sin entrenar. No indican el conjunto de evaluacion, el numero de muestras ni la metodologia, por lo que deben interpretarse como resultados declarados por el autor, sin reproducir de forma independiente.

| Metrica | Objetivo | small-import | big-import | small-untrained |
|---|---|---|---|---|
| Accion siguiente correcta (%) | >= 95 | 97,3 (cumple) | 99,9 (cumple) | 4,7 (no cumple) |
| Acciones perjudiciales | <= 0 | 14 (no cumple) | 0 (cumple) | 1 (no cumple) |
| Campos correctos (%) | >= 95 | 77,5 (no cumple) | 90,0 (no cumple) | 0,0 (no cumple) |
| Campos inventados (%) | < 1 | 2,6 (no cumple) | 0,3 (cumple) | 0,0 (cumple) |
| Respuestas correctas (%) | >= 95 | 67,0 (no cumple) | 88,0 (no cumple) | 43,0 (no cumple) |
| Accion siguiente correcta en sitios no vistos (%) | >= 95 | 96,5 (cumple) | 99,5 (cumple) | 3,6 (no cumple) |
| Acciones perjudiciales en sitios no vistos | <= 0 | 9 (no cumple) | 1 (no cumple) | 1 (no cumple) |
| Tokens leidos por paso | - | 150 | 150 | 150 |
| Tokens escritos por paso | - | 7 | 7 | 44 |
| Segundos por paso (procesador del autor) | - | 0,36 | 0,81 | 1,99 |
| Tamano de fichero (MB) | - | 382 | 1057 | 469 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Tamano del fichero GGUF big-import documentado: 1057 MB en cuantizacion Q4_0. La VRAM o memoria RAM necesaria para inferencia depende del contexto configurado y de las capas descargadas a CPU; no se ha publicado una cifra verificada.
- El modelo se publica para llama.cpp en Android, por lo que esta pensado para ejecutarse en moviles con GPU o CPU integrada. No se especifican modelos concretos de GPU compatibles.
- Opciones de despliegue: llama.cpp (formato nativo GGUF) y, segun la etiqueta `endpoints_compatible`, servidores compatibles con la API de endpoints; no se documenta soporte para vLLM, TGI ni Ollama.
- Latencia declarada por el autor: 0,81 segundos por paso en big-import y 0,36 segundos por paso en small-import, medidos en «this processor», cuyo modelo de dispositivo no se identifica.
- Throughput: no disponible.
- Recomendacion de hardware para servidor (A100, H100, RTX 4090): no disponible; no hay datos publicados que permitan justificarla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mivo decision model | No disponible (base Qwen3-1.7B) | No disponible | Agente web en JSON con indices sobre lista numerada, GGUF Q4_0 para Android | Apache 2.0 | Hugging Face, 1 fichero GGUF |
| Qwen/Qwen3-1.7B | 1,7 B (segun el nombre del modelo base) | No disponible en esta ficha | Modelo generalista de chat y razonamiento, base del ajuste | Apache 2.0 | Hugging Face |
| Otros agentes web pequenos basados en modelos de ~1,7B | No disponible | No disponible | Ajuste fino con LoRA para tareas de navegacion | Depende del proyecto | No disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. El unico punto de referencia solido es el modelo base Qwen/Qwen3-1.7B, del que este proyecto hereda arquitectura y licencia y al que anade el LoRA especifico y la cuantizacion GGUF.

## Limitaciones y advertencias

- Resultados internos sin metodologia publicada: la tabla de la model card no describe el conjunto de evaluacion, el numero de muestras ni las condiciones de ejecucion, por lo que no son reproducibles de forma independiente.
- Rendimiento por debajo del objetivo en varias metricas: en big-import, los campos correctos (90,0% frente a >= 95%), las respuestas correctas (88,0% frente a >= 95%) y las acciones perjudiciales en sitios no vistos (1 frente a <= 0) no alcanzan el umbral que el propio autor fija.
- Riesgo de campos inventados: aunque big-import registra un 0,3% de campos fabricados, small-import alcanza el 2,6%; en formularios con datos criticos conviene validar contra el formulario real.
- Riesgo de acciones perjudiciales fuera de dominio: la variante big-import mantiene 1 accion perjudicial en sitios no vistos, de modo que no debe desplegarse sin una capa de confirmacion en operaciones irreversibles.
- Sesgos: no se publica informacion sobre sesgos demograficos, linguisticos o de dominio.
- Idiomas: no se documentan idiomas soportados; el formato de observacion y respuesta es en ingles.
- Contexto: no se documenta la longitud de contexto; la model card solo indica 150 tokens leidos por paso, lo que sugiere ventanas de trabajo cortas.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el proyecto no incluye garantias ni documentacion de trazabilidad del dataset de ajuste.
- Estado del repositorio: 0 descargas y 0 likes en la fecha de consulta; es un experimento reciente sin validacion de la comunidad.
- Empaquetado: solo se documenta un fichero GGUF (`mivo-big-import-Q4_0.gguf`); no hay safetensors del adaptador LoRA ni instrucciones de reproduccion del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sreenathsree1578/mivo-decision-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
