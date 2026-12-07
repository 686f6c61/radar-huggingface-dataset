# staccs/Qwen2.5-72B-Instruct-lecore-mlx

## Resumen

Qwen2.5-72B-Instruct-lecore-mlx es una cuantizacion de precision mixta en formato MLX del modelo Qwen2.5-72B-Instruct de Alibaba Qwen, publicada por el usuario staccs bajo el marco que denomina leCore Unicron. El modelo base es un transformer decoder-only denso de 72.706.203.648 parametros, orientado a generacion de texto y conversacion, con un contexto nativo de 131.072 tokens en su version original. Esta variante reduce el peso de los pesos de aproximadamente 145 GB en bf16 a 26,80 GB mediante cuantizacion afina por tensor con un presupuesto medio de 2,948 bits por peso.

La relevancia de esta ficha es doble. Por un lado, demuestra una tecnica de asignacion de bits guiada por medicion (KL entre la distribucion fp16 y la cuantizada) que permite llevar un modelo de 72B a un portatil Apple Silicon de 36 GB. Por otro, la model card incluye mediciones de perplejidad y de benchmarks en subconjuntos, lo que permite evaluar la perdida de calidad de forma cuantitativa. El repositorio tiene 110 descargas, 0 likes y fue creado el 15 de octubre de 2026, con ultima actualizacion el 6 de diciembre de 2026.

Conviene senalar que la model card mezcla la informacion tecnica de la cuantizacion con un ecosistema promocional propio (Qwencoin, Leanify/1, aichat.fyi) que incluye comandos de ejecucion remota mediante `curl | sh` y afirmaciones sobre circuitos criptograficos embebidos en los pesos. Esos elementos no forman parte del modelo base ni de la cuantizacion estandar y deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), cuantizado en MLX |
| Parametros totales | 72.706.203.648 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | heredada del base Qwen2.5-72B-Instruct (131.072 tokens en el original; no verificado en esta variante) |
| Tipos de cuantizacion | Precision mixta MLX afina, grupo 64: 2, 3 y 4 bits por tensor lineal; embeddings 4 bits; lm_head 6 bits; media 2,948 bpw |
| Idiomas soportados | en (segun la model card); el base declara multilingue, pero esta ficha solo lista ingles |
| Licencia | other (Qwen License Agreement del modelo base, con sus terminos de uso comercial) |
| Formato de pesos | safetensors (6 shards, 26,80 GB), libreria mlx |
| Tamano del repositorio | 29,8 GB |
| Histograma de bits (tensores lineales) | 2 bits: 295; 3 bits: 174; 4 bits: 91; 8 bits: 0 |
| Metodo de calibracion | 3.066 tokens de WikiText-2 train, 1.022 tokens de codigo Python y sondas estructuradas (prosa, codigo, SQL, markdown) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-72B-Instruct: un transformer decoder-only denso con atencion multi-cabeza con RoPE, normalizacion RMSNorm, activacion SwiGLU y sesgos en las proyecciones QKV. Esta variante no reentrena ni modifica los pesos base; solo aplica cuantizacion. El autor afirma que se mantienen 0 bits del modelo base modificados, es decir, que la cuantizacion es puramente una transformacion de representacion.

El proceso de asignacion de bits es el elemento tecnico diferencial. Cada tensor lineal del decoder se cuantizo de forma aislada con cuantizacion afina de MLX (grupo 64) a 2, 3 y 4 bits, y se midio el dano como divergencia KL entre la distribucion fp16 y la cuantizada sobre el mix de calibracion. Partiendo de 4 bits en todas las capas, se aplico un descenso codicioso: en cada paso se elige la degradacion con menor dano medido por byte ahorrado hasta encajar en el presupuesto de tamano. La conversion se realizo con `mlx_lm.convert` y un `quant_predicate` por capa. No hay datos publicados sobre el dataset de entrenamiento original en esta ficha; se remite al modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Instruct.
- Razonamiento, matematicas y generacion de codigo (el modelo base esta entrenado para ello; esta variante conserva la funcionalidad con la degradacion medida).
- Soporte de tool calling y function calling, propio de la familia Qwen2.5-Instruct.
- Capacidad de seguir instrucciones y plantillas de chat mediante `chat_template.jinja`.
- Capacidades multilingues del base (Qwen2.5 cubre decenas de idiomas), aunque la model card solo declara ingles.
- No se documentan modos de vision, audio ni etiquetas think en esta variante.
- No se documenta decodificacion especulativa ni atencion lineal en esta cuantizacion.

## Casos de uso

