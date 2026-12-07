# Wolkyen/Pluto-0.5

## Resumen

Pluto 0.5 es un modelo de lenguaje de 350 millones de parametros desarrollado por Wolkyen, ajustado para seguir instrucciones y publicado con pesos abiertos bajo licencia Apache 2.0. Se presenta como el primer miembro de la familia Pluto y como la base sobre la que el autor planea construir generaciones posteriores de mayor tamano. Su propuesta de valor es la eficiencia: un modelo conversacional pensado para inferencia rapida en hardware muy limitado, incluidos dispositivos de placa unica como Raspberry Pi.

El modelo se distribuye en formato GGUF (el repositorio ocupa aproximadamente 0,2 GB), lo que facilita su despliegue con llama.cpp y herramientas compatibles. Esta etiquetado como `instruct`, `conversational` y `small-language-model`, y declara soporte unicamente para ingles.

La relevancia de Pluto 0.5 es acotada: compite en la franja de modelos por debajo de 500 millones de parametros, un segmento donde abundan alternativas consolidadas (Qwen2.5-0.5B, SmolLM2-360M, Gemma-2-270M). No se han publicado especificaciones detalladas de arquitectura, datos de entrenamiento ni resultados de benchmarks en la informacion disponible, por lo que su evaluacion practica exige pruebas directas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de lenguaje, inferido por la pipeline `text-generation`) |
| Parametros totales | 350 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en GGUF; niveles concretos no especificados) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna (numero de capas, dimension del modelo, tipo de atencion, tokenizador) ni sobre el proceso de entrenamiento: numero de tokens, composicion del corpus, tecnicas de alineacion (SFT, RLHF, DPO) o datos de ajuste por instrucciones. La model card unicamente indica que se trata de un modelo ajustado para instrucciones y orientado a eficiencia en inferencia.

Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, destilacion desde un modelo mayor, etc.). Cualquier afirmacion sobre estos puntos requeriria consultar al autor o inspeccionar los metadatos del GGUF.

## Capacidades

- Generacion de texto conversacional en ingles con ajuste por instrucciones.
- Seguimiento de instrucciones en lenguaje natural de complejidad baja o media, coherente con su tamano.
- Inferencia de baja latencia en CPU y dispositivos de recursos limitados.
- Despliegue local sin dependencia de servicios en la nube.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades multimodales (vision, audio).
- Multilingue: limitado a ingles segun los metadatos del modelo.

## Casos de uso

- Asistentes conversacionales embebidos: el modelo puede gestionar dialogos simples en ingles dentro de aplicaciones de escritorio o moviles, ejecutandose en local con llama.cpp y sin coste de API.
- Prototipado rapido de interfaces de chat: util para validar productos conversacionales antes de migrar a modelos mayores, gracias a su tamano reducido y a la licencia Apache 2.0.
- Despliegue en dispositivos edge: adecuado para Raspberry Pi u otros equipos con poca memoria, donde un modelo de 350M en GGUF cabe holgadamente y permite respuestas interactivas.
- Generacion de texto auxiliar: resumenes cortos, reescritura de frases o clasificacion ligera de texto en ingles dentro de pipelines que no requieren alta precision.
- Educacion y experimentacion: sirve como modelo de referencia para estudiar ajuste por instrucciones y tecnicas de cuantizacion en un tamano manejable.
- Filtrado y preprocesado de datos: tareas de etiquetado o normalizacion de texto a gran escala donde el coste por token es determinante y la precision exigida es moderada.
- Base para fine-tuning: al ser Apache 2.0 y pequeno, es un punto de partida economico para adaptar el modelo a dominios concretos con recursos de GPU modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos, pese a mencionar de forma generica que compite con los mejores modelos por debajo de 500M de parametros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Por tamano, un modelo de 350M en cuantizacion de 4 bits ocupa en torno a 0,2-0,3 GB de pesos; en FP16 rondaria los 0,7 GB. Estas cifras son estimaciones por parametros, no datos del autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con holgura; tambien cabe en GPUs integradas y en CPU.
- Consumer GPU: si, cabe en practicamente cualquier GPU consumer e incluso en placas como Raspberry Pi segun la model card.
- Opciones de despliegue: llama.cpp y herramientas basadas en GGUF (Ollama, LM Studio, llama-cpp-python). No se confirma soporte de vLLM o TGI, que requieren pesos en safetensors no incluidos en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pluto 0.5 | 350M | no disponible | Apache 2.0 | GGUF en Hugging Face | Ajustado a instrucciones, solo ingles |
| Qwen2.5-0.5B-Instruct | 500M | 32K (segun documentacion del modelo) | Apache 2.0 | safetensors, GGUF | Multilingue, ampliamente evaluado |
| SmolLM2-360M-Instruct | 360M | 8K (segun documentacion del modelo) | Apache 2.0 | safetensors, GGUF | Entrenado sobre corpus publico documentado |
| Gemma-2-270M | 270M | no disponible en esta ficha | Gemma license | safetensors, GGUF | Requiere aceptar terminos de uso |

Los datos de contexto y licencia de los modelos comparados provienen de su documentacion publica; los benchmarks de Pluto 0.5 no estan disponibles para una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Con 350M de parametros, la capacidad de razonamiento, matematicas y codigo es limitada en comparacion con modelos de mayor escala.
- Riesgo elevado de alucinacion en preguntas factuales; no debe usarse como fuente de verdad sin verificacion.
- No se documentan sesgos; al no publicarse la composicion del dataset, no es posible evaluar sesgos de entrenamiento.
- No se documenta longitud de contexto, lo que impide planificar casos de uso con entradas largas.
- No se confirma soporte de tool calling, agentes ni modos de razonamiento; no asumir estas capacidades en produccion.
- La licencia Apache 2.0 permite uso comercial, modificacion y redistribucion, pero no exime de responsabilidad sobre el contenido generado.
- El modelo tiene muy poca traccion (17 descargas, 1 like en el momento de la consulta) y documentacion minima; conviene validarlo con pruebas propias antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Wolkyen/Pluto-0.5
- Web del autor: https://wolkyen.grok.me
