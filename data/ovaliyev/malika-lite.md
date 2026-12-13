# ovaliyev/malika-lite

## Resumen

Malika Lite es una distribucion del modelo Gemma 3 1B instruct de Google, publicada por el usuario ovaliyev bajo el identificador `ovaliyev/malika-lite`. Segun la model card, los ficheros del repositorio son copias sin modificar de los modelos originales de Google Gemma, empaquetadas en formato LiteRT-LM (`.litertlm`) para su uso en la aplicacion movil Malika AI en modo sin conexion. No se trata, por tanto, de un modelo entrenado o afinado por el autor, sino de una redistribucion de pesos oficiales de Gemma con fines de despliegue en dispositivo.

El modelo subyacente, Gemma 3 1B IT, es un transformer decoder-only de aproximadamente mil millones de parametros desarrollado por Google DeepMind, pensado para tareas de generacion de texto, razonamiento ligero y conversacion en entornos con recursos limitados. La variante empaquetada en este repositorio esta cuantizada a int4, lo que reduce el peso del fichero a unos 584 MB y lo hace viable en telefonos y dispositivos de gama media.

La relevancia de esta ficha es acotada: el repositorio no aporta pesos nuevos, ni datos de entrenamiento propios, ni benchmarks adicionales. Su interes practico reside en el formato de distribucion (LiteRT-LM para Android/iOS) y en las obligaciones de licencia Gemma que hereda. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano total de 4,2 GB, que incluye tanto la variante Lite como la Pro (Gemma 3n E2B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B, modelo subyacente) |
| Parametros totales | Aproximadamente 1B (Gemma 3 1B); no confirmado de forma explicita en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 (fichero `gemma3-1b-it-int4.litertlm`) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma (Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 1B en su variante instruct, un transformer decoder-only de Google DeepMind. La model card de este repositorio no describe la arquitectura interna, los datos de entrenamiento, el numero de tokens ni las fases de alineacion (RLHF, DPO u otras); esa informacion corresponde a la documentacion oficial de Gemma 3, no a esta redistribucion. El autor declara explicitamente que los ficheros son "copias sin modificar" de los modelos Gemma, por lo que cualquier innovacion tecnica del modelo base (atencion, tokenizador, post-entrenamiento) es la de Gemma 3 y no una aportacion de este repositorio.

La unica intervencion tecnica documentada es el empaquetado en formato LiteRT-LM con cuantizacion int4. LiteRT-LM es el runtime de Google para ejecutar modelos de lenguaje en dispositivo (sucesor de MediaPipe LLM Inference), y el formato `.litertlm` esta disenado para inferencia local en Android, iOS y otros entornos embebidos. No se documentan cambios en los pesos, en el tokenizador ni en la configuracion de generacion respecto al modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas de Gemma 3 1B instruct.
- Razonamiento ligero y respuesta a instrucciones en el rango de capacidad de un modelo de 1B parametros.
- Ejecucion completamente offline en dispositivo mediante el runtime LiteRT-LM.
- Capacidades multilingues: no detalladas en la model card de este repositorio; dependen del modelo Gemma 3 base.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; previsiblemente limitado por el tamano del modelo.
- Capacidades de vision o audio: no documentadas para esta variante Lite.
- Modo thinking explicito: no documentado en la informacion proporcionada.

## Casos de uso

- Aplicaciones moviles sin conexion: el fichero `.litertlm` int4 de 584 MB se integra en apps Android/iOS mediante LiteRT-LM para ofrecer asistencia conversacional sin enviar datos a la nube, lo que encaja con el proposito declarado del autor (app Malika AI).
- Asistentes personales en dispositivo: resumenes de notas, redaccion de mensajes cortos y respuesta a preguntas frecuentes con latencia local y sin coste de API.
- Procesamiento de texto sensible a la privacidad: clasificacion o reescritura de contenido que no debe salir del dispositivo, aprovechando que la inferencia es 100% local.
- Prototipado rapido de funciones de IA en apps: validar flujos de chat o generacion antes de invertir en infraestructura de servidor o en modelos mayores.
- Educacion y demos offline: entornos sin conectividad estable (aulas, campo, dispositivos aislados) donde se necesita un modelo de instrucciones basico.
- Filtrado y preprocesado en el borde: tareas sencillas de normalizacion, etiquetado o extraccion de entidades antes de enviar datos a un modelo mayor en servidor.
- Distribucion empaquetada para integradores: al ser una copia sin modificar de Gemma 3 1B en LiteRT-LM, sirve como artefacto listo para usar en pipelines de build de aplicaciones moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni similares, y cualquier dato de rendimiento corresponderia al modelo Gemma 3 1B original de Google, no a esta redistribucion.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero int4 ocupa 584.417.280 bytes (aproximadamente 557 MiB); se recomienda al menos 1-2 GB de memoria libre para el runtime y el contexto.
- GPU recomendadas: no aplica en el caso de uso previsto (inferencia en dispositivo via LiteRT-LM); en escritorio, una GPU consumer con 2-4 GB de VRAM seria suficiente para un modelo de 1B en int4.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y en telefonos de gama media-alta.
- Opciones de despliegue: LiteRT-LM (formato nativo del fichero). Para otros runtimes (llama.cpp, Ollama, vLLM, TGI) habria que obtener los pesos originales de Gemma 3 1B en safetensors y convertirlos, ya que este repositorio solo distribuye el artefacto `.litertlm`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Malika Lite (esta ficha) | ~1B (Gemma 3 1B) | No disponible | LiteRT-LM int4 | Gemma | Copia sin modificar de Gemma 3 1B IT, empaquetada para movil |
| Gemma 3 1B IT (original) | ~1B | No disponible en esta ficha | safetensors, GGUF (segun distribucion oficial) | Gemma | Modelo base oficial de Google; misma capacidad, mas opciones de runtime |
| Malika Pro (mismo repositorio) | Gemma 3n E2B | No disponible | LiteRT-LM int4 | Gemma | Variante mayor del mismo autor, fichero de 3,66 GB |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son copias sin modificar de Gemma 3 1B IT; no hay afinado, ni datos propios, ni mejoras declaradas.
- Riesgo de alucinacion: inherente a un modelo de aproximadamente 1B parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Sesgos: los del modelo Gemma 3 base, no evaluados ni documentados en esta redistribucion.
- Contexto e idiomas: no se especifican en la model card; conviene consultar la documentacion oficial de Gemma 3 antes de asumir capacidades multilingues o ventanas largas.
- Licencia: uso sujeto a Gemma Terms of Use y Prohibited Use Policy; es obligatorio revisar ambas antes de cualquier uso comercial o redistribucion.
- Formato cerrado al ecosistema LiteRT-LM: el artefacto `.litertlm` no es directamente utilizable en vLLM, llama.cpp u Ollama sin conversion desde los pesos originales.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado en la misma fecha; sin senales de adopcion ni mantenimiento.
- El repositorio incluye tambien la variante Pro (Gemma 3n E2B, 3,66 GB), lo que explica el tamano total de 4,2 GB; verificar que se descarga el fichero correcto y comprobar el SHA-256 indicado en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ovaliyev/malika-lite
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