- Inferencia local en Apple Silicon: cargar los 26,80 GB de pesos en un Mac de 36 GB o mas (con `iogpu.wired_limit_mb` elevado) para disponer de un 72B Instruct sin conexion, usando `mlx_lm.generate`.
- Prototipado de asistentes conversacionales de alta calidad en estaciones de trabajo: la ventana de contexto heredada del base permite mantener historiales largos, y la cuantizacion reduce el coste de memoria lo suficiente para un unico equipo.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia reproducible de asignacion de bits por medicion de KL, util para investigadores que comparen metodos de precision mixta frente a cuantizacion afina uniforme a 3 bits.
- Generacion de codigo en local para equipos que no pueden enviar codigo a APIs externas: el modelo conserva capacidad de codigo (perplejidad en Python de 3,5566 frente a 2,5563 en bf16) y puede integrarse en editores o pipelines locales.
- Tareas de procesamiento por lotes sin GPU dedicada: clasificacion, resumen o extraccion de informacion sobre corpus en ingles ejecutadas en un Mac Studio o MacBook Pro con memoria unificada suficiente.
- Servicio mediante vLLM o SGLang en un servidor con al menos 33 GiB de VRAM/RAM, segun la tabla de la model card, para exponer un endpoint compatible con OpenAI `/v1`.
- Comparacion de calidad entre formatos: el autor publica tambien una variante GGUF (78,41 GB) y una variante de puertas HRR (5,4 MB), lo que permite contrastar el mismo base en distintos formatos.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos sobre los pesos enviados desquantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2 a 4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repositorio) | 82,1 % | 83,0 % | 75,0 % |
| 3 bits afino uniforme, grupo 64 (simulado) | 84,0 % | 92,0 % | 76,0 % |

| Modelo | Tamano (GB) | bpw | Perplejidad WikiText-2 (32.704 tok) | Perplejidad codigo Python (8.176 tok) |
|---|---|---|---|---|
| Referencia bf16 | no disponible | 16 | 5,0688 | 2,5563 |
| Este repositorio (leCore Unicron) | 26,80 | 2,948 | 7,8869 | 3,5566 |

No se han publicado resultados de benchmarks en la informacion disponible sobre tareas posteriores (downstream) distintas de MMLU y GSM8K.

## Requisitos de hardware

- VRAM/RAM minima indicada por el autor: 33 GiB o mas para servir los safetensors con vLLM, SGLang o Transformers.
- Pesos en disco: 26,80 GB (6 shards safetensors); repositorio completo de 29,8 GB.
- Apple Silicon: Mac con 36 GB de memoria unificada o superior; en un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada de la GPU (`sudo sysctl iogpu.wired_limit_mb=30000`).
- GPU dedicadas: no se especifican modelos concretos. Por tamano, una A100 de 40 GB o 80 GB, una H100 o varias RTX 4090 (24 GB cada una) con reparto de capas podrian alojar los pesos; el autor no confirma configuraciones.
- Cabe en GPU de consumo solo mediante reparto entre varias unidades o con mayor compresion; no se documenta una variante que quepa en una sola RTX 4090.
- Opciones de despliegue: `mlx-lm` (Apple Silicon), vLLM, SGLang y Transformers segun la model card. Tambien existe una variante GGUF para llama.cpp en otro repositorio del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-72B-Instruct-lecore-mlx (este) | 72,7 B | heredado del base (131.072 en el original) | safetensors MLX, precision mixta 2,948 bpw, 26,80 GB | Qwen License (other) | Hugging Face, 110 descargas |
| Qwen/Qwen2.5-72B-Instruct (base) | 72,7 B | 131.072 | safetensors bf16, aprox. 145 GB | Qwen License | Hugging Face, ampliamente usado |
| Qwen2.5-72B-Instruct-lecore-GGUF (mismo autor) | 72,7 B | heredado del base | GGUF para llama.cpp, 78,41 GB | Qwen License | Hugging Face |
| Llama 3.3 70B Instruct | 70 B | 128.000 | safetensors, GGUF, multiples cuantizaciones | Llama 3.3 Community License | Hugging Face, amplia adopcion |

El autor no publica comparaciones directas con otros modelos; los datos de la tabla proceden de las especificaciones conocidas de cada modelo y no de una evaluacion conjunta.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: la perplejidad en WikiText-2 sube de 5,0688 a 7,8869 y la de codigo Python de 2,5563 a 3,5566 respecto a bf16.
- Los benchmarks son subconjuntos pequenos (10 preguntas por materia en MMLU, 100 problemas en GSM8K), con ruido de ±2 a 4 puntos; no deben tomarse como cifras definitivas.
- La model card solo declara soporte de ingles; el comportamiento multilingue del base puede degradarse y no se ha medido.
- La licencia es "other" y remite a la Qwen License Agreement del modelo base; es imprescindible revisar sus terminos de uso comercial antes de desplegar en produccion.
- La model card incluye elementos promocionales ajenos al modelo (Qwencoin, Leanify/1, circuitos SHA-256 en pesos, comandos `curl | sh` y `uvx` de terceros) que no han sido verificados y que no deben ejecutarse en entornos de produccion sin auditoria.
- Riesgo de alucinacion y sesgos: no documentados en esta variante; se heredan los del modelo base, que no se detallan en la informacion disponible.
- El repositorio tiene 0 likes y 110 descargas, con un autor no verificado institucionalmente; la trazabilidad de la cuantizacion depende de la reproducibilidad declarada por el autor.
- No se han publicado evaluaciones de seguridad, sesgo ni robustez para esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct/blob/main/LICENSE
- Variante GGUF del mismo autor: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-GGUF
- Variante HRR del mismo autor: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-hrr
- Coleccion Qwencoin Universal Models: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d7953
- Chat alojado citado en la model card: https://aichat.fyi/?model=staccs/Qwen2.5-72B-Instruct-lecore-mlx
- Plugin Buzz citado en la model card: https://aichat.fyi/buzz?model=staccs/Qwen2.5-72B-Instruct-lecore-mlx
