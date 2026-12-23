# SoonPing/trav-planner

## Resumen

Trav planner es un ajuste fino (fine-tuning) de Qwen/Qwen3-0.6B, un modelo de 596 millones de parametros, publicado por el usuario SoonPing bajo licencia Apache 2.0. El modelo esta especializado en tres tareas concretas dentro de una aplicacion web de viajes denominada Trav: planificar un dia a partir de una lista de lugares proporcionada, interpretar una peticion de viaje escrita en texto libre y responder preguntas basandose exclusivamente en un texto de guia suministrado.

La relevancia de este modelo radica en su enfoque: no pretende ser un asistente generalista, sino un componente pequeno y ejecutable en el navegador mediante llama.cpp o wllama. El archivo `trav.gguf` ocupa aproximadamente 397 MB en cuantizacion Q4_K_M, lo que permite inferencia local en hardware modesto con una ventana de contexto y unos requisitos de memoria muy reducidos.

El modelo se entrena con 48.000 ejemplos generados por reglas a partir de volcados de Wikivoyage (1 de diciembre de 2026), con contenido de sus contribuidores bajo CC BY-SA 4.0. Su utilidad principal es servir como motor de planificacion y respuesta anclada a datos dentro de una aplicacion de viajes, con la garantia de que admite cuando la guia no contiene la respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo `trav.gguf`, ~397 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-0.6B, un modelo denso de 596 millones de parametros. El ajuste fino se realizo sobre 48.000 ejemplos construidos mediante reglas a partir del volcado de Wikivoyage del 1 de diciembre de 2026, con contenido de los contribuidores de Wikivoyage bajo licencia CC BY-SA 4.0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

La especializacion se orienta a tres tareas: generar planes diarios en JSON valido a partir de una lista de lugares suministrada, extraer los campos de una peticion de viaje (destino, dias, mes, presupuesto, ritmo e intereses) y responder preguntas usando solo el texto de guia proporcionado. La evaluacion publicada por el autor mide la conformidad estructural de las respuestas y la fidelidad a la guia, no la calidad subjetiva de los planes.

## Capacidades

- Generacion de planes diarios en JSON valido con al menos dos lugares distintos de la lista suministrada, franjas horarias conocidas y motivos breves.
- Interpretacion de peticiones de viaje en texto libre: extrae destino, numero de dias, mes, presupuesto, ritmo e intereses.
- Respuesta a preguntas anclada a un texto de guia proporcionado, con capacidad de admitir explicitamente cuando la guia no contiene la respuesta.
- Generacion de texto conversacional en ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Planificacion diaria de itinerarios dentro de una aplicacion web: el modelo recibe una lista de lugares y devuelve un plan en JSON valido que la interfaz puede renderizar directamente, gracias a la tasa del 99,5 % de planes utilizables medida por el autor.
- Extraccion de parametros de una peticion de viaje: a partir de una frase como "cinco dias en Roma en mayo con presupuesto medio", el modelo devuelve los campos estructurados con un 96,5 % de acierto completo segun la evaluacion publicada.
- Asistente de preguntas y respuestas sobre guias de viaje: el modelo responde usando unicamente el texto de guia suministrado, con un 100 % de acierto al admitir cuando la guia no contiene la respuesta, lo que reduce el riesgo de inventar datos.
- Ejecucion local en el navegador: con el archivo GGUF Q4_K_M de ~397 MB, la aplicacion puede ejecutar el modelo con wllama sin depender de una API externa, util para demos y entornos con conectividad limitada.
- Prototipado de asistentes de viaje en entornos de desarrollo: al ser un modelo de 0,6B en GGUF, puede integrarse en pipelines de prueba con llama.cpp para validar flujos de planificacion antes de escalar a modelos mayores.
- Filtrado y normalizacion de consultas de viaje: el modelo puede clasificar y estructurar solicitudes de usuarios en un backend ligero antes de pasarlas a un motor de busqueda o reserva.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre los pesos de `trav.gguf` con 200 ejemplos de cada tarea, procedentes de lugares no usados en entrenamiento:

| Metrica | Resultado | Que mide |
|---|---|---|
| Planes utilizables por la aplicacion | 99,5 % | La respuesta es JSON valido con al menos dos lugares distintos suministrados, franjas horarias conocidas y motivos breves. No mide la calidad del plan ni de la redaccion. |
| Peticiones comprendidas completamente | 96,5 % | Destino, dias, mes, presupuesto, ritmo e intereses coinciden con los valores esperados. |
| Respuestas identicas a la guia | 71 % | La respuesta coincide palabra por palabra con la esperada; una respuesta correcta con otras palabras cuenta como fallo. |
| Admite cuando la guia no lo dice | 100 % | Cuando el texto suministrado no contiene la respuesta, el modelo lo indica. |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 397 MB para el archivo GGUF Q4_K_M, mas la memoria necesaria para el contexto y el runtime (del orden de varios cientos de MB adicionales en funcion de la longitud de contexto).
- GPU recomendadas: no se especifican; por tamano, el modelo es ejecutable en CPU y en practicamente cualquier GPU consumer.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~1 GB de memoria libre; tambien en CPU.
- Opciones de despliegue: llama.cpp y wllama (ejecucion en navegador). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Trav planner (SoonPing/trav-planner) | 596 M | no disponible | Apache 2.0 | GGUF | Ajuste fino de Qwen3-0.6B para planificacion de viajes; solo ingles |
| Qwen/Qwen3-0.6B (modelo base) | 596 M | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista multilingue; sin especializacion en viajes |
| Alternativas de ~0,5-1B para tareas ancladas: no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Los motivos para visitar un lugar pueden ser genericos o quedar cortados.
- Puede cometer errores: el propio autor recomienda verificar precios, horarios de apertura y avisos de seguridad en otras fuentes.
- Requiere que se le proporcionen lugares reales y texto de guia; no es una fuente de datos de viaje por si mismo.
- La metrica del 71 % de respuestas identicas a la guia es estricta (coincidencia palabra por palabra), por lo que no debe interpretarse como una tasa de acierto semantico.
- La evaluacion publicada mide conformidad estructural y fidelidad a la guia, no la calidad de los planes generados.
- Licencia Apache 2.0: permite uso comercial, pero el contenido de entrenamiento derivado de Wikivoyage esta bajo CC BY-SA 4.0, lo que puede requerir atribucion y compartir-igual en los datos derivados.
- Riesgo de alucinacion en preguntas fuera del texto de guia suministrado, aunque la evaluacion reporta un 100 % de admision de ausencia de respuesta en los ejemplos probados.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar el uso con guias extensas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoonPing/trav-planner
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- wllama (runtime en navegador): https://github.com/ngxson/wllama
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Wikivoyage: https://en.wikivoyage.org
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
