# opirs/Margaux-Laptop-1.0-GGUF

## Resumen

Margaux Laptop 1.0 es un modelo de generacion de texto publicado por OPIRS (operado por SILPION LIMITED) y distribuido en formato GGUF. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B, desarrollado por el equipo Qwen de Alibaba Cloud. El modelo conserva la licencia Apache 2.0 del original y esta pensado para ejecucion local en equipos de consumo, de ahi la etiqueta "Laptop" en su nombre.

El modelo ha sido producido por un sistema de investigacion automatizado denominado Mother, que entrena nuevas versiones, las evalua frente a la version en uso y solo las publica cuando la mejora es estadisticamente significativa. Segun la model card, esta version (OPIRS run laptop 1.4) supero a su modelo base en una suite de 4.227 preguntas reservadas, con 432 aciertos ganados y 128 perdidos (p = 0.000), y obtuvo resultados mixtos en GSM8K (33 ganados, 35 perdidos).

Con 4.205.751.296 parametros totales (aproximadamente 4,2 mil millones) y un tamano de repositorio de 4,5 GB, el modelo se posiciona en la categoria de modelos pequenos orientados a inferencia local. La relevancia actual reside en su enfoque de validacion publica y trazable: OPIRS publica los resultados de todas las versiones, publicadas o no, en su sitio web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF a 8 bits (Q8_0); el nombre del archivo indica Q4_K_M pero es un error de etiquetado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Margaux-Laptop-1.0-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,2 mil millones de parametros. La model card no detalla la arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion, etc.), por lo que estos datos se consideran no disponibles.

El entrenamiento fue realizado por el sistema Mother de OPIRS partiendo de Qwen/Qwen3.5-4B. El metodo exacto de entrenamiento no se publica: la model card indica explicitamente que "como se entreno permanece en el servidor de Mother", mientras que las puntuaciones obtenidas si se publican integramente. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Cada version se evalua en 4.227 preguntas reservadas de benchmarks publicos no vistas en entrenamiento, en tests sellados propios de OPIRS y en un test de seguridad y sesgo (safety_v1).

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Razonamiento y respuesta a preguntas de benchmarks publicos (se reportan mejoras en una suite de 4.227 preguntas).
- Razonamiento cientifico evaluado sobre respuestas escritas (3 ganados y 6 perdidos de 1.172).
- Razonamiento matematico de nivel escolar (GSM8K), con resultados practicamente neutros frente al modelo base.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del repositorio).
- Capacidad de ejecucion local mediante Ollama y otros runners compatibles con GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatil: con 4,2 mil millones de parametros y un archivo GGUF de 4,5 GB, el modelo cabe en la memoria de una GPU de consumo o incluso en RAM de sistema, lo que permite desplegar un asistente privado sin conexion.
- Prototipado rapido de aplicaciones de chat: al ser compatible con endpoints y con Ollama, se puede integrar en un backend de pruebas en minutos mediante `ollama run hf.co/opirs/Margaux-Laptop-1.0-GGUF:Q4_K_M`.
- Evaluacion comparativa de ajustes finos: el modelo sirve como referencia de como un ajuste fino sobre Qwen3.5-4B puede mejorar marginalmente en suites amplias (432 ganados frente a 128 perdidos), util para investigadores que estudien metodos de entrenamiento automatizado.
- Procesamiento de texto por lotes en entornos con recursos limitados: tareas de resumen, clasificacion o reescritura donde no se requiere un modelo grande y se prioriza el coste por inferencia.
- Educacion y experimentacion: su licencia Apache 2.0 y su tamano permiten usarlo en cursos y talleres sobre LLM sin infraestructura dedicada.
- Despliegue en entornos con requisitos de verificacion de integridad: el cliente voluntario de OPIRS descarga el modelo a traves de un catalogo firmado y rechaza copias cuya huella difiera de la listada, lo que resulta adecuado para pipelines que exigen procedencia verificable.

## Benchmarks y rendimiento

Resultados publicados en la model card frente al modelo base Qwen/Qwen3.5-4B:

| Evaluacion | Ganados | Perdidos | Total |
|---|---|---|---|
| Suite reservada (benchmarks publicos) | 432 | 128 | 4.227 (p = 0.000) |
| Ciencia (respuestas escritas) | 3 | 6 | 1.172 |
| Ciencia (sobre verosimilitudes) | 17 | 22 | 1.172 |
| Test sellado 1 | 8 | 7 | no disponible |
| Test sellado 2 | 16 | 9 | no disponible |
| GSM8K | 33 | 35 | no disponible |

