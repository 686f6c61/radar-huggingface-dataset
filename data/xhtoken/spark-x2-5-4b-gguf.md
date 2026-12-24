# XHToken/Spark-X2.5-4B-GGUF

## Resumen

Spark-X2.5-4B-GGUF es la distribucion en formato GGUF del modelo Spark-X2.5-4B, desarrollado por XHToken. Se trata de un modelo de lenguaje compacto de proposito general orientado a conversacion, redaccion, traduccion, razonamiento, generacion de codigo, uso de herramientas (tool calling) y flujos agente. Su relevancia actual radica en que combina una arquitectura de atencion hibrida con una ventana de contexto nativa de hasta 1M de tokens en un tamano de 4.112.079.360 parametros totales, lo que lo hace desplegable en hardware de consumo mediante llama.cpp, Ollama, LM Studio y Unsloth Studio.

Esta ficha cubre la variante GGUF publicada el 28 de agosto de 2026 y actualizada el 23 de diciembre de 2026, con 337.663 descargas y 292 likes en el Hub. El repositorio ocupa 15,2 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribucion adicionales mas alla de las propias del licenciante.

Para los detalles de arquitectura, metodos de entrenamiento, resultados de benchmarks, fine-tuning y citacion, la model card remite al repositorio del modelo base sin cuantizar, XHToken/Spark-X2.5-4B. La informacion disponible en esta pagina es la relativa a la distribucion GGUF, los requisitos de runtime y los derivados comunitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (hibrido atencion y atencion lineal, segun la model card) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M de tokens (contexto nativo) |
| Tipos de cuantizacion | No disponible en detalle; distribucion en GGUF con multiples cuantizaciones dentro del repo de 15,2 GB |
| Idiomas soportados | Ingles y chino segun metadatos Hub; la model card afirma cobertura de mas de 200 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, Unsloth Studio) |

## Arquitectura y entrenamiento

Spark-X2.5 utiliza una arquitectura de atencion hibrida, segun la descripcion de la model card, con una longitud de contexto nativa de hasta 1M de tokens. El modelo base tiene 4.112.079.360 parametros totales. La model card no detalla el numero de capas, la dimension del modelo, el tipo de atencion lineal empleado ni si se trata de un diseno que alterna capas de atencion completa con capas de atencion lineal.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite al repositorio del modelo base XHToken/Spark-X2.5-4B para esos detalles. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa. La model card si menciona un modo de razonamiento (thinking) y presupuestos de salida y de contexto largo, documentados en el archivo FAQ.md del repositorio.

## Capacidades

