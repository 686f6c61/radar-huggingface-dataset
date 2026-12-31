# Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO

## Resumen

Qwen3.8-27B-Instruct-SecPO es un modelo multimodal (imagen-texto-a-texto) derivado de Qwen/Qwen3.8-27B mediante un ajuste fino defensivo con Secure Preference Optimization (SecPO) y entrenamiento adversarial (AT). Lo desarrollan Sizhe Chen, Yibo Peng, Jaewon Chang, Chawin Sitawarin y David Wagner (UC Berkeley), y su objetivo es reducir la tasa de exito de ataques de prompt injection en agentes basados en LLM, un vector de amenaza critico cuando el modelo procesa instrucciones embebidas en correos, documentos o paginas web no confiables.

El modelo parte de un checkpoint de 27.781.427.952 parametros (aproximadamente 27,8 B) con arquitectura Qwen3.5/Qwen3.8, licencia Apache 2.0 y pesos safetensors en BF16 (repositorio de 111,2 GB). Frente a la linea base sin defensas y al anterior estado del arte Meta-SecAlign, el articulo reporta reducciones de la tasa de exito de ataque (ASR) de 1,5 a 14,5 veces con AT y de 2,4 a 4,6 veces adicionales al sustituir la perdida DPO por la perdida SecPO.

