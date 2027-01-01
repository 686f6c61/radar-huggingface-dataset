# Veyth/Veyth-Core-9B-v1-GGUF

## Resumen

Veyth Core 9B v1 es una edicion "abliterated" (pesos modificados para eliminar mecanismos de rechazo) del modelo Qwen3.5-9B de Qwen, publicada por Veyth en formato GGUF v3 cuantizado a Q4_K_M. Incluye un modelo de texto principal y un compañero de vision en BF16 (`mmproj`) que habilita la entrada de imagenes, por lo que el pipeline del repositorio es `image-text-to-text`.

El modelo esta disenado para conversacion local, escritura, investigacion y lectura de capturas de pantalla sin subir imagenes a servicios externos. Con 8.953.803.264 parametros (aproximadamente 8,95B), el fichero de texto Q4_K_M ocupa 5,68 GB y el conjunto con vision 6,60 GB, lo que permite ejecutarlo en GPU de consumo con memoria suficiente.

Su relevancia actual radica en que ofrece una alternativa local y con licencia Apache 2.0 para flujos conversacionales y multimodales, aunque se trata de un modelo derivado con modificaciones declaradas por el autor y sin benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (configuracion indicada en los ejemplos de ejecucion) |
| Tipos de cuantizacion | Q4_K_M (texto) y BF16 (compañero de vision mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (standalone) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 6,6 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Libreria | gguf |
| Pipeline | image-text-to-text |
| Companero de vision | mmproj-Veyth-Core-9B-v1-BF16.gguf (922 MB) |
| Fichero de texto | Veyth-Core-9B-v1-Q4_K_M.gguf (5,68 GB) |
| Revision | v1.0.0 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B ni el proceso de entrenamiento original (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). Lo que si se indica es que Veyth modifico los pesos del modelo Qwen3.5-9B utilizando la herramienta Heretic 1.4.0, en una edicion de tipo "abliterated", y posteriormente cuantizo el modelo de texto con llama.cpp para producir el GGUF Q4_K_M.

Como innovacion tecnica destacable, el repositorio separa el modelo de texto del adaptador de vision: el fichero `mmproj` en BF16 añade entrada de imagen al modelo de texto, permitiendo lectura de capturas con un minimo de 1.024 tokens visuales por imagen, configurable mediante el parametro `--image-min-tokens 1024` de llama.cpp.

## Capacidades

- Generacion de texto y conversacion multi-turno en local.
- Escritura y reescritura de texto (por ejemplo, reformulacion de titulares con restricciones de longitud).
- Razonamiento y analisis de argumentos (el modelo card muestra un ejemplo pidiendo el mejor argumento, la mejor objecion y una pregunta clave).
- Entrada de imagenes con el compañero de vision BF16: lectura de capturas de pantalla, extraccion de datos de billetes de tren, documentos o interfaces.
- Preguntas de seguimiento sobre imagenes sin subirlas a servicios externos.
- Conversacion con modo de razonamiento desactivable (`--reasoning off` en llama.cpp).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni otros idiomas distintos del ingles del ejemplo.

## Casos de uso

- Lectura de capturas de pantalla en local: con el fichero `mmproj` BF16, el modelo lee imagenes de billetes, recibos o interfaces y responde a preguntas sobre su contenido (hora de salida, estacion, numero de billete) sin enviar las imagenes a la nube.
- Asistente de investigacion y analisis de propuestas: el modelo puede razonar sobre textos normativos o politicos y ofrecer argumentos a favor, en contra y preguntas criticas, segun el ejemplo de la model card.
- Edicion y reescritura controlada de titulares: util para equipos editoriales que necesitan condensar textos a una longitud maxima manteniendo fidelidad a la fuente.
- Chat privado en navegador: ejecutando `llama-server` localmente y abriendo `http://127.0.0.1:8080`, se obtiene una interfaz conversacional sin dependencias externas.
- Procesamiento de documentos escaneados o capturas de aplicaciones: la configuracion `--image-min-tokens 1024` prioriza la lectura de detalles finos, adecuada para extraer campos concretos.
- Prototipado y desarrollo con llama.cpp: al ser un GGUF standalone con tokenizador y plantilla de chat incluidos, sirve para integraciones rapidas mediante `llama-cli`, `llama-server` o la libreria llama-cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento publicados son mediciones de memoria GPU realizadas en una NVIDIA L40S con llama.cpp b13874 y contexto de 8.192 tokens:

| Configuracion | Descarga | Memoria GPU al cargar |
|---|---:|---:|
| Chat y lectura de capturas (Q4_K_M + vision BF16) | 6,60 GB | 6,75 GiB |
| Chat de texto, escritura e investigacion (Q4_K_M) | 5,68 GB | 5,61 GiB |

## Requisitos de hardware

- VRAM estimada al cargar: 5,61 GiB para el modelo de texto Q4_K_M y 6,75 GiB con el compañero de vision BF16, medidos en NVIDIA L40S con contexto de 8.192 tokens. Hay que dejar margen adicional para la conversacion y otras aplicaciones.
- Tamaño en disco: 5,68 GB el fichero de texto; 922 MB el compañero de vision; 6,60 GB el total del repositorio.
- GPU recomendadas: no se especifican modelos concretos aparte de la L40S usada en las mediciones. Por memoria requerida (6,75 GiB), el conjunto con vision cabe en GPUs de consumo con al menos 8 GB de VRAM, como las de gama media y alta recientes, siempre que se reduzca el contexto o el numero de tokens visuales si el margen es ajustado.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), formato GGUF v3; el repositorio incluye tokenizador y plantilla de chat en el fichero de texto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Parametros relevantes de ejecucion: `--image-min-tokens 1024`, `-c 8192`, `-np 1`, `--reasoning off`, `--temp 0` en los ejemplos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veyth Core 9B v1 GGUF | 8,95B | 8.192 tokens (configuracion de ejemplo) | Si (mmproj BF16) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | 9B aprox. | no disponible | no disponible | no disponible | Hugging Face |
| Otras ediciones abliterated de Qwen 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos alternativos comparables, por lo que la comparativa se limita a la relacion con el modelo base declarado.

