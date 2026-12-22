# William-WSDS/Ternary-Bonsai-2.5-27B-GGUF

## Resumen

Ternary Bonsai 2.5 27B GGUF es una réplica byte a byte de dos ficheros del repositorio `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, que contiene la version ternaria de Qwen3.8 27B desarrollada por Prism ML. El repositorio lo mantiene William-WSDS (Ward Software Defined Systems LLC) para que el sistema operativo embraOS pueda fijar por sha256 los ficheros que descarga cuando el modelo se instala como modelo nativo experimental, servido por el llama.cpp integrado en la imagen del sistema.

El modelo base es `Qwen/Qwen3.8-27B` (licencia Apache-2.0), y la cuantizacion ternaria reduce los pesos del modelo de lenguaje a valores -1, 0 y +1 con una escala por cada grupo de 128 pesos, almacenados en una base rotada mediante transformada de Hadamard. El repositorio incluye dos ficheros: el modelo principal con cabecera de prediccion multi-token (`Q2_0-mtp`, 7,9 GB) y el proyector de vision (`mmproj-Q8_0`, 629 MB), con una ventana de contexto declarada de 262.144 tokens.

La relevancia de este repositorio es operativa mas que tecnica: no introduce cambios propios, sino que actua como copia verificable de una publicacion de terceros para un caso de uso concreto (modelo local nativo en embraOS). Para cualquier otro proposito, el repositorio de referencia es el de Prism ML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `qwen35` (64 bloques; uno de cada cuatro con atencion completa sobre el prompt y el resto con atencion lineal) |
| Parametros totales | No disponible (el alcance del recuento de parametros no esta verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternaria en Q2_0 para el modelo de lenguaje (con escala por grupo de 128 en base rotada), Q4_0 para el bloque de drafting, Q8_0 para el proyector de vision |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalle de los ficheros:

| Fichero | Contenido | Bytes | sha256 |
|---|---|---|---|
| `Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf` | Modelo principal, pesos ternarios en Q2_0, con bloque de drafting | 7.912.178.944 | `b0f83de8481c3200c529aef5fb495dbfedf2a4a3f017f7a3ea0a69c67be1d306` |
| `Ternary-Bonsai-2.5-27B-mmproj-Q8_0.gguf` | Proyector de vision, Q8_0 | 629.246.976 | `6807ede61d570bb86ba34b756a0fa109edc33668604de867c6ea6d8f1d631903` |

Composicion interna del fichero principal: 866 tensores, de los cuales 402 son Q2_0 (7.207 MiB), 8 son Q4_0 (228 MiB) y 456 son F32 (100 MiB). El proyector tiene 334 tensores: 83 Q8_0 (326 MiB), 27 F16 (255 MiB) y 224 F32 (18 MiB), con tipo de proyector `qwen3vl_merger`.

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3.8 27B, identificada en el fichero como `qwen35`: 64 bloques, con atencion completa sobre el prompt en uno de cada cuatro bloques y atencion lineal en los restantes. Sobre esa base, Prism ML aplica una cuantizacion ternaria: cada peso del modelo de lenguaje toma el valor -1, 0 o +1, con una unica escala por cada grupo de 128 pesos, almacenados en una base rotada. El fichero declara la rotacion mediante claves `prism.hadamard.*` y llama.cpp aplica la transformada correspondiente a las activaciones.

El bloque de drafting (`qwen35.nextn_predict_layers = 1`, bloque 64, con sus ocho matrices de pesos en Q4_0) es la cabecera de prediccion multi-token de Prism ML, empleada para decodificacion especulativa. El proyector de vision es de tipo `qwen3vl_merger`. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con proyector de vision Qwen3-VL.
- Modo de razonamiento controlable mediante `reasoning_effort` con valores `low`, `medium` y `xhigh` (por defecto `xhigh`); segun la model card de Prism ML, `low` se comporta de forma cercana a `xhigh`.
- Desactivacion del razonamiento mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Decodificacion especulativa mediante cabecera de prediccion multi-token (bloque de drafting), activada en embraOS solo si el arranque la solicita.
- Ventana de contexto de 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Modelo local nativo en embraOS: el caso de uso principal del repositorio. El sistema operativo descarga estos dos ficheros, verifica su sha256 y los sirve con el llama.cpp integrado en la imagen, sin necesidad de configurar un servidor de inferencia externo.
- Asistente multimodal en escritorio: con el proyector Q8_0 y el servidor de llama.cpp, el modelo procesa imagenes y texto en la misma peticion; es adecuado para tareas de descripcion de capturas, extraccion de datos de documentos escaneados y preguntas sobre imagenes en un entorno local.
- Analisis de documentos largos: la ventana de 262.144 tokens permite cargar contratos, informes o codigo de repositorio completos en una sola peticion, con razonamiento configurable segun la profundidad requerida.
- Razonamiento con presupuesto de computo ajustable: el parametro `reasoning_effort` permite reducir el coste de inferencia en tareas simples (`low`) y aumentarlo en tareas complejas (`xhigh`), lo que resulta util en entornos con recursos limitados.
- Despliegue en hardware de consumo: el modelo principal ocupa 7,9 GB en Q2_0, por lo que cabe en GPU de consumo con 8-12 GB de VRAM o en CPU con llama.cpp, a costa de la degradacion propia de una cuantizacion ternaria.
- Decodificacion especulativa en produccion: el bloque de drafting permite acelerar la generacion cuando el servidor lo habilita, util en escenarios interactivos donde la latencia percibida es critica.
- Integracion en pipelines de CI/CD: al ser un GGUF servido por llama.cpp, puede desplegarse como servidor HTTP (`llama-server`) en contenedores y consumirse mediante API compatible con OpenAI, aunque la informacion disponible no detalla soporte de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal ocupa 7.912.178.944 bytes (aproximadamente 7,4 GiB) y el proyector 629.246.976 bytes (aproximadamente 600 MiB). A estos pesos hay que sumar la memoria de la cache KV para el contexto elegido, que con 262.144 tokens puede ser considerable; no se dispone de cifras concretas de VRAM total.
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU de consumo: los pesos del modelo principal caben en tarjetas con 8-12 GB de VRAM si se limita la longitud de contexto; no se especifica compatibilidad con modelos concretos.
- Opciones de despliegue: llama.cpp, en concreto `llama-server` con los parametros `-m`, `--mmproj`, `--image-min-tokens 1024` y `--image-max-tokens 1024`. El repositorio indica que la version b11556 de llama.cpp es la primera que incluye el soporte de la rotacion Hadamard de Prism ML, y que llama.cpp 1.1.1 (la que compila embraOS) ya lo tiene.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B (este repositorio) | No disponible (base Qwen3.8 27B) | 262.144 tokens | Ternaria Q2_0 + Q8_0 (proyector) | Apache-2.0 | GGUF en Hugging Face (copia de Prism ML) |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | No disponible (base Qwen3.8 27B) | 262.144 tokens | Ternaria Q2_0; proyector en Q8_0 y BF16 | Apache-2.0 | GGUF en Hugging Face (repositorio original) |
| Qwen/Qwen3.8-27B | No disponible | No disponible | Pesos originales | Apache-2.0 | Hugging Face |

La diferencia entre este repositorio y el de Prism ML es exclusivamente de custodia: los ficheros son identicos byte a byte y la revision de origen es `28a7093cc25bc151cc2b284c5570f12ce343fdcf`. Prism ML no ha probado, aprobado ni respaldado esta copia.

## Limitaciones y advertencias

- La cuantizacion ternaria (tres valores por peso con una escala por grupo de 128) implica una perdida de precision significativa frente a los pesos originales; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Requiere un llama.cpp con soporte de la rotacion Hadamard declarada en el fichero (`prism.hadamard.*`). Una version sin ese soporte carga el fichero sin aviso y produce salida incoherente. El repositorio cita la build b11556 como la primera compatible.
- El servidor exige al menos 1.024 tokens por imagen para los modelos de vision de Qwen; embraOS fija exactamente ese valor.
- Los valores validos de `reasoning_effort` son `low`, `medium` y `xhigh`. Otros valores conocidos por el servidor (`high`, `max`, `minimal`) devuelven HTTP 400, y cualquier otro devuelve HTTP 500 desde la plantilla de chat.
- El bloque de drafting solo se usa en embraOS si el arranque lo solicita; no es una capacidad activa por defecto.
- Este repositorio no es de Prism ML: Ward Software Defined Systems LLC copio los ficheros y no esta afiliada a Prism ML ni al equipo de Qwen. Prism ML solicita atribucion ("Created using Bonsai by Prism ML") donde el modelo se despliegue o redistribuya.
- En embraOS, estos ficheros se rigen por la seccion 5 y el anexo A de la licencia de embraOS, ademas de la licencia Apache-2.0 del modelo.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de uso comercial mas alla de Apache-2.0.
- El alcance del recuento de parametros no esta verificado; no se debe inferir el tamano real del modelo a partir del tamano de los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/William-WSDS/Ternary-Bonsai-2.5-27B-GGUF
- Repositorio original de Prism ML: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Model card de Prism ML: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia Apache-2.0 referenciada: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/blob/main/LICENSE
- embraOS: https://github.com/Ward-Software-Defined-Systems/embraOS
- Licencia de embraOS: https://github.com/Ward-Software-Defined-Systems/embraOS/blob/main/LICENSE