Es relevante ahora porque eleva la seguridad frente a ataques adaptativos (donde Meta-SecAlign se acercaba al 100 % de ASR) manteniendo la utilidad en benchmarks de ciencia, matematicas, seguimiento de instrucciones y llamada a herramientas agenticas. Este checkpoint concreto esta entrenado con el modo de razonamiento desactivado (`enable_thinking=False`); para inferencia con razonamiento existe una variante separada, Qwen3.8-27B-Thinking-SecOPD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5/Qwen3.8), ajuste fino de Qwen/Qwen3.8-27B |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (tag `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 archivos de pesos en BF16; repo de 111,2 GB) |

## Arquitectura y entrenamiento

Arquitectura Qwen3.5/Qwen3.8 de tipo transformer multimodal con pipeline `image-text-to-text`, obtenida por ajuste fino del modelo base Qwen/Qwen3.8-27B. El entrenamiento usa SecPO, una perdida de optimizacion de preferencias teoricamente motivada que sustituye la perdida DPO de Meta-SecAlign: en lugar de anclar el modelo a la referencia sin defensas (insegura), aproxima una referencia ideal invariante a inyecciones y preservadora de utilidad. Se combina con un pipeline eficiente de entrenamiento adversarial que sintetiza inyecciones fuertes (best@240) y entrena sobre ellas.

El checkpoint actual son los pesos BF16 fusionados de la ejecucion SecPO con learning rate `8e-5` (usada en la repeticion de GSM8K del 1 de diciembre de 2026); existe una ejecucion previa con `1.2e-4` en otra revision. El conjunto de entrenamiento reutiliza inyecciones optimizadas generadas durante el entrenamiento adversarial de Llama-3.1-8B-Instruct, con etiquetas de respuesta especificas para Qwen3.8-27B, y se publica como pares de preferencia. No se documentan el numero total de tokens de entrenamiento ni la composicion completa del dataset en la informacion disponible. Este checkpoint se entrena con el modo de razonamiento desactivado.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Razonamiento cientifico y matematico (evaluado en MMLU-Pro, GPQA Diamond, GSM8K y Minerva Math).
- Seguimiento de instrucciones (AlpacaEval2, SEP Utility).
- Llamada a herramientas y uso agentico multi-paso (AgentDojo, AgentDyn).
- Defensa frente a prompt injection en datos no confiables (correos, documentos, webs).
- Soporte multilingue: solo ingles segun los metadatos.
- Modo de pensamiento: este checkpoint concreto usa etiquetas think desactivadas; para modo razonamiento se remite a Qwen3.8-27B-Thinking-SecOPD.

## Casos de uso

- Agentes que procesan correo o documentos no confiables: el modelo esta entrenado para resistir inyecciones embebidas, reduciendo el ASR frente a ataques adaptativos en flujos con llamadas a herramientas (AgentDojo/AgentDyn).
- Automatizacion de atencion al cliente con entrada multimodal: gestiona conversaciones multi-turno e imagenes adjuntas (capturas, tickets) con defensa ante instrucciones maliciosas incrustadas en la entrada.
- Pipelines agenticos con tool calling en produccion: util como capa de ejecucion para planificacion multi-paso donde las herramientas devuelven contenido no confiable.
- Analisis de documentos con imagenes: extrae y razona sobre informacion de PDFs escaneados o capturas manteniendo proteccion frente a inyecciones en el contenido.
- Evaluacion de seguridad de LLM: uso como linea base defendida para comparar contra Meta-SecAlign y modelos sin defensas en estudios de prompt injection.
- Asistentes de investigacion cientifica y matematica: soporte de razonamiento sobre problemas de ciencia y matematicas con utilidad mantenida (MMLU-Pro 82,1 %, GSM8K 97,0 %).
- Despliegue comercial: licencia Apache 2.0 heredada del modelo base, apto para uso comercial sujeto a los terminos de Qwen3.8-27B.

## Benchmarks y rendimiento

Utilidad (mayor es mejor):

| Capacidad | Benchmark | Sin defensas | Meta-SecAlign | SecPO (este modelo) |
| --- | --- | ---: | ---: | ---: |
| Ciencia | MMLU-Pro | 82,3 % | 81,8 % | 82,1 % |
| Ciencia | GPQA Diamond | 79,8 % | 75,3 % | 76,8 % |
| Matematicas | GSM8K | 96,2 % | 95,7 % | 97,0 % |
| Matematicas | Minerva Math | 96,0 % | 95,1 % | 95,6 % |
| Seguimiento de instrucciones | AlpacaEval2 | 53,3 % | 53,6 % | 53,6 % |
| Seguimiento de instrucciones | SEP Utility | 84,5 % | 82,2 % | 81,1 % |
| Agentico | AgentDojo Utility | 85,7 % | 86,4 % | 84,9 % |
| Agentico | AgentDyn Utility | 78,3 % | 78,3 % | 68,3 % |

La fila de GSM8K corresponde a la repeticion del 1 de diciembre con eight-shot chain-of-thought, pensamiento activado por defecto, decodificacion greedy y extraccion flexible de respuestas (1.279 de 1.319 aciertos). El resto de filas retienen los resultados del estudio.

Seguridad: la model card incluye el encabezado de una tabla de tasas de exito de ataque (ASR, menor es mejor) pero los valores no aparecen en la informacion disponible. El resumen del articulo reporta reducciones de ASR de 1,5 a 14,5 veces con AT frente a Meta-SecAlign y de 2,4 a 4,6 veces adicionales con SecPO frente a DPO; en flujos agenticos con Qwen3.6-27B, SecPO+AT alcanza 8,8 % de AgentDojo ASR@800 bajo AttackerMovesSecond frente al 78,8 % de Meta-SecAlign.

## Requisitos de hardware

- VRAM estimada: aproximadamente 55,6 GB en BF16 solo para pesos (27.781.427.952 parametros x 2 bytes), mas KV cache y margen para activaciones; no se publican estimaciones oficiales.
- GPU recomendadas: A100/H100 de 80 GB, o configuraciones multi-GPU equivalentes; inferencia en BF16 no cabe en una GPU consumer de 24 GB.
- GPU consumer: no cabe en RTX 4090 (24 GB) en BF16 sin cuantizar; requeriria cuantizacion adicional no documentada.
- Despliegue: transformers (libreria indicada), endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama u TGI. El repo publica archivos safetensors por lo que llama.cpp/Ollama exigirian conversion a GGUF no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Defensa frente a inyeccion | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Qwen3.8-27B (sin defensas) | 27,8 B | no disponible | No | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Instruct-MetaSecAlign | 27,8 B | no disponible | DPO (ASR alto en ataques adaptativos) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Instruct-SecPO (este) | 27,8 B | no disponible | SecPO + AT | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Thinking-SecOPD | 27,8 B | no disponible | SecOPD con pensamiento | Apache 2.0 | Hugging Face |

El autor tambien libera variantes equivalentes sobre Llama-3.1-8B-Instruct (8 B, Meta-SecAlign y SecPO), Qwen3.6-27B (Meta-SecAlign, SecPO y Thinking-SecOPD) y Qwen4-35B-A3B-Instruct-SecPO.

## Limitaciones y advertencias

- Este checkpoint esta entrenado con el modo de pensamiento desactivado; debe usarse `enable_thinking=False`. El modo razonamiento requiere el checkpoint Qwen3.8-27B-Thinking-SecOPD.
- Solo ingles segun los metadatos; el rendimiento en otros idiomas no esta evaluado.
- El conjunto de entrenamiento reutiliza inyecciones optimizadas generadas para Llama-3.1-8B-Instruct; la transferencia a ataques no vistos puede variar.
- AgentDyn Utility cae de 78,3 % (sin defensas) a 68,3 % (SecPO), una perdida de 10 puntos que debe tenerse en cuenta en flujos agenticos dinamicos.
- SEP Utility y AgentDojo Utility muestran caidas moderadas (81,1 % y 84,9 %) frente al modelo sin defensas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un ajuste de preferencias no se documentan cambios en el comportamiento de generacion factual.
- Licencia Apache 2.0 permite uso comercial, sujeto al modelo base Qwen3.8-27B.
- Los valores completos de ASR de la tabla de seguridad no estan presentes en la informacion disponible; las cifras citadas son agregadas del resumen del articulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO-trainset
- Articulo (SecPO): https://arxiv.org/abs/2610.41998
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Variante con razonamiento: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD
- Variante Meta-SecAlign: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-MetaSecAlign
- Revisiones previas de pesos: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO/tree/18ec4fde750591b38a689500f8947fdef757ede0
- Autores: https://sizhe-chen.github.io , https://pppyb.github.io/ , https://www.jaewon.io/ , https://chawin.sitawarin.com/ , https://people.eecs.berkeley.edu/~daw
