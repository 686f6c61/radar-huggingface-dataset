# sbdhkfl/agentic-qwen-tiny

## Resumen

Agentic Qwen Tiny es un adaptador LoRA (PEFT) publicado por el usuario sbdhkfl que se monta sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, de 0,5 mil millones de parametros, para especializarlo en el uso de herramientas (tool calling) en trayectorias agenticas. Forma parte del proyecto Laptop AI Suite, una coleccion de diez modelos diminutos entrenados integramente en un portatil con un Intel i7-1260P, 16 GB de RAM y sin GPU CUDA, lo que explica su enfoque en eficiencia en CPU.

El problema que aborda es el de disponer de un modelo capaz de emitir llamadas a herramientas con un formato estructurado en hardware muy limitado. El adaptador se entreno exclusivamente sobre trayectorias sinteticas de agente (listar, leer, escribir, editar, grep y shell, con recuperacion de errores) y su proposito declarado es ser un "cebo de comportamiento" (behaviour primer), no un runtime de agente completo.

Es relevante ahora por su caracter demostrativo y reproducible, no por sus resultados: se publican las metricas exactas del entrenamiento (32 pasos, 40 filas, perdida final 0,8743) y el codigo en un repositorio publico. Su utilidad practica consiste en servir de plantilla para experimentos de fine-tuning de bajo coste en CPU sobre un modelo base pequeno y de licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA (PEFT) sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 0,5 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base soporta cuantizacion GGUF/AWQ/INT8 segun su propia ficha) |
| Idiomas soportados | No disponibles (heredados del modelo base, la ficha no los declara) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

Datos adicionales del entrenamiento registrados en la model card:

| Parametro de entrenamiento | Valor |
|---|---|
| Rango LoRA | 16 |
| Parametros entrenables | 8.798.208 |
| Pasos | 32 |
| Tasa de aprendizaje | 0,0005 |
| Filas de entrenamiento | 40 |
| Perdida final | 0,8743 |
| Perdida media de los ultimos 8 pasos | 0,7201 |
| Tiempo de entrenamiento | 401,9 segundos (CPU) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con la libreria PEFT sobre Qwen/Qwen2.5-0.5B-Instruct. El modelo base es un transformer decoder-only denso de tipo Qwen2.5, especializado en instrucciones mediante ajuste supervisado en origen. El adaptador anade 8.798.208 parametros entrenables y se entreno durante 32 pasos con tasa de aprendizaje de 0,0005 sobre 40 filas de datos, todo en CPU con un Intel i7-1260P y 16 GB de RAM.

Los datos de entrenamiento son trayectorias sinteticas de uso de herramientas: operaciones de listado, lectura, escritura, edicion, busqueda con grep y ejecucion en shell, incluyendo ejemplos de recuperacion de errores y tareas de varios pasos. Se supervisan todos los turnos del asistente, incluidos los turnos que contienen llamadas a herramientas. El formato esperado de salida son etiquetas tool_call con un objeto JSON de nombre y argumentos, y la respuesta de la herramienta se reinyecta en el contexto envuelta en etiquetas tool_response.

No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el unico procedimiento registrado es el ajuste supervisado de las trayectorias con LoRA. La innovacion tecnica destacable no es el algoritmo sino la reproducibilidad: codigo de entrenamiento, generadores de datos, metricas y muestras de evaluacion estan publicados en el repositorio del autor.

## Capacidades

- Generacion de llamadas a herramientas en formato estructurado JSON dentro de etiquetas tool_call.
- Uso del esquema de herramientas de tipo sistema de ficheros: list_dir, read, write, edit, grep y shell.
- Encadenamiento de varios pasos con reinyeccion de respuestas de herramienta en etiquetas tool_response.
- Recuperacion basica de errores presente en las trayectorias de entrenamiento.
- Conversacion de texto heredada del modelo base Qwen2.5-0.5B-Instruct.
- Capacidad multilingue no verificada; depende del modelo base y la ficha no la declara.
- No dispone de vision, audio, modo de razonamiento dedicado ni otras capacidades multimodales documentadas.

## Casos de uso

