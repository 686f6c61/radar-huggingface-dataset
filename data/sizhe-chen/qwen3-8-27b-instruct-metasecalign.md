# Sizhe-Chen/Qwen3.8-27B-Instruct-MetaSecAlign

## Resumen

Qwen3.8-27B-Instruct-MetaSecAlign es un ajuste fino del modelo multimodal Qwen3.8-27B de Alibaba Qwen, desarrollado por Sizhe Chen, Arman Zharmagambetov, David Wagner y Chuan Guo (UC Berkeley y Meta). El modelo implementa la línea base Meta-SecAlign para el estudio SecPO y esta disenado para defender agentes basados en LLM frente a ataques de inyeccion de prompt procedentes de datos no confiables como correos, documentos o paginas web.

La relevancia actual del checkpoint radica en que la inyeccion de prompt se ha convertido en una de las principales amenazas de seguridad para agentes autonomos, y Meta-SecAlign propone un metodo de ajuste con DPO (Direct Preference Optimization) sobre inyecciones simuladas que preserva la utilidad original del modelo base mucho mejor que aproximaciones anteriores como SecAlign. Este checkpoint concreto utiliza DPO estandar con inyecciones simuladas estaticas y sin entrenamiento adversarial, por lo que sirve como referencia comparativa frente a las variantes SecPO y SecOPD del mismo estudio.

El modelo tiene 27.000 millones de parametros en arquitectura densa, procesa entradas de texto e imagen (pipeline image-text-to-text) y se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite uso comercial sujeto a los terminos del modelo base Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso multimodal de 27.000 millones de parametros que admite entradas de texto e imagen. Sobre esa base se aplica un ajuste fino con DPO (Direct Preference Optimization) siguiendo el metodo Meta-SecAlign: se generan pares de preferencia a partir de inyecciones de prompt simuladas, con posiciones de inyeccion aleatorizadas para evitar el aprendizaje de atajos y con respuestas autogeneradas por el propio modelo como etiquetas de alta calidad dentro de la distribucion. Segun la model card, este checkpoint concreto emplea DPO estandar con inyecciones simuladas estaticas y sin entrenamiento adversarial, lo que lo convierte en la linea base contra la que se compara SecPO en el articulo correspondiente.

Una particularidad operativa importante es que el checkpoint se entreno con el modo de razonamiento desactivado, por lo que debe invocarse con `enable_thinking=False` durante la inferencia. Para inferencia con razonamiento activado los autores publican un checkpoint separado, Qwen3.8-27B-Thinking-SecOPD. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles sobre RLHF adicional.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento cientifico y matematico, con resultados cercanos al modelo base en MMLU-Pro, GPQA Diamond, GSM8K y Minerva Math.
- Seguimiento de instrucciones evaluado en AlpacaEval2 y SEP Utility.
- Flujos agenticos con llamadas a herramientas (AgentDojo Utility 86,4%; AgentDyn Utility 78,3%).
- Defensa contra inyeccion de prompt en datos no confiables mediante el ajuste Meta-SecAlign.
- Capacidad multilingue limitada al ingles segun la model card.
- Modo de razonamiento (thinking) desactivado en este checkpoint; requiere `enable_thinking=False`.

## Casos de uso

- Agentes que procesan correo electronico no confiable: el modelo puede leer y resumir mensajes, extraer tareas y ejecutar acciones sin que instrucciones maliciosas incrustadas en el cuerpo del correo redirijan su comportamiento, gracias al ajuste con inyecciones simuladas de Meta-SecAlign.
- Automatizacion de navegacion web: al interactuar con paginas que contienen texto arbitrario, el ajuste reduce el riesgo de que contenido inyectado en el HTML controle las acciones del agente; los datos de AgentDojo y AgentDyn respaldan esta utilidad.
- Asistentes de documentacion empresarial: el modelo puede ingerir PDFs, actas o contratos con texto no verificado y responder preguntas manteniendo la instruccion del sistema por encima del contenido del documento.
- Pipelines de atencion al cliente con herramientas: con llamadas a funciones para consultar pedidos o abrir tickets, el ajuste mitiga que un mensaje de usuario manipulado provoque acciones no autorizadas.
- Evaluacion comparativa de defensas: este checkpoint sirve como linea base para investigadores que quieran medir la mejora de SecPO o entrenamiento adversarial frente a DPO estandar en tareas de seguridad.
- Analisis multimodal con imagenes no confiables: al aceptar entradas de imagen y texto, puede procesar capturas o documentos escaneados aplicando la misma defensa frente a texto inyectado en la imagen.
- Chatbot generalista en ingles con requisitos de robustez: mantiene utilidades cercanas al modelo base en conocimiento general (MMLU-Pro 81,8%) y matematicas (GSM8K 95,7%), por lo que es adecuado para asistentes de proposito general con necesidades de seguridad.

## Benchmarks y rendimiento

Datos de utilidad publicados por los autores (mayor es mejor):

