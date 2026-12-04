# pranil00/ONIX-DeepSeek-R1-Distill-Qwen-14B-GGUF

## Resumen

ONIX-DeepSeek-R1-Distill-Qwen-14B-GGUF es una cuantizacion en formato GGUF (concretamente Q4_K_M) del modelo DeepSeek-R1-Distill-Qwen-14B, publicado por el usuario pranil00 bajo el sello de la comunidad ONIX. No se trata de un modelo original, sino de una conversion de pesos del destilado de DeepSeek-R1 sobre la base de Qwen2.5-14B, empaquetada para su uso en entornos de inferencia local como llama.cpp u Ollama. El objetivo es ofrecer los pesos del modelo en un tamano manejable (unos 8,37 GB) para equipos con recursos limitados.

El modelo subyacente es un transformer denso de aproximadamente 14.770 millones de parametros, destilado por DeepSeek a partir de su modelo de razonamiento R1. Al estar basado en Qwen2.5, hereda las capacidades generales de esa familia (generacion de texto, codigo, matematicas y razonamiento multi-paso), con el sesgo hacia el razonamiento explicito que caracteriza a los destilados de R1. La cuantizacion Q4_K_M reduce el peso a menos de la mitad del original en BF16, a costa de una perdida de precision que el autor declara verificada mediante llama.cpp.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de 14B en hardware de consumo. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque conviene revisar las condiciones del destilado original. No obstante, la informacion publicada por el autor es muy escasa: no hay datos de benchmarks, ni de idiomas soportados, ni de proceso de cuantizacion mas alla de la mencion a Metal en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (destilado de DeepSeek-R1 sobre base Qwen2.5-14B) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base DeepSeek-R1-Distill-Qwen-14B: un transformer denso de 14.770 millones de parametros construido sobre Qwen2.5-14B y afinado mediante destilacion a partir de las trazas de razonamiento generadas por DeepSeek-R1. El proceso de destilacion entrena al modelo para producir cadenas de razonamiento extensas antes de emitir la respuesta final, usando etiquetas think para delimitar el bloque de pensamiento. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre la composicion del dataset en la informacion proporcionada.

La contribucion de este repositorio concreto es la conversion a GGUF con cuantizacion Q4_K_M, realizada segun el autor en Apple Silicon con Metal y verificada mediante llama.cpp. El resultado son 8,37 GB de pesos funcionales. No se documentan innovaciones tecnicas adicionales ni ajustes posteriores al destilado original.

## Capacidades

- Generacion de texto conversacional y de respuesta a instrucciones, heredadas de Qwen2.5-14B.
- Razonamiento explicito multi-paso mediante cadenas de pensamiento delimitadas por etiquetas think, caracteristica de los destilados de R1.
- Resolucion de problemas matematicos y de logica, gracias al entrenamiento de destilacion sobre trazas de R1.
- Generacion y comprension de codigo, capacidad nativa de la familia Qwen2.5.
- Soporte de conversaciones multi-turno en formato chat (el repo se etiqueta como conversational).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere uso mediante APIs de inferencia.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling y function calling: no documentado en la model card; no disponible.

## Casos de uso

- Razonamiento asistido en local: el modelo puede resolver problemas de logica o matematicas mostrando su cadena de pensamiento, util para entornos sin conexion o con requisitos de privacidad, gracias a que los pesos Q4_K_M caben en equipos de consumo.
- Generacion de codigo en estaciones de trabajo: al heredar la base Qwen2.5-14B, puede completar funciones, explicar fragmentos y sugerir refactorizaciones ejecutandose via llama.cpp u Ollama sin depender de la nube.
- Prototipado rapido de asistentes conversacionales: la etiqueta conversational y el formato GGUF permiten desplegar un chatbot multi-turno con Ollama en pocos minutos para validar flujos de producto.
- Educacion y tutoria: el modo de razonamiento explicito hace que el modelo muestre los pasos intermedios, lo que resulta util para explicar soluciones paso a paso a estudiantes.
- Analisis de documentos con contexto moderado: para tareas de resumen o extraccion sobre textos de longitud media, siempre que se confirme la ventana de contexto real del modelo base (no documentada aqui).
- Evaluacion de modelos de razonamiento en investigacion: investigadores pueden comparar el comportamiento del destilado cuantizado frente al original en BF16 para medir el impacto de Q4_K_M en tareas de razonamiento.
- Despliegue en hardware Apple Silicon: el autor indica que la cuantizacion se realizo con Metal, lo que sugiere un flujo probado en Macs con GPU integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con el modelo original sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,5-10 GB en Q4_K_M (pesos de 8,37 GB mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080 (16 GB), A100 o H100 para despliegues de mayor throughput; tambien funciona en GPUs de 12 GB con contextos reducidos.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM; en 8 GB requeriria offloading parcial a CPU.
- Apple Silicon: viable en Macs con 16 GB o mas de memoria unificada, dado que el autor cuantizo en Metal.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (ollama run), y potencialmente otros runners compatibles con GGUF como LM Studio o text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ONIX-DeepSeek-R1-Distill-Qwen-14B-GGUF (este) | 14,77B | no disponible | GGUF Q4_K_M | Apache 2.0 | Cuantizacion comunitaria, 437 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14,77B | no disponible | safetensors | Apache 2.0 | Modelo original en precision completa; mayor calidad, mayor VRAM |
| Qwen2.5-14B-Instruct | 14,77B | 32.768 tokens (segun Qwen) | safetensors, GGUF | Apache 2.0 | Base del destilado; sin modo de razonamiento explicito |
| DeepSeek-R1-Distill-Llama-8B | 8,03B | no disponible | safetensors, GGUF | Licencia Llama | Alternativa mas ligera para hardware modesto |

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original en BF16; puede degradar tareas de razonamiento largo o matematicas complejas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo de razonamiento explicito no elimina respuestas incorrectas y puede alargar las respuestas con cadenas de pensamiento erroneas.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- No hay informacion sobre idiomas soportados; el rendimiento en castellano no esta verificado.
- La longitud de contexto no esta indicada; no debe asumirse el contexto de Qwen2.5 sin verificacion.
- El repositorio tiene 0 likes y 437 descargas, con publicacion reciente (noviembre de 2026); la trazabilidad y el mantenimiento por parte del autor no estan garantizados.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base y del destilado original antes de uso comercial.
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-DeepSeek-R1-Distill-Qwen-14B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Repositorio de DeepSeek-R1 (modelo original): https://huggingface.co/deepseek-ai/DeepSeek-R1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
