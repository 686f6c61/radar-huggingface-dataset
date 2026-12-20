# Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Qwen/Qwen2.5-14B-Instruct-1M, un transformer denso de 14.000 millones de parametros desarrollado por Alibaba Qwen con una ventana de contexto extensible hasta 1 millon de tokens. El modelo original esta ajustado por instrucciones y disenado para tareas de generacion de texto, razonamiento y codigo con contextos muy largos.

Esta version concreta la publica Xylolabs, que aplica una cuantizacion afin de 8 bits con grupo de 64 (`8-bit affine g=64`) manteniendo normas, escalas y sesgos en BF16. El resultado ocupa 15,69 GB en disco (el repo suma 15,7 GB) y esta pensado para ejecutarse con `mlx_lm` en equipos con memoria unificada, desde un MacBook Pro de 24 GB (con contexto limitado a 8K) hasta un Mac Studio Ultra de 256 GB.

Su relevancia radica en que permite ejecutar localmente un modelo de 14B con contexto largo en hardware Apple sin GPU dedicada, con una perdida de fidelidad frente al BF16 de referencia muy baja (KL media de 0,001633 en WikiText-2 y 97,74% de acuerdo top-1), lo que lo hace util para prototipado, analisis de documentos extensos y despliegues privados en estaciones de trabajo Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, decoder-only), cuantizado en MLX 8-bit affine con grupo de 64 |
| Parametros totales | 14B (modelo base Qwen2.5-14B-Instruct-1M); parametros de la cuantizacion no verificados |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1M tokens en el modelo base; en esta version MLX se documenta un uso practico de 8K a 32K segun memoria unificada |
| Tipos de cuantizacion | 8-bit affine (g=64, normas/escalas/sesgos en BF16); existe una variante 4-bit OBS del mismo autor |
| Idiomas soportados | no disponible en la ficha de Hugging Face (el modelo base Qwen2.5 soporta multiples idiomas, incluido espanol, ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), repo de 15,7 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B-Instruct-1M, un transformer decoder-only denso de la familia Qwen2.5 de Alibaba Qwen. La variante `-1M` extiende la ventana de contexto del modelo Instruct hasta 1 millon de tokens mediante tecnicas de escalado de posiciones (RoPE con ajuste de longitud) y entrenamiento adicional sobre secuencias largas. El modelo base se entrena con datos multilingues (texto, codigo, matematicas) y se ajusta posteriormente con tecnicas de alineacion por instrucciones (SFT y optimizacion de preferencias). Los detalles concretos de numero de tokens de entrenamiento, composicion del dataset y metodos de RLHF/DPO no estan disponibles en la informacion proporcionada.

La contribucion especifica de esta ficha es la cuantizacion. Xylolabs aplica una cuantizacion afin de 8 bits con tamano de grupo 64 sobre los pesos lineales, manteniendo las capas de normalizacion, escalas y sesgos en BF16 para preservar la precision. El autor reporta metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,001633 y 97,74% de acuerdo top-1 en WikiText-2, y KL de 0,000921 con 98,21% top-1 en prosa reservada (held-out). La variante 4-bit OBS del mismo autor, de 8,54 GB, degrada de forma notable (KL de 0,0566 en WikiText-2, 90,77% top-1), lo que justifica la eleccion de 8 bits cuando la memoria lo permite.

## Capacidades

- Generacion de texto conversacional y de instrucciones en un solo turno y multi-turno.
- Razonamiento y resolucion de problemas con cadenas de pensamiento.
- Generacion y comprension de codigo en multiples lenguajes.
- Matematicas y calculo simbolico basico.
- Manejo de contextos muy largos gracias a la ventana de hasta 1M tokens del modelo base (limitada en la practica por la memoria disponible en MLX).
- Capacidades multilingues heredadas del modelo base Qwen2.5 (ingles, chino, espanol y otros; la lista exacta no esta disponible en esta ficha).
- Ejecucion local en Apple Silicon mediante `mlx_lm` (comando `mlx_lm.generate`).
- No se documentan en esta ficha capacidades de vision, audio, tool calling o modo thinking especifico; deben asumirse las del modelo base Qwen2.5-14B-Instruct-1M, no detalladas aqui.

## Casos de uso

