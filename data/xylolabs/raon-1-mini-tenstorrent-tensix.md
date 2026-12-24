# Xylolabs/Raon-1-mini-Tenstorrent-Tensix

## Resumen

Raon-1-mini-Tenstorrent-Tensix es una cuantizacion de los pesos de KRAFTON/Raon-1-mini (commit `0e4f53b9`) publicada por Xylolabs para ejecutarse sobre la arquitectura Tensix de Tenstorrent mediante TT-NN. El modelo base es un modelo de generacion de texto de tipo Mixture of Experts (por la presencia de expertos enrutados, compartidos y routers), y esta version almacena los pesos como tiles de TT-NN en formato block floating point (`bfloat4_b` y `bfloat8_b`), no como checkpoints convencionales de safetensors que `transformers` pueda cargar directamente.

La relevancia de esta ficha radica en que es un ejemplo temprano de cuantizacion especifica para aceleradores de Tenstorrent: los pesos se empaquetan para la unidad Tensix y se calibran con GPTQ sobre 270.336 tokens de ingles y coreano, con estadisticas de entrada por experto mezcladas con 8.192 tokens aleatorios de su capa para cubrir expertos con pocas muestras. Segun el autor, con los formatos empleados se obtiene un KL medio de 0,0508 y un top-1 del 91,67% frente al original en BF16 sobre 16.320 posiciones * 4,096 tokens? (1024), pero todavia no hay un comando de ejecucion publico: solo tres capas se han probado en el simulador Blackhole.

