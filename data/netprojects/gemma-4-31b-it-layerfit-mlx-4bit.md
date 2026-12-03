# netprojects/gemma-4-31B-it-LayerFit-MLX-4bit

## Resumen

Gemma 4 31B IT LayerFit MLX 4-bit es una cuantizacion del modelo denso multimodal `google/gemma-4-31B-it` de Google, adaptada especificamente para Apple Silicon mediante la libreria MLX. La publica el usuario netprojects (Paris Michalas, NetProjects) y no tiene vinculacion con Google. El modelo acepta entrada de texto e imagen (pipeline `image-text-to-text`) y conserva la licencia Apache-2.0 del modelo base.

La innovacion principal es LayerFit, una tecnica de cuantizacion de precision mixta que, en lugar de asignar el mismo numero de bits a todas las capas, mide la sensibilidad de cada componente (atencion, MLP, embeddings) y distribuye el presupuesto de bits donde mas reduce el error. Con el mismo tamano de pesos de lenguaje que las cuantizaciones estandar de 4 bits (17,3 GB), el autor reporta una mayor fidelidad respecto al modelo bf16 original.

El repositorio ocupa 18,4 GB en disco porque, ademas de los pesos de lenguaje cuantizados, incluye la torre de vision y los embeddings en bf16. Esta pensado para ejecutarse en Macs con 24 GB de memoria unificada (ajustado) o 32 GB, usando mlx-vlm 0.7.11. Es relevante para desarrolladores que quieran desplegar localmente un modelo de 31.000 millones de parametros con vision en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision), base google/gemma-4-31B-it |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits con precision mixta por capa (LayerFit); existen builds de 3 bits y 2,5 bits del mismo autor |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-vlm |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 31.000 millones de parametros con capacidad de entrada de imagen, segun indica la model card. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion remite a la tarjeta original de Google. Tampoco se especifican innovaciones de atencion ni de decodificacion mas alla de las del modelo base.

La aportacion tecnica de esta publicacion es el proceso de cuantizacion LayerFit. El autor describe una busqueda por capa que mide cuanto degrada cada parte del modelo (atencion, MLP y embeddings de cada capa) al bajar a pocos bits y reparte el presupuesto de tamano donde mas ayuda. El resultado es un build de 17,3 GB de pesos de lenguaje que, segun sus mediciones, obtiene un 94,5 % de coincidencia top-1 con bf16 y un error KL de 0,0588, frente al 93,3 % y 0,0803 de una cuantizacion estandar de 4 bits del mismo tamano. La receta exacta esta en `layerfit-recipe.json`. Las mediciones se realizaron el 29 de noviembre de 2026 en un MacBook Pro M5 Max.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat (pipeline conversacional).
- Entrada de imagen junto con texto (image-text-to-text), procesada por la torre de vision incluida en bf16.
- Razonamiento matematico basico: el autor reporta 20/20 en GSM8K en el conjunto de prueba y 47/50 en el conjunto retenido.
- Generacion de codigo: la model card incluye un ejemplo de generacion de una funcion Python.
- Modo thinking del modelo base (la tarjeta original describe su modo de razonamiento y los ajustes de muestreo; esta ficha no reproduce etiquetas internas).
- Servidor compatible con la API de OpenAI mediante `mlx_vlm.server`.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: el modelo puede generar funciones y explicar codigo en un Mac con 32 GB de memoria, sin enviar datos a la nube, usando `mlx_vlm.generate` o el servidor compatible con OpenAI.
- Analisis de imagenes en local: con `--image` se pueden enviar capturas, diagramas o documentos escaneados junto a una pregunta, util para prototipos de OCR asistido o extraccion de informacion de figuras.
- Chatbot de atencion al cliente en prototipado: el formato conversacional y el servidor OpenAI permiten integrarlo en un backend existente para pruebas de concepto antes de migrar a infraestructura mayor.
- Razonamiento matematico asistido: los resultados reportados en GSM8K (47/50 en el conjunto retenido) lo hacen adecuado para tutoria o resolucion de problemas aritmeticos de varios pasos en local.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar LayerFit frente a builds estandar de mlx-community, lmstudio-community o unsloth con la misma bateria de pruebas y la receta incluida.
- Desarrollo offline en portatiles Apple: al caber en 24-32 GB de memoria unificada, permite trabajar en entornos sin conectividad o con requisitos de privacidad estrictos.
- Prototipado de asistentes multimodales: combinacion de texto e imagen en un unico modelo sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Datos reportados por el autor. La medida "Text weights" corresponde solo a los pesos de lenguaje; la comparacion es contra la conversion bf16 del propio autor. GSM8K con thinking desactivado.

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (este build) | 17,3 GB | 94,5 % | 0,0588 | 20/20 |
| Cuantizacion estandar 4-bit (mismo tamano) | 17,3 GB | 93,3 % | 0,0803 | 20/20 |
| lmstudio-community/gemma-4-31B-it-MLX-4bit | 17,3 GB | 93,5 % | 0,0786 | 20/20 |
| mlx-community/gemma-4-31b-it-4bit | 17,3 GB | 93,3 % | 0,0803 | 20/20 |
| unsloth/gemma-4-31b-it-UD-MLX-4bit | 22,1 GB | 95,4 % | 0,0421 | 20/20 |
| mlx-community/gemma-4-31B-it-qat-OptiQ-4bit | 22,4 GB | 93,8 % | 0,0600 | 20/20 |

