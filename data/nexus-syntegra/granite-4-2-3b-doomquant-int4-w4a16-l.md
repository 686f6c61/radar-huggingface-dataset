# nexus-syntegra/Granite-4.2-3B-DoomQuant-INT4-W4A16-L

## Resumen

Granite-4.2-3B-DoomQuant-INT4-W4A16-L es una cuantizacion de 4 bits del modelo base ibm-granite/granite-4.2-3b, publicada por el usuario nexus-syntegra bajo el metodo propietario DoomQuant. El modelo original de IBM Granite 4.2 tiene 3.659.737.600 parametros y una ventana de contexto de 131.072 tokens, y esta pensado para generacion de texto y conversacion multilingue en 12 idiomas. La cuantizacion reduce el peso del modelo de 7,32 GB a 2,43 GB (un 67% menos) manteniendo la misma ventana de contexto.

La version W4A16-L aplica cuantizacion de pesos a int4 con activaciones en fp16 (W4A16) y un esquema de precision mixta que, segun el autor, conserva un 92,7% de coincidencia con el modelo original en la eleccion del siguiente token, medido sobre 274.050 tokens de texto no visto durante el proceso de cuantizacion. El autor reporta 409 tokens/s en generacion con una sola conversacion y 16.914 tokens/s en lote de 128 conversaciones sobre una NVIDIA RTX 5090, frente a 191 y 13.907 tokens/s del modelo original.

Su relevancia practica radica en que permite desplegar un modelo de 3B con contexto de 131K en GPUs de consumo RTX 30 series o superiores mediante vLLM, con un formato estandar compatible con compressed-tensors y sin necesidad de instalar componentes adicionales. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Granite 4.2 3B) |
| Parametros totales | 3.659.737.600 (en el modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | INT4 W4A16 (pesos int4, activaciones fp16) con precision mixta, media de 5,31 bits por parametro |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, formato compressed-tensors para vLLM |

## Arquitectura y entrenamiento

El modelo base ibm-granite/granite-4.2-3b es un transformer de 3.659.737.600 parametros con una ventana de contexto de 131.072 tokens. La version publicada en este repositorio no reentrena el modelo: aplica una cuantizacion post-entrenamiento mediante el metodo DoomQuant, que segun el autor ajusta cada version del modelo al hardware y al motor de inferencia concreto (en este caso vLLM en GPU NVIDIA RTX 30 series o superiores). El esquema W4A16 cuantiza los pesos a 4 bits y mantiene las activaciones en 16 bits, con una precision media resultante de 5,31 bits por parametro.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se detalla que capas o modulos reciben mayor precision dentro del esquema de precision mixta, mas alla de que el backend de kernel usado es "humming" para mixed_precision.

## Capacidades

- Generacion de texto y conversacion multilingue en 12 idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino).
- Razonamiento y respuesta a preguntas con ventana de contexto larga de 131.072 tokens.
- Modo conversacional (pipeline_tag: text-generation, etiqueta conversational).
- No se documentan en la model card capacidades de vision, audio, tool calling ni uso como agente; deben considerarse no disponibles salvo verificacion adicional con el modelo base.
- Servido mediante API compatible con OpenAI a traves de vLLM (`/v1/chat/completions`).

## Casos de uso

- Atencion al cliente multilingue: el modelo puede mantener conversaciones multi-turno en 12 idiomas con hasta 131.072 tokens de contexto, lo que permite incluir historiales largos o documentacion de producto sin truncar. La cuantizacion reduce el coste de servir el modelo en una sola GPU.
- Resumen y analisis de documentos largos: con 131K tokens de ventana se pueden procesar informes extensos, contratos o articulos completos en una unica pasada, y el formato W4A16 reduce el peso en disco y en VRAM respecto al modelo original.
- Despliegue en hardware de consumo: al ocupar 2,43 GB en disco y ejecutarse en RTX 30 series o superiores, es viable montar un asistente local en una estacion de trabajo con una sola GPU consumer.
- Prototipado de aplicaciones con vLLM: el modelo es cargable por vLLM 0.36.0rc1.dev475+g83481a0be o posterior sin instalaciones extra, lo que facilita iterar sobre endpoints compatibles con OpenAI.
- Generacion de texto en produccion con alta concurrencia: el autor reporta 16.914 tokens/s en lote de 128 conversaciones sobre RTX 5090, cifra superior a los 13.907 tokens/s del modelo original, lo que lo hace adecuado para cargas de inferencia concurrentes.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye junto a las versiones W4A16 y NVFP4 del mismo modelo, con metricas de fidelidad (drift) y velocidad, lo que permite elegir la variante segun restricciones de memoria o de throughput de lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas propias de fidelidad y velocidad frente al modelo original, medidas sobre 274.050 tokens de texto no visto:

