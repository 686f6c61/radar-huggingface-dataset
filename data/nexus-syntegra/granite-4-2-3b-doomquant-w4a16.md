# nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16

## Resumen
Granite-4.2-3B-DoomQuant-W4A16 es una version cuantizada en W4A16 del modelo base ibm-granite/granite-4.2-3b, publicada por el usuario nexus-syntegra bajo el esquema de cuantizacion propietario DoomQuant. El modelo original, desarrollado por IBM, es un transformer de 3.659.737.600 parametros con una ventana de contexto de 131.072 tokens orientado a generacion de texto y conversacion.

La version W4A16 reduce el peso descargable de 7,32 GB a 2,27 GB (un 69 % menos) y, segun la model card, mantiene la misma eleccion de siguiente token en el 90,8 % de los casos respecto al original, con una puntuacion de deriva (drift) de 114,7. Esta pensada para servir en vLLM sobre GPU NVIDIA RTX 30 o superiores, e incluye configuracion de kernels (`mixed_precision: humming`) para la carga en vLLM.

Su relevancia radica en ofrecer una alternativa de bajo coste de memoria para desplegar un modelo de 3B con contexto de 128K en hardware de consumo alto o servidores modestos, manteniendo la licencia Apache 2.0 del modelo base y soporte para 12 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de ibm-granite/granite-4.2-3b) |
| Parametros totales | 3.659.737.600 (segun model card del autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), formato compressed-tensors |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde al modelo base ibm-granite/granite-4.2-3b, un transformer de 3,66 mil millones de parametros con ventana de contexto de 131.072 tokens. Esta publicacion no entrena el modelo, sino que aplica cuantizacion post-entrenamiento de pesos a 4 bits con activaciones en 16 bits, siguiendo el metodo DoomQuant del autor.

Segun la model card, la cuantizacion se optimiza priorizando calidad, luego velocidad y finalmente tamano, se evalua por modelo y por motor de ejecucion, y se valida sobre 274.050 tokens de texto no visto durante el proceso de cuantizacion. No se proporcionan detalles sobre el dataset de entrenamiento original, el numero de tokens vistos ni el uso de RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto y conversacion multi-turno en 12 idiomas (entre ellos espanol, ingles, aleman, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino).
- Razonamiento y generacion de codigo, heredados del modelo base Granite 4.2 3B.
- Atencion sobre ventanas largas de hasta 131.072 tokens.
- Integracion directa con la API compatible con OpenAI de vLLM mediante `vllm serve`.
- Carga nativa en vLLM sin dependencias adicionales al usar el formato compressed-tensors.
- Ejecucion en GPU NVIDIA RTX 30 o superiores segun la model card.
- No se documentan en la informacion disponible capacidades de vision, audio ni tool calling especificas de esta version.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales largos gracias a sus 131.072 tokens de contexto, reduciendo la necesidad de resumir o truncar el historial.
- Procesamiento de documentos largos: analisis y resumen de contratos, informes o articulos extensos en una sola pasada, aprovechando la ventana de 128K tokens.
- Generacion de codigo asistida en entornos de desarrollo: el modelo base Granite 4.2 3B esta orientado a tareas de programacion, y la version cuantizada permite ejecutarlo en estaciones de trabajo con GPU de consumo alto.
- Despliegue en servidores modestos con vLLM: con 2,27 GB de pesos, se puede servir a multiples usuarios concurrentes en una unica GPU RTX 30/40/50, con un throughput agregado reportado de 17.191 tokens/s con 128 conversaciones simultaneas en una RTX 5090.
- Chat multilingue para soporte internacional: cubre 12 idiomas, lo que permite atender consultas en espanol, ingles, aleman, frances, japones, arabe y otros sin cambiar de modelo.
- Prototipado e investigacion: al ser una version cuantizada con licencia Apache 2.0 y formato estandar para vLLM, es adecuada para experimentos de evaluacion de cuantizacion comparando W4A16 frente al original o frente a W4A16-L y NVFP4.
- Generacion de contenido en produccion con baja latencia: la model card reporta 2,2 veces mas velocidad de escritura que el original (423 frente a 191 tokens/s en una RTX 5090 con un unico chat).

## Benchmarks y rendimiento
La model card del autor proporciona metricas comparativas frente al modelo original y frente a otras versiones cuantizadas de DoomQuant, no benchmarks academicos estandar como MMLU o HumanEval.

