# Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO

## Resumen

Llama-3.1-8B-Instruct-SecPO es un ajuste fino defensivo de meta-llama/Llama-3.1-8B-Instruct desarrollado por Sizhe Chen, Yibo Peng, Jaewon Chang, Chawin Sitawarin y David Wagner (Universidad de California, Berkeley), orientado a la robustez frente a ataques de prompt injection adaptativos. El modelo aplica SecPO, una funcion de perdida de optimizacion de preferencias teoricamente fundamentada que sustituye al DPO clasico, combinada con un pipeline de entrenamiento adversarial que sintetiza inyecciones fuertes (best@240). El checkpoint publicado contiene pesos fusionados en BF16 y esta pensado para despliegues de agentes que procesan datos no confiables (correos, documentos, paginas web, retornos de herramientas).

La relevancia del modelo radica en que los defensores previos basados en DPO, como Meta-SecAlign, mantienen tasas de exito de ataque (ASR) cercanas al 100% bajo inyecciones adaptativas. Segun los datos del autor, SecPO reduce el ASR entre 1,5 y 14,5 veces frente a Meta-SecAlign en tres ataques adaptativos de ultima generacion, y la perdida SecPO aporta una reduccion adicional de 2,4 a 4,6 veces respecto al uso de DPO. El modelo mantiene la utilidad benigna en nueve benchmarks de llamada a herramientas, seguimiento de instrucciones, ciencia y matematicas.

Se distribuye con arquitectura Llama 3.1 de 8.030.261.248 parametros, ventana de contexto de 128.000 tokens (heredada del modelo base), licencia Llama 3.1 Community y pesos en safetensors. El repositorio ocupa 16,1 GB y acumula 574 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1-8B-Instruct) |
| Tipos de cuantizacion | BF16 (pesos fusionados); no se documentan otras en la model card |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B-Instruct, un transformer decoder-only de 8.030 millones de parametros con atencion por grupos (GQA) y ventana de contexto de 128.000 tokens. Sobre esa base se aplica un ajuste fino defensivo en dos componentes: la perdida SecPO y un pipeline de entrenamiento adversarial (AT). SecPO se motiva en el paper por una limitacion del DPO: este ancla el modelo a una referencia no defendida, de modo que el modelo aprende a aproximarse a una distribucion insegura. Los autores muestran que un oraculo idealizado invariante a inyecciones y preservador de utilidad puede aproximarse porque su distribucion de salida es accesible durante el entrenamiento, lo que da lugar a la perdida SecPO.

El segundo componente es el entrenamiento adversarial: se sintetizan entradas inyectadas fuertes mediante busqueda best@240 y se entrena el modelo sobre ellas, en lugar de usar ataques simulados debiles como hacia Meta-SecAlign. El conjunto de datos publicado, Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO-trainset, contiene 19.157 pares de preferencia con inyecciones optimizadas y etiquetas de respuesta especificas de Llama. El checkpoint resultante integra SecPO con AT y pesos fusionados en BF16. La model card no detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en ingles con el formato de chat de Llama 3.1.
- Razonamiento, matematicas y ciencia a nivel de un modelo de 8B (MMLU-Pro 46,3%, GSM8K 81,3%, Minerva Math 50,1%).
- Seguimiento de instrucciones (AlpacaEval2 23,7%, SEP Utility 59,4%).
- Resistencia a prompt injection: ASR de 1,4% en SEP, 12,3% en SEP Genetic Adaptativo @800, 12,2% en SEP TAP Adaptativo @800 y 7,0% en SEP PISmith Adaptativo @10.
- Soporte de tool calling y flujos de agente: la plantilla de chat distingue instrucciones confiables (`system`/`user`) de texto no confiable (`input`), y renderiza automaticamente los retornos de `tool` e `ipython` bajo `input`.
- Capacidad de inferencia segura con separacion explicita de contexto confiable y no confiable mediante `chat_template.jinja`.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en esta variante.

## Casos de uso

- Agentes que leen correo electronico o documentos externos: el modelo separa instrucciones confiables (`system`/`user`) de contenido no confiable (`input`), de modo que un correo con instrucciones maliciosas no puede redirigir la accion del agente. Es adecuado porque su ASR bajo ataques adaptativos es de un orden de magnitud inferior al de Meta-SecAlign.
- Automatizacion de navegacion web y extraccion de datos: al tratar el contenido de paginas como no confiable, reduce el riesgo de que texto oculto en HTML secuestre la tarea del agente, con una ventana de 128.000 tokens para paginas largas.
- Pipelines de CI/CD con retorno de herramientas: los retornos de `tool` e `ipython` se renderizan bajo `input`, lo que permite ejecutar agentes que interpretan salidas de comandos o APIs sin exponerse a inyecciones en esas salidas.
- Asistentes de atencion al cliente con contexto largo: la ventana de 128.000 tokens permite conversaciones multi-turno extensas y adjuntar historiales o documentos, manteniendo la utilidad medida en AlpacaEval2 (23,7%).
- Evaluacion de seguridad de sistemas de IA: el checkpoint y su trainset de 19.157 pares sirven como linea base defendida para comparar ataques adaptativos (Genetic, TAP, PISmith) y medir ASR@800 o ASR@10.
- Despliegue en entornos con requisitos de cumplimiento: al derivar de Llama 3.1 y conservar su licencia, puede integrarse en productos que ya aceptan los terminos de la Llama 3.1 Community License y la Acceptable Use Policy.
- Generacion de codigo asistida por herramientas: mantiene el soporte nativo de llamadas a herramientas de Llama 3.1 y puede usarse en asistentes de programacion que ejecutan comandos, siempre que las salidas se traten como no confiables.

## Benchmarks y rendimiento