Conjunto retenido (chats nuevos de ultrachat test_sft y GSM8K items 20-69):

| Build | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (este build) | 17,3 GB | 94,3 % | 0,0312 | 47/50 |
| lmstudio-community/gemma-4-31B-it-MLX-4bit | 17,3 GB | 93,7 % | 0,0415 | 47/50 |
| mlx-community/gemma-4-31b-it-4bit | 17,3 GB | 93,6 % | 0,0416 | 47/50 |
| unsloth/gemma-4-31b-it-UD-MLX-4bit | 22,1 GB | 95,4 % | 0,0184 | 47/50 |
| mlx-community/gemma-4-31B-it-qat-OptiQ-4bit | 22,4 GB | 94,7 % | 0,0279 | 47/50 |
| bf16 original (referencia) | — | 100 % | 0 | 47/50 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) para este build; la model card remite a la tarjeta original de Google para las puntuaciones publicadas del modelo base.

## Requisitos de hardware

- Memoria recomendada: 24 GB de memoria unificada (ajustado) o 32 GB para el build de 4 bits; 24 GB para los builds de 3 bits (14,6 GB) y 2,5 bits (14,1 GB).
- Tamano en disco: 18,4 GB para este build.
- GPU: exclusivamente Apple Silicon; el autor probo en un MacBook Pro M5 Max. No es compatible con GPU NVIDIA ni AMD.
- GPU de consumo: si, en Macs con chip M-series y al menos 24 GB de memoria unificada.
- Despliegue: `mlx-vlm` 0.7.11 o superior, tanto en CLI (`python -m mlx_vlm.generate`) como en servidor compatible con OpenAI (`python -m mlx_vlm.server`). No soporta vLLM, llama.cpp, Ollama ni TGI, que no ejecutan pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos de texto | Top-1 vs bf16 | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| LayerFit 4-bit (este build) | 31,3 B | no disponible | 17,3 GB | 94,5 % | Apache-2.0 | MLX / Apple Silicon |
| lmstudio-community/gemma-4-31B-it-MLX-4bit | 31,3 B | no disponible | 17,3 GB | 93,5 % | Apache-2.0 | MLX / Apple Silicon |
| mlx-community/gemma-4-31b-it-4bit | 31,3 B | no disponible | 17,3 GB | 93,3 % | Apache-2.0 | MLX / Apple Silicon |
| unsloth/gemma-4-31b-it-UD-MLX-4bit | 31,3 B | no disponible | 22,1 GB | 95,4 % | Apache-2.0 | MLX / Apple Silicon |
| mlx-community/gemma-4-31B-it-qat-OptiQ-4bit | 31,3 B | no disponible | 22,4 GB | 93,8 % | Apache-2.0 | MLX / Apple Silicon |

Frente a los builds de 17,3 GB, LayerFit ofrece mayor fidelidad al mismo tamano. Frente a unsloth UD (22,1 GB), LayerFit ocupa menos espacio pero queda por debajo en top-1 (94,5 % frente a 95,4 %) y en error KL (0,0588 frente a 0,0421). La eleccion depende del presupuesto de memoria disponible.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a CUDA, ROCm ni CPU generica.
- El repositorio incluye la torre de vision y los embeddings en bf16, por lo que el consumo real de memoria supera el de los 17,3 GB de pesos de lenguaje.
- En Macs de 24 GB el autor califica el uso como "ajustado"; el contexto largo o las imagenes de alta resolucion pueden provocar presion de memoria.
- Es una cuantizacion de 4 bits: introduce degradacion respecto a bf16 (94,5 % de top-1 en el conjunto de prueba, 94,3 % en el retenido), con riesgo de errores sutiles en tareas sensibles a la precision.
- Los benchmarks reportados son del propio autor, con su propio arnes y contra su conversion bf16; no son comparables de forma directa con puntuaciones publicas de terceros.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales en esta publicacion.
- Sesgos conocidos, idiomas soportados y limitaciones de contexto: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 heredada del modelo base; el autor declara no estar afiliado a Google. LayerFit es una marca registrada de NetProjects.
- La model card tiene fecha de noviembre de 2026 y solo 58 descargas; el ecosistema de pruebas de terceros es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build de 3 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Alternativa lmstudio-community: https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-4bit
- Alternativa mlx-community 4-bit: https://huggingface.co/mlx-community/gemma-4-31b-it-4bit
- Alternativa mlx-community QAT OptiQ: https://huggingface.co/mlx-community/gemma-4-31B-it-qat-OptiQ-4bit
- Alternativa unsloth UD: https://huggingface.co/unsloth/gemma-4-31b-it-UD-MLX-4bit
- Sitio del autor: https://netprojects.com