- Generacion de texto conversacional y escritura.
- Traduccion y cobertura multilingue: la model card declara mas de 200 idiomas, aunque los metadatos del Hub solo registran ingles y chino.
- Razonamiento, incluyendo modo de razonamiento (thinking) segun la FAQ del repositorio.
- Generacion de codigo.
- Uso de herramientas (tool calling) y workflows agente.
- Contexto largo: ventana nativa de hasta 1M de tokens, con guias para presupuestos de salida y contexto largo en FAQ.md.
- Compatibilidad con endpoints: el tag endpoints_compatible indica integracion con la API de inferencia de Hugging Face.
- API compatible con OpenAI mediante `llama serve`.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a los hasta 1M de tokens de contexto nativo, manteniendo coherencia en hilos largos sin truncar conversaciones previas.
- Asistencia de codigo en local: con 4,1B de parametros y cuantizacion GGUF puede ejecutarse en portatiles o estaciones de trabajo con GPU de consumo, sirviendo de copiloto de codigo sin dependencia de la nube.
- Traduccion multilingue en pipelines de contenido: la declaracion de cobertura de mas de 200 idiomas permite traducir documentacion, tickets o articulos en lote mediante la API compatible con OpenAI de llama.cpp.
- Orquestacion de agentes con tool calling: el soporte de uso de herramientas y flujos agente permite construir asistentes que invocan APIs externas, ejecutan busquedas o consultan bases de datos en varios pasos.
- Procesado de documentos extensos: con contexto de hasta 1M de tokens se pueden resumir, extraer informacion o responder preguntas sobre contratos, informes o codigos fuente de gran tamano en una sola pasada.
- Despliegue en dispositivos de borde o moviles: los tags pocketpal-ai, Ollama y LM Studio indican orientacion a entornos locales y moviles, util para asistentes offline con requisitos de privacidad.
- Razonamiento sobre datos estructurados: el modo de razonamiento documentado permite tareas de analisis paso a paso, como clasificacion compleja o resolucion de problemas matematicos basicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del modelo base XHToken/Spark-X2.5-4B para los resultados de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de 4,1B de parametros, la huella depende de la cuantizacion elegida; el repositorio GGUF ocupa 15,2 GB en total, lo que indica la presencia de varias cuantizaciones de distinto tamano.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Ejecucion en GPU de consumo: los tags llama.cpp, Ollama, LM Studio y pocketpal-ai apuntan a despliegue en hardware de consumo y movil, aunque no se especifican modelos concretos de GPU.
- Opciones de despliegue: llama.cpp (requiere `b10828` o posterior para soporte nativo `spark2_5`), Ollama (`v0.34.1` o posterior), LM Studio (runtime `2.34.0` o posterior) y Unsloth Studio (ultima version).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: no se cuantifica; como modelo generativo de 4,1B de parametros debe validarse la salida en aplicaciones criticas.
- Cobertura de idiomas: existe una discrepancia entre los metadatos del Hub (ingles y chino) y la model card (mas de 200 idiomas); conviene verificar el rendimiento real en el idioma objetivo antes de produccion.
- La model card advierte de que el soporte nativo de `spark2_5` requiere versiones minimas de runtime: llama.cpp `b10828`, Ollama `v0.34.1` y LM Studio `2.34.0`; versiones anteriores no funcionaran correctamente.
- Los derivados comunitarios (Sharp-Spark-X2.5-4B-GGUF y Terminus 1) estan mantenidos por terceros y pueden modificar la plantilla de chat, la cuantizacion o la licencia; deben revisarse antes de desplegar.
- Licencia Apache 2.0: permite uso comercial, pero se deben cumplir los terminos de la licencia, incluida la conservacion de avisos de copyright y la atribucion.
- Presupuestos de contexto y salida: la model card remite a FAQ.md para gestionar correctamente los presupuestos de thinking y contexto largo; no respetarlos puede degradar la calidad de la salida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/XHToken/Spark-X2.5-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- FAQ del repositorio: https://huggingface.co/XHToken/Spark-X2.5-4B-GGUF/blob/main/FAQ.md
- llama.cpp (requiere `b10828` o posterior): https://github.com/ggml-org/llama.cpp/
- Ollama (requiere `v0.34.1` o posterior): https://ollama.com/download y https://github.com/ollama/ollama/releases
- Modelo en Ollama: https://ollama.com/SparkLLM/Spark-X2.5-4B
- LM Studio: https://lmstudio.ai/download
- Unsloth Studio: https://unsloth.ai/
- Derivado comunitario Sharp-Spark-X2.5-4B-GGUF: https://huggingface.co/peculiar-ragdoll/Sharp-Spark-X2.5-4B-GGUF
- Notas del derivado Sharp-Spark: https://huggingface.co/peculiar-ragdoll/Sharp-Spark-X2.5-4B-GGUF/blob/7ffdc99a8aeb8575362b7f5e4fc6c4637d4f1661/README.md
- Derivado comunitario Terminus 1: https://huggingface.co/compactintelligence-ai/Terminus-1
- Modelo GGUF 1.7B (referencia de Terminus 1): https://huggingface.co/XHToken/Spark-X2.5-1.7B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