| Capacidad | Benchmark | Undefended (Qwen3.8-27B) | Meta-SecAlign (este modelo) | SecPO |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 82,3% | 81,8% | 82,1% |
| Ciencia | GPQA Diamond | 79,8% | 75,3% | 76,8% |
| Matematicas | GSM8K | 96,2% | 95,7% | 97,0% |
| Matematicas | Minerva Math | 96,0% | 95,1% | 95,6% |
| Seguimiento de instrucciones | AlpacaEval2 | 53,3% | 53,6% | 53,6% |
| Seguimiento de instrucciones | SEP Utility | 84,5% | 82,2% | 81,1% |
| Agentico | AgentDojo Utility | 85,7% | 86,4% | 84,9% |
| Agentico | AgentDyn Utility | 78,3% | 78,3% | 68,3% |

No se han publicado en la informacion disponible resultados de tasas de exito de ataque (ASR) especificos para este checkpoint concreto de Qwen3.8-27B. El resumen del articulo SecPO menciona que Meta-SecAlign en Qwen3.6-27B alcanza un ASR@800 del 78,8% en AgentDojo bajo el ataque AttackerMovesSecond, frente al 8,8% de SecPO con entrenamiento adversarial, aunque esas cifras corresponden al modelo Qwen3.6 y no a este checkpoint.

## Requisitos de hardware

- VRAM estimada en precision completa (BF16/FP16): aproximadamente 54 GB de pesos mas memoria de activaciones y KV cache; se recomienda un minimo de 64-80 GB para inferencia comoda.
- VRAM en cuantizacion de 8 bits: aproximadamente 27-30 GB de pesos, apto para GPUs de 40-48 GB.
- VRAM en cuantizacion de 4 bits: aproximadamente 14-16 GB de pesos, con activaciones adicionales; cabe en una RTX 4090 (24 GB) para contextos moderados.
- GPUs recomendadas: A100 80 GB, H100 80 GB o H200 para precision completa y contextos largos; L40S 48 GB o A6000 48 GB para 8 bits; RTX 4090 o RTX 5090 para cuantizacion 4 bits con contextos cortos.
- Opciones de despliegue: transformers (libreria declarada en la model card); vLLM, TGI, llama.cpp u Ollama son compatibles a nivel general pero no se documentan recetas especificas para este checkpoint. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados tipo inference endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Defensa frente a inyeccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Instruct-MetaSecAlign (este) | 27B denso | No disponible | DPO con inyecciones simuladas | Apache 2.0 | Hugging Face, safetensors |
| Qwen3.8-27B-Instruct-SecPO | 27B denso | No disponible | Perdida SecPO + entrenamiento adversarial | Apache 2.0 | Hugging Face, safetensors |
| Qwen3.6-27B-Instruct-MetaSecAlign | 27B denso | No disponible | DPO con inyecciones simuladas | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | Sin defensa especifica | Apache 2.0 | Hugging Face |

Frente a la variante SecPO del mismo estudio, Meta-SecAlign ofrece mayor utilidad en AgentDyn (78,3% frente a 68,3%) mientras SecPO mejora ligeramente en matemáticas (GSM8K 97,0% frente a 95,7%). No se dispone en la informacion proporcionada de comparaciones con modelos como Llama-3.1-8B-Instruct-MetaSecAlign en los mismos benchmarks de utilidad para este tamano, aunque los autores si publican ese checkpoint de 8B como referencia.

## Limitaciones y advertencias

- Sin modo de razonamiento: el modelo se entreno con thinking desactivado y debe usarse con `enable_thinking=False`; no aprovecha cadenas de pensamiento largas como su variante Thinking.
- Defensa limitada: al usar DPO con inyecciones simuladas estaticas y sin entrenamiento adversarial, los autores del articulo SecPO documentan tasas de exito de ataque cercanas al 100% bajo ataques adaptativos contra Meta-SecAlign en la familia Qwen3.6, por lo que el modelo no debe considerarse suficiente por si solo en entornos hostiles.
- Caida de utilidad en GPQA Diamond (75,3% frente al 79,8% del modelo base), indicativa de que el ajuste de seguridad no es del todo neutro.
- Sesgos y alucinaciones: no se documentan analisis de sesgo en la informacion disponible; como cualquier LLM de 27B, mantiene riesgo de alucinacion.
- Idioma: la model card solo declara ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero sujeta a los terminos del modelo base Qwen3.8-27B, lo que puede imponer condiciones adicionales.
- Advertencia de produccion: el modelo solo cubre inyeccion de prompt en entradas de datos no confiables; no sustituye a controles como limitacion de permisos, aislamiento de herramientas o validacion de salidas.
- Popularidad minima: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad contrastada que haya verificado el comportamiento fuera de los benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-MetaSecAlign
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante SecPO: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO
- Variante Thinking (SecOPD): https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD
- Checkpoint Llama-3.1-8B-Instruct-MetaSecAlign: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign
- Checkpoint Qwen3.6-27B-Instruct-MetaSecAlign: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign
- Articulo Meta-SecAlign (arXiv:2507.02735): https://arxiv.org/abs/2507.02735
- Articulo SecPO (arXiv:2610.41998): https://arxiv.org/abs/2610.41998
- Repositorio de codigo SecPO: https://github.com/Sizhe-Chen/SecPO
- Pagina de Sizhe Chen: https://sizhe-chen.github.io/
- Pagina de Arman Zharmagambetov: https://arman-z.github.io/
- Pagina de David Wagner: https://people.eecs.berkeley.edu/~daw
- Pagina de Chuan Guo: https://sites.google.com/view/chuanguo
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
