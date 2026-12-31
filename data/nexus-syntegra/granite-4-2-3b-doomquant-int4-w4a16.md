# nexus-syntegra/Granite-4.2-3B-DoomQuant-INT4-W4A16

## Resumen

Granite-4.2-3B-DoomQuant-INT4-W4A16 es una cuantizacion de 4 bits del modelo base ibm-granite/granite-4.2-3b, publicada por nexus-syntegra bajo el metodo propio DoomQuant. Convierte un modelo de aproximadamente 3,66 mil millones de parametros (7,32 GB en precision original) en un checkpoint de 2,27 GB, un 69 % mas pequeno, manteniendo la misma ventana de contexto de 131.072 tokens.

El objetivo es doble: reducir la huella de memoria para que el modelo quepa en GPU de consumo NVIDIA RTX 30 y posteriores, y mejorar el rendimiento de inferencia. Segun los datos del autor, en una RTX 5090 el modelo cuantizado genera 423 tokens por segundo con una sola conversacion frente a 191 del original, y alcanza 17.191 tokens por segundo con 128 conversaciones concurrentes frente a 13.907 del original.

Es relevante porque demuestra cuantizacion INT4 con pesos cuantizados y activaciones en FP16 (W4A16) mediante compressed-tensors para vLLM, con una perdida medida de fidelidad: coincide con el siguiente token del modelo original un 90,8 % de las veces. Usa la licencia Apache 2.0 del modelo base y soporta doce idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (cuantizacion de ibm-granite/granite-4.2-3b; no se detalla la arquitectura del modelo base) |
| Parametros totales | 3.659.737.600 (segun model card) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | INT4 W4A16 (4,96 bits por parametro de media), formato compressed-tensors |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) para vLLM; el mismo modelo se distribuye tambien en GGUF, MLX y NVFP4 en otros repos |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Granite 4.2 3B (no se especifica si es transformer denso, hibrilo u otra familia), por lo que ese dato queda como no disponible. Lo que si se detalla es el proceso de cuantizacion: se parte de ibm-granite/granite-4.2-3b y se aplica DoomQuant en configuracion W4A16, es decir, pesos en INT4 con activaciones en 16 bits, empaquetados con el formato compressed-tensors que consume vLLM.

El autor indica que la cuantizacion se disena por separado para cada modelo y cada runtime, y que la evaluacion se realiza sobre texto no visto durante el proceso: 274.050 tokens de validacion. No se mencionan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas como decodificacion especulativa, atencion lineal o SSM. Tampoco se detalla el algoritmo exacto de DoomQuant mas alla del nombre y de las metricas publicadas.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, con tag conversational en los metadatos del repo).
- Inferencia de largo contexto: hasta 131.072 tokens, util para documentos extensos y conversaciones de muchas vueltas.
- Soporte multilingue en doce idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Capacidad de escritura a throughput alto: 423 tokens/s con una conversacion y 17.191 tokens/s con 128, medido en RTX 5090.
- Compatibilidad directa con el servidor vLLM y su API compatible con OpenAI (chat/completions).
- No se mencionan en la model card capacidades de vision, audio, tool calling, function calling ni agentes multi-paso; se consideran no disponibles en la informacion proporcionada.
- El modelo base es de la familia Granite 4.2 de IBM, pero la ficha no aporta detalle adicional sobre capacidades especificas de razonamiento, codigo o matematicas.

## Casos de uso

- Atencion al cliente multilingue: el modelo gestiona conversaciones en doce idiomas con 131.072 tokens de contexto, lo que permite mantener historiales largos y documentacion de producto sin truncar; los 423 tokens/s en una sola conversacion reducen la latencia percibida.
- Servicio de chat con alta concurrencia en una sola GPU: los 17.191 tokens/s con 128 conversaciones simultaneas medidos en RTX 5090 lo hacen adecuado para un endpoint compartido de prototipado o entornos de desarrollo interno sobre hardware de consumo.
- Procesamiento de documentos largos: analisis y resumen de contratos, informes o bases de conocimiento de hasta 131.072 tokens, con la ventaja de cargar el modelo en 2,27 GB de VRAM.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en RTX 30 y posteriores, permite ejecutar un modelo de 3,6 mil millones de parametros en local para asistencia de redaccion y generacion de texto sin depender de la nube.
- Generacion de contenido en varios idiomas: redaccion de borradores, textos de marketing o descripciones en espanol, aleman, frances, japones, arabe, etc., sirviendose de la cobertura de doce idiomas del modelo base.
- Integracion en pipelines existentes de vLLM: por ser un checkpoint compressed-tensors con libreria vllm, se puede servir con el mismo comando de vLLM y exponer la API OpenAI-compatible para aplicaciones ya desarrolladas sobre ella.
- Evaluacion comparativa de cuantizaciones: al ofrecer el autor tres formatos (W4A16, W4A16-L y NVFP4) con metricas de drift y velocidad, sirve como caso de estudio reproducible para decidir el compromiso entre fidelidad y rendimiento.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el modelo cuantizado con el original en tareas de fidelidad y velocidad de inferencia, no en benchmarks academicos (MMLU, HumanEval, GSM8K).

