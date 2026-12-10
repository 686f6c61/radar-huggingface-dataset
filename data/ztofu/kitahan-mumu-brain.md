# zTofu/kitahan-mumu-brain

## Resumen

Kitahan Mumu brain es una copia sin modificaciones del fichero `gemma3-1b-it-int4.task` publicado originalmente en el repositorio litert-community/Gemma3-1B-IT. No se trata, por tanto, de un modelo entrenado o afinado por el autor (zTofu), sino de una redistribucion del artefacto cuantizado a int4 de Gemma 3 1B IT de Google, empaquetado en formato LiteRT (antiguo TensorFlow Lite) para su ejecucion en dispositivo. El autor lo emplea dentro de la aplicacion Kitahan.

El modelo subyacente es Gemma 3 1B Instruction Tuned, un transformer decoder-only de aproximadamente 1.000 millones de parametros disenado por Google DeepMind para tareas de generacion de texto y conversacion en entornos con recursos limitados. Su relevancia radica en que es una de las variantes mas pequenas de la familia Gemma 3 y en que el formato `.task` con cuantizacion int4 permite desplegarlo en moviles, navegadores y dispositivos de borde sin GPU dedicada.

El repositorio tiene un tamano de 0,6 GB y no registra descargas ni interacciones en el momento de la consulta. La model card es minima y no documenta datos de entrenamiento, evaluacion ni idiomas soportados mas alla de lo que hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), segun el modelo base |
| Parametros totales | aproximadamente 1.000 millones (Gemma 3 1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 (fichero `gemma3-1b-it-int4.task`) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT `.task` (TensorFlow Lite) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente a Gemma 3 1B Instruction Tuned de Google DeepMind: un transformer decoder-only con atencion por multi-query y normalizacion RMSNorm, afinado con instrucciones. El autor no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO u otras); todos esos datos deben consultarse en la documentacion oficial de Gemma 3.

La unica transformacion aplicada es la conversion al formato LiteRT con cuantizacion de pesos a int4, realizada por el equipo litert-community. Esta conversion no modifica la arquitectura ni los pesos en coma flotante de origen mas alla de la perdida inherente a la cuantizacion. No se documenta ninguna innovacion tecnica adicional en este repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruccion, heredadas de Gemma 3 1B IT.
- Razonamiento basico y respuesta a preguntas.
- Generacion de codigo sencillo, limitada por el tamano del modelo.
- Capacidades multilingues: el modelo base Gemma 3 es multilingue, aunque este repositorio no especifica la lista concreta de idiomas.
- Ejecucion en dispositivo (on-device) mediante el runtime LiteRT, sin necesidad de servidor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no documentadas.
- Vision, audio o modo thinking: no disponibles en la informacion proporcionada para esta variante.

## Casos de uso

- Aplicaciones moviles con asistente conversacional offline: el formato `.task` int4 y el tamano de 1B permiten ejecutar el modelo en un telefono sin conexion, gestionando dialogos basicos con baja latencia.
- Funciones de autocompletado o sugerencia de texto en editores: el modelo puede generar continuaciones cortas localmente, evitando enviar datos del usuario a un servidor.
- Clasificacion y extraccion de informacion en el borde: con prompts adecuados, sirve para etiquetar texto, extraer entidades o resumir notas breves dentro de una app.
- Prototipado rapido de asistentes embebidos: util para validar flujos de conversacion en dispositivos antes de migrar a modelos mayores.
- Filtrado y moderacion local de contenido: puede preclasificar mensajes en el propio dispositivo como primera capa de un sistema de moderacion.
- Educacion y demos de IA en navegador: al ejecutarse con LiteRT, permite desplegar demos interactivas sin backend, util para talleres y pruebas de concepto.
- Uso como base para experimentos de cuantizacion o empaquetado: sirve como referencia de como se distribuye un modelo Gemma 3 en formato LiteRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion, y el autor no aporta comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual, ya que el artefacto esta pensado para ejecucion en CPU/GPU integrada mediante LiteRT; el fichero ocupa aproximadamente 0,6 GB en disco.
- GPU recomendadas: no requiere GPU dedicada; esta disenado para aceleracion en dispositivo (CPU, GPU movil o NPU compatible con LiteRT).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1-2 GB de memoria libre si se ejecuta mediante un runtime compatible, aunque el formato `.task` esta orientado a dispositivos moviles y de borde.
- Opciones de despliegue: LiteRT (TensorFlow Lite), Google AI Edge, y conversiones a otros runtimes no documentadas en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kitahan Mumu brain (este repo) | ~1B | no disponible | Gemma Terms of Use | LiteRT `.task` int4 | Hugging Face |
| Gemma 3 1B IT (original) | ~1B | no disponible en esta ficha | Gemma Terms of Use | safetensors | Hugging Face, Google AI |
| litert-community/Gemma3-1B-IT | ~1B | no disponible | Gemma Terms of Use | LiteRT `.task` int4 | Hugging Face |

La unica diferencia relevante frente al repositorio de litert-community es que este es una copia identica alojada por otro usuario; no aporta mejoras, ajustes ni cambios de licencia.

## Limitaciones y advertencias

- No es un modelo afinado: es una copia literal del artefacto de litert-community, por lo que no incorpora ninguna mejora especifica para la aplicacion Kitahan.
- Alucinacion: como todo modelo de 1B, la tasa de respuestas incorrectas o inventadas es elevada en tareas de conocimiento factual.
- Sesgos: hereda los sesgos del modelo base Gemma 3, no documentados en este repositorio.
- Contexto e idiomas: la longitud de contexto y la lista de idiomas no estan especificadas en la informacion disponible.
- Licencia: el uso esta sujeto a los Gemma Terms of Use, que imponen restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de integrarlo en produccion.
- Formato: el fichero `.task` no es directamente compatible con vLLM, llama.cpp u Ollama; requiere el runtime LiteRT o una conversion previa.
- Mantenimiento: el repositorio no tiene descargas ni actividad, por lo que no hay garantia de soporte ni actualizaciones.
- Fecha de creacion: la metadata indica 2026-12-10, lo que puede deberse a un error de fecha del autor; conviene verificar la procedencia del fichero antes de usarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zTofu/kitahan-mumu-brain
- Repositorio del modelo base: https://huggingface.co/litert-community/Gemma3-1B-IT
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
