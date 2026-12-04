# Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-8bit es una cuantizacion en 8 bits del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, realizada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base combina un transformer de lenguaje de aproximadamente 4.000 millones de parametros con un codificador visual, lo que le permite procesar imagenes y texto de forma conjunta para tareas de generacion, razonamiento visual y comprension de documentos.

El problema que resuelve esta version concreta es el despliegue eficiente del modelo original en equipos Mac con memoria unificada, sin necesidad de GPU dedicada ni de servidores remotos. La cuantizacion 8-bit con calibracion affine de grupo 64 y normas, escalas y sesgos en BF16 reduce el peso del repositorio a 4,3 GB, lo que permite ejecutarlo en un MacBook Air o Mac mini con 16 GB de memoria unificada manteniendo una ventana de contexto de hasta 32K tokens segun la model card.

Es relevante ahora porque el ecosistema MLX esta madurando rapidamente y permite inferencia local de modelos multimodales de tamano medio con perdida de calidad muy contenida: la model card reporta una divergencia KL media de 0,001803 y un 97,83% de acuerdo top-1 frente a la referencia BF16 en WikiText-2. La licencia Apache 2.0 facilita su uso comercial y su integracion en herramientas de desarrollo para macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_vl): modelo de lenguaje mas codificador visual |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine g=64 con normas, escalas y sesgos en BF16; existe variante 4-bit OBS mixta (4/6/8-bit) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal de la familia Qwen3-VL, que acopla un modelo de lenguaje con un codificador visual para tareas de comprension de imagenes y texto. Esta publicacion no entrena el modelo desde cero: es una cuantizacion post-entrenamiento del checkpoint `ebb281ec` de Qwen/Qwen3-VL-4B-Instruct. La informacion sobre el numero de tokens de entrenamiento, la composicion del dataset y las fases de RLHF o DPO del modelo original no esta disponible en la informacion proporcionada.

La innovacion tecnica de esta version reside en el proceso de cuantizacion. Se aplica cuantizacion affine de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la estabilidad numerica. La model card menciona ademas una calibracion Hessian OBS en la variante 4-bit, con mezcla de precisiones 4/6/8 bits. La evaluacion de calidad se realiza midiendo divergencia KL media y acuerdo top-1 contra la referencia BF16 sobre WikiText-2 y prosa reservada, lo que aporta una metrica objetiva de la perdida introducida por la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo Instruct base.
- Comprension de imagenes y razonamiento visual, al tratarse de un modelo de la familia VL con codificador visual.
- Procesamiento de documentos e imagenes con contexto largo de hasta 32K tokens.
- Generacion de codigo y matematicas, capacidades propias de la familia Qwen3.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no detallado en esta model card).
- Razonamiento multi-paso y uso en flujos de agente (no detallado en esta model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en macOS: ejecutar el modelo con `mlx_lm.generate` en un MacBook con 16 GB de memoria unificada para conversaciones privadas sin enviar datos a la nube, aprovechando que el modelo cabe holgadamente en ese hardware.
- Analisis de capturas y documentos: enviar imagenes de pantalla, diagramas o PDFs escaneados junto a preguntas en lenguaje natural para extraer informacion, gracias al codificador visual y a la ventana de 32K tokens.
- Generacion de codigo en el editor: integrar el modelo en extensiones de VS Code o scripts locales para autocompletado y explicacion de codigo, con la ventaja de que la licencia Apache 2.0 permite uso comercial sin restricciones.
- Prototipado de agentes multimodales: construir pipelines que alternen observaciones visuales y llamadas a herramientas sobre MLX, usando el modelo como razonador local de bajo coste.
- Procesamiento por lotes de imagenes y texto: clasificar o resumir grandes volumenes de capturas y documentos en un Mac Studio con 64 GB o mas, donde el modelo deja margen para lotes mayores.
- Educacion y demostraciones: desplegar un asistente que explique figuras, graficos o ejercicios a partir de imagenes en entornos sin GPU, ideal para talleres y aulas con hardware Apple.
- Evaluacion comparativa de cuantizaciones: usar la pareja 8-bit y 4-bit del mismo autor para medir el impacto de la cuantizacion en tareas reales antes de decidir el despliegue en produccion.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si aporta metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 4,27 GB | 2,32 GB |
| WikiText-2 KL media | 0,001803 | 0,057746 |
| WikiText-2 top-1 | 97,83% | 87,96% |
| Held-out KL media | 0,001875 | 0,051659 |
| Held-out top-1 | 98,05% | 89,54% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 16 GB para la variante 8-bit con contexto de 32K; segun la model card funciona en MacBook Air y Mac mini de 16 GB.
- Equipos validados en la model card: MacBook Air, Mac mini, MacBook Pro y Mac Studio con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, el formato MLX esta pensado para Apple Silicon; para CUDA seria necesario usar el modelo base con otra herramienta.
- Cabe en GPU de consumo solo en el sentido de que Apple Silicon integra GPU y CPU con memoria compartida; no hay soporte documentado para GPUs NVIDIA o AMD en esta publicacion.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate` documentado), y por extension el ecosistema MLX para Apple Silicon. vLLM, llama.cpp, Ollama y TGI no estan soportados por este repositorio al ser pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit | 4.022 M | 32K | MLX safetensors 8-bit | Apache 2.0 | Objeto de esta ficha; requiere Apple Silicon |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | 4.022 M | 32K | MLX safetensors 4-bit mixto | Apache 2.0 | Misma base, menor tamano (2,32 GB) y mayor perdida (top-1 87,96%) |
| Qwen/Qwen3-VL-4B-Instruct | 4.022 M | no disponible | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar; requiere mas memoria y soporte CUDA o MLX |
| Otros modelos multimodales de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce una perdida medible aunque pequena: 97,83% de acuerdo top-1 en WikiText-2 implica que aproximadamente 2 de cada 100 tokens predichos difieren de la referencia BF16.
- El formato MLX limita el despliegue a Apple Silicon; no es utilizable directamente en servidores con GPU NVIDIA o en contenedores Linux sin adaptacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B parametros, especialmente en tareas de razonamiento complejo o con imagenes ambiguas.
- Idiomas soportados no documentados en esta publicacion; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- Aunque la licencia Apache 2.0 permite uso comercial, esta publicacion es una cuantizacion de terceros: conviene revisar tambien los terminos del modelo base Qwen.
- La model card no detalla el soporte de tool calling ni de modo thinking en esta variante cuantizada; verificar empiricamente antes de depender de esas funciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
