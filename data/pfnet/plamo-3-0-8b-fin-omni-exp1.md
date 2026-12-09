# pfnet/plamo-3-0.8b-fin-omni-exp1

## Resumen

PLaMo-3-0.8B-Fin-Omni-exp1 es un modelo experimental omni-modal desarrollado por Preferred Networks (PFN) orientado al dominio financiero y entrenado principalmente en japones. Se construye sobre el modelo de lenguaje PLaMo-3-0.8B-Fin-Instruct, al que se le anaden un codificador visual y un codificador de audio, de modo que acepta entradas de texto, imagen y audio y genera respuestas de texto siguiendo el formato de chat de la familia PLaMo-3.

El modelo resuelve el problema de procesar documentos financieros heterogeneos (tablas escaneadas, capturas de pantalla, grabaciones de voz) dentro de un unico pipeline, sin necesidad de encadenar modelos OCR, ASR y LLM por separado. Con 1.180.530.816 parametros totales en BF16 y un repositorio de 2,4 GB, es un modelo compacto pensado para despliegues con recursos limitados.

Es relevante ahora porque representa una de las primeras incursiones de PFN en modelos omni-modales para un vertical concreto (finanzas) en japones, combinando componentes de terceros bien conocidos (SigLIP2, Granite-Docling, Qwen3-ASR) sobre una base propia. Su naturaleza experimental (sufijo exp1) implica que no debe tratarse como un asistente de proposito general ni como un sistema listo para produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal con codificador visual y codificador de audio |
| Parametros totales | 1.180.530.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (maximo del modelo base; el entrenamiento omni uso secuencias de hasta 24.576 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | japones (ja) |
| Licencia | PLaMo Community License (otros componentes bajo Apache 2.0) |
| Formato de pesos | safetensors |
| Codificador visual | SigLIP2-base-patch16-512 interpolado con el vision tower de Granite-Docling-258M |
| Codificador de audio | codificador de audio de Qwen3-ASR-0.6B |
| Tipo de tensor | BF16 |
| Tokenizer | PLaMo-3 (tokenizer.jsonl y tokenization_plamo.py) |
| Libreria | transformers (>= 5.0.0), custom_code |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only causal con dos torres adicionales: un codificador visual basado en SigLIP2-base-patch16-512, interpolado con el vision tower de Granite-Docling-258M (lo que aporta capacidades orientadas a documentos), y un codificador de audio tomado de Qwen3-ASR-0.6B. Los proyectores que conectan ambas torres con el modelo de lenguaje forman parte del modelo y estan cubiertos por la licencia PLaMo. El modelo base de lenguaje es PLaMo-3-0.8B-Fin-Instruct, ya especializado en finanzas.

El entrenamiento omni-modal se realizo con secuencias de hasta 24.576 tokens, aunque el modelo hereda una ventana de contexto teorica de 262.144 tokens del modelo base. La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO especificas para esta variante. El modelo soporta un modo de razonamiento opcional activado con `enable_thinking=True`, que produce un bloque delimitado por etiquetas think propias de PLaMo antes de la respuesta final, terminada con el token especial `<|plamo:tag|>`.

## Capacidades

- Generacion de texto en japones con formato de chat PLaMo-3.
- Comprension de imagenes, incluyendo tablas y documentos financieros escaneados, gracias a la combinacion SigLIP2 + Granite-Docling.
- Transcripcion y comprension de audio en japones mediante el codificador de Qwen3-ASR.
- Razonamiento multi-paso opcional mediante modo thinking con etiquetas think.
- Respuesta a preguntas sobre contenido financiero (por ejemplo, extraccion de cifras de una tabla).
- Procesamiento conjunto de texto, imagen y audio en una misma conversacion.
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte de agentes ni de multi-step reasoning mas alla del modo thinking.
- Capacidad multilingue limitada al japones segun la model card.

## Casos de uso

- Extraccion de datos de estados financieros escaneados: el modelo puede recibir la imagen de una pagina de balance o cuenta de resultados y responder preguntas concretas como el importe de una partida, apoyandose en el vision tower especializado en documentos.
- Transcripcion de reuniones financieras: dado un archivo de audio, el modelo puede transcribir el contenido en japones y resumirlo, combinando el codificador de Qwen3-ASR con el LLM especializado.
- Analisis de capturas de pantalla de terminales de trading: permite consultar valores o series mostradas en una imagen y obtener una explicacion textual en japones.
- Asistencia a analistas en la revision de informes: el modelo puede responder preguntas sobre un PDF convertido a imagenes, siempre con revision humana por su tendencia a la alucinacion en un modelo de este tamano.
- Procesamiento de notas de voz de clientes en banca: transcripcion y clasificacion de grabaciones en japones para su enrutamiento posterior a un sistema de gestion.
- Prototipado de interfaces omni-modales en fintech: sirve como base para experimentar con entrada mixta texto/imagen/audio en productos financieros antes de escalar a modelos mayores.
- Investigacion academica sobre modelos omni-modales compactos en dominios verticales, al ser un checkpoint experimental con componentes de terceros bien documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,4 GB solo para pesos, mas overhead de activaciones y de las torres de vision y audio; en la practica se recomienda al menos 6-8 GB para secuencias cortas.
- Cuantizacion: la model card no publica versiones GGUF ni cuantizadas; al ser BF16, puede reducirse a FP8/INT8 con herramientas externas, pero no hay datos oficiales de calidad tras cuantizar.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, 4060, 4070, 4090) deberia poder cargar el modelo en BF16 para inferencia basica; para lotes grandes o contexto largo se recomienda A100 o H100.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas para uso individual.
- Opciones de despliegue: transformers >= 5.0.0 con `trust_remote_code=True`, `accelerate` y `device_map="auto"`; no se documenta soporte oficial de vLLM, llama.cpp, Ollama ni TGI, y el uso de `custom_code` complica su integracion en servidores de inferencia estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| PLaMo-3-0.8B-Fin-Omni-exp1 | 1,18 B | 262.144 (entrenado a 24.576) | texto, imagen, audio | PLaMo Community License | Experimental, japones, dominio financiero |
| Qwen3-ASR-0.6B | 0,6 B | no disponible | audio, texto | Apache 2.0 | Solo ASR; usado como codificador de audio en este modelo |
| Granite-Docling-258M | 0,258 B | no disponible | imagen, texto | Apache 2.0 | Orientado a documentos; aporta el vision tower |
| SigLIP2-base-patch16-512 | ~0,1 B | no disponible | imagen, texto | Apache 2.0 | Codificador visual base |