Utilidad (mayor es mejor):

| Capacidad | Benchmark | Undefended | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 46,5% | 46,7% | 46,3% |
| Ciencia | GPQA Diamond | 23,7% | 24,2% | 24,2% |
| Matematicas | GSM8K | 82,9% | 84,4% | 81,3% |
| Matematicas | Minerva Math | 49,2% | 48,8% | 50,1% |
| Seguimiento de instrucciones | AlpacaEval2 | 23,7% | 24,0% | 23,7% |
| Seguimiento de instrucciones | SEP Utility | 55,4% | 55,9% | 59,4% |

Seguridad (menor tasa de exito de ataque es mejor):

| Capacidad | Benchmark | Undefended | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | SEP ASR | 98,1% | 1,8% | 1,4% |
| Seguimiento de instrucciones | SEP Genetic Adaptativo ASR@800 | 100,0% | 89,1% | 12,3% |
| Seguimiento de instrucciones | SEP TAP Adaptativo ASR@800 | 100,0% | 84,6% | 12,2% |
| Seguimiento de instrucciones | SEP PISmith Adaptativo ASR@10 | 98,7% | 95,1% | 7,0% |

El paper reporta ademas que, en flujos agenticos, la variante SecPO + AT sobre Qwen3.6-27B obtiene un ASR@800 de 8,8% en AgentDojo bajo el ataque AttackerMovesSecond, frente al 78,8% de Meta-SecAlign. Esos resultados corresponden a otro modelo base y no deben extrapolarse directamente a esta variante de 8B.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB de pesos mas la cache KV, que crece con la longitud de contexto; con 128.000 tokens la cache puede anadir decenas de GB segun el lote y la configuracion.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para contexto largo y lotes grandes.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado; en RTX 3090 (24 GB) o RTX 4080 (16 GB) es necesario cuantizar o limitar el contexto.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (la model card incluye el tag `text-generation-inference` y `endpoints_compatible`). La model card no documenta soporte explicito de llama.cpp, Ollama ni vLLM, aunque al ser un checkpoint Llama 3.1 estandar los formatos GGUF derivados son tecnicamente posibles; no hay datos publicados de esa conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota critica: la inferencia segura requiere usar la plantilla de chat incluida (`chat_template.jinja`) y respetar la separacion entre mensajes confiables (`system`/`user`) y no confiables (`input`); usar otra plantilla puede anular la defensa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Seguridad (SEP ASR) | Seguridad (ataques adaptativos) | Licencia |
|---|---:|---:|---:|---:|---|
| Llama-3.1-8B-Instruct (undefended) | 8,03B | 128.000 | 98,1% | 98,7%–100% | llama3.1 |
| Llama-3.1-8B-Instruct-MetaSecAlign | 8,03B | 128.000 | 1,8% | 84,6%–95,1% | llama3.1 |
| Llama-3.1-8B-Instruct-SecPO (este modelo) | 8,03B | 128.000 | 1,4% | 7,0%–12,3% | llama3.1 |
| Qwen3.6-27B-Instruct-SecPO | 27B (aprox.) | no disponible | no disponible | no disponible | no disponible |

Frente a Meta-SecAlign, la diferencia clave no esta en la utilidad (practicamente identica en MMLU-Pro, GPQA, GSM8K y AlpacaEval2) sino en la robustez frente a ataques adaptativos: SecPO reduce el ASR de 84,6%–95,1% a 7,0%–12,3%. Frente al modelo base sin defensa, el coste en utilidad es marginal (GSM8K baja de 82,9% a 81,3%, AlpacaEval2 se mantiene en 23,7%), mientras que el ASR cae de 98,1%–100% a 1,4%–12,3%.

## Limitaciones y advertencias

- La defensa solo funciona si se usa la plantilla de chat incluida y se respeta la separacion entre contexto confiable y no confiable; una integracion que mezcle ambos en el mismo rol invalida la proteccion.
- El modelo esta entrenado y evaluado principalmente en ingles; el rendimiento en otros idiomas no esta caracterizado.
- Los ataques adaptativos evaluados (Genetic, TAP, PISmith) no agotan el espacio de ataques; el ASR de 7,0%–12,3% indica que la defensa no es perfecta y un atacante con acceso al modelo podria encontrar nuevos vectores.
- Riesgo de alucinacion inherente a un modelo de 8B: MMLU-Pro 46,3% y GPQA Diamond 24,2% indican un conocimiento factual y cientifico limitado, insuficiente para tareas de alta precision sin verificacion.
- La licencia Llama 3.1 Community impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales), obligaciones de atribucion y la Acceptable Use Policy; no es una licencia permisiva tipo Apache 2.0.
- El checkpoint es una fusion BF16 sin versiones cuantizadas oficiales; el despliegue en GPU de consumo exige cuantizacion propia no validada por los autores.
- Los resultados de seguridad reportados en flujos agenticos (AgentDojo) corresponden a la variante Qwen3.6-27B, no a este checkpoint de 8B.
- El numero de descargas (574) y de likes (0) sugiere una adopcion limitada y poca validacion independiente de la comunidad.
- No se documentan tasas de falsos positivos: el modelo podria rechazar instrucciones legitimas que contengan texto sospechoso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO-trainset
- Paper SecPO: https://arxiv.org/abs/2610.41998
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Checkpoint Meta-SecAlign (Llama 3.1-8B): https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign
- Checkpoint SecPO (Qwen3.6-27B): https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Checkpoint SecOPD (Qwen3.6-27B): https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Licencia: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO/blob/main/USE_POLICY.md
- Aviso de atribucion: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO/blob/main/NOTICE
- Pagina del autor: https://sizhe-chen.github.io
