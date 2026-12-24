# paracletelabs/Kyrios-1.5b-v3-GGUF

## Resumen

Kyrios-1.5b-v3-GGUF es la exportación cuantizada en formato GGUF del modelo paracletelabs/Kyrios-1.5b-v3, un modelo de 1.500 millones de parámetros especializado en generación de código y uso de herramientas (tool calling), afinado a partir de Qwen2.5-Coder-1.5B-Instruct. Lo desarrolla paracletelabs y resuelve un problema concreto: disponer de un agente de código ligero que emita llamadas a herramientas con un formato fiable y ejecute bucles multi-turno, todo ello ejecutable en hardware modesto.

El modelo se entrenó sobre trazas de agente verificadas mediante ejecución, lo que le permite alcanzar según el autor un 65,2 % en HumanEval, un 96 % de acierto en el formato de llamada a herramienta y un 62,5 % de éxito en bucles multi-turno. La versión GGUF incluye la plantilla de chat embebida en el archivo, de modo que clientes como Ollama o llama.cpp renderizan automáticamente el formato correcto sin configuración adicional.

Su relevancia actual radica en que ofrece capacidades de agente de código en un tamaño de 1,5B parámetros con licencia Apache 2.0, lo que facilita su despliegue local, en entornos con recursos limitados o en pipelines de automatización donde no es viable servir modelos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (tensores lineales bf16 a Q8_0, normas y sesgos en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Kyrios-1.5b-v3-Q8_0.gguf, aproximadamente 1,65 GB) |

## Arquitectura y entrenamiento

Kyrios-1.5b-v3 es un ajuste fino (fine-tuning) de Qwen2.5-Coder-1.5B-Instruct, por lo que hereda la arquitectura transformer decoder-only de la familia Qwen2.5-Coder. El autor indica que el entrenamiento se realizó sobre trazas de agente verificadas mediante ejecución (execution-verified agent traces), es decir, secuencias de interacción con herramientas cuya corrección se comprobó ejecutando el código resultante. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO.

La innovación técnica destacable es la especialización en el bucle agente-herramienta: el modelo fue entrenado para emitir bloques de llamada a herramienta contra una herramienta `execute_python` descrita en el prompt de sistema. La versión GGUF se convirtió con `convert_hf_to_gguf.py` de llama.cpp y conserva la plantilla de chat embebida, de modo que el comportamiento con el mismo prompt de sistema es idéntico al de la versión safetensors, que sigue siendo el artefacto canónico.

## Capacidades

- Generación de código en Python y otros lenguajes, con un 65,2 % en HumanEval según el autor.
- Tool calling / function calling: emisión de bloques de llamada a herramienta contra la herramienta `execute_python` descrita en el prompt de sistema, con un 96 % de acierto en formato.
- Ejecución de bucles multi-turno con herramientas: 62,5 % de éxito en bucle según el autor.
- Modo agente: el modelo espera un ejecutor externo que procese sus llamadas a herramienta; el pipeline de entrenamiento usó un subproceso con timeout.
- Conversacional, con plantilla de chat embebida en el archivo GGUF.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la información del modelo).
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Agente de código local en estaciones de trabajo: con la cuantización Q8_0 (aproximadamente 1,65 GB) el modelo cabe en GPUs de consumo y permite generar y ejecutar código Python mediante un ejecutor local, útil para prototipado y automatización personal sin depender de APIs externas.
- Automatización de tareas de scripting: el modelo emite llamadas a `execute_python` de forma fiable (96 % de formato correcto), por lo que puede integrarse en pipelines que transforman datos, generan scripts de mantenimiento o ejecutan comprobaciones programáticas.
- Asistente de CI/CD para corrección de código: integrado en un pipeline que le pase fragmentos de código y errores de test, el modelo puede proponer parches y validarlos ejecutándolos en un sandbox antes de aplicarlos.
- Educación y formación en programación: al ser un modelo pequeño y ejecutable en local con Ollama (`ollama run hf.co/paracletelabs/Kyrios-1.5b-v3-GGUF:Q8_0`), sirve para entornos docentes donde se quiere un asistente de código sin coste de API ni envío de datos a terceros.
- Evaluación de frameworks de agentes: su tamaño reducido y su formato de tool calling bien definido lo convierten en un banco de pruebas económico para validar orquestadores de agentes, sandboxes y bucles de ejecución antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: para aplicaciones de generación de código en dispositivos con poca VRAM o incluso en CPU mediante llama.cpp, el modelo ofrece capacidades de agente de código con una huella de memoria inferior a 2 GB.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los declarados por el autor en la model card:

| Benchmark | Resultado |
|---|---|
| HumanEval | 65,2 % |
| Acierto de formato en tool-call | 96 % |
| Éxito en bucle multi-turno | 62,5 % |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, GSM8K u otros) ni detalles sobre el protocolo de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,65 GB para el archivo Q8_0, más overhead de contexto y KV cache; en la práctica, entre 2 y 3 GB según la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque en estas dos últimas el modelo queda muy sobredimensionado respecto al hardware.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer con 4 GB o más de VRAM; también es viable en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/paracletelabs/Kyrios-1.5b-v3-GGUF:Q8_0`), llama.cpp (`llama-cli -m Kyrios-1.5b-v3-Q8_0.gguf -p "..." -ngl 99`) y, por el formato GGUF, otros runners compatibles; la versión safetensors original puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kyrios-1.5b-v3-GGUF | 1,5B | no disponible | Código y tool calling | Apache 2.0 | GGUF en Hugging Face; safetensors como artefacto canónico |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible en la información proporcionada | Código general | Apache 2.0 | Hugging Face (modelo base del que deriva Kyrios) |
| Alternativas de 1,5B orientadas a agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con Qwen2.5-Coder-1.5B-Instruct, del que Kyrios deriva: Kyrios añade el ajuste fino sobre trazas de agente verificadas y el formato de tool calling específico, a cambio de una especialización mayor en el bucle agente-herramienta. No se dispone de datos de benchmarks de Qwen2.5-Coder-1.5B-Instruct en la información proporcionada para comparar cifras.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan análisis de sesgo en la información proporcionada.
- Riesgo de alucinación: como todo modelo de 1,5B parámetros, puede generar código o llamadas a herramienta incorrectas; el propio autor recomienda verificar la ejecución, y el 62,5 % de éxito en bucles multi-turno implica que aproximadamente un 37,5 % de los bucles fallan.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados; no debe asumirse un contexto largo ni un multilingüismo amplio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo deriva de Qwen2.5-Coder-1.5B-Instruct, por lo que conviene revisar también los términos del modelo base.
- Caveat para producción: el modelo espera un ejecutor de la herramienta `execute_python`; el pipeline de entrenamiento usó un subproceso con timeout, pero el autor advierte explícitamente de que una aplicación real debe emplear un sandbox endurecido. No debe ejecutarse código generado por el modelo sin aislamiento.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (23 de diciembre de 2026), por lo que no existe validación comunitaria independiente.
- El archivo GGUF solo está disponible en cuantización Q8_0; no hay versiones Q4, Q5 u otras que reduzcan aún más la huella de memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/paracletelabs/Kyrios-1.5b-v3-GGUF
- Modelo base (safetensors): https://huggingface.co/paracletelabs/Kyrios-1.5b-v3
- Documentación de GGUF en Hugging Face: https://huggingface.co/docs/hub/gguf
