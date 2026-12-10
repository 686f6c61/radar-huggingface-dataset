# Vxtzq/Crowd-v1.6

## Resumen

Crowd-v1.6 es un modelo de lenguaje de aproximadamente 1.000 millones de parametros desarrollado por Vxtzq en el marco del proyecto comunitario CrowdGPT. Se trata de la tercera arquitectura publicada de este proyecto de entrenamiento distribuido, en el que distintos participantes aportan capacidad de computo para entrenar de forma colectiva un unico modelo compartido. A diferencia de una publicacion convencional de pesos ya entrenados, Crowd-v1.6 se distribuye con pesos parcialmente entrenados: su proposito es servir como definicion comun de arquitectura y formato de pesos que los clientes de CrowdGPT descargan y siguen entrenando.

El modelo se ha entrenado hasta la fecha con aproximadamente 10.000 millones de tokens y utiliza una arquitectura transformer densa con 24 capas, dimension oculta de 1536, atencion con Grouped-Query Attention (16 cabezas de consulta y 4 de clave/valor), codificacion posicional rotatoria (RoPE), MLP SwiGLU y atado de pesos entre la capa de entrada y la de salida. El vocabulario es de 151.669 tokens y la longitud maxima de secuencia es de 2048 tokens.

La relevancia de este modelo es principalmente experimental y de investigacion sobre entrenamiento distribuido y colaborativo, no de uso en produccion. El propio autor advierte de que los pesos actuales contienen conocimiento linguistico parcial y que no debe esperarse una generacion de texto plenamente coherente. El repositorio ocupa 181,4 GB y el modelo se publica bajo licencia GPL-3.0 segun los metadatos de Hugging Face, aunque la model card menciona MIT, una discrepancia que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (causal) con Grouped-Query Attention, RoPE y SwiGLU |
| Parametros totales | 1.007.787.392 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16: model_bf16.safetensors y engram_bf16.safetensors) |
| Idiomas soportados | Codigo de idioma declarado "ia"; cobertura real no disponible |
| Licencia | GPL-3.0 en los metadatos de Hugging Face; la model card indica MIT (discrepancia) |
| Formato de pesos | safetensors (bf16) |

Otros datos de arquitectura: vocabulario de 151.669 tokens, dimension oculta 1536, 24 capas, 16 cabezas de atencion, 4 cabezas KV, dimension de cabeza 96, dimension oculta del MLP 2560, atado de pesos activado, inicializacion normal con sigma 0.02 y una memoria de "engrams" de aproximadamente 350 millones de parametros en CPU con 227.865 buckets.

## Arquitectura y entrenamiento

Crowd-v1.6 es un transformer causal denso. Cada bloque combina LayerNorm previo a la atencion y al MLP, atencion con Grouped-Query Attention (16 cabezas de consulta compartiendo 4 cabezas de clave/valor, lo que reduce el coste de memoria de la cache KV) con RoPE y atencion causal troceada, y un MLP SwiGLU de dimension intermedia 2560. El modelo usa atado de pesos entre el embedding de entrada y la proyeccion de salida, lo que reduce el numero de parametros unicos.

Una peculiaridad tecnica es el modulo EngramMemory: una tabla de embedding dispersa de 227.865 buckets y dimension 1536 que reside en CPU y se consulta mediante hashing de pares de tokens consecutivos. Segun el codigo de inferencia publicado, esta memoria de "engrams" aporta aproximadamente 350 millones de parametros en CPU y se combina con la salida del transformer. El entrenamiento se ha realizado hasta la fecha sobre unos 10.000 millones de tokens, empleando los datasets openbmb/Ultra-FineWeb-L3, HuggingFaceFW/fineweb y Vxtzq/CrowdGPT. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni sobre la composicion exacta del dataset mas alla de los nombres citados. El estado del modelo es "entrenamiento en curso", por lo que los pesos son parciales.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el estado parcial de entrenamiento (el autor advierte de coherencia reducida).
- Razonamiento y conocimiento linguistico incipiente, fruto de los aproximadamente 10.000 millones de tokens vistos.
- Soporte de conversacion declarado en los tags del repositorio (conversational), aunque sin garantias de calidad por el entrenamiento incompleto.
- Memoria de "engrams" basada en hashing de pares de tokens, orientada a reforzar la recuperacion de secuencias frecuentes.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues no verificadas; el unico codigo de idioma declarado es "ia".

