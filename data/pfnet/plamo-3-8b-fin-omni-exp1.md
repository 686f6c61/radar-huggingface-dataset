# pfnet/plamo-3-8b-fin-omni-exp1

## Resumen

PLaMo-3-8B-Fin-Omni-exp1 es un modelo experimental omni-modal desarrollado por Preferred Networks (PFN) para el dominio financiero. Se construye sobre el modelo de lenguaje PLaMo-3-8B-Fin-Instruct, al que se le incorporan un codificador visual y un codificador de audio, permitiendo entrada de texto, imagen y audio. El modelo sigue el formato de chat de PLaMo-3 y esta disenado especificamente para casos de uso financieros en japones.

La relevancia de este modelo radica en su caracter multimodal (texto, imagen y audio) aplicado a un dominio vertical como las finanzas, con una ventana de contexto de 262.144 tokens heredada del modelo base. El modelo tiene 9.341.451.120 parametros totales segun los pesos en safetensors, aunque su model card lo describe como un modelo de 8B en su componente de lenguaje. Se distribuye en BF16 con un peso de repositorio de 18,7 GB.

Es importante senalar que se trata de una version experimental (exp1), orientada a investigacion y evaluacion, no a produccion directa. La licencia PLaMo Community License impone restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal con codificador visual y codificador de audio |
| Parametros totales | 9.341.451.120 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (maximo del modelo base; el entrenamiento omni uso secuencias de hasta 24.576 tokens) |
| Tipos de cuantizacion | BF16 (tipo de tensor publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | Japones (ja) |
| Licencia | PLaMo Community License |
| Formato de pesos | safetensors |
| Codificador visual | SigLIP2-So400m-patch16-512, inicializado desde SigLIP-HD |
| Codificador de audio | Codificador de audio de Qwen3-ASR-1.7B |
| Tokenizer | Tokenizer de PLaMo-3 (tokenizer.jsonl, tokenization_plamo.py) |
| Libreria | transformers (>=5.0.0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal que integra dos torres adicionales: un codificador visual basado en la arquitectura SigLIP2-So400m-patch16-512 (inicializado desde SigLIP-HD) y un codificador de audio tomado de Qwen3-ASR-1.7B. Los pesos del lenguaje, los proyectores y el tokenizer estan cubiertos por la PLaMo Community License, mientras que los componentes de terceros conservan sus licencias originales (Apache 2.0 para Qwen3-ASR y SigLIP2, MIT para SigLIP-HD). El modelo parte de PLaMo-3-8B-Fin-Instruct, un modelo ya especializado en finanzas, sobre el que se anaden las capacidades omni-modales.

No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset omni-modal ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el entrenamiento omni utilizo secuencias de hasta 24.576 tokens, muy por debajo del maximo de contexto de 262.144 tokens del modelo base. El modelo soporta un modo de razonamiento opcional (etiquetas think) activable mediante `enable_thinking=True` en la plantilla de chat, que genera un bloque de razonamiento delimitado por tokens especiales antes de la respuesta final.

## Capacidades

- Generacion de texto en japones con especializacion en dominio financiero.
- Comprension de imagenes: lectura de tablas, graficos y documentos financieros escaneados.
- Comprension de audio: transcripcion de voz y procesamiento de grabaciones.
- Razonamiento multi-paso opcional mediante modo thinking (etiquetas think).
- Conversacion multi-turno con formato de chat PLaMo-3.
- Procesamiento conjunto de texto, imagen y audio en una misma consulta.
- Extraccion de caracteristicas (feature-extraction) segun los tags del repositorio.
- Capacidades multilingues: limitadas al japones segun la model card.

## Casos de uso

- Analisis de estados financieros escaneados: el modelo puede recibir una imagen de una pagina de balance o cuenta de resultados y responder preguntas sobre cifras concretas (por ejemplo, beneficio operativo), gracias a su codificador visual SigLIP2 y su contexto de 262.144 tokens.
- Transcripcion y analisis de llamadas o reuniones financieras: mediante el codificador de audio de Qwen3-ASR, puede transcribir grabaciones y extraer informacion relevante de conversaciones con clientes o reuniones de inversion.
- Atencion al cliente en banca o seguros: gestion de conversaciones multi-turno en japones con contexto largo, adecuado para consultas que requieren recordar informacion previa del usuario.
- Extraccion de datos de documentos mixtos: procesamiento de informes que combinan texto, tablas e imagenes en una sola consulta, util para pipelines de digitalizacion de archivos financieros.
- Asistencia en cumplimiento normativo: resumen y consulta sobre documentacion regulatoria japonesa, con verificacion humana obligatoria dada la propension a alucinaciones del modelo.
- Investigacion academica sobre modelos multimodales de dominio: al ser una version experimental, sirve como base para estudiar la integracion de codificadores visuales y de audio en modelos financieros especializados.
- Analisis de graficos de cotizacion: interpretacion de imagenes de graficos bursatiles y respuesta a preguntas sobre tendencias, con la salvedad de que las salidas no constituyen asesoramiento financiero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,7 GB solo para los pesos, mas memoria para el contexto y las activaciones; se recomienda al menos 24-32 GB de VRAM para secuencias moderadas.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer de gama alta con 24 GB o mas (RTX 3090, RTX 4090) para contextos reducidos.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas en BF16 con contexto limitado; no se documentan cuantizaciones alternativas que reduzcan el requisito.
- Opciones de despliegue: transformers (>=5.0.0) con `trust_remote_code=True` y `device_map="auto"`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.
- Dependencias: python>=3.10.0, torch>=2.6.0, torchaudio, accelerate, pillow, soundfile, numpy>=1.26.4, numba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PLaMo-3-8B-Fin-Omni-exp1 | 9,34B totales | 262.144 tokens | Texto, imagen, audio | PLaMo Community License | Hugging Face (experimental) |
| PLaMo-3-8B-Fin-Instruct | no disponible | 262.144 tokens (heredado) | Texto | PLaMo Community License | Hugging Face |
| Qwen3-ASR-1.7B | 1,7B | no disponible | Audio | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto, modalidad y licencia.

## Limitaciones y advertencias

- Modelo experimental (exp1): no orientado a produccion sin evaluacion previa.
- Especializado en finanzas: no es un asistente de proposito general; debe evaluarse en la tarea concreta antes de usarlo fuera del dominio financiero.
- Propension a alucinaciones: con 8B parametros en el componente de lenguaje, retiene menos conocimiento factual que modelos mayores y puede generar texto fluido pero incorrecto; verificar cifras y afirmaciones contra fuentes autoritativas.
- Alineacion de seguridad incompleta: puede generar contenido danino, ofensivo o violento; requiere filtrado de contenido.
- No constituye asesoramiento legal, financiero, fiscal ni de inversion; no debe presentarse como tal ni usarse para tomar decisiones de inversion por el usuario.
- Idiomas: solo japones; no se garantiza rendimiento en otros idiomas.
- Licencia PLaMo Community License: revisar condiciones para uso comercial; los componentes de terceros tienen licencias propias (Apache 2.0, MIT).
- Contexto de entrenamiento omni limitado a 24.576 tokens, aunque el maximo teorico sea 262.144 tokens; el rendimiento en contextos muy largos con entrada multimodal no esta garantizado.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-8b-fin-omni-exp1
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en
- SigLIP-HD (codificador visual base): https://huggingface.co/LiheYoung/SigLIP-HD
- Qwen3-ASR-1.7B (codificador de audio): https://huggingface.co/Qwen/Qwen3-ASR-1.7B