| Metrica | W4A16 | Original | W4A16-L | NVFP4 |
|---|---:|---:|---:|---:|
| Descarga | 2,27 GB | 7,32 GB | 2,43 GB | 2,43 GB |
| Mismo siguiente token, de 100 | 90,8 | 100 | 92,7 (7,3 de cambio) | 88,9 (11,1 de cambio) |
| Drift (menor mejor) | 114,7 | 0 | 78,1 | 149,1 |
| Generacion, 1 chat (tokens/s) | 423 | 191 | 409 | 269 |
| Generacion, 128 chats (tokens/s total) | 17.191 | 13.907 | no disponible | no disponible |
| Lectura, tokens/s | 32.779 | 30.686 | 32.841 | 75.122 |
| Bits por parametro | 4,96 | 16 | no disponible | no disponible |

Notas de medicion segun el autor: velocidades medidas en una NVIDIA GeForce RTX 5090; la fidelidad se midio cargando el modelo y evaluandolo sobre 274.050 tokens de texto no utilizado en la cuantizacion; el drift es una puntuacion propia (0 es copia perfecta). No se publican resultados de benchmarks estandar, MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos: la descarga es de 2,27 GB, por lo que los pesos en INT4 W4A16 ocupan aproximadamente esa cantidad; la VRAM total necesaria sera mayor por cache KV y activaciones, que dependen de la longitud de contexto y del batch (no se da una cifra exacta).
- GPU recomendadas: NVIDIA RTX 30 y posteriores (requisito indicado por el autor para este formato); las mediciones publicadas se hicieron en una RTX 5090.
- GPU de consumo: si, cabe en GPU de consumo de la serie RTX 30 o superior, aunque no se especifican modelos concretos ni VRAM minima verificada.
- Opciones de despliegue: vLLM es el runtime objetivo (probado con vLLM 0.36.0rc1.dev475+g83481a0be); el mismo modelo se ofrece en GGUF para llama.cpp, Ollama y LM Studio, y en MLX para chips Apple M1 o posteriores, en repos separados.
- Configuracion de vLLM indicada por el autor: `--kernel-config '{"linear_backend_per_quant": {"mixed_precision": "humming"}}`.
- Latencia y throughput: 423 tokens/s en generacion con una conversacion y 17.191 tokens/s con 128 conversaciones; 32.779 tokens/s de lectura (prefill) con la configuracion medida en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Runtime | Fidelidad / rendimiento |
|---|---|---|---|---|---|---|
| Granite-4.2-3B-DoomQuant-INT4-W4A16 | 3,66 mil millones | 131.072 | 2,27 GB | Apache 2.0 | vLLM | 90,8 % mismo siguiente token; 423 tokens/s (1 chat) |
| Granite-4.2-3B-DoomQuant-INT4-W4A16-L | 3,66 mil millones | 131.072 | 2,43 GB | Apache 2.0 | vLLM | 92,7 % mismo siguiente token; drift 78,1; 409 tokens/s |
| Granite-4.2-3B-DoomQuant-NVFP4 | 3,66 mil millones | 131.072 | 2,43 GB | Apache 2.0 | vLLM | 88,9 % mismo siguiente token; 269 tokens/s; lectura 75.122 tokens/s |
| ibm-granite/granite-4.2-3b (original) | 3,66 mil millones | 131.072 | 7,32 GB | Apache 2.0 | vLLM y otros | Referencia; 191 tokens/s (1 chat), 13.907 con 128 |

Las alternativas son las otras versiones DoomQuant del mismo modelo base y el modelo original; no se dispone en la informacion proporcionada de comparaciones con cuantizaciones de terceros ni con modelos de distinta familia.

## Limitaciones y advertencias

- Perdida de fidelidad: el modelo elige un token distinto al original en el 9,2 % de los casos (drift 114,7); esto puede acumularse en generaciones largas y provocar derivas semanticas o alucinaciones mayores que el modelo sin cuantizar.
- No se han publicado evaluaciones en benchmarks estandar (MMLU, HumanEval, GSM8K) ni pruebas de riesgo de alucinacion; la unica evidencia de calidad es la metrica de coincidencia de siguiente token del autor.
- Sesgos: no se documentan analisis de sesgos de la cuantizacion ni del modelo base en la informacion disponible.
- Compatibilidad de runtime restringida: requiere vLLM reciente (probado con 0.36.0rc1.dev475+g83481a0be); versiones antiguas pueden no reconocer el formato compressed-tensors.
- Requisito de hardware: el autor indica que el formato funciona en NVIDIA RTX 30 y posteriores, por lo que no es utilizable directamente en GPU anteriores ni en Apple Silicon (para eso existen los repos GGUF y MLX).
- Licencia Apache 2.0: permite uso comercial, pero se debe cumplir con las obligaciones de atribucion y avisos de la licencia; no hay restricciones adicionales conocidas de uso.
- Modelo con 0 descargas y 1 like en el momento de esta ficha: no hay comunidad ni reportes independientes de estabilidad en produccion.
- Contexto de 131.072 tokens anunciado, pero no se detalla el impacto en memoria del cache KV a esa longitud ni si la calidad se degrada en contextos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-INT4-W4A16
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Variante W4A16-L: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-INT4-W4A16-L
- Variante NVFP4: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-NVFP4
- Variante GGUF: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-GGUF
- Variante MLX: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ4e
- No se han encontrado papers, blogs ni repositorios externos adicionales en la informacion proporcionada.