- Prototipado de agentes de ficheros en local: el modelo emite llamadas list_dir y grep sobre rutas locales, lo que permite construir un bucle de agente minimo en un portatil sin GPU y validar el diseno de herramientas antes de escalar a modelos mayores.
- Pruebas de pipelines de function calling en CI: al ser un adaptador de 8,8 millones de parametros entrenables y ejecutable en CPU, se puede usar como caso de prueba rapido para verificar parsers de tool_call y el manejo de tool_response en integracion continua.
- Educacion y formacion en agentes: las muestras de evaluacion incluidas documentan prompt y respuesta esperada, lo que la convierte en un material didactico para explicar el ciclo de uso de herramientas en modelos pequenos.
- Base para investigacion de fine-tuning de bajo coste: el repositorio incluye generadores de datos y script de entrenamiento, de modo que se puede reproducir el experimento completo y sustituir las trayectorias por datos propios.
- Normalizacion de tareas de lectura de repositorios: tareas como "encuentra todos los TODO del codigo y resume donde estan" se cubren con una llamada grep seguida de una sintesis en texto, util como borrador en flujos de revision interna.
- Pruebas de cuantizacion y despliegue en CPU: sirve para medir latencia y consumo de memoria del stack PEFT/transformers en un hardware objetivo antes de decidir el modelo final de produccion.
- Demostracion de seguridad de formatos: permite evaluar esquemas de validacion de JSON de argumentos y limites de longitud de contexto con un modelo barato de ejecutar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye dos muestras de evaluacion cualitativas: una peticion de listar ficheros y leer el README, que produce una llamada list_dir con ruta ".", y una peticion de buscar comentarios TODO, que produce una llamada grep con patron y resumen, si bien el JSON de esa segunda muestra esta mal formado (la clave summary queda dentro del bloque de la llamada y el patron repetido no es una expresion regular valida).

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial. Con el modelo base de 0,5 mil millones de parametros, la inferencia en precision de 16 bits se situa aproximadamente entre 1 y 2 GB de memoria, y en cuantizacion de 4 bits del orden de 0,5 GB, calculo orientativo basado en el tamano del modelo base y no en mediciones publicadas.
- GPU recomendadas: el autor disena el modelo para ejecucion en CPU y declara compatibilidad con CPU; cualquier GPU consumer con 4 GB o mas de VRAM deberia ser suficiente, aunque la ficha no indica modelos concretos.
- Cabe en GPU consumer: si, previsiblemente en gamas como RTX 3060 o superiores, sin datos publicados de latencia.
- Opciones de despliegue: la model card muestra el uso con las librerias peft y transformers (AutoPeftModelForCausalLM y AutoTokenizer). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors del adaptador no es directamente cargable en llama.cpp sin fusionar y convertir el modelo base.
- Latencia y throughput: no disponibles. El unico dato de tiempo es el de entrenamiento, 401,9 segundos en 32 pasos sobre CPU Intel i7-1260P.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sbdhkfl/agentic-qwen-tiny | Adaptador de 8,8 M sobre base de 0,5 M | No disponible | LoRA para tool calling en CPU | Apache-2.0 | Hugging Face, repositorio GitHub |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5 mil millones | No disponible en esta ficha | Modelo base de proposito general y conversacional | Apache-2.0 | Hugging Face |
| Adaptadores LoRA pequenos de la misma suite | No disponible | No disponible | Otros modelos de la Laptop AI Suite | No disponible | Repositorio GitHub del autor |

La comparacion relevante es con su propio modelo base: el adaptador no supera en capacidad general a Qwen2.5-0.5B-Instruct, sino que impone un sesgo hacia el formato de llamada a herramientas con un coste de almacenamiento minimo. No se dispone de datos de rendimiento comparativos publicados que permitan cuantificar la mejora.

## Limitaciones y advertencias

- Escala de demostracion: 40 trayectorias sinteticas y 32 pasos de entrenamiento. El propio autor lo describe como un cebo de comportamiento y no como un agente completo.
- Riesgo alto de alucinacion en llamadas a herramientas: el modelo puede inventar nombres de herramientas, rutas o argumentos; es imprescindible validar el JSON y los parametros en el orquestador.
- Formato fragil: la segunda muestra de evaluacion publicada contiene JSON mal formado, lo que indica que los parsers deben estar preparados para reintentos.
- Sesgos: no se han evaluado; dependen del modelo base y de los datos sinteticos generados.
- Idiomas: no declarados en la ficha; no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles presente en las muestras.
- Licencia Apache-2.0: permite uso comercial, pero no elimina las obligaciones de atribucion ni las condiciones del modelo base Qwen2.5-0.5B-Instruct, tambien bajo Apache-2.0.
- Sin datos de descargas ni de adopcion en el momento de la consulta; no hay evidencia externa de estabilidad ni de soporte.
- La ficha indica que el repositorio ocupa 0,0 GB, coherente con un adaptador, pero conviene verificar la integridad de los ficheros antes de integrarlo en produccion.
- No apto para tareas de razonamiento complejo, matematicas avanzadas ni generacion de codigo extenso; el modelo base de 0,5 mil millones impone un techo muy bajo.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/sbdhkfl/agentic-qwen-tiny
- Repositorio del proyecto Laptop AI Suite: https://github.com/sbdhkfl/laptop-ai-suite
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