- Analisis de documentos extensos en local: con hasta 32K tokens de contexto practico en equipos de 36 GB o mas, el modelo puede resumir, extraer entidades o responder preguntas sobre contratos, informes o libros sin enviar datos a la nube, algo relevante para entornos con requisitos de privacidad.
- Asistente de codigo en estacion de trabajo Mac: integrado via `mlx_lm` en editores o scripts, permite autocompletado, explicacion y refactorizacion de codigo sin depender de una GPU NVIDIA ni de una API externa.
- Prototipado de aplicaciones conversacionales: el modelo ofrece calidad de instrucciones de un 14B con cuantizacion 8-bit casi sin perdida (97,74% top-1 en WikiText-2), adecuado para validar prompts y flujos antes de pasar a produccion.
- Razonamiento y matematicas asistidas: util para resolver problemas paso a paso en cuadernos de investigacion o pipelines de evaluacion educativa, con la ventaja de ejecutarse offline.
- Generacion aumentada por recuperacion (RAG) local: su ventana larga permite insertar varios fragmentos recuperados de una base documental y sintetizar respuestas citando el contexto, todo en el mismo equipo.
- Traduccion y redaccion multilingue: al heredar el soporte multilingue de Qwen2.5, sirve para tareas de traduccion y redaccion en espanol, ingles y chino en entornos sin conexion.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16, por lo que este modelo es util como referencia para medir el impacto de cuantizaciones 8-bit frente a 4-bit en tareas propias.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64, BF16 norms/scales/biases) | 15,69 GB | 0,001633 | 97,74% | 0,000921 | 98,21% |
| Xylolabs MLX 4-bit (OBS) | 8,54 GB | 0,056638 | 90,77% | 0,019256 | 93,36% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Para esos datos habria que consultar la model card del modelo base Qwen/Qwen2.5-14B-Instruct-1M.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,69 GB de pesos en 8-bit; el autor indica ajuste en 24 GB de memoria unificada con contexto de 8K, y en 36 GB o mas con contexto de 32K.
- Equipos recomendados segun el autor: MacBook Pro o Mac mini con 24 GB (contexto 8K); MacBook Pro con 36 GB, MacBook Pro/Mac mini con 48 GB, MacBook Pro/Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB (contexto 32K en todos estos).
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX esta orientado a Apple Silicon; para GPU NVIDIA habria que usar el modelo base en safetensors con vLLM, TGI o llama.cpp.
- Cabe en GPU consumer: no en el sentido de MLX; en formato GGUF equivalente de 8 bits (unos 15-16 GB) cabria en GPUs con 24 GB como la RTX 4090, aunque esta ficha no lo verifica.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate` segun la model card) y la guia del Model Zoo de Xylolabs; no se documentan vLLM, Ollama ni TGI para esta variante concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit | 14B | 1M (base); 8K-32K practico en MLX | MLX 8-bit affine, 15,69 GB | Apache 2.0 | Hugging Face, 192 descargas |
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit | 14B | 1M (base); practico segun memoria | MLX 4-bit OBS, 8,54 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14B | 1M | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Instruct (sin -1M) | 14B | 128K | safetensors, GGUF, etc. | Apache 2.0 | Hugging Face |

La comparativa relevante es frente a la variante 4-bit del mismo autor (menor huella, 8,54 GB, pero con degradacion clara: 90,77% top-1 frente a 97,74% en WikiText-2) y frente al modelo base BF16 (mayor fidelidad pero mayor consumo de memoria). No se dispone de comparativas con otros modelos de 14B en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce una perdida pequena pero no nula: 97,74% de acuerdo top-1 en WikiText-2 y 98,21% en prosa reservada frente a BF16; en tareas sensibles a la precision puede haber diferencias.
- El contexto practico documentado en MLX se limita a 8K-32K tokens segun la memoria unificada, muy por debajo del millon de tokens del modelo base; no asumir ventanas de 1M en esta variante.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 14B, especialmente en tareas factuales y con contextos muy largos.
- Sesgos conocidos del modelo base Qwen2.5 (sesgos de genero, culturales y de idioma) no documentados en esta ficha; deben evaluarse antes de uso en produccion.
- La lista de idiomas soportados no esta disponible en la ficha; el soporte multilingue se hereda del modelo base y no ha sido verificado en esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen2.5-14B-Instruct-1M por si anaden condiciones adicionales.
- El modelo esta orientado exclusivamente a Apple Silicon (MLX); no es directamente desplegable en GPU NVIDIA ni en servidores x86 sin conversion.
- La ficha tiene pocas descargas (192) y cero likes, lo que sugiere una validacion comunitaria limitada.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