El repositorio ocupa 25,2 GB, la licencia es Apache-2.0 y la model card no declara idiomas oficiales en los metadatos; el autor indica que la calibracion cubre ingles y coreano. No se detalla la longitud de contexto ni el numero de parametros del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (expertos enrutados y compartidos, routers, normas y embeddings); formato de pesos empaquetado como tiles TT-NN para Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE; no se publica el numero) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) y BFP8 (`bfloat8_b`) con block floating point; calibracion GPTQ para las matrices BFP4 |
| Idiomas soportados | no disponible (calibracion evaluada sobre ingles y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | Packed TT-NN tiles en `bfp4m-packed/` (safetensors y formatos propios empaquetados); unpack a BF16 mediante `tensix-bfp-gptq` |

Detalle de la configuracion de cuantizacion publicada:

| Componente | Formato |
|---|---|
| Gate y up de expertos enrutados, capas 4 a 20 | `bfloat4_b` |
| Resto de expertos, atencion, MLP densa, expertos compartidos y LM head | `bfloat8_b` |
| Routers, normas y embeddings | `bf16` |

## Arquitectura y entrenamiento

El modelo base, KRAFTON/Raon-1-mini, es un transformer con capas Mixture of Experts: la cuantizacion expone expertos enrutados ("gate" y "up"), expertos compartidos, routers, MLP densa, atencion y LM head como componentes separados. Xylolabs mantiene el resto de la red en precisiones mayores y aplica BFP4 solo a las matrices gate y up de los expertos enrutados de las capas 4 a 20, una eleccion coherente con la mayor tolerancia a cuantizacion de las proyecciones internas de expertos. Los pesos se almacenan como tiles TT-NN dirigidos a las unidades Tensix y a la pila tt-metal.

No se publica informacion sobre el numero de tokens de preentrenamiento, composicion del dataset, RLHF, DPO ni tecnicas de post-entrenamiento. Lo que si se documenta es la calibracion de la cuantizacion: GPTQ sobre 270.336 tokens de texto en ingles y coreano, con las estadisticas de entrada de cada experto mezcladas con 8.192 tokens aleatorios de su capa para evitar que los expertos poco activados queden sin calibrar. El autor reporta que, con los mismos formatos, un redondeo directo al mas cercano obtiene 0,0779 de KL medio, frente a 0,0508 con GPTQ.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Modelo base: no se documenta un modo de razonamiento explicito ni etiquetas think en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Multilingue: solo consta que la calibracion y la evaluacion cubren ingles y coreano; el resto de idiomas no se detalla.
- Capacidades de vision o audio: no disponibles (modelo de texto).
- Ejecucion en aceleradores Tenstorrent mediante TT-NN / tt-metal; carga alternativa descomprimiendo a BF16 y usando `transformers` con `trust_remote_code=True`.

## Casos de uso

- Evaluacion de cuantizacion en hardware Tenstorrent: permite medir el impacto real de BFP4/BFP8 frente al BF16 original en un modelo MoE concreto, usando las metricas de KL y top-1 ya publicadas como referencia.
- Investigacion de block floating point en MoE: la configuracion selectiva (BFP4 solo en gate/up de expertos) sirve como punto de partida reproducible para estudiar que capas toleran 4 bits.
- Desarrollo de toolchains para acceleradores: los tiles TT-NN exportados son un caso de prueba para el stack tt-metal y para software de empaquetado/desempaquetado como `tensix-bfp-gptq`.
- Inferencia de texto en ingles y coreano sobre hardware Tenstorrent: el autor reporta KL mas bajo en coreano (0,0111 en texto plano) que en ingles (0,0919), lo que sugiere evaluar primero escenarios coreanos si la fidelidad cuantitativa es critica.
- Benchmarking de GPTQ en modelos con expertos poco activados: el esquema de mezcla de estadisticas por capa es reutilizable para calibrar modelos MoE con distribuciones de activacion sesgadas.
- Pruebas de regresion de cuantizacion en CI: la metrica de KL media y top-1 sobre WikiText-2 y Wikipedia coreana proporciona una base de comparacion objetiva para versiones futuras de los pesos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (fidelidad de la cuantizacion frente al modelo original con backend `dequantize` de expertos, sobre 16.320 posiciones):

| Texto | KL medio | Top-1 |
|---|---:|---:|
| Global | 0,0508 | 91,67% |
| Ingles, texto plano | 0,0919 | 89,25% |
| Ingles, plantilla de chat | 0,0899 | 88,34% |
| Coreano, texto plano | 0,0111 | 94,48% |
| Coreano, plantilla de chat | 0,0104 | 94,61% |

Comparativa interna de metodo de redondeo sobre las mismas posiciones:

| Metodo | KL medio |
|---|---:|
| GPTQ (publicado) | 0,0508 |
| Redondeo al mas cercano | 0,0779 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Repositorio de pesos: 25,2 GB en el formato empaquetado BFP4/BFP8.
- Al descomprimir a BF16 implicito (segun la precision mixta de los tiles), el peso logico es considerablemente mayor que los 25,2 GB empaquetados; no se publica la cifra exacta.
- Hardware objetivo: aceleradores Tenstorrent (Tensix; se mencionan Wormhole y Blackhole como marcas), a traves de tt-metal / TT-NN.
- Estado de ejecucion: segun el autor, solo tres capas se han ejecutado en el simulador Blackhole; no hay comandos de ejecucion publicados para este modelo en la model card.
- No se indica si cabe en GPU de consumo; el formato de pesos empaquetado no es directamente utilizable por vLLM, llama.cpp, Ollama o TGI sin desempaquetado a BF16 y carga con `transformers` (`trust_remote_code=True`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Raon-1-mini-Tenstorrent-Tensix | no disponible | no disponible | Tiles TT-NN empaquetados (BFP4/BFP8) | Tenstorrent Tensix | Apache-2.0 |
| KRAFTON/Raon-1-mini (original) | no disponible | no disponible | Checkpoint BF16 para `transformers` | GPU convencionales | no disponible en la informacion |
| Otras cuantizaciones BFP de modelos MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa reproducible con datos es frente al modelo original: KL medio de 0,0508 y top-1 del 91,67% sobre las 16.320 posiciones evaluadas. No hay en la informacion disponible otros modelos de la misma categoria con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Estado experimental: no existe comando de ejecucion publicado; solo tres capas se han probado en el simulador Blackhole.
- Los pesos estan empaquetados como tiles TT-NN; para usarlos en `transformers` es obligatorio desempaquetar a BF16 con `tensix-bfp-gptq` y pasar `trust_remote_code=True`, lo que implica ejecutar codigo remoto.
- La cuantizacion BFP4 se aplica solo a gate y up de expertos enrutados de las capas 4 a 20; el resto de la red es BFP8 o BF16. Los resultados de KL estan dominados por la mezcla de formatos y no deben extrapolarse a otros esquemas.
- La calibracion cubre ingles y coreano; no hay evaluacion en otros idiomas ni en tareas fuera de modelado de lenguaje sobre texto plano y plantilla de chat.
- El KL en ingles (0,0919) es un orden de magnitud mayor que en coreano (0,0111); la fidelidad de la cuantizacion no es uniforme entre idiomas.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; proceden del modelo base y de la cuantizacion.
- Licencia Apache-2.0 en este repositorio; las condiciones de uso del modelo base KRAFTON/Raon-1-mini deben verificarse por separado en su model card.
- Nota legal del autor: proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de dicha empresa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente (creada el 2026-12-03) y con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-mini-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks (referenciado en la model card): BENCHMARKS.md del repositorio de Hugging Face