## Casos de uso

- Investigacion en entrenamiento distribuido: el modelo sirve como definicion comun de arquitectura y pesos para que multiples clientes de CrowdGPT contribuyan al entrenamiento colectivo, que es su proposito declarado.
- Experimentacion academica con arquitecturas transformer de ~1B: su configuracion concreta (GQA 16/4, RoPE, SwiGLU, atado de pesos) permite estudiar el efecto de estas decisiones en modelos de escala media.
- Estudio de mecanismos de memoria externa: el modulo EngramMemory con tabla en CPU y hashing de pares de tokens es un caso practico para investigar memorias de recuperacion desacopladas del transformer.
- Reproduccion de pipelines de preentrenamiento: los checkpoints parciales permiten validar infraestructuras de entrenamiento y reanudacion antes de escalar a modelos mayores.
- Pruebas de integracion de codigo de inferencia personalizado: el repositorio incluye codigo de inferencia propio que puede usarse para validar cargas de safetensors y ejecucion en PyTorch.
- Docencia sobre arquitecturas transformer: la simplicidad del codigo publicado (atencion, SwiGLU, bloque y memoria) lo hace util como material didactico de implementacion desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 2 GB para los pesos del transformer (1.000 millones de parametros) mas la cache KV y activaciones; el modulo de engrams (aproximadamente 350 millones de parametros) reside en CPU.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16, como RTX 3060, RTX 4060 o superiores; A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas de VRAM.
- Opciones de despliegue: el codigo de inferencia publicado es PyTorch puro con safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el autor indica que el codigo de inferencia se deprecara en versiones futuras.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Crowd-v1.6 | ~1.000 M | 2048 | GPL-3.0 (metadatos) / MIT (model card) | Entrenamiento parcial |
| TinyLlama-1.1B | ~1.100 M | 2048 | Apache 2.0 | Entrenado y publicado |
| Llama 3.2 1B | ~1.200 M | 128.000 | Llama 3.2 Community License | Entrenado y publicado |
| Qwen2.5-1.5B | ~1.500 M | 32.768 | Apache 2.0 | Entrenado y publicado |

La comparacion es orientativa: Crowd-v1.6 es un checkpoint de entrenamiento en curso, por lo que no es directamente equiparable a modelos ya finalizados como TinyLlama, Llama 3.2 1B o Qwen2.5-1.5B en terminos de calidad de generacion. Su contexto de 2048 tokens es notablemente inferior al de las alternativas modernas.

## Limitaciones y advertencias

- Pesos parcialmente entrenados: el autor advierte explicitamente de que el modelo no debe esperar generar texto muy coherente.
- Riesgo elevado de alucinacion y de salidas degeneradas por el estado incompleto del preentrenamiento.
- Contexto limitado a 2048 tokens, insuficiente para tareas de contexto largo.
- Idiomas soportados no verificados; el unico codigo declarado es "ia".
- Discrepancia de licencia: los metadatos indican GPL-3.0 y la model card menciona MIT; conviene aclararlo antes de cualquier uso comercial, y en todo caso GPL-3.0 impone obligaciones de copyleft.
- El codigo de inferencia publicado se declara para pruebas y sera deprecado en versiones futuras.
- No se documentan sesgos conocidos, datos de evaluacion de seguridad ni procesos de alineacion (RLHF/DPO).
- No apto para produccion en su estado actual.

## Enlaces

- Hugging Face: https://huggingface.co/Vxtzq/Crowd-v1.6
- Repositorio GitHub: https://github.com/Vxtzq/CrowdGPT
- Sitio del proyecto: https://crowdgpt.net
