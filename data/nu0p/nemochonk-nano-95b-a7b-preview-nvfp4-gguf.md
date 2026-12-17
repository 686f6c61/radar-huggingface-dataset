# Nu0p/NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF

## Resumen

NemoChonk Nano 95B A7B Preview NVFP4 GGUF es una cuantizacion comunitaria en formato GGUF del modelo multimodal Mistral 5 Nano Preview, publicado por el usuario Nu0p. El modelo base, desarrollado por Mistral AI, es un transformer de tipo mixture-of-experts (MoE) con 95.200 millones de parametros totales y 6.700 millones activos por token, disenado para generacion de texto y comprension de imagenes.

Esta edicion convierte los expertos enrutados originales en MXFP4 a GGML NVFP4, e incluye la cabeza nativa de prediccion multi-token (MTP) para decodificacion especulativa, asi como el codificador de vision original de 30 capas y su proyector en un archivo complementario. El resultado son dos ficheros GGUF que suman 66,19 GB en disco y permiten ejecutar el modelo en local con llama.cpp.

Su relevancia radica en que ofrece una via practica para desplegar un modelo MoE multimodal de gran escala en hardware local mediante llama.cpp, con soporte de vision, razonamiento configurable y decodificacion especulativa integrada, aunque requiere una version experimental del runtime con kernels NVFP4 y escalas por experto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (arquitectura `nemochonk` en GGUF) con cabeza MTP nativa |
| Parametros totales | 95,2B (segun el modelo base) |
| Parametros activos | 6,7B por token (10 expertos de 512 por capa MoE mas un experto compartido) |
| Longitud de contexto | No disponible (el ejemplo de ejecucion usa `-c 4096`) |
| Tipos de cuantizacion | NVFP4 para expertos enrutados; BF16 y F32 para el resto de tensores; codificador de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B de parametros totales y 6,7B activos por token. Cada capa MoE selecciona 10 expertos de un total de 512, ademas de un experto compartido. El modelo es multimodal: incorpora un codificador de vision de 30 capas con un fusionador de parches y un adaptador vision-lenguaje, empaquetado en el fichero `mmproj` en BF16. El tokenizador es Tekken con 262.144 entradas.

La cuantizacion de esta edicion mantiene 58 tensores NVFP4 para los expertos, 405 tensores BF16 y 670 tensores F32 (incluidas 58 vectores de escala) en el modelo de lenguaje, y 212 tensores BF16 y 65 F32 en la parte de vision. Incluye un bloque MTP nativo que permite hasta tres propuestas por paso en la configuracion validada, lo que habilita decodificacion especulativa sin modelo borrador externo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`) mediante la plantilla de chat.
- Comprension de imagenes: entrada image-text-to-text con codificador de vision de 30 capas y proyector.
- Decodificacion especulativa nativa mediante la cabeza MTP (hasta tres propuestas por paso).
- Soporte de plantilla de chat Jinja y tokenizador Tekken de 262.144 entradas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modo de razonamiento configurable sugiere capacidad de cadena de pensamiento.

## Casos de uso

- Procesamiento local de documentos con imagenes: el modelo puede leer periodicos, capturas o formularios y extraer texto o resumenes mediante el codificador de vision, como demuestra el ejemplo de la model card que lee el titular de un periodico.
- Asistente multimodal en estacion de trabajo: con 6,7B parametros activos y decodificacion especulativa MTP, es adecuado para interaccion conversacional local con entrada de imagen y texto en un unico servidor llama.cpp.
- Analisis de imagenes tecnicas: interpretacion de diagramas, planos o fotografias de producto en flujos de inspeccion o documentacion, usando la API compatible con OpenAI de llama-server.
- Razonamiento con esfuerzo configurable: tareas que requieren mas o menos profundidad de razonamiento pueden ajustar el parametro de esfuerzo (`low`, `high`, `max`) segun el coste computacional disponible.
- Prototipado de pipelines multimodal en local: investigadores que necesitan evaluar un MoE de 95B con vision sin depender de servicios en la nube, usando los GGUF y llama.cpp.
- Generacion de texto de proposito general en entornos con GPU limitada: al activar solo 6,7B parametros por token, el coste por token es menor que el de un modelo denso de 95B, lo que facilita su despliegue en hardware de gama alta pero no de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los dos ficheros GGUF ocupan 66,19 GB (61,65 GiB) en disco; el modelo de lenguaje solo ocupa 62,82 GB y el codificador de vision 3,38 GB. Hay que anadir memoria para la ventana de contexto, buffers de trabajo y sistema operativo.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano de los pesos, se requiere hardware con al menos 66 GB de memoria para cargar ambos ficheros completos, lo que apunta a GPU de centro de datos como A100 80GB o H100, o a configuraciones con memoria unificada.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en su totalidad; el ejemplo de la model card usa `-ngl 0` (sin descarga en GPU) con 16 hilos de CPU, lo que indica ejecucion en CPU.
- Opciones de despliegue: llama.cpp con soporte de arquitectura `nemochonk`, tensores GGML NVFP4 y escalas F32 por experto; se valida con un build experimental del PR #35025 de llama.cpp (commit `6bc142277bcdaa27e8a9411185aade071d645871`). El servidor expone API compatible con OpenAI.
- Latencia y throughput: no disponibles. La model card menciona el registro `draft acceptance` en el log del servidor para confirmar que MTP esta activo, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Preview NVFP4 GGUF | 95,2B totales / 6,7B activos | No disponible | Si | mistral-5-ecosystem-open-weight-license | GGUF |
| Mistral 5 Nano Preview (base) | 95,2B totales / 6,7B activos | No disponible | Si | mistral-5-ecosystem-open-weight-license | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa disponible es con el modelo base Mistral 5 Nano Preview, del que esta edicion es una cuantizacion NVFP4. La model card indica que la representacion MXFP4 nativa ocupa aproximadamente 2,92 GB menos que esta version NVFP4. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un runtime experimental de llama.cpp (PR #35025) con soporte de arquitectura `nemochonk`, tensores GGML NVFP4 y escalas F32 por experto; versiones estandar pueden mostrar "unknown model architecture".
- La cuantizacion NVFP4 ocupa unos 2,92 GB mas que la representacion MXFP4 nativa, por lo que no es la opcion mas compacta.
- El modelo base es un "Preview", lo que implica posible inestabilidad o cambios en versiones posteriores.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de lenguaje generativo, es esperable en tareas de extraccion o razonamiento.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other"; deben revisarse los terminos del fichero LICENSE.md antes de uso comercial.
- La model card advierte que la barra lateral de Hugging Face puede mostrar `clip` y unos 1,67B parametros, que corresponden al fichero de vision, no al modelo principal.
- El ejemplo de ejecucion usa contexto de 4096 tokens y CPU (`-ngl 0`), lo que sugiere que el rendimiento en GPU no esta validado en la documentacion.
- No hay datos de benchmarks ni de latencia, por lo que la evaluacion de calidad en produccion requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fichero NVFP4 + MTP: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF/resolve/main/NemoChonk-Nano-95B-A7B-Preview-NVFP4-MTP.gguf
- Fichero de vision: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF/resolve/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf
- Checksums: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF/resolve/main/SHA256SUMS
- Licencia: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF/blob/main/LICENSE.md
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35025
- Fork de llama.cpp usado: https://github.com/eauchs/llama.cpp
- Imagen de ejemplo: https://github.com/eauchs/llama.cpp/blob/6bc142277bcdaa27e8a9411185aade071d645871/tools/mtmd/test-1.jpeg
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