La comparativa directa con un modelo omni-modal completo de la misma categoria no esta disponible en la informacion proporcionada; los modelos listados son componentes o referencias parciales.

## Limitaciones y advertencias

- Modelo pequeno (1,18 B): retiene menos conocimiento factual que modelos mayores y es mas propenso a alucinaciones fluidas y seguras pero incorrectas.
- Especializado en finanzas: no es un asistente de proposito general; su uso fuera del dominio financiero requiere evaluacion propia.
- Solo japones: la model card indica que las pruebas se han realizado en japones y no cubren otros idiomas.
- Alineamiento de seguridad menos fiable a este tamano: puede generar contenido ofensivo o violento; se recomienda filtrado de contenido.
- No constituye asesoramiento legal, financiero, fiscal ni de inversion; no debe presentarse como tal ni usarse para tomar decisiones de inversion por el usuario.
- Licencia PLaMo Community License: revisar terminos antes de uso comercial; los componentes de terceros (Qwen3-ASR, SigLIP2, Granite-Docling, transformers) estan bajo Apache 2.0 pero solo para sus pesos y codigo correspondientes.
- Requiere `trust_remote_code=True` y transformers >= 5.0.0, lo que anade riesgo de seguridad y dependencia de codigo personalizado.
- Naturaleza experimental (exp1): sin benchmarks publicados, sin garantias de estabilidad y con 0 descargas en el momento de la consulta.
- Verificar siempre cifras y afirmaciones factuales contra una fuente autoritativa y mantener revision humana en decisiones consecuentes.

## Enlaces

- Hugging Face: https://huggingface.co/pfnet/plamo-3-0.8b-fin-omni-exp1
- Licencia PLaMo Community (EN): https://plamo.preferredai.jp/info/plamo-community-license-en
- SigLIP2-base-patch16-512: https://huggingface.co/google/siglip2-base-patch16-512
- Granite-Docling-258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