| Metrica | W4A16 | W4A16-L | NVFP4 | Original |
|---|---:|---:|---:|---:|
| Tamano de descarga | 2,27 GB | 2,43 GB | 2,43 GB | 7,32 GB |
| Mismo siguiente token, de 100 | 90,8 | 92,7 | 88,9 | 100 |
| Drift (menor es mejor) | 114,7 | 78,1 | 149,1 | 0 |
| Escritura, 1 chat (tokens/s) | 423 | 409 | 269 | 191 |
| Escritura, 128 chats (tokens/s total) | 17.191 | no disponible | no disponible | 13.907 |
| Lectura (tokens/s) | 32.779 | 32.841 | 75.122 | 30.686 |
| Bits por parametro (media) | 4,96 | no disponible | no disponible | 16 |

Las mediciones de velocidad se realizaron en una NVIDIA GeForce RTX 5090. La evaluacion de fidelidad se hizo sobre 274.050 tokens de texto no visto durante la cuantizacion. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 2,3 GB en disco; en vLLM con pesos W4A16 y cache KV para 131.072 tokens, la VRAM efectiva sera mayor y no se especifica en la model card.
- GPU recomendadas segun el autor: NVIDIA RTX 30 series y posteriores.
- Cabe en GPU de consumo: si, el autor indica RTX 30 series o superiores; las pruebas de rendimiento se hicieron en una RTX 5090.
- Motor de despliegue: vLLM, cargado nativamente como compressed-tensors. Requiere vLLM 0.36.0rc1.dev475+g83481a0be o posterior; versiones antiguas pueden no reconocer el modelo.
- Configuracion de despliegue recomendada: `vllm serve nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16 --kernel-config '{"linear_backend_per_quant": {"mixed_precision": "humming"}}'`.
- Latencia y throughput estimados: 423 tokens/s en un unico chat y 17.191 tokens/s agregados con 128 conversaciones simultaneas en una RTX 5090; lectura a 32.779 tokens/s.
- Variantes alternativas del autor: W4A16-L (2,43 GB, menor drift) y NVFP4 (2,43 GB, mayor velocidad de lectura), mas formatos GGUF y MLX en repositorios separados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite-4.2-3B-DoomQuant-W4A16 (este) | 3,66B | 131.072 | apache-2.0 | safetensors (compressed-tensors) | Cuantizado W4A16, 2,27 GB, drift 114,7 sobre el original |
| Granite-4.2-3B-DoomQuant-W4A16-L | 3,66B | 131.072 | apache-2.0 | safetensors | 2,43 GB, drift 78,1 (32 % menos que W4A16) |
| Granite-4.2-3B-DoomQuant-NVFP4 | 3,66B | 131.072 | apache-2.0 | safetensors | 2,43 GB, lectura 75.122 tokens/s, drift 149,1 |
| ibm-granite/granite-4.2-3b (original) | 3,66B | 131.072 | apache-2.0 | safetensors | 7,32 GB, sin cuantizar, referencia de calidad |

No se han encontrado en la informacion disponible comparativas con otros modelos de 3B no pertenecientes a la familia Granite 4.2.

## Limitaciones y advertencias
- La cuantizacion W4A16 introduce deriva respecto al modelo original: la model card reporta un 9,2 % de palabras cambiadas y un drift de 114,7, por lo que la salida puede diferir del modelo sin cuantizar.
- Los sesgos conocidos del modelo base Granite 4.2 3B no se documentan en la informacion proporcionada; al heredar el comportamiento del original, cabe esperar sesgos similares a los de ese modelo.
- Riesgo de alucinacion: no se han publicado estudios especificos sobre alucinacion para esta version cuantizada; el modelo base tambien puede alucinar en tareas factuales.
- Requiere una version reciente de vLLM (0.36.0rc1.dev475 o posterior) con configuracion de kernel especifica, lo que limita la portabilidad frente a formatos como GGUF.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y aviso correspondiente; no se detallan restricciones adicionales.
- Uso en produccion: las mediciones de rendimiento se limitan a una unica GPU (RTX 5090); no se documenta comportamiento en hardware AMD, Intel o Apple para esta variante concreta (si existen repositorios GGUF y MLX alternativos del mismo autor).
- La model card advierte de que versiones antiguas de vLLM podrian no reconocer el modelo; se recomienda fijar la version en despliegues de produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16
- Modelo base: ibm-granite/granite-4.2-3b (https://huggingface.co/ibm-granite/granite-4.2-3b)
- Variante W4A16-L: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16-L
- Variante NVFP4: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-NVFP4
- Variante GGUF: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-GGUF
- Variante MLX oQ4e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ4e
