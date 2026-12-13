# seoan1024/Hanok-LLM

## Resumen

Hanok LLM 1.0 es un modelo de lenguaje de tipo decoder-only Transformer desarrollado por el usuario independiente seoan1024, orientado de forma nativa al coreano. Se presenta como una pila modular de código (modelo, datos, entrenamiento, inferencia, evaluacion y exportacion) construida sobre PyTorch nativo, con una arquitectura de 33 capas, dimension oculta de 1.280, 10 cabezas de atencion y SwiGLU de 5.881, sumando aproximadamente 1.000 millones de parametros con embeddings atados y un vocabulario de 30.004 tokens.

El modelo busca resolver la escasez de stacks de investigacion abiertos y auditables para el coreano, permitiendo a investigadores entrenar, evaluar y exportar un LLM propio sin depender de frameworks opacos. La propuesta es mas de infraestructura que de un checkpoint final: el repositorio de Hugging Face no contiene pesos todavia y la model card indica explicitamente que se publicaran cuando finalice el entrenamiento.

Es relevante ahora como base reproducible para experimentacion en coreano, con pipeline de preentrenamiento y SFT, exportacion a formato Llama de Transformers, GGUF para llama.cpp y creacion de modelos Ollama. Su licencia MIT y su enfoque en flujos locales con Windows 11 y CUDA 12.x lo hacen accesible para equipos con hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only nativo (clase KoreanLLM), pre-norm, RMSNorm, RoPE, SwiGLU, embeddings atados, KV cache |
| Parametros totales | 1.000.000.000 (aproximado, vocabulario 30.004) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens por defecto en entrenamiento e inferencia; la tabla RoPE del constructor directo admite 4.096 |
| Tipos de cuantizacion | no disponible de forma explicita; la exportacion a GGUF permite las cuantizaciones estandar de llama.cpp |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | no disponible (sin pesos publicados); exportacion prevista a bundle Llama de Transformers, GGUF y Ollama |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only con 33 bloques, dimension oculta de 1.280, 10 cabezas de atencion de 128 dimensiones cada una y capa SwiGLU con tamaño intermedio de 5.881. Usa normalizacion RMSNorm con epsilon 1e-6, codificacion posicional rotatoria RoPE con theta 10.000, estilo residual pre-norm y pesos de embedding y salida atados. Soporta KV cache por capa y desconectada. La longitud de secuencia por defecto en entrenamiento es 1.024 tokens, configurable, mientras que el constructor directo del modelo define una tabla RoPE de 4.096.

El entrenamiento se organiza en dos fases, preentrenamiento y SFT, con acumulacion de gradientes, schedule coseno y reanudacion desde checkpoint. El pipeline de datos carga datasets de Hugging Face, cachea en Parquet, parsea campos orientados a coreano y aplica enmascaramiento solo en la respuesta durante el SFT. Los datasets declarados son eliceai/korean-webtext-edu, wikimedia/wikipedia, kuotient/gsm8k-ko, BCCard/gemma-4-31B-korean-on-policy-150k, beomi/KoAlpaca-v1.1a y mkd-chanwoo/aihub_conversation. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto en coreano con decodificacion configurable mediante temperatura, top-k, top-p y penalizacion por repeticion.
- Razonamiento y matematicas basicas, con presencia de gsm8k-ko en el conjunto de datos de entrenamiento.
- Conversacion multi-turno, apoyada por el dataset de conversaciones de AI Hub y el masking de respuesta en SFT.
- Instrucciones y dialogo, gracias a KoAlpaca v1.1a.
- Inferencia con KV cache para generacion secuencial eficiente.
- Evaluacion integrada de perplejidad y un benchmark de regresion de opcion multiple en coreano.
- Exportacion a formatos estandar (bundle Llama, GGUF, Ollama) para despliegue.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al coreano segun los metadatos.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Investigacion academica en modelado de lenguaje coreano: el stack permite reproducir el preentrenamiento y el SFT con codigo legible, checkpoints locales y evaluacion de perplejidad, lo que facilita experimentos controlados sobre tokenizacion y datos.
- Desarrollo de asistentes conversacionales en coreano: el modelo se entrena con datos de dialogo (AI Hub y KoAlpaca) y soporta generacion multi-turno con KV cache, adecuado para prototipos de atencion al cliente en ese idioma.
- Ajuste fino especifico de dominio: al ser un modelo de 1B parametros con licencia MIT, un equipo puede hacer SFT sobre datos propios de su sector (legal, sanitario, interno) sin restricciones comerciales.
- Despliegue local en estaciones de trabajo: la exportacion a GGUF y Ollama permite ejecutar el modelo en equipos con GPU de consumo o incluso en CPU, util para entornos sin conectividad o con requisitos de privacidad.
- Evaluacion comparativa de tecnicas de entrenamiento: la orquestacion de preentrenamiento y SFT con schedule coseno y acumulacion de gradientes sirve para medir el impacto de decisiones de datos y hiperparametros en un modelo pequeno.
- Generacion de texto educativo y divulgativo en coreano: el uso de korean-webtext-edu y Wikipedia como fuentes sugiere utilidad para resumen y redaccion de contenido pedagogico.
- Base para experimentos de destilacion o ajuste con datos sinteticos: el modelo pequeno y el pipeline modular permiten probar tecnicas de destilacion desde modelos mayores usando el dataset on-policy de 150k ejemplos coreanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 1B parametros, una estimacion orientativa en FP16 seria de unos 2 GB de pesos mas overhead de KV cache; en cuantizacion de 8 bits alrededor de 1 GB y en 4 bits en torno a 0,6-0,8 GB, aunque estas cifras no las confirma el autor.
- GPU recomendadas: no especificadas. El flujo documentado menciona Windows 11 con CUDA 12.x, sin modelos de GPU concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamaño de 1B parametros, en tarjetas con 4-8 GB de VRAM o mas, aunque no hay confirmacion oficial.
- Opciones de despliegue: exportacion a bundle Llama de Transformers, llama.cpp en formato GGUF y creacion de modelos Ollama; tambien inferencia nativa cargando checkpoints `.pth`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Hanok LLM 1.0 | ~1.000 M | 1.024 (hasta 4.096 en constructor) | Coreano | MIT | No publicados aun |
| Qwen2.5-1.5B | ~1.500 M | 32.768 | Multilingue (incluye coreano) | Apache 2.0 | Disponibles |
| Llama 3.2 1B | ~1.200 M | 128.000 | Multilingue | Llama 3.2 Community License | Disponibles |
| Gemma 2 2B | ~2.600 M | 8.192 | Multilingue | Gemma Terms of Use | Disponibles |

