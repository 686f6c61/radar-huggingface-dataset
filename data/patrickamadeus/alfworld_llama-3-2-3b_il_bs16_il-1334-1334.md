# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.1334.1334

## Resumen

alfworld_Llama-3.2-3B_IL_bs16_IL.1334.1334 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el conjunto de datos osunlp/early-experience, en su particion alfworld. El objetivo es especializar el modelo en tareas de agentes sobre ALFWorld, un entorno de tareas domesticas basado en TextWorld donde el modelo debe interpretar observaciones textuales y emitir acciones validas paso a paso.

El modelo emplea aprendizaje por imitacion (imitation learning, IL) sobre filas de experto (estado a accion) y no incorpora etapas de RLHF ni de modelado del mundo implicito. Se trata de un artefacto de investigacion reutilizable: el nombre codifica el benchmark, el modelo base, el algoritmo, el tamano de lote, la etapa y el paso del checkpoint, de modo que la reproducibilidad del entrenamiento queda documentada en el propio identificador.

Con 3.212.749.824 parametros y una ventana de 4.096 tokens, el modelo es pequeno para los estandares actuales, lo que lo hace apto para experimentacion en una sola GPU. Su relevancia radica en servir como referencia base de imitation learning en ALFWorld: la model card reporta una tasa de exito del 73,6 % en valid_seen y del 67,2 % en valid_unseen, cifras que permiten comparar directamente con las variantes de modelado del mundo implicito y autorreflexion del paper asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion posterior posible con herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion causal estandar y tokenizador de Llama 3. El ajuste fino es completo (no LoRA), realizado con LlamaFactory SFT en precision bf16, con optimizador paged AdamW de 8 bits, learning rate 1e-5 con schedule coseno y un 3 % de warmup, longitud maxima de 4.096 tokens y semilla 0. Se entreno durante 1.334 pasos con un lote efectivo de 16 filas, lo que equivale a 1,00 epoca sobre las 21.335 filas de experto liberadas del dataset.

El algoritmo es aprendizaje por imitacion sobre pares (estado, accion) de un experto en ALFWorld. No hay etapas de RLHF, DPO ni modelado del mundo implicito en este checkpoint, a diferencia de otras variantes del paper de referencia. Los datos provienen de osunlp/early-experience (particion alfworld) y se usaron sin modificaciones. El nombre del modelo documenta la etapa unica de entrenamiento (IL.1334.1334), cuyo primer y segundo numero coinciden, lo que indica que el schedule se completo y los pesos no son una instantanea intermedia.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Razonamiento paso a paso sobre observaciones textuales de un entorno domestico simulado (ALFWorld).
- Emision de acciones validas en el espacio de acciones de ALFWorld (ir a, coger, examinar, abrir, calentar, enfriar, limpiar, etc.).
- Planificacion de horizonte corto a medio: la evaluacion se realizo con 50 pasos por episodio.
- Capacidad multilingue: no disponible de forma especifica; depende del modelo base y no se documento para esta especializacion.
- Tool calling / function calling: no disponible de forma nativa; el modelo no fue entrenado para ese protocolo.
- Modo de razonamiento explicito (thinking mode): no disponible.
- Vision y audio: no soportados.

## Casos de uso

- Investigacion en agentes sobre ALFWorld: sirve como linea base de imitation learning para comparar con variantes de modelado del mundo implicito (83,6 %) y autorreflexion (85,9 %) reportadas en el paper. Es el uso principal del checkpoint.
- Evaluacion de tecnicas de ajuste fino: al estar documentados hiperparametros, semilla, lote y numero de pasos, permite reproducir y aislar el efecto de cambios en el entrenamiento SFT.
- Generacion de trayectorias sinteticas: el modelo puede producir secuencias de acciones plausibles en entornos TextWorld que sirvan como datos de arranque para otros agentes o para distillation.
- Pruebas de robustez de agentes: util para medir degradacion al variar temperatura y top_p, dado que la model card reporta resultados con temperatura 0,4 y top_p 1,0.
- Prototipado de agentes de bajo coste: con 3,2 B de parametros cabe en GPUs de consumo, lo que permite iterar rapidamente en pipelines de evaluacion de tareas domesticas.
- Analisis de generalizacion: la separacion valid_seen / valid_unseen permite estudiar la brecha entre entornos vistos y no vistos (73,6 % frente a 67,2 %) en un modelo de tamano reducido.

## Benchmarks y rendimiento

Tasa de exito (%) en ALFWorld, 3 episodios por partida, temperatura 0,4, top_p 1,0, 50 pasos, media sobre partidas con intervalo de confianza del 95 %.

| Split | Media de 3 muestras | Primera muestra |
|---|---|---|
| valid_seen (140 partidas) | 73,6 (67,4-79,5) | 77,1 (70,0-83,6) |
| valid_unseen (134 partidas) | 67,2 (60,7-73,6) | 70,1 (62,7-77,6) |

Comparacion con las cifras del paper de referencia (Early Experience, tabla 4, Llama-3.2-3B, ALFWorld):

| Metodo | Tasa de exito (%) |
|---|---|
| Imitation learning (este checkpoint) | 78,1 (paper) / 73,6 (reproduccion) |
| Modelado del mundo implicito | 83,6 |
| Autorreflexion | 85,9 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 6,5 GB solo para pesos; con cache KV y overhead de inferencia, entre 8 y 10 GB para secuencias de hasta 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5 a 4 GB; en 4 bits, alrededor de 2 a 2,5 GB (cuantizacion no publicada por el autor, requiere conversion externa).
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion por lotes a gran escala; RTX 4090, RTX 3090, RTX 4080 y A10G suficientes para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4 a 6 GB si se cuantiza.
- Opciones de despliegue: vLLM y TGI para servido con throughput alto; llama.cpp y Ollama tras conversion a GGUF; transformers con accelerate para scripts de evaluacion.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (valid_seen / valid_unseen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (IL) | 3,2 B | 4.096 | 73,6 / 67,2 | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K (modelo base) | no disponible para ALFWorld sin ajuste | llama3.2 | Hugging Face |
| Variante implicit world modeling (paper) | 3,2 B | no disponible | 83,6 / no disponible | llama3.2 | no disponible como checkpoint publico |
| Variante self-reflection (paper) | 3,2 B | no disponible | 85,9 / no disponible | llama3.2 | no disponible como checkpoint publico |

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a ALFWorld y puede degradar capacidades generales del modelo base fuera de ese dominio.
- Brecha de generalizacion: la caida de 73,6 % a 67,2 % entre valid_seen y valid_unseen indica menor robustez en entornos no vistos.
- Varianza en la evaluacion: los intervalos de confianza del 95 % son amplios (por ejemplo, 67,4-79,5 en valid_seen), por lo que diferencias de pocos puntos entre metodos deben interpretarse con cautela.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede emitir acciones no validas o inventar objetos y ubicaciones en el entorno.
- Contexto limitado a 4.096 tokens, insuficiente para tareas con historiales muy largos o entornos con muchas observaciones acumuladas.
- Idiomas no documentados; el entrenamiento se realizo sobre datos en ingles de ALFWorld, por lo que el rendimiento en castellano no esta caracterizado.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Llama 3.2, que incluyen restricciones y obligaciones de atribucion.
- Sin datos de sesgos especificos ni de evaluacion de seguridad para este checkpoint.
- Modelo de investigacion con 48 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.1334.1334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia (Early Experience, tabla 4): no disponible como enlace directo en la informacion proporcionada
- Repositorio de LlamaFactory: no disponible como enlace directo en la informacion proporcionada
