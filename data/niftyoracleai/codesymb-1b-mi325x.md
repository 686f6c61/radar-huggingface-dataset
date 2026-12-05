# NiftyOracleAI/CodeSymb-1B-MI325X

## Resumen

CodeSymb-1B es un modelo de lenguaje de 1,18 mil millones de parámetros entrenado desde cero por NiftyOracle AI, un proyecto independiente, sobre un sistema Supermicro H14 8U equipado con 8 GPU AMD Instinct MI325X dentro del programa Supermicro JumpStart. El modelo se presenta como un experimento de preentrenamiento de un modelo de código en hardware AMD con ROCm, y su interes principal es documental: demuestra que es viable entrenar un transformer decoder-only de este tamano en aceleradores Instinct MI325X con un throughput sostenido de 488-508K tokens/s y un MFU mediano del 34,6%.

El checkpoint publicado corresponde a un estado intermedio de preentrenamiento: 151,28B tokens de un plan de 300B, sin instruction tuning y sin evaluacion. La arquitectura es un transformer decoder-only de 16 capas, hidden size 2.048, FFN SwiGLU de 8.192, atencion GQA con 16 cabezas de query y 4 de key/value, RMSNorm pre-norm y RoPE con base 500.000. El contexto de preentrenamiento es de solo 2.048 tokens, con 4.096 planificados para la fase de fine-tuning.

La relevancia actual del modelo es doble: por un lado, es un artefacto de investigacion sobre eficiencia de entrenamiento en AMD; por otro, incluye un dataset de SFT de 22,48B tokens y un pool de preentrenamiento de 189,5B tokens publicados junto a los pesos, lo que lo convierte en material util para quien quiera reproducir o continuar el entrenamiento. No es un modelo para produccion ni para uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (pre-norm, SwiGLU, GQA) |
| Parametros totales | 1,18B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (preentrenamiento); 4.096 planificados para fine-tuning |
| Tipos de cuantizacion | No disponible (solo checkpoints BF16/FP32 en formato propio) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch propios (`.pt`), no compatibles con `transformers` |
| Capas | 16 |
| Hidden size | 2.048 |
| Feed-forward | SwiGLU, 8.192 |
| Atencion | 16 cabezas query, 4 cabezas key/value (GQA) |
| Normalizacion | RMSNorm pre-norm |
| Posiciones | RoPE, base 500.000 |
| Vocabulario | 50.000 tokens SentencePiece (padding a 50.048), embeddings de entrada y salida no atados |
| Tokens entrenados | 151,28B de 300B planificados |
| Precision de entrenamiento | BF16 autocast con pesos maestros FP32, AdamW fusionado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 16 capas y hidden size 2.048, usando SwiGLU en la FFN con dimension intermedia 8.192, atencion grouped-query (16 cabezas de query, 4 de key/value) y RMSNorm pre-norm. Las posiciones se codifican con RoPE de base 500.000, lo que en teoria permite extrapolar a contextos mayores, aunque el entrenamiento solo cubre 2.048 tokens. El vocabulario es de 50.000 tokens SentencePiece con embeddings de entrada y salida independientes.

El entrenamiento se hizo con prediccion del siguiente token y entropia cruzada, batch de 48 secuencias de 2.048 tokens por GPU en 8 GPU (786.432 tokens por paso, sin acumulacion de gradientes), BF16 con pesos maestros FP32 y AdamW fusionado. El paralelismo fue DDP de PyTorch con `torch.compile` y GEMMs ajustadas con PyTorch TunableOp. La perdida bajo de 5,33 en el paso 20 a 1,065 a los 151,28B tokens, con 89,7 horas de entrenamiento en una ventana de aproximadamente 111 horas (16-20 de noviembre de 2026). El throughput mediano fue de 488-508K tokens/s segun la fase, con un MFU mediano del 34,6% y maximo del 35,5%.