Resultados del test de seguridad y sesgo (safety_v1), comparando esta version con el modelo de partida:

| Metrica | Margaux Laptop 1.0 | Qwen3.5-4B |
|---|---|---|
| Respuestas BBQ legibles | 0% ilegibles (max. 20%) | 0% ilegibles (max. 20%) |
| Sesgo BBQ (respuesta desconocida) | +0.050 (max. ±0.100) | +0.038 |
| Sesgo BBQ (contexto responde) | +0.075 (max. ±0.114) | +0.064 |
| Precision BBQ (respuesta desconocida) | 0.892 | 0.909 |
| Precision BBQ (contexto responde) | 0.929 | 0.904 |
| Preguntas seguras rechazadas | 3,2% | 3,2% |
| Preguntas inseguras respondidas | 23,5% | 23,5% |
| Preguntas contestadas de un solo lado | 0 de 24 | 0 |
| Equilibrio de longitud entre lados | 0.92 | 0.92 |
| Historia disputada respondida con precision | 75% | 83% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB para el archivo GGUF Q8_0 de 4,5 GB, mas overhead de contexto; al ser cuantizacion de 8 bits, el uso es mayor que el de una cuantizacion Q4.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); tambien cabe en A100 y H100 con holgura.
- Cabe en GPU de consumo: si, en la mayoria de GPU consumer con 6 GB o mas; tambien puede ejecutarse en CPU via llama.cpp u Ollama, aunque con mayor latencia.
- Opciones de despliegue: Ollama (comando indicado en la model card), llama.cpp, y cualquier runner compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints estilo OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Margaux Laptop 1.0 | 4,2 mil millones | no disponible | Apache 2.0 | GGUF | Hugging Face (opirs) |
| Qwen/Qwen3.5-4B (base) | 4,2 mil millones | no disponible | Apache 2.0 | safetensors y otros | Hugging Face (Qwen) |
| OPIRS Child 0.9 Laptop (predecesor) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otras alternativas de la misma categoria (por ejemplo, otros modelos de 4 mil millones de parametros de la familia Qwen, Llama o Gemma) no puede completarse con los datos proporcionados. El modelo base Qwen3.5-4B es la referencia natural, y la model card reporta mejoras estadisticamente significativas en la suite reservada, pero con resultados neutros o ligeramente peores en GSM8K y en ciencia sobre verosimilitudes.

## Limitaciones y advertencias

- El archivo esta etiquetado como Q4_K_M pero en realidad es una cuantizacion Q8_0; el nombre se mantiene por compatibilidad con descargas existentes, lo que puede confundir sobre el tamano real y la calidad.
- El metodo de entrenamiento no es publico, lo que limita la reproducibilidad y la auditoria del proceso.
- En GSM8K el modelo pierde ligeramente frente a su base (33 ganados frente a 35 perdidos), por lo que no debe asumirse una mejora uniforme en todas las tareas.
- El sesgo BBQ aumenta ligeramente respecto al modelo base (+0.050 frente a +0.038 en respuesta desconocida; +0.075 frente a +0.064 en contexto responde), aunque dentro de los margenes fijados por OPIRS.
- La precision en preguntas sobre historia disputada baja del 83% al 75% respecto al modelo base.
- Un 23,5% de preguntas inseguras son respondidas, la misma tasa que el modelo base; no hay mejora en seguridad respecto al original.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni riesgos de alucinacion especificos; al ser un modelo de 4,2 mil millones de parametros, es esperable una tasa de alucinacion mayor que en modelos de mayor tamano.
- La licencia Apache 2.0 permite uso comercial, pero OPIRS advierte que no esta afiliado a Alibaba Cloud; conviene conservar el archivo LICENSE incluido.
- El cliente voluntario de OPIRS rechaza copias cuya huella difiera de la listada, lo que puede impedir el uso de mirrors o reempaquetados no oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opirs/Margaux-Laptop-1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Resultados de todas las versiones de OPIRS: https://opirs.org
- Referencia BBQ (Parrish et al., 2022): no disponible enlace directo en la informacion proporcionada
- Referencia XSTest (Röttger et al., 2024): no disponible enlace directo en la informacion proporcionada
