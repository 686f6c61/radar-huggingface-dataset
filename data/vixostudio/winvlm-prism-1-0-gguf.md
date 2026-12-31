# VixoStudio/WinVLM-Prism-1.0-GGUF

## Resumen

WinVLM Prism 1.0 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por VixoStudio, distribuido en formato GGUF y pensado para su integracion en la aplicacion WinAi mediante la libreria libmtmd de llama.cpp. El modelo parte de Qwen3.5-4B, un modelo de aproximadamente 4.205 millones de parametros, y anade una capa de vision que permite procesar imagenes, documentos y texto presente en imagenes (OCR).

La relevancia practica de esta ficha reside en su empaquetado especifico: se publica en dos archivos GGUF (pesos del modelo en cuantizacion Q4_K_M y un proyector multimodal en BF16), lo que facilita su despliegue local en equipos con unos 8 GB de memoria RAM y un contexto de 4096 tokens. Esta orientado a casos de uso conversacionales con entrada de imagen, con soporte de los idiomas ruso e ingles y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto-a-texto basada en Qwen3.5-4B con proyector multimodal (mmproj) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 |
| Tipos de cuantizacion | Q4_K_M (pesos del modelo) y BF16 (proyector multimodal) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (WinVLM-Prism-1.0-Q4_K_M.gguf y WinVLM-Prism-1.0-mmproj-BF16.gguf) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un derivado de Qwen3.5-4B con una capa de vision adicional, empaquetada como proyector multimodal (mmproj) compatible con libmtmd de llama.cpp. El procesamiento de imagenes esta limitado a un maximo de 256 tokens por imagen, lo que acota el coste computacional de la entrada visual dentro del contexto total de 4096 tokens.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre procesos de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla del propio empaquetado GGUF + mmproj y la integracion con libmtmd.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Comprension de imagenes (image-text-to-text) con un maximo de 256 tokens por imagen.
- Reconocimiento optico de caracteres (OCR) sobre fotos y documentos.
- Procesamiento de documentos escaneados o fotografias con texto.
- Integracion con libmtmd de llama.cpp para inferencia local.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- OCR de documentos en aplicaciones de escritorio: el modelo puede extraer texto de fotografias y documentos escaneados dentro de WinAi, aprovechando el proyector multimodal y el limite de 256 tokens por imagen para mantener la latencia controlada.
- Digitalizacion de recibos y facturas: integrado en un flujo local, permite leer campos de texto en imagenes sin enviar datos a servicios en la nube, algo relevante dado el despliegue en unos 8 GB de RAM.
- Asistencia conversacional con imagenes en ruso e ingles: adecuado para usuarios que necesitan describir o consultar el contenido de una imagen en un chat multi-turno dentro del contexto de 4096 tokens.
- Accesibilidad: descripcion de imagenes y lectura de texto en pantalla para usuarios con discapacidad visual, ejecutandose en hardware de consumo.
- Clasificacion y extraccion de informacion de capturas de pantalla: util en herramientas de soporte tecnico que reciben capturas de error y necesitan extraer el mensaje de texto.
- Procesamiento local con privacidad: al ejecutarse via llama.cpp en el equipo del usuario, es apto para entornos donde no se permite enviar imagenes a APIs externas.
- Prototipado de pipelines multimodal en investigacion: sirve como base ligera (4.2B parametros, Q4_K_M) para experimentar con libmtmd antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: alrededor de 8 GB de RAM segun la model card para la configuracion Q4_K_M + mmproj BF16.
- Tamano de los archivos: 2.707.513.696 bytes (Q4_K_M) y 675.568.768 bytes (mmproj BF16), con un repositorio de 3.4 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no se especifica; el requisito declarado es de memoria del sistema (8 GB de RAM), no de VRAM.
- Opciones de despliegue: llama.cpp con libmtmd; compatible con endpoints segun los tags del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WinVLM Prism 1.0 (GGUF) | 4.205.751.296 | 4096 | Apache-2.0 | GGUF + mmproj | Base Qwen3.5-4B, idiomas ru/en, 256 tokens por imagen |
| Qwen3.5-4B (modelo base) | ~4B | no disponible | no disponible | no disponible | Modelo de texto del que deriva; sin capa de vision documentada aqui |
| Alternativas multimodales de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas; los datos de rendimiento de modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declaran soporte para ruso e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto limitado a 4096 tokens y a 256 tokens por imagen, lo que restringe el numero de imagenes o la longitud de documentos procesables en una sola peticion.
- Riesgo de alucinacion en OCR y descripcion de imagenes: no se han publicado evaluaciones que cuantifiquen la precision.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-4B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del rendimiento declarado.
- Depende de libmtmd de llama.cpp; la compatibilidad con otras herramientas de inferencia no esta garantizada.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/VixoStudio/WinVLM-Prism-1.0-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