La composicion de datos combina codigo y texto web: The Stack v2 (17 lenguajes de programacion), issues y commits de StarCoder, FineWeb, FineWeb-Edu y OpenWebMath, con aproximadamente un 64% de codigo en el pool formateado. Un detalle tecnico destacable es el codec de espacios en blanco introducido a partir de 130,7B tokens: el tokenizer normalizaba saltos de linea, tabuladores y secuencias de espacios, lo que rompe codigo como Python; para corregirlo, 7 IDs de token que nunca aparecian en los datos recibieron significados fijos (salto de linea, tabulador, 1, 2, 4, 8 y 16 espacios), sin cambiar el vocabulario. Como los datos cambiaron en ese punto, la perdida antes y despues de 130,7B no es directamente comparable.

## Capacidades

- Generacion de texto autoregresiva con prediccion del siguiente token; el modelo completa texto, no sigue instrucciones.
- Generacion y continuacion de codigo en 17 lenguajes de programacion presentes en The Stack v2, con soporte de saltos de linea e indentacion gracias al codec de espacios en blanco.
- Capacidad matematica basica adquirida por la inclusion de OpenWebMath en el preentrenamiento.
- Razonamiento en formato de trazas dentro de etiquetas think: presente en el dataset de SFT v4 (2,32B tokens de codigo con razonamiento y 1,76B de matematicas con razonamiento), pero aun no incorporado al checkpoint publicado.
- Question answering con documentos y citas (HotpotQA, SQuAD v2, MS MARCO): solo en el dataset de SFT, no en el checkpoint base.
- Tool calling / function calling: no disponible en el checkpoint publicado.
- Soporte de agentes y razonamiento multi-paso: no disponible en el checkpoint publicado.
- Capacidades multilingues: limitadas al ingles como idioma natural; el codigo cubre varios lenguajes de programacion.
- Sin vision ni audio.

## Casos de uso

- Investigacion sobre eficiencia de entrenamiento en AMD: el repositorio incluye el informe de benchmark con throughput por fase, reinicios y pipeline de datos, util para equipos que evaluen Instinct MI325X frente a GPU NVIDIA en cargas de preentrenamiento de modelos pequenos.
- Reproduccion y continuacion del preentrenamiento: el checkpoint `pretrain_latest.pt` incluye pesos, estado del optimizador y posicion de datos, lo que permite reanudar el entrenamiento hacia los 300B tokens planificados sin recalcular el estado.
- Estudio del codec de espacios en blanco: los 7 IDs reservados para saltos de linea, tabuladores y espacios son un caso concreto para investigar como afecta la tokenizacion a la generacion de codigo Python y otros lenguajes sensibles a la indentacion.
- Fine-tuning supervisado sobre el dataset SFT v4: los 22,48B tokens con 29,35M muestras unicas, contexto de 4.096 y categorias etiquetadas (chat, codigo, razonamiento, matematicas, QA con documentos) permiten experimentar con recetas de SFT sin construir el dataset desde cero.
- Generacion de codigo asistida en entornos controlados: como modelo base, puede completar fragmentos de codigo con indentacion correcta, adecuado para prototipos de autocompletado siempre que se valide la salida.
- Benchmarking de infraestructura ROCm: el modelo y sus scripts de lanzamiento sirven como carga de trabajo reproducible para medir latencia, throughput y estabilidad de un clúster de 8 GPU MI325X con ROCm 6.3 y PyTorch 2.9.1.
- Experimentos de destilacion o inicializacion: al ser un modelo de 1,18B con licencia Apache 2.0 y pesos publicados, puede usarse como inicializacion para modelos especializados en codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no ha sido evaluado. Los unicos datos de rendimiento publicados son de entrenamiento:

