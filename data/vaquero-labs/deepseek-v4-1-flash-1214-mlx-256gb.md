# vaquero-labs/DeepSeek-V4.1-Flash-1214-MLX-256GB

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-256GB es una cuantizacion experimental publicada por vaquero-labs del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, empaquetada en formato MLX para ejecutarse en Apple Silicon con 256 GB de memoria unificada (concretamente un Mac Studio M5 Ultra). El objetivo es servir el modelo completo, con ventana de contexto de 262.144 tokens, cuatro slots concurrentes y decodificacion especulativa DSpark, dentro del limite de 224 GiB de memoria cableada a GPU que impone el sistema.

La propuesta tecnica es una cuantizacion mixta selectiva: solo se cuantizan los expertos enrutados del MoE (40 capas x 384 expertos, top-6), con esquema afino de 2, 3 y 4 bits y tamano de grupo 128, mientras que la espina dorsal (atencion, expertos compartidos, indexador, capas densas) se mantiene en MXFP8, el modulo DSpark MTP en MXFP4 nativo, la torre de vision en BF16 y las tablas Engram en int8row transmitidas desde disco. El resultado declarado son 201,44 GiB de pesos y 204,5 GiB de memoria cableada en reposo.

Es relevante porque demuestra que un modelo de esta escala puede ejecutarse en hardware de consumo profesional de Apple sin swap, con throughput utilizable (76,4 tok/s en prosa con DSpark y hasta 127,6 tok/s en generacion de codigo) y sin binarios personalizados: usa cuantizacion afino estandar de MLX, por lo que carga en `mlx-serve` upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas decoder, 384 expertos enrutados por capa (top-6), expertos compartidos, torre de vision y modulo DSpark MTP de 3 etapas |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y la model card no lo declara) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Expertos enrutados en MLX affine 2/3/4-bit con group size 128; espina dorsal en MXFP8; DSpark MTP en MXFP4 nativo; vision en BF16; embeddings, normas, routers, HC y LM head en BF16/F32; Engram en int8row |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (repo de 419,4 GB; 201,44 GiB de pesos en GPU y 189,13 GiB en disco para Engram) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts: 40 capas decoder, cada una con 384 expertos enrutados y seleccion top-6, mas expertos compartidos. Cada experto tiene tres proyecciones de igual tamano (`gate`, `up`, `down`). La cuantizacion aplicada por vaquero-labs asigna precision de forma diferenciada segun la sensibilidad de cada capa, medida con un ranking de traza Hessiana sobre un conjunto de calibracion multidisciplinar de 31.005 tokens (codigo, documentacion tecnica, matematicas, prosa y llamadas a herramientas).

El reparto de bits es el siguiente: capas 0 a 22 con `gate`/`up` en 2 bits y `down` en 3 bits; capas 23 a 37 (las 15 de mayor sensibilidad) con las tres proyecciones en 3 bits; capas 38 y 39 con `gate`/`up` en 3 bits y `down` en 4 bits para proteger la estabilidad de logits y evitar bucles de repeticion. El coste nominal resultante es de 2,63 bits por peso antes de escalas y aproximadamente 2,88 bits incluyendo escala y sesgo BF16 por grupo de 128 pesos.

La innovacion tecnica principal esta en el metodo de cuantizacion: en lugar del min/max estandar de MLX, se ejecuta en GPU una busqueda de rango optimo con recorte (8 rangos candidatos dentro de `[min, max]`, seleccionando el de menor error cuadratico medio de reconstruccion) seguida de minimos cuadrados alternos para resolver escala y sesgo en forma cerrada. Segun la model card, esto reduce el MSE de cuantizacion un 39,2 % a 2 bits y un 41,4 % a 3 bits frente a min/max en los expertos enrutados de la capa 0. El resultado sigue siendo formato affine estandar de MLX, legible por cualquier runtime MLX.

## Capacidades

