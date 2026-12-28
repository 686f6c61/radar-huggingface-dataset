# RagingGirlAI/HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon

## Resumen

HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon es una distribucion GGUF derivada de OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de tipo Mixture of Experts (MoE) de Qwen4 con 35B de parametros totales y 3B activos, al que se ha aplicado una cuantizacion Q4_K_M orientada a equipos de 32 GB de memoria, en particular portatiles con Qualcomm Snapdragon X y Linux ARM64. El autor, RagingGirlAI, aporta unicamente la compresion y el empaquetado: no es un entrenamiento nuevo.

El bloque de pesos tiene 55.518.065.792 parametros segun los metadatos del Hub, y el repositorio ocupa 33,7 GB repartidos entre un modelo principal de 20,5 GB, una tabla de n-gramas de 11,5 GB (parte del propio GGUF, pensada para residir en SSD mediante `--lazy-mode on`), un proyector de vision Q8_0 de 0,6 GB y un modelo borrador MTP de 1,1 GB para decodificacion especulativa.

Su interes practico es que permite ejecutar un MoE de 35B con multimodalidad en hardware personal de 32 GB, incluyendo ARM64 con NPU, mediante llama.cpp (build b13489 o superior) y un motor propio de la autora, `engine-omarchy`, para Snapdragon X bajo Omarchy. El modelo ha sido "abliterado" (sin salvaguardas de contenido) y esta publicado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con proyeccion de vision y modulo MTP para decodificacion especulativa |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | no disponible (la nomenclatura 35B-A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible en la informacion; el ejemplo de despliegue usa `-c 32768` (32K) |
| Tipos de cuantizacion | Q4_K_M (modelo principal y tabla n-gram), Q8_0 (proyector de vision), Q4_K (modelo borrador MTP) |
| Idiomas soportados | Ingles (en); no se declaran otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, dividido en ficheros `00001-of-00002` y `00002-of-00002`, mas `mmproj` y fichero de borrador MTP |

## Arquitectura y entrenamiento

Se trata de un modelo Qwen4 de arquitectura MoE (tag `qwen4_moe`) con capacidad de vision (pipeline `image-text-to-text`) y un modulo MTP (Multi-Token Prediction) que actua como modelo borrador para decodificacion especulativa en llama.cpp (`--spec-type draft-mtp`). La variante base es OpenUncensored/Qwen4-35B-A3B-Uncensored, una version "abliterated", es decir, con las direcciones de rechazo eliminadas para suprimir salvaguardas de contenido.

No hay informacion sobre el volumen o composicion del dataset de entrenamiento, ni sobre RLHF, DPO ni otros procesos de alineamiento del modelo base. En cuanto a la parte propia de este repositorio, la cuantizacion se realizo con una receta proveniente de un proceso denominado RSI (recursive self-improvement) codificada como `RSI-80`, generada a partir del trabajo con la variante Chiseled del mismo modelo; el autor indica que aqui no se ejecuto un RSI propio, solo se reutilizo la receta, y que las mediciones completas se hicieron sobre Chiseled. Utiliza una matriz de importancia para el ajuste de cuantizacion (tag `imatrix`).

## Capacidades

- Generacion de texto conversacional en ingles con ventana de 32K tokens en la configuracion de ejemplo.
- Comprension de imagenes (image-text-to-text) mediante el proyector de vision `mmproj-Qwen4-35B-A3B-Q8_0.gguf`.
- Inferencia con decodificacion especulativa usando el fichero borrador MTP, lo que reduce latencia en generacion autoregresiva.
- Ejecucion on-device en ARM64: el motor `engine-omarchy` usa CPU, NPU y GPU de Snapdragon X de forma conjunta.
- Modelo sin censura (abliterated) que no rechaza solicitudes por politicas de contenido.
- No se documentos tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente local en portatil Snapdragon X: ejecucion de un MoE de 35B sin conexion gracias a la cuantizacion Q4_K_M y a `--lazy-mode on`, que mantiene la tabla de n-gramas de 11,5 GB en SSD para no exceder los 32 GB de RAM.
- Procesamiento de documentos con imagenes: capturas de pantalla, escaneos o graficos se pueden combinar con texto usando el proyector de vision.
- Generacion de texto interactiva con baja latencia: el uso del borrador MTP acelera la decodificacion, util para chats de varios turnos en equipos sin GPU dedicada.
- Automatizacion de tareas internas sin filtros de contenido: clasificacion, extraccion y redaccion sobre corpus propios en ingles, donde el modelo no bloquea temas delicados.
- Investigacion sobre inferencia heterogenea ARM64: servir con `llama-server` o con `engine-omarchy` para evaluar rendimiento de NPU, GPU y CPU coexistiendo.
- Entornos de laboratorio de seguridad de IA: analisis de comportamiento de modelos ablitterated y de cuantizacion agresiva sobre calidad.
- Desarrollo de pipelines de CI/automatizacion: el binario `llama-server` expone API HTTP compatible con llama.cpp, sencillo de integrar en scripts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- 32 GB de RAM recomendados (el motor propio esta disenado para Snapdragon X con 32 GB).
- Para llama.cpp: ~20,5 GB del modelo principal cargados en memoria; la tabla de n-gramas (11,5 GB) puede quedarse en SSD con `--lazy-mode on`; sumar 0,6 GB del proyector y 1,1 GB del borrador.
- GPU recomendadas: no especificadas para CUDA; el perfil objetivo es ARM64 con NPU (Snapdragon X) y GPUs integradas.
- En consumer GPU: con 24 GB de VRAM es posible cargar la parte principal Q4_K_M, aunque la tabla n-gramas necesitaria gestion similar. No se confirman pruebas con tarjetas NVIDIA.
- Opciones de despliegue: `llama-server` (llama.cpp build >= b13489), `engine-omarchy` bajo Linux/Omarchy, `engine-windows` (directorio vacio, se pide ayuda a la comunidad).
- Latencia y throughput: no disponibles; solo se indica que el borrador MTP acelera la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B (este) | 55,5B nominal, ~3B activos (segun nombre) | 32K en ejemplo | Si (proyector Q8_0) | Apache 2.0 | GGUF en HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B-A3B | no disponible | no disponible | no disponible | HF |
| HexaDragon-32GB-Qwen4-35B-A3B-Chiseled (mismo autor) | 35B-A3B | no disponible | no disponible | no disponible | HF |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin salvaguardas: el propio autor advierte de que puede responder con contenido erroneo, ofensivo o danino. No apto para produccion de cara al publico sin filtros externos.
- Solo declarado en ingles; rendimiento en castellano no evaluado.
- Riesgo de alucinacion no cuantificado; los benchmarks completos se hicieron sobre la variante Chiseled, no sobre esta.
- La tabla de n-gramas representa 11,5 de los 33,7 GB: si se carga en RAM se excede el perfil de 32 GB; requiere `--lazy-mode on`.
- `engine-windows` aun no existe: fuera de Linux/Omarchy no hay motor propio.
- Aparece tag `image-text-to-text` pero no hay documentacion detallada sobre calidad multimodal.
- Cumplimiento de licencia Apache 2.0: se deben conservar avisos y NOTICE.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Sitio del autor del base: https://openuncensored.com
- Variante Chiseled: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Motor: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/tree/main/engine-omarchy
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/blob/main/LICENSE
- NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/blob/main/NOTICE
- Omarchy: https://omarchy.org
