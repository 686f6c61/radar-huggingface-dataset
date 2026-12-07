# Omega-Factory/Gemma-4-26B-A4B-Turbo-GGUF

## Resumen

Gemma-4-26B-A4B-Turbo-GGUF es una compilacion cuantizada y comprimida del modelo multimodal google/gemma-4-26b-a4b, publicada por Omega-Factory. Se distribuye en formato GGUF con tres niveles de cuantizacion (Q8_0, Q4_K_M y Q2_K) mas un proyector visual mmproj en BF16, lo que permite ejecutar un modelo de vision-lenguaje de arquitectura Mixture-of-Experts en GPUs de consumo de 16-24 GB. El modelo base es un transformer MoE multimodal con 30 capas de decodificador y una ventana de contexto de 262.144 tokens.

La relevancia de esta ficha radica en que reduce un artefacto de 50,51 GB en BF16 a 14,67 GB en Q4_K_M (un 71% menos), manteniendo segun el autor una degradacion acotada en tareas de razonamiento (ARC-Challenge, GSM8K, MATH-500). Es, por tanto, una opcion practica para desplegar localmente un modelo multimodal de gran contexto sin infraestructura de centro de datos.

El autor declara 22,27B parametros totales tras la compresion (frente a 26,54B antes) y aproximadamente 3,8B parametros activos por token, con licencia Apache 2.0 y soporte exclusivo del idioma ingles segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 26B-A4B MoE multimodal (vision-lenguaje), transformer decoder con atencion hibrida sliding-window/global |
| Parametros totales | 26,54B antes de compresion; 22,27B despues (dato real en safetensors del repo: 20.948.991.566) |
| Parametros activos | ~3,8B por token (top-8 expertos + 1 MLP denso compartido siempre activo) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q2_K; proyector visual mmproj en BF16 |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas mmproj BF16 para vision) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder de tipo Mixture-of-Experts con 30 capas. Cada capa combina atencion de ventana deslizante de 1024 tokens con atencion global en una proporcion 5:1, lo que reduce el coste computacional en contextos largos manteniendo acceso global periodico. El bloque MoE contiene 128 expertos enrutados por capa en el modelo original, reducidos a 104 tras la compresion de Omega-Factory, con top-8 activos por token mas un MLP denso compartido que siempre se ejecuta. La componente multimodal se implementa mediante un proyector visual separado (mmproj-BF16, 1,19 GB) que traduce representaciones de imagen al espacio del modelo.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la model card de esta compilacion no lo detalla. La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en la compresion: Omega-Factory aplica cuantizacion con matrices de importancia (imatrix) y publica verificacion SHA-256 por fichero, benchmarks emparejados contra el BF16 base y analisis item-level con test de McNemar para medir que preguntas concretas se rompen o se arreglan con cada nivel de cuantizacion.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Razonamiento matematico y resolucion de problemas (evaluado en GSM8K y MATH-500).
- Comprension de imagenes y respuesta image-text-to-text mediante el proyector mmproj.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos o conversaciones multi-turno prolongadas.
- Capacidad de ejecucion local en GPUs de consumo gracias a la cuantizacion GGUF.
- Compatibilidad con endpoints OpenAI a traves de llama-server (tag endpoints_compatible).
- Soporte de inferencia con llama.cpp, llama-mtmd-cli (vision) y Ollama.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Analisis de documentos largos en local: con 256K tokens de contexto, el modelo puede ingerir informes, contratos o expedientes completos y responder preguntas sobre ellos sin fragmentacion, en una unica GPU de 24 GB con Q4_K_M.
- Descripcion y extraccion de informacion de imagenes: mediante llama-mtmd-cli y el proyector mmproj, se puede usar para generar alt-text, clasificar capturas o extraer datos de formularios escaneados en un flujo por lotes.
- Asistente de codigo y matematicas en estacion de trabajo: el rendimiento en GSM8K (75% en Q4_K_M) y MATH-500 (36,5%) lo hace util para resolver problemas paso a paso y verificar calculos, integrado en editores o scripts.
- Prototipado de agentes multimodales: al exponer una API compatible con OpenAI via llama-server, se puede conectar a frameworks de agentes para tareas que combinen lectura de imagenes y razonamiento textual.
- Despliegue en entornos con GPU limitada: Q2_K ocupa 9,33 GB y permite ejecutar el modelo en GPUs de 12 GB, a costa de una caida notable en GSM8K (-14 pp), aceptable para tareas de resumen o clasificacion donde la precision aritmetica no es critica.
- Evaluacion comparativa de cuantizaciones: los benchmarks emparejados y los hashes SHA-256 publicados permiten reproducir la evaluacion y decidir que nivel de cuantizacion usar en produccion segun el presupuesto de VRAM.
- Procesamiento por lotes offline: con llama.cpp y offload completo (-ngl 99), se puede ejecutar en un servidor con una RTX 4090 para tareas de generacion masiva de texto e imagen a texto sin coste de API.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (200 items por categoria):