- Generacion de texto conversacional y continuacion de prosa en ingles (la model card reporta evaluacion en un conjunto de soporte al cliente en ese idioma).
- Generacion de codigo y refactorizacion de codigo, con throughput medido superior al de prosa.
- Generacion de llamadas a herramientas en JSON (tool calling), con 127,0 tok/s declarados en ese escenario.
- Razonamiento multi-paso y flujos de agente, con proteccion especifica en las capas finales para evitar bucles de repeticion.
- Procesamiento de vision mediante torre BF16 integrada en el modelo base.
- Contexto largo de 262.144 tokens con recuperacion exacta verificada (needle hit) a 244K tokens.
- Decodificacion especulativa mediante DSpark MTP de 3 etapas.
- Memoria externa Engram con tablas int8row transmitidas desde disco.
- Servicio concurrente de 4 a 8 slots con contexto compartido o contextos independientes.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion local en Mac Studio: el modelo alcanza 96,4 a 127,6 tok/s en generacion de codigo y 109,9 tok/s en refactorizacion, lo que permite integrarlo en un flujo de edicion asistida sin depender de la nube y sin fuga de codigo propietario.
- Agentes con tool calling en produccion interna: el soporte de llamadas a funciones en JSON a 127,0 tok/s y la proteccion de las capas 38 y 39 contra bucles de repeticion lo hacen adecuado para agentes que encadenan varias herramientas por turno.
- Analisis de repositorios y documentacion extensa: con 262.144 tokens de contexto y 6.329 tok/s de prefill a 70K (4.905 tok/s a 244K), se pueden cargar varios ficheros o manuales completos en una sola pasada y consultarlos con recuperacion exacta.
- Atencion al cliente automatizada: la evaluacion interna de soporte reporta 81,9 % de factualidad y 66,7 % de respuestas listas para cliente sobre 72 casos reales, por encima de las variantes 1017 en la nube (58,3 %) y en local (54,2 %).
- Servicio multi-tenant en un solo equipo: con concurrencia 4 a 8 y 0,00 GiB de swap, se pueden atender varios usuarios simultaneos con contextos de 16K a 32K y recuperacion correcta en todos los casos (8/8 y 4/4 needles).
- Procesamiento de documentos con imagenes: la torre de vision en BF16 permite extraer informacion de capturas, diagramas o PDF renderizados dentro del mismo pipeline de texto.
- Base de conocimiento compartida para un equipo pequeno: el modo de 8 slots con una base de conocimiento compartida de 8K sostiene 228,2 tok/s agregados (28,5 tok/s por slot), suficiente para un asistente interno de consulta.

## Benchmarks y rendimiento

Evaluacion interna de soporte al cliente (`chat-ai-v3`, 72 casos reales):

| Modelo | Factual | Listo para cliente |
|---|---|---|
| DeepSeek-V4.1-Flash-1214 MLX 256 GB (esta ficha) | 81,9 % (59/72) | 66,7 % (48/72) |
| DeepSeek-V4.1-Flash-1214 sin perdida (lossless) | 79,2 % | 59,7 % |
| DeepSeek-V4.1-Flash-1017 en la nube | no disponible | 58,3 % |
| DeepSeek-V4.1-Flash-1017 FITQ 256 GB | no disponible | 54,2 % |

Rendimiento medido en Mac Studio M5 Ultra 256 GB (SSD interno, `--prefill-chunk 8192`):

| Escenario | Resultado |
|---|---|
| Decodificacion simple (`--no-mtp`) | 67,4 tok/s (851 GB/s de ancho de banda efectivo de pesos) |
| Prosa con `--dspark` | 76,4 tok/s |
| Generacion de codigo | 96,4 a 127,6 tok/s |
| Refactorizacion de codigo | 109,9 tok/s |
| Llamadas a herramientas en JSON | 127,0 tok/s |
| Prefill a 70K | 6.329 tok/s |
| Prefill a 162K | 6.005 tok/s |
| Prefill a 244K | 4.905 tok/s (needle hit exacto, 94,5 tok/s decode, 208,5 GiB cableados, 0,00 GiB swap) |
| Concurrencia 4 en codigo | 184,3 tok/s agregados estables (46,1/slot) |
| Concurrencia 8 con base de conocimiento compartida de 8K | 228,2 tok/s agregados estables (28,5/slot) |
| Concurrencia 4 x 32K | 140,9 tok/s agregados estables (4/4 needles) |
| Concurrencia 8 x 16K | 276,5 tok/s agregados estables (8/8 needles, 207,0 GiB cableados) |