La comparativa se limita a modelos de tamano similar con soporte de coreano; no hay datos de rendimiento de Hanok que permitan una comparacion cuantitativa. Los modelos alternativos ofrecen contextos notablemente mayores y pesos ya publicados, mientras que Hanok destaca por su licencia MIT y su enfoque de stack de investigacion auditable.

## Limitaciones y advertencias

- No hay pesos publicados: los tres repositorios de Hugging Face (Hanok-LLM, Hanok-LLM-Base y Hanok-LLM-Beta) solo contienen documentacion; el uso real requiere entrenar desde cero con el codigo del repositorio de GitHub.
- Contexto corto: 1.024 tokens por defecto en entrenamiento e inferencia, insuficiente para tareas de contexto largo; el limite de 4.096 solo aplica al constructor directo y no garantiza calidad mas alla de lo entrenado.
- Monolingue: los metadatos declaran unicamente coreano, por lo que el rendimiento en castellano u otros idiomas sera previsiblemente pobre.
- Riesgo de alucinacion: inherente a un modelo de 1B parametros entrenado con datos web y de conversacion; no se documentan tecnicas de mitigacion como RLHF o DPO.
- Sesgos: los datasets de web y conversacion pueden introducir sesgos culturales y de dominio; no se ha publicado ninguna evaluacion de sesgo.
- Estado de madurez: el proyecto esta en fase de investigacion, sin benchmarks publicados ni garantias de calidad en produccion.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar el archivo LICENSE del repositorio.
- Dependencia de checkpoints propios: los comandos de exportacion requieren un checkpoint proporcionado por el usuario, no incluido en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seoan1024/Hanok-LLM
- Repositorio GitHub: https://github.com/seoan1024/Hanok-LLM.git
- Proyecto de investigacion base: https://github.com/seoan1024/Korean-llm.git
- Variante base: https://huggingface.co/seoan1024/Hanok-LLM-Base
- Variante beta: https://huggingface.co/seoan1024/Hanok-LLM-Beta
- Dataset eliceai/korean-webtext-edu: https://huggingface.co/datasets/eliceai/korean-webtext-edu
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset kuotient/gsm8k-ko: https://huggingface.co/datasets/kuotient/gsm8k-ko
- Dataset BCCard/gemma-4-31B-korean-on-policy-150k: https://huggingface.co/datasets/BCCard/gemma-4-31B-korean-on-policy-150k
- Dataset beomi/KoAlpaca-v1.1a: https://huggingface.co/datasets/beomi/KoAlpaca-v1.1a
- Dataset mkd-chanwoo/aihub_conversation: https://huggingface.co/datasets/mkd-chanwoo/aihub_conversation