| Variante | Tamano en disco | Compresion | ARC-MC | GSM8K | MATH-500 |
|---|---|---:|---:|---:|---:|
| BF16 base | 50,51 GB | 1,00x | 97,00% | 77,50% | 34,50% |
| Q8_0 | 22,30 GB | 2,26x | 94,00% (-3,00 pp) | 74,50% (-3,00 pp) | 35,50% (+1,00 pp) |
| Q4_K_M | 14,67 GB | 3,44x | 93,50% (-3,50 pp) | 75,00% (-2,50 pp) | 36,50% (+2,00 pp) |
| Q2_K | 9,33 GB | 5,42x | 92,50% (-4,50 pp) | 63,50% (-14,00 pp) | 24,00% (-10,50 pp) |

El autor reporta intervalos de confianza al 95%: para ARC-Challenge en Q4_K_M, [-6,05, -0,95] pp (degradacion significativa); para GSM8K, [-8,63, 3,63] pp y para MATH-500, [-4,36, 8,36] pp (sin diferencia significativa dentro del error de medida). El analisis McNemar item-level muestra que en Q4_K_M se rompen 7 items de ARC, 22 de GSM8K y 19 de MATH-500, mientras se arreglan 0, 17 y 23 respectivamente.

## Requisitos de hardware

- VRAM estimada: el autor indica GPU de 16-24 GB para Q4_K_M y 80 GB para BF16, pero advierte explicitamente que el tamano en disco no equivale a VRAM medida; el consumo real depende del backend, batch y longitud de contexto (KV cache). No se han publicado mediciones de VRAM pico.
- GPU recomendadas: RTX 4090 o RTX 4080 (24/16 GB) para Q4_K_M; GPUs de 12 GB para Q2_K; A100/H100 80 GB para BF16.
- Cabe en GPU de consumo: si, en RTX 4090, 4080, 3090 y similares con Q4_K_M; en GPUs de 12 GB con Q2_K.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-mtmd-cli para vision, Ollama (ollama run hf.co/Omega-Factory/Gemma-4-26B-A4B-Turbo-GGUF).
- Parametros de muestreo recomendados: temperature 0,0 y seed 42 para evaluacion determinista; temperature 0,6-0,7 y min_p 0,01 para chat interactivo; -ngl 99 -fa on para offload completo en GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Turbo-GGUF (este) | 22,27B totales, ~3,8B activos | 262.144 | Apache 2.0 | GGUF | Vision incluida, benchmarks emparejados con BF16 |
| google/gemma-4-26b-a4b (base) | 26,54B totales | 262.144 | Apache 2.0 | safetensors | Referencia BF16, requiere ~50 GB en disco |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta evaluado y puede degradarse.
- La cuantizacion introduce degradacion medible: ARC-Challenge cae 3,5 pp en Q4_K_M con intervalo de confianza que no incluye el cero, es decir, la perdida es estadisticamente significativa.
- Q2_K pierde 14 pp en GSM8K y 10,5 pp en MATH-500; no es recomendable para tareas aritmeticas o de razonamiento cuantitativo.
- No se han publicado mediciones de VRAM pico ni de latencia; el tamano en disco no debe tomarse como requisito de memoria.
- No se documenta soporte de tool calling, function calling ni modo thinking; verificar antes de integrar en pipelines de agentes.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de seguridad para esta compilacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base google/gemma-4-26b-a4b por si imponen condiciones adicionales.
- El modelo tiene 388 descargas y 0 likes en el momento de la consulta; es una publicacion reciente con validacion externa limitada.
- La compresion reduce el numero de expertos enrutados de 128 a 104, lo que puede afectar a la diversidad de representaciones respecto al base.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Gemma-4-26B-A4B-Turbo-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b
- Pagina de release y benchmarks: https://omega-factory.ai/models/gemma-4-26b-a4b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