Uso de memoria: 204,5 GiB cableados en reposo y 209,4 GiB en pico, con 0,00 GiB de swap durante prefill de 55,8K y concurrencia de 4 vias con contexto de 262.144 tokens, dejando unos 14,6 GiB de margen bajo el limite de 224 GiB.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 256 GB es el requisito declarado; el modelo ocupa 201,44 GiB de pesos y 204,5 GiB cableados a GPU en reposo, con pico de 209,4 GiB. No cabe en ningun equipo con menos de 256 GB de memoria unificada.
- Hardware objetivo: Apple Mac Studio M5 Ultra de 256 GB. La model card no reporta pruebas en otros chips Apple.
- GPU de consumo: no aplica; el formato MLX esta orientado a Apple Silicon y no hay indicacion de ejecucion en GPU NVIDIA o AMD.
- Almacenamiento: el repo pesa 419,4 GB; las tablas Engram (189,13 GiB) se transmiten desde disco, por lo que se recomienda SSD interno rapido.
- Motor de despliegue: `mlx-serve` upstream v26.12.4, sin binarios personalizados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; el prefill se mantiene por encima de 4.900 tok/s incluso a 244K de contexto y la decodificacion entre 67 y 127 tok/s segun tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 MLX 256 GB (esta ficha) | No disponible | 262.144 | 66,7 % listo para cliente en eval interna de soporte | MIT | Hugging Face (0 descargas, 0 likes) |
| DeepSeek-V4.1-Flash-1214 lossless | No disponible | No disponible | 59,7 % listo para cliente en la misma eval | No disponible | Referenciado en la model card |
| DeepSeek-V4.1-Flash-1017 FITQ 256 GB | No disponible | No disponible | 54,2 % listo para cliente | No disponible | Referenciado en la model card |
| DeepSeek-V4.1-Flash-1017 en la nube | No disponible | No disponible | 58,3 % listo para cliente | No disponible | Servicio en la nube |

La comparativa se limita a las variantes citadas en la model card; no se dispone de datos de modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits en las capas 0 a 22 introduce perdida de precision inevitable; la propia model card documenta el error de reconstruccion (rel-err 0,3504 a 2 bits y 0,1841 a 3 bits en los expertos de la capa 0), por lo que el modelo no es equivalente al original sin perdida.
- El repositorio registra 0 descargas y 0 likes y fue creado el 14 de diciembre de 2026; no hay validacion independiente de los resultados declarados por el autor.
- Los benchmarks presentados son evaluaciones internas del autor (72 casos de soporte al cliente) y no benchmarks academicos estandar; no hay datos de MMLU, HumanEval ni GSM8K.
- El recuento de parametros del repositorio no esta verificado y la model card no declara parametros totales ni activos.
- No se especifican los idiomas soportados; la evaluacion reportada es en ingles, por lo que el rendimiento en castellano no esta documentado.
- Requiere 256 GB de memoria unificada en Apple Silicon; no es desplegable en GPU de consumo ni en servidores x86 convencionales con el formato publicado.
- Las tablas Engram se transmiten desde disco (189,13 GiB), lo que introduce dependencia del almacenamiento y puede afectar a la latencia en discos lentos.
- La licencia MIT permite uso comercial, pero se aplica sobre una cuantizacion de un modelo base cuyas condiciones originales no se detallan en la informacion disponible; conviene verificar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de un despliegue comercial.
- Riesgo de alucinacion y sesgos: no hay informacion publicada al respecto en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vaquero-labs/DeepSeek-V4.1-Flash-1214-MLX-256GB
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime mlx-serve: https://github.com/ddalcu/mlx-serve
- Autor de la cuantizacion: https://bot.dev
