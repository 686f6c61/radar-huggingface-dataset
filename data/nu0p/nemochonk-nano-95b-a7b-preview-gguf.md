# Nu0p/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk Nano 95B A7B Preview es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, distribuido en formato GGUF por el usuario de la comunidad Nu0p. El modelo combina un backbone de lenguaje con expertos enrutados de 95,2B parametros totales y 6,7B parametros activos por token, junto con un codificador de vision de 30 capas que permite entrada de texto e imagen.

Esta edicion GGUF preserva los expertos enrutados nativos en precision MXFP4 (4 bits) e incluye la cabeza nativa de prediccion multi-token (MTP) para decodificacion especulativa, ademas del codificador de vision y el proyector en un archivo separado. Su relevancia radica en que permite ejecutar localmente un modelo multimodal de escala 95B con solo 6,7B parametros activos, lo que reduce los requisitos de computo en inferencia y facilita el despliegue en hardware de consumo o estaciones de trabajo con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con codificador de vision; arquitectura `nemochonk` en llama.cpp |
| Parametros totales | 95,2B (segun el modelo base Mistral) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de servidor usa `-c 4096`) |
| Tipos de cuantizacion | MXFP4 para expertos enrutados; BF16 y F32 en tensores no expertos; mmproj en BF16 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | GGUF (llama.cpp); archivo principal MXFP4+MTP y archivo mmproj BF16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 10 expertos seleccionados de 512 por cada capa MoE, mas un experto compartido. El archivo principal GGUF contiene 58 tensores de expertos en MXFP4, 405 tensores BF16 y 612 tensores F32; el codificador de vision incluye 212 tensores BF16 y 65 F32. La conversion preserva los codigos y escalas de 4 bits originales de Mistral sin recuantizar los expertos enrutados, y anade una cabeza nativa de prediccion multi-token (MTP) que permite hasta tres propuestas por paso en decodificacion especulativa.

El tokenizador es Tekken con 262.144 entradas y plantilla de chat Jinja de la comunidad. La model card menciona un modo de razonamiento configurable mediante el parametro `reasoning-effort` con valores `low`, `high` y `max`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la informacion proporcionada no los detalla.

## Capacidades

- Generacion de texto y entrada multimodal de imagen y texto (`image-text-to-text`).
- Razonamiento configurable mediante el parametro de esfuerzo de razonamiento (`low`, `high`, `max`).
- Decodificacion especulativa nativa mediante la cabeza MTP, con hasta tres propuestas por paso.
- Procesamiento de imagenes con codificador de vision de 30 capas y proyector vision-lenguaje.
- Plantilla de chat Jinja y tokenizador Tekken de 262.144 entradas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo multimodal de 95B: gracias a los 6,7B parametros activos y a la cuantizacion MXFP4, es posible ejecutar el modelo en estaciones de trabajo con llama.cpp sin necesidad de GPUs de datacenter, manteniendo capacidad de entrada de imagen.
- Analisis de documentos e imagenes: el modelo puede leer imagenes (por ejemplo, titulares de un periodico) y responder preguntas sobre su contenido, como demuestra el ejemplo de la model card con la imagen de prueba y la respuesta esperada "MEN WALK ON MOON".
- Generacion de texto con razonamiento ajustable: el parametro `reasoning-effort` permite equilibrar latencia y profundidad de razonamiento segun la tarea, desde respuestas rapidas (`low`) hasta analisis mas elaborados (`max`).
- Decodificacion especulativa en produccion: la cabeza MTP integrada permite acelerar la generacion en llama.cpp mediante `--spec-type draft-mtp`, reduciendo la latencia en escenarios de servidor local.
- Servidor de chat compatible con API OpenAI: el ejemplo de la model card levanta `llama-server` en `127.0.0.1:8140` con endpoint `/v1/chat/completions`, lo que permite integrarlo en aplicaciones existentes que consuman esa API.
- Procesamiento de imagenes en entornos sin GPU: el ejemplo oficial arranca con `-ngl 0` (sin capas en GPU), lo que demuestra que el modelo puede ejecutarse completamente en CPU para tareas de vision y texto.
- Verificacion de integridad en despliegues: el repositorio incluye `SHA256SUMS` para validar ambos GGUF antes de su uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el archivo principal MXFP4+MTP ocupa 59,90 GB y el mmproj BF16 3,38 GB; en total 63,27 GB (58,93 GiB) en disco. Hay que anadir memoria adicional para la ventana de contexto, buffers de trabajo y sistema operativo.
- GPU recomendadas: no se especifican en la informacion proporcionada. El ejemplo oficial usa `-ngl 0`, es decir, inferencia en CPU.
- Cabe en GPU de consumo: no disponible; el tamano de 59,90 GB del archivo principal supera la VRAM de las GPUs de consumo habituales, por lo que el despliegue documentado es en CPU.
- Opciones de despliegue: llama.cpp con soporte para la arquitectura `nemochonk`, usando el build experimental del PR #35025 (commit `6bc142277bcdaa27e8a9411185aade071d645871`). Se compila `llama-server` con CMake.
- Latencia y throughput: no disponibles. La model card indica que se puede confirmar la activacion de MTP buscando "draft acceptance" en el log del servidor, pero no aporta cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La arquitectura `nemochonk` requiere un runtime de llama.cpp con soporte especifico; con versiones sin ese soporte aparece el error "unknown model architecture".
- El build validado es experimental (PR #35025) y esta fijado a un commit concreto; no se garantiza compatibilidad con versiones estables de llama.cpp.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo `other`; deben revisarse sus terminos en `LICENSE.md` antes de cualquier uso comercial.
- La cuantizacion MXFP4 de los expertos enrutados implica perdida de precision respecto al modelo original en BF16, aunque la model card afirma que no se aplica recuantizacion adicional.
- El archivo mmproj es necesario para entrada de imagen; sin el, el modelo solo procesa texto.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni datos de entrenamiento.
- La model card advierte de que la barra lateral del Hub puede mostrar `clip` y unos 1,67B parametros, que corresponden al archivo de vision y no al modelo principal.
- El ejemplo de servidor usa `-c 4096`; no se documenta la longitud maxima de contexto soportada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Archivo principal MXFP4+MTP: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/NemoChonk-Nano-95B-A7B-Preview-MXFP4-MTP.gguf?download=true
- Codificador de vision mmproj: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf?download=true
- Checksums: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/SHA256SUMS
- Licencia: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/LICENSE.md
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35025
- Fork de llama.cpp usado: https://github.com/eauchs/llama.cpp
- Imagen de prueba: https://github.com/eauchs/llama.cpp/blob/6bc142277bcdaa27e8a9411185aade071d645871/tools/mtmd/test-1.jpeg
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