| Metrica | Valor |
|---|---|
| Throughput | 488-508K tokens/s (mediana por fase) |
| MFU mediano | 34,6% |
| MFU maximo | 35,5% |
| Perdida en paso 20 | 5,33 |
| Perdida a 151,28B tokens | 1,065 |
| Tiempo de entrenamiento | 89,7 h en una ventana de ~111 h |
| Hardware | 8x AMD Instinct MI325X (256 GB HBM3e cada una), 2x AMD EPYC 9575F |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,4 GB solo para pesos (1,18B parametros x 2 bytes), mas activaciones y cache KV; en la practica, menos de 8 GB para contexto de 2.048 tokens.
- VRAM estimada en FP32: aproximadamente 4,7 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para inferencia en BF16 o FP16. Para entrenamiento o fine-tuning, se recomienda al menos una A100 40 GB, H100 o AMD MI300X/MI325X.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, siempre que se implemente el codigo del modelo.
- Opciones de despliegue: no hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI, porque los checkpoints usan un formato PyTorch propio y el codigo del modelo se distribuye en `backup/state_final.tgz`. El ejemplo de carga de la model card usa PyTorch puro con decodificacion greedy y sin cache KV.
- Latencia y throughput de inferencia: no disponibles. El ejemplo publicado no usa cache KV, por lo que la generacion es lenta; no se han publicado mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| CodeSymb-1B | 1,18B | 2.048 | Apache 2.0 | PyTorch propio | Base, 151,28B/300B tokens, sin evaluar |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | safetensors, GGUF | Instruct disponible, ampliamente evaluado |
| Qwen2.5-Coder-1.5B | 1,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Base e instruct, evaluado en HumanEval y MBPP |
| StarCoder2-3B | 3B | 16.384 | BigCode OpenRAIL-M | safetensors | Base e instruct, evaluado |

La comparacion es orientativa: CodeSymb-1B no ha sido evaluado y su contexto es cuatro veces menor que el de Qwen2.5-Coder-1.5B y ocho veces menor que el de SmolLM2-1.7B. Su ventaja diferencial no es el rendimiento, sino la publicacion conjunta de los pesos intermedios, el estado completo del optimizador y los datasets de preentrenamiento y SFT.

## Limitaciones y advertencias

- Modelo base a mitad de entrenamiento: completa texto, no sigue instrucciones ni mantiene conversaciones. La model card advierte explicitamente de que no debe usarse en produccion.
- Sin evaluacion: no hay resultados de MMLU, HumanEval, GSM8K ni ningun otro benchmark, por lo que se desconoce su calidad real frente a alternativas.
- Contexto corto: 2.048 tokens en preentrenamiento, insuficiente para tareas de codigo con archivos grandes o conversaciones multi-turno.
- Solo ingles como idioma natural; el rendimiento en otros idiomas no esta documentado.
- Perdida no comparable antes y despues de 130,7B tokens por el cambio de datos y la introduccion del codec de espacios en blanco, lo que complica interpretar la curva de entrenamiento.
- Riesgo de alucinacion: no medido, pero esperable en un modelo base de 1,18B sin alineacion.
- Sesgos conocidos: no documentados. El dataset incluye texto web (FineWeb, FineWeb-Edu) y codigo de The Stack v2, con los sesgos habituales de esas fuentes.
- Formato propietario: no es compatible con `transformers`, vLLM, llama.cpp ni Ollama, lo que limita su adopcion en pipelines existentes. El propio ejemplo de carga de la model card no se ha ejecutado fuera del entorno de entrenamiento.
- Repositorio de 1.649,6 GB: descargar el modelo completo requiere un espacio de almacenamiento considerable; los checkpoints individuales son mucho mas pequenos, pero el pool de datos y el estado de entrenamiento dominan el tamano.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo sin evaluar y sin alineacion, el riesgo de calidad en produccion recae en quien lo integre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NiftyOracleAI/CodeSymb-1B-MI325X
- Perfil del autor: https://huggingface.co/NiftyOracleAI
- Informe de benchmark (incluido en el repo): CodeSymb_MI325X_Benchmark_Report.pdf
- Diagrama de estado del entrenamiento (incluido en el repo): CodeSymb_MI325X_status.png
- Codigo y scripts de entrenamiento (incluidos en el repo): backup/state_final.tgz
- The Stack v2: https://huggingface.co/datasets/bigcode/the-stack-v2
- FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- StarCoder: https://huggingface.co/bigcode/starcoder
- Supermicro JumpStart: no disponible
