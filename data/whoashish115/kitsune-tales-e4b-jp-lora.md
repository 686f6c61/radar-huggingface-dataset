# whoashish115/Kitsune-Tales-E4B-JP-LoRA

## Resumen

Kitsune-Tales-E4B-JP-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario whoashish115, entrenado sobre el modelo base google/gemma-4-E4B-it. Su proposito es especializar al modelo en escritura creativa en japones, concretamente en el genero de novela ligera (light novel) y fantasia, a partir de un conjunto de datos propio de ajuste supervisado (SFT) denominado Kitsune-Tales-JP-Fantasy-SFT. El adaptador no es un modelo autonomo: requiere cargar el checkpoint base de Gemma 4 E4B-it y aplicar los pesos LoRA encima.

El adaptador entrena 77,8 millones de parametros, lo que representa aproximadamente el 0,97 % del checkpoint base, con rango 32, alpha 64 y dropout 0,05, aplicado a todas las capas lineales del modelo de lenguaje (atencion y MLP). El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors compatibles con la libreria peft.

Su relevancia es acotada: se trata de un experimento de ajuste fino de un unico autor, con 28 descargas y 1 like en el momento de la consulta, orientado a un caso de uso muy especifico (generacion narrativa en japones). Resulta util como referencia para quien quiera replicar un pipeline de SFT + DPO sobre Gemma 4 E4B-it, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (google/gemma-4-E4B-it) |
| Parametros totales | 77,8 M entrenables en el adaptador (0,97 % del checkpoint base); total del modelo base no disponible |
| Parametros activos | no disponible (el modelo base se denomina E4B; no se confirma si es MoE en la informacion proporcionada) |
| Longitud de contexto | 2.048 tokens (longitud maxima de entrenamiento del adaptador) |
| Tipos de cuantizacion | no disponible en la model card del adaptador; existe un repositorio GGUF separado (Kitsune-Tales-E4B-JP-GGUF) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); existe version GGUF del modelo fusionado |
| Rank / alpha / dropout | 32 / 64 / 0,05 |
| Modulos objetivo | todas las capas lineales del modelo de lenguaje (atencion y MLP) |
| Precision de entrenamiento | bf16 |
| Revision del modelo base | ee0ef6023621cff504d758262d4e04895a5af4a2 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it, un modelo de la familia Gemma 4 con denominacion E4B. La informacion disponible no detalla la arquitectura interna del modelo base (si es denso o mezcla de expertos, numero de capas, dimension oculta o composicion del corpus de preentrenamiento), por lo que esos datos deben consultarse en la model card de Google. El adaptador LoRA en si es una actualizacion de bajo rango sobre todas las capas lineales del modelo de lenguaje, con rango 32, alpha 64 y dropout 0,05, entrenado en precision bf16 con una longitud maxima de secuencia de 2.048 tokens.

El entrenamiento consistio en ajuste supervisado (SFT) sobre 10.090 ejemplos durante una epoca, con optimizador AdamW, schedule coseno, learning rate 2e-4, batch efectivo de 16 y semilla 42. La model card menciona ademas una fase de DPO con learning rate 2e-5 y beta 0,1, aunque la receta descrita como principal es la de SFT. El conjunto de datos es propio (whoashish115/Kitsune-Tales-JP-Fantasy-SFT) y esta orientado a fantasia y novela ligera en japones. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto narrativo en japones, con enfasis en fantasia y estilo de novela ligera.
- Escritura creativa conversacional: continuacion de escenas, dialogos y descripciones.
- Ajuste de estilo mediante prompt de sistema y formato de peticion definidos en la model card del modelo fusionado.
- Generacion condicionada por contexto de hasta 2.048 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento explicito (thinking mode).
- Capacidad multilingue limitada al japones segun la etiqueta de idioma declarada.

## Casos de uso

- Generacion de borradores de novela ligera en japones: el adaptador produce texto con el registro y las convenciones del genero gracias al ajuste sobre 10.090 ejemplos de fantasia, adecuado para prototipado rapido de capitulos.
- Asistencia a autores de ficcion serializada: continuacion de escenas y dialogos a partir de un contexto de hasta 2.048 tokens, util para superar bloqueos creativos manteniendo coherencia estilistica.
- Creacion de contenido para plataformas de ficcion web: generacion de sinopsis, descripciones de personajes y fragmentos promocionales en japones con un tono consistente.
- Prototipado de videojuegos narrativos: generacion de lineas de dialogo para personajes en un entorno de fantasia, con el modelo desplegado en local sobre el checkpoint base.
- Investigacion sobre ajuste fino: el adaptador sirve como caso de estudio reproducible de un pipeline SFT + DPO sobre Gemma 4 E4B-it, con curvas de entrenamiento publicadas en Weights & Biases.
- Experimentacion con cuantizacion: al existir un repositorio GGUF del modelo fusionado, es posible probar el modelo en hardware de consumo para generar texto narrativo en japones.
- Evaluacion comparativa de adaptadores LoRA: util para medir el impacto de un ajuste de bajo rango (0,97 % de parametros) en la calidad de la prosa generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo fusionado (whoashish115/Kitsune-Tales-E4B-JP) para la evaluacion completa, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del tamano del checkpoint base google/gemma-4-E4B-it, no documentado aqui.
- El adaptador en si ocupa 0,3 GB en disco y se carga junto al modelo base en bf16, por lo que el requisito dominante es el del checkpoint base.
- GPU recomendadas: no disponible. Para el modelo base habria que consultar la model card de Google; el adaptador no anade requisitos propios significativos.
- Existencia de un repositorio GGUF (Kitsune-Tales-E4B-JP-GGUF) sugiere que el modelo fusionado puede ejecutarse en hardware de consumo mediante llama.cpp u Ollama, aunque no se especifican niveles de cuantizacion ni requisitos concretos.
- Opciones de despliegue: peft + transformers (carga del adaptador sobre el base), llama.cpp u Ollama a traves de la version GGUF del modelo fusionado. Soporte de vLLM o TGI con adaptadores LoRA no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para escritura creativa en japones sobre Gemma 4) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Especializado exclusivamente en japones; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Entrenado para fantasia y novela ligera; puede producir respuestas fuera de tono o poco adecuadas en tareas factuales, tecnicas o de codigo.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por el enfoque narrativo del ajuste.
- Ventana de contexto limitada a 2.048 tokens durante el entrenamiento; contextos mas largos pueden degradar la calidad.
- El adaptador requiere el checkpoint base google/gemma-4-E4B-it en una revision concreta; cambios en el base pueden romper la compatibilidad.
- Proyecto de un unico autor con muy poca traccion (28 descargas, 1 like); no hay garantia de mantenimiento ni de soporte.
- Aunque la licencia declarada es Apache 2.0, el uso comercial debe verificar tambien los terminos del modelo base de Google, que pueden imponer condiciones adicionales.
- No se documentan evaluaciones de sesgo, seguridad ni robustez; para produccion seria necesario realizar pruebas propias.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP-LoRA
- Modelo fusionado: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP
- Version GGUF: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-JP-Fantasy-SFT
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Sitio del proyecto: https://kitsune-tales-qwen.vercel.app
- Repositorio GitHub: https://github.com/whoashish115/kitsune-tales-qwen
- Informe tecnico: https://github.com/whoashish115/kitsune-tales-qwen/blob/main/REPORT.md
- Registro en Weights & Biases: https://wandb.ai/whoashish115-base/Kitsune-Tales-E4B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/whoashish115/Kitsune-Tales