| Metrica | W4A16-L | W4A16 | NVFP4 | Original |
|---|---:|---:|---:|---:|
| Tamano de descarga | 2,43 GB | 2,27 GB | 2,43 GB | 7,32 GB |
| Coincidencia con el siguiente token (de 100) | 92,7 | 90,8 | 88,9 | 100 |
| Drift (menor es mejor) | 78,1 | 114,7 | 149,1 | 0 |
| Generacion, 1 chat (tokens/s) | 409 | 423 | 269 | 191 |
| Generacion, 128 chats (tokens/s totales) | 16.914 | no disponible | no disponible | 13.907 |
| Lectura de prompt (tokens/s) | 32.841 | 32.779 | 75.122 | 30.686 |
| Bits medios por parametro | 5,31 | no disponible | no disponible | 16 |

Las cifras de velocidad fueron medidas por el autor en una NVIDIA GeForce RTX 5090 y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica explicitamente en la model card; el peso en disco de los pesos cuantizados es de 2,43 GB, por lo que la VRAM necesaria sera mayor al anadir cache KV para la ventana de 131K tokens.
- GPU soportadas segun el autor: NVIDIA RTX 30 series y posteriores. Las cifras de rendimiento se midieron en una RTX 5090.
- Cabe en GPU de consumo: si, en RTX 30 series o superiores segun el autor, siempre que se ajuste la longitud de contexto a la VRAM disponible.
- Opciones de despliegue: vLLM (libreria declarada, probado con vLLM 0.36.0rc1.dev475+g83481a0be) con `--kernel-config '{"linear_backend_per_quant": {"mixed_precision": "humming"}}'`. El autor ofrece variantes GGUF (llama.cpp, Ollama, LM Studio) y MLX (Mac con chip Apple) en repositorios separados.
- Latencia y throughput reportados por el autor en RTX 5090: 409 tokens/s en generacion de una conversacion, 16.914 tokens/s en 128 conversaciones concurrentes y 32.841 tokens/s de lectura de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Coincidencia con siguiente token | Generacion (tokens/s, RTX 5090) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Granite-4.2-3B-DoomQuant-INT4-W4A16-L | 3.659.737.600 (base) | 131.072 | 92,7 / 100 | 409 (1 chat) | apache-2.0 | Hugging Face, vLLM |
| Granite-4.2-3B-DoomQuant-INT4-W4A16 | 3.659.737.600 (base) | no disponible | 90,8 / 100 | 423 (1 chat) | apache-2.0 | Hugging Face |
| Granite-4.2-3B-DoomQuant-NVFP4 | 3.659.737.600 (base) | no disponible | 88,9 / 100 | 269 (1 chat) | apache-2.0 | Hugging Face |
| ibm-granite/granite-4.2-3b (original) | 3.659.737.600 | 131.072 | 100 / 100 | 191 (1 chat) | apache-2.0 | Hugging Face |

No se dispone de datos de comparativas con cuantizaciones de otros metodos (GPTQ, AWQ, ...) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce deriva respecto al modelo original: el autor reporta un 7,3% de cambios en la eleccion del siguiente token y un valor de drift de 78,1 (menor es mejor) frente a 0 del original.
- No se han publicado evaluaciones independientes de las metricas del autor; todas las cifras de rendimiento y fidelidad provienen de la propia model card.
- El modelo base puede alucinar contenido, aunque la model card no detalla tasas concretas ni sesgos conocidos.
- La model card no documenta capacidades de tool calling, agentes ni modo de razonamiento; no deben asumirse sin verificar el comportamiento del modelo base.
- La cuantizacion W4A16-L usa un kernel especifico (`linear_backend_per_quant` con `mixed_precision: humming`); versiones antiguas de vLLM pueden no cargar el modelo correctamente.
- Alcance de uso comercial permitido por la licencia Apache 2.0 del modelo base, siempre que se mantenga la atribucion correspondiente.
- El repositorio tiene 0 descargas en el momento de la consulta y procede de un autor no verificado; conviene validar el comportamiento antes de usarlo en produccion.
- La ventana de contexto de 131.072 tokens es la del modelo base; en la practica, la longitud maxima util dependera de la VRAM disponible para cache KV en la GPU concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-INT4-W4A16-L
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Variante W4A16: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-INT4-W4A16
- Variante NVFP4: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-NVFP4
- Variante GGUF: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-GGUF
- Variante MLX: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ4e