## Limitaciones y advertencias

- El modelo es una edicion "abliterated": los pesos han sido modificados con Heretic 1.4.0 para eliminar mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible o inapropiado sin filtros. Debe evaluarse antes de usarlo en produccion.
- No hay benchmarks publicados que permitan verificar la calidad tras la modificacion de pesos frente al modelo base Qwen3.5-9B.
- Los idiomas soportados no estan declarados; los ejemplos de la model card estan en ingles, por lo que el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; conviene validar las salidas en tareas de extraccion de datos de imagenes y documentos.
- La vision requiere descargar el fichero `mmproj` BF16 adicional (922 MB) y activar `--image-min-tokens` para detalles finos; sin el, el modelo solo procesa texto.
- El contexto indicado en los ejemplos es de 8.192 tokens; no se documenta una longitud maxima oficial en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones de pesos y su procedencia deben revisarse en el fichero NOTICE del repositorio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor indica que la aplicacion y API de Veyth usan una linea de modelos alojada distinta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Veyth/Veyth-Core-9B-v1-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision concreta del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Fichero de texto Q4_K_M: https://huggingface.co/Veyth/Veyth-Core-9B-v1-GGUF/blob/main/Veyth-Core-9B-v1-Q4_K_M.gguf
- Companero de vision BF16: https://huggingface.co/Veyth/Veyth-Core-9B-v1-GGUF/blob/main/mmproj-Veyth-Core-9B-v1-BF16.gguf
- Licencia: https://huggingface.co/Veyth/Veyth-Core-9B-v1-GGUF/blob/main/licenses/LICENSE
- Aviso de cambios: https://huggingface.co/Veyth/Veyth-Core-9B-v1-GGUF/blob/main/NOTICE
- Checksums SHA-256: https://huggingface.co/Veyth/Veyth-Core-9B-v1-GGUF/blob/main/SHA256SUMS
- Heretic 1.4.0: https://github.com/p-e-w/heretic/releases/tag/v1.4.0
- llama.cpp b13874: https://github.com/ggml-org/llama.cpp/releases/tag/b13874
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Aplicacion y API de Veyth: https://veyth.app
