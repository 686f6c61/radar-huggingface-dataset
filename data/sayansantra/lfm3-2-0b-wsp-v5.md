# Sayansantra/LFM3-2.0B-WSP-V5

## Resumen

LFM3-2.0B-WSP-V5 es un modelo de generacion de texto orientado a function calling y uso agentico de herramientas, desarrollado por el usuario independiente Sayansantra. Se construye sobre el modelo base LiquidAI/LFM3-1.7B mediante una tecnica de expansion de bloques en el espacio de pesos (weight-space programming): se insertan cinco bloques identidad-residuales en las profundidades 13, 16, 19, 22 y 25, pasando de 24 a 29 capas y de 1,73B a 2,02B parametros. El resultado es un modelo de 2.017.366.016 parametros reales segun los pesos safetensors.

La propuesta del autor es mejorar la precision en llamadas a funciones y en la abstencion ante peticiones irrelevantes sin reentrenar el backbone original, que permanece congelado. Solo se ajustan las cinco capas nuevas mediante SFT y DPO, con una mezcla ponderada en la frontera de Pareto (lambda = 0,22). El modelo declara resultados en el benchmark UC Berkeley Gorilla BFCL V4, con una media AST no-live de 87,19 sobre 1.000 tareas.

Es relevante porque demuestra una via de subida de capacidad en modelos pequenos mediante expansion estructural y ajuste quirurgico, y porque ofrece pesos en safetensors y GGUF (Q4_K_M y Q8_0) listos para llama.cpp, Ollama y LM Studio, lo que facilita su despliegue en entornos de borde. No obstante, conviene tratar los benchmarks como datos declarados por el autor y no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LFM3 (29 capas: 24 originales congeladas + 5 bloques insertados, 4 de convolucion corta y 1 de atencion completa) |
| Parametros totales | 2.017.366.016 (2,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q4_K_M (1,18 GB), GGUF Q8_0 (2,01 GB) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (licencia "other" heredada del modelo base) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de 24 capas y 1,73B parametros. Sobre el se aplica una expansion de bloques en el espacio de pesos: se insertan cinco bloques identidad-residuales en las profundidades 13, 16, 19, 22 y 25, cuatro de ellos con convolucion corta y uno con atencion completa. Los pesos de estos bloques se inicializan mediante interpolacion armonica y coseno de las capas vecinas, de modo que el modelo expandido arranca cerca del comportamiento del original. El resultado son 29 capas y 2,02B parametros.

El entrenamiento posterior congela las 24 capas originales y ajusta exclusivamente las cinco capas nuevas. Se realiza un SFT sobre datos de tool calling y abstencion ante irrelevancia, seguido de un DPO quirurgico sobre el parametro w2 orientado a reforzar la abstencion, con un peso lambda = 0,22 que equilibra ambas capacidades en la frontera de Pareto. El autor declara que el dataset de entrenamiento esta libre de contaminacion respecto al benchmark. No se especifican el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo RLHF adicional.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Function calling y tool calling: emision de llamadas estructuradas a funciones con argumentos tipados.
- Llamadas simples, multiples, en paralelo y en paralelo con multiples funciones.
- Abstencion ante peticiones irrelevantes o sin herramienta adecuada (irrelevance guard).
- Uso agentico de herramientas en escenarios de un solo turno y multi-turno con estado.
- Integracion con plantillas de chat que aceptan el parametro `tools` en `apply_chat_template`.
- Despliegue via transformers con `trust_remote_code`, y via GGUF en llama.cpp, Ollama y LM Studio con servidor compatible con la API de OpenAI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Agentes de atencion al cliente con herramientas: el modelo puede decidir que funcion invocar (consulta de pedidos, estado de envio, cambio de direccion) y abstenerse cuando la peticion queda fuera del catalogo de herramientas, gracias al entrenamiento especifico de irrelevancia.
- Orquestacion de APIs en pipelines de automatizacion: su soporte de llamadas en paralelo permite resolver varias consultas independientes en una sola pasada, reduciendo latencia frente a encadenar llamadas secuenciales.
- Asistentes locales en portatiles y dispositivos de borde: la version Q4_K_M de 1,18 GB cabe en memoria de equipos modestos y puede ejecutarse con Ollama o llama.cpp para tareas de extraccion y enrutado de intenciones.
- Enrutado de intenciones en sistemas RAG: el modelo clasifica la consulta del usuario y emite la llamada al recuperador o a la herramienta adecuada, con la opcion de abstenerse si no procede.
- Automatizacion de back-office: generacion de llamadas a funciones internas para consultar bases de datos, crear tickets o actualizar registros, con salida estructurada que se valida en el backend.
- Prototipado rapido de agentes: al exponer un servidor compatible con la API de OpenAI mediante `llama-server --jinja`, se puede integrar en frameworks de agentes existentes sin adaptadores adicionales.
- Evaluacion de tecnicas de expansion de modelos: sirve como referencia practica para investigadores que quieran reproducir la expansion de bloques en el espacio de pesos sobre otros backbones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, sobre UC Berkeley Gorilla BFCL V4. No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Media AST no-live Python (1.000 tareas) | 87,19 |
| Simple Python AST (400 tareas) | 93,25 |
| Multiple Function AST (200 tareas) | 93,00 |
| Parallel Function AST (200 tareas) | 85,00 |
| Parallel Multiple Function AST (200 tareas) | 77,50 |
| Irrelevance Abstention no-live (240 tareas) | 80,83 |
| Media core de un solo turno en 6 splits (1.498 tareas) | 83,16 |
| Suite Live completa (1.993 tareas) | 69,03 |
| Estado final multi-turno con estado real (800 episodios) | 17,25 |

Comparativa del autor con el modelo base en el mismo harness:

| Modelo | Capas / parametros | AST no-live | Irrelevance | Core 6 splits | Multi-turno con estado |
|---|---|---|---|---|---|
| LiquidAI/LFM3-1.7B (presupuesto 420 tareas) | 24L / 1,73B | 85,00 | 89,17 | 83,19 | No disponible |
| LiquidAI/LFM3-1.7B (presupuesto extendido 1.498 tareas) | 24L / 1,73B | 88,75 | 83,33 | 85,65 | No disponible |
| LFM3-2.0B-WSP-V4 | 29L / 2,02B | 87,17 | 75,00 | 82,06 | 17,00 |
| LFM3-2.0B-WSP-V5 | 29L / 2,02B | 87,19 | 80,83 | No disponible en la tabla | No disponible en la tabla |

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 4,1 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 6-8 GB.
- GGUF Q8_0: 2,01 GB en disco; inferencia comoda en GPUs consumer con 4-6 GB de VRAM.
- GGUF Q4_K_M: 1,18 GB en disco; apto para CPU, portatiles y dispositivos de borde.
- GPUs recomendadas: cualquier RTX con 6 GB o mas para Q8_0; A100 o H100 no son necesarias por el tamano del modelo, pero aceleran el throughput en lote.
- Cabe en GPUs consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: transformers con `trust_remote_code`, llama.cpp (build b12774, compatible con b11960 en adelante), Ollama, LM Studio, y servidor compatible con la API de OpenAI mediante `llama-server --jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor reporta una media de unos 180 tokens de salida por respuesta con 0,13 % de truncamiento a `max_new_tokens=768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sayansantra/LFM3-2.0B-WSP-V5 | 2,02B | No disponible | Function calling agentico | lfm1.0 | Hugging Face, safetensors y GGUF |
| LiquidAI/LFM3-1.7B | 1,73B | No disponible | Modelo base generalista | lfm1.0 | Hugging Face |
| Sayansantra/LFM3-2.0B-WSP-V4 | 2,02B | No disponible | Version previa del mismo linaje | lfm1.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos de terceros comparables en la misma categoria, por lo que la comparativa se limita al linaje del propio modelo.

## Limitaciones y advertencias

- Los resultados de BFCL son declarados por el autor y constan como no verificados; no deben tomarse como validacion independiente.
- El rendimiento en multi-turno con estado real es muy bajo (17,25 % de precision en el estado final de 800 episodios), lo que limita su uso en agentes que mantienen estado complejo a lo largo de muchas interacciones.
- La media core de un solo turno es inferior a la del modelo base con presupuesto extendido (83,16 frente a 85,65), por lo que la expansion no mejora todas las metricas.
- La abstencion ante irrelevancia es inferior a la del modelo base en el gate de 420 tareas (80,83 frente a 89,17).
- Riesgo de alucinacion en argumentos de funciones y en la seleccion de herramientas cuando el catalogo es amplio o ambiguo.
- Idiomas soportados no documentados; el comportamiento fuera del ingles no esta caracterizado.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificar.
- Licencia lfm1.0 heredada del modelo base: es necesario revisar sus terminos para uso comercial antes de desplegar en produccion.
- Requiere `trust_remote_code=True` en transformers por el codigo personalizado del modelo.
- Modelo de autor independiente con 965 descargas y 0 likes en el momento de la ficha; no hay senales de adopcion ni soporte de la comunidad.
- No se declaran capacidades de vision, audio ni razonamiento extendido; no debe usarse como modelo generalista de proposito multiple.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sayansantra/LFM3-2.0B-WSP-V5
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Version previa V4: https://huggingface.co/Sayansantra/LFM3-2.0B-WSP-V4
- Version previa V3: https://huggingface.co/Sayansantra/LFM3-1.7B-WSP-V3
- Pull request de envio al leaderboard BFCL: https://github.com/ShishirPatil/gorilla/pull/1402
- Repositorio Gorilla (BFCL): https://github.com/ShishirPatil/gorilla
- Leaderboard BFCL: https://gorilla.cs.berkeley.edu/leaderboard.html
