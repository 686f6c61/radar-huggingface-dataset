# Xylolabs/Spark-X2.6-4B-Base-MLX-8bit

## Resumen

Spark-X2.6-4B-Base-MLX-8bit es una cuantizacion en 8 bits del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs para su ejecucion sobre Apple Silicon mediante la libreria MLX. El modelo original cuenta con 4.112.079.360 parametros y esta orientado a generacion de texto y conversacion. Esta version concreta no introduce capacidades nuevas: su proposito es reducir el peso del modelo a 4,37 GB manteniendo una fidelidad muy alta respecto a la referencia en BF16, de modo que pueda ejecutarse en equipos Mac con memoria unificada de 16 GB en adelante.

La cuantizacion emplea un esquema affine de 8 bits con grupo de 64, manteniendo las normas, escalas y sesgos en BF16. Segun los datos del autor, la divergencia KL media frente a la referencia BF16 es de 0,001580 en WikiText-2 y 0,000673 en prosa reservada, con una coincidencia top-1 del 98,32% y 98,87% respectivamente. Estas cifras indican una degradacion practicamente despreciable para la mayoria de tareas de generacion.

El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con MLX. Su relevancia actual reside en la posibilidad de desplegar un modelo de 4B parametros en portatiles y mini-PC de Apple sin GPU dedicada, con una ventana de contexto declarada de 32K tokens en todos los perfiles de hardware listados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Spark-X2.6-4B-Base; esta version es una cuantizacion MLX) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS mixta (4/6/8 bits) publicada aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. La model card de esta version se limita a describir el proceso de cuantizacion: se parte del checkpoint XHToken/Spark-X2.6-4B-Base (commit ec7af5e1) y se aplica una cuantizacion affine de 8 bits con grupo de 64, preservando normas, escalas y sesgos en BF16. El autor menciona el uso de calibracion Hessian OBS para la variante de 4 bits, pero no detalla el procedimiento de calibracion aplicado a la version de 8 bits.

Tampoco se documentan en esta ficha el volumen de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por fases de RLHF o DPO. Cualquier afirmacion sobre estos puntos requeriria consultar la model card del modelo base original.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Uso conversacional, segun la etiqueta "conversational" del repositorio.
- Ejecucion nativa en Apple Silicon mediante MLX y mlx_lm.
- Ventana de contexto de 32K tokens en los perfiles de hardware listados.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se detallan capacidades multilingues especificas.

## Casos de uso

- Asistente local en portatil Mac: con 16 GB de memoria unificada el modelo cabe en formato 8-bit y permite conversaciones multi-turno de hasta 32K tokens sin conexion a servicios externos.
- Prototipado rapido en equipos de desarrollo Apple: al ejecutarse con `mlx_lm.generate` y pesar 4,37 GB, se puede iterar sobre prompts y plantillas sin aprovisionar GPU en la nube.
- Generacion de texto en aplicaciones de escritorio macOS: integrable en apps nativas que necesiten resumen o redaccion asistida sin salir del dispositivo.
- Procesamiento por lotes de documentos de hasta 32K tokens en un Mac Studio: la ventana de contexto permite resumir o extraer informacion de textos largos en local.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de alta fidelidad (KL 0,001580 en WikiText-2) frente a la variante 4-bit del mismo autor para medir el impacto de la cuantizacion en tareas downstream.
- Base para fine-tuning ligero en MLX: al estar en safetensors y bajo Apache 2.0, puede servir de punto de partida para adaptaciones con LoRA en hardware Apple.
- Filtrado y clasificacion de texto en pipelines locales: generacion de etiquetas o reformulaciones en flujos de datos que no pueden enviarse a la nube por requisitos de privacidad.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 4,37 GB | 2,40 GB |
| WikiText-2 KL | 0,001580 | 0,039792 |
| WikiText-2 top-1 | 98,32% | 89,26% |
| Held-out KL | 0,000673 | 0,029558 |
| Held-out top-1 | 98,87% | 90,62% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,37 GB de pesos en 8-bit; el autor indica que cabe desde 16 GB de memoria unificada.
- Perfiles validados por el autor: MacBook Air / Mac mini (16 GB), MacBook Pro / Mac mini (24, 36 y 48 GB), MacBook Pro / Mac Studio (64 GB), Mac Studio (128 GB), Mac Studio Ultra (256 GB), todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato es MLX para Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o superior.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Spark-X2.6-4B-Base-MLX-8bit | 4,11B | 32K | MLX safetensors 8-bit | Apache 2.0 | Fidelidad alta frente a BF16 (KL 0,001580 en WikiText-2) |
| Spark-X2.6-4B-Base-MLX-4bit | 4,11B | 32K | MLX safetensors 4/6/8-bit mixto | Apache 2.0 | 2,40 GB, KL 0,039792 en WikiText-2 |
| XHToken/Spark-X2.6-4B-Base | 4,11B | no disponible | safetensors (BF16) | Apache 2.0 | Modelo de referencia sin cuantizar |

No se dispone de datos de rendimiento en tareas que permitan comparar con modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de veracidad para esta version.
- La cuantizacion introduce una degradacion pequena pero medible: top-1 del 98,32% en WikiText-2 implica que aproximadamente 1,7 de cada 100 tokens predichos difieren del modelo BF16.
- El contexto de 32K se declara en la tabla de hardware, pero no se detalla el metodo de extension de contexto ni su calidad en el limite de la ventana.
- Idiomas soportados no especificados; no se garantiza un rendimiento adecuado en castellano.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su propia model card.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente compatible con CUDA ni con servidores x86 convencionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- No se documentan capacidades de tool calling ni de agentes, por lo que no deberia asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
