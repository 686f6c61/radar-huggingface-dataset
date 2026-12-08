# sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

`sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1` es un modelo de lenguaje de aproximadamente 1.880 millones de parametros (1.881.825.088 segun los pesos en safetensors) publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio sugiere que se trata de un ajuste fino supervisado (SFT, segun la etiqueta `trl`) sobre una base identificada como "qwen35-2b", orientado a tareas de razonamiento matematico del conjunto de datos GSM8K, con una variante de configuracion etiquetada como "language_medium" y una revision "r1".

La arquitectura declarada en los tags del Hub es `qwen3_5_text`, lo que indica un transformer de la familia Qwen con procesamiento exclusivamente de texto. El pipeline es `text-generation` y el formato de pesos disponible es safetensors, con un tamano de repositorio de 3,9 GB, coherente con pesos en precision de 16 bits para un modelo de este tamano.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de ajuste fino de pequena escala sobre un dataset aritmetico, sin model card sustantiva (la tarjeta es la plantilla autogenerada de Hugging Face, con todos los campos marcados como "More Information Needed"). No hay descargas ni likes, no se declara licencia ni idiomas, y no se publican resultados de evaluacion. Cualquier uso en produccion debe partir de la verificacion empirica por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (tag `qwen3_5_text`), familia Qwen 3.5 |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Metodo de ajuste | SFT con TRL |
| Fecha de creacion | 2026-12-08 |
| Fecha de actualizacion | 2026-12-08 |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5 en su variante de texto (`qwen3_5_text`), con aproximadamente 1,88 mil millones de parametros. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni sobre si emplea mecanismos como attention lineal o decodificacion especulativa; la model card no los detalla.

El entrenamiento declarado es un ajuste fino supervisado (SFT) realizado con la libreria TRL, segun los tags del repositorio. El identificador del modelo sugiere que el dataset de ajuste es GSM8K (problemas aritmeticos de nivel escolar) en una configuracion etiquetada como "language_medium" y una revision "r1", pero no se aporta informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros, precision mixta ni si hubo etapas posteriores de RLHF o DPO. La model card es la plantilla autogenerada y deja todos los campos tecnicos sin rellenar.

## Capacidades

- Generacion de texto conversacional en formato de chat (tag `conversational`).
- Razonamiento aritmetico y resolucion de problemas matematicos de estilo GSM8K, presumiblemente el objetivo del ajuste fino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el ajuste a GSM8K implica cadenas de razonamiento, pero no se documenta un modo agente.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de ajustes finos sobre GSM8K: el modelo sirve como referencia para comparar el efecto de un SFT con TRL sobre una base Qwen 3.5 de ~2B en tareas aritmeticas, midiendo la mejora frente al modelo base en exactitud de respuesta final.
- Prototipado de tutoria matematica: dado su entrenamiento orientado a problemas de nivel escolar, puede emplearse en un cuaderno de pruebas para generar explicaciones paso a paso de ejercicios aritmeticos, siempre con validacion humana de las respuestas.
- Generacion de datos sinteticos de razonamiento: util para producir borradores de cadenas de razonamiento que luego se filtren y verifiquen antes de reutilizarse en otros pipelines de entrenamiento.
- Experimentacion academica en entornos con recursos limitados: con ~1,88B parametros y pesos safetensors de 3,9 GB, cabe en una unica GPU de consumo para pruebas de investigacion sobre SFT y evaluacion de robustez.
- Base para nuevos ajustes finos: al ser un checkpoint SFT pequeno, puede servir como punto de partida para especializaciones posteriores (por ejemplo, otros dominios matematicos) en flujos con TRL.
- Pruebas de regresion de pipelines de inferencia: util para validar integraciones con transformers y endpoints compatibles (`endpoints_compatible`) en entornos de CI antes de desplegar modelos mayores de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada y no se aportan metricas de GSM8K, MMLU ni de ninguna otra tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8-4,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 2 GB de pesos; a 4 bits, alrededor de 1-1,2 GB (requiere conversion previa, ya que el repo solo publica safetensors).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, L4); A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas; en 6 GB requeriria cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servir en fp16, llama.cpp/Ollama tras conversion a GGUF (no incluida en el repo).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1 | ~1,88B | No disponible | No disponible | Hugging Face, safetensors |
| Qwen2.5-1.5B-Instruct (referencia de la familia) | ~1,54B | 32.768 tokens (segun model card oficial) | Apache 2.0 (segun model card oficial) | Hugging Face, safetensors y GGUF |
| Qwen2.5-Math-1.5B-Instruct (referencia matematica) | ~1,54B | 4.096 tokens (segun model card oficial) | Apache 2.0 (segun model card oficial) | Hugging Face, safetensors y GGUF |

La comparacion con los modelos oficiales de Qwen se ofrece como referencia de categoria (modelos pequenos de ~1,5-2B orientados a instrucciones y matematicas); no se dispone de datos de rendimiento del modelo de sanggusti que permitan una comparacion cuantitativa. La ventaja practica de los modelos oficiales es la disponibilidad de licencia declarada, pesos GGUF y documentacion tecnica completa, ausentes en este checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste sobre GSM8K, el modelo puede estar sesgado hacia el formato y la distribucion de problemas de ese dataset.
- Riesgo de alucinacion: alto en tareas fuera de la aritmetica escolar, dado el ajuste estrecho y la ausencia de evaluacion publicada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados; no debe asumirse soporte multilingue.
- Restricciones de licencia: la licencia no esta disponible, lo que impide determinar si el uso comercial esta permitido. No debe desplegarse en produccion sin aclarar este punto con el autor o con la licencia del modelo base.
- Caveat de procedencia: la model card es la plantilla autogenerada sin contenido tecnico; no hay garantia documentada sobre datos de entrenamiento, hiperparametros ni calidad del ajuste.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Fecha de creacion inusualmente futura (2026-12-08) en los metadatos del Hub; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1
- Paper de TRL (referencia de la libreria de SFT): no disponible en la informacion proporcionada
- Paper de GSM8K: no disponible en la informacion proporcionada
- Repositorio o demo del autor: no disponible en la informacion proporcionada
