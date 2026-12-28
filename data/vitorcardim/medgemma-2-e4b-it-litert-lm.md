# vitorcardim/medgemma-2-e4b-it-litert-lm

## Resumen
MedGemma 2 E4B IT (LiteRT-LM) es una copia sin modificar del fichero `medgemma-2-e4b-it.litertlm` publicada por el usuario vitorcardim a partir del repositorio de la comunidad LiteRT (`litert-community/medgemma-2-e4b-it-litert-lm`). Se corresponde con la version optimizada para el runtime LiteRT-LM de Google de MedGemma 2 E4B IT, un modelo multimodal de IA para salud derivado de la serie MedGemma 2 y distribuido bajo los terminos Health AI Developer Foundations (HAI-DEF).

El modelo resuelve el problema de ejecutar localmente, y sobre dispositivos con recursos limitados, un modelo medico con instrucciones (it) empaquetado en el formato LiteRT-LM, orientado a inferencia en Android, ChromeOS, iOS, macOS, Windows y Linux via LiteRT. En este repositorio no hay fine-tuning adicional ni cambios en los pesos: el enlace `base_model` y el uso de la etiqueta `finetune` indican unicamente la relacion con `google/medgemma-2-E4B-it`, no una adaptacion. El repo pesa 4,7 GB y el fichero `.litertlm` pesa exactamente 4.692.606.976 bytes.

Es relevante ahora porque Google ha promovido un formato de empaquetado propio (LiteRT-LM) para modelos de salud que facilita el despliegue en entornos clínicos con requisitos de privacidad, aunque las restricciones de la licencia HAI-DEF y la ausencia de datos tecnicos detallados en la model card limitan su evaluacion sin consultar el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/medgemma-2-E4B-it; formato LiteRT-LM) |
| Parametros totales | no disponible (nomenclatura E4B sugiere ~4.000 M, sin confirmar en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (empaquetado LiteRT-LM; cuantizacion interna no documentada) |
| Idiomas soportados | no disponibles |
| Licencia | Health AI Developer Foundations (HAI-DEF), licencia "other" |
| Formato de pesos | LiteRT-LM (fichero `.litertlm`, 4.692.606.976 bytes, SHA-256 `559f7104cf562b26d201019879ab3f122b5566817915bdb3b86099c3e6f4d793`) |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna, el numero de parametros, la composicion del dataset ni el proceso de entrenamiento en la informacion proporcionada. La model card unicamente indica que el modelo es una copia sin modificar del fichero `medgemma-2-e4b-it.litertlm` de `litert-community/medgemma-2-e4b-it-litert-lm` y que el modelo base es `google/medgemma-2-E4B-it`.

Por el identificador `E4B` se podria inferir un tamano aproximado de 4.000 millones de parametros y una variante eficiente, pero no hay confirmacion en la documentacion disponible. Tampoco se documentan tecnicas de entrenamiento (RLHF, DPO, SFT), decodificacion especulativa ni mecanismos de atencion especiales. Para obtener el detalle de arquitectura y entrenamiento es necesario consultar la model card del modelo base `google/medgemma-2-E4B-it` o del repositorio `litert-community/medgemma-2-e4b-it-litert-lm`.

## Capacidades
- Generacion de texto con instrucciones (variante `-it`): no se detallan capacidades concretas en la model card.
- Capacidades medicas: el modelo pertenece a la familia MedGemma, pero la model card no enumera tareas (diagnostico, resumen de notas clínicas, radiologia, etc.).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no documentadas en la informacion proporcionada.
- Ejecucion local via runtime LiteRT-LM: es la caracteristica principal explicitamente documentada.

## Casos de uso
- Despliegue local en aplicaciones de salud para Android o iOS: el formato `.litertlm` se integra con la libreria LiteRT de Google, permitiendo ejecutar inferencia en el dispositivo sin enviar datos medicos a la nube, un requisito habitual por cumplimiento de privacidad (RGPD, HIPAA).
- Prototipado de asistentes clínicos en entornos sin conectividad: al ser un modelo empaquetado para ejecucion local, se puede desplegar en hospitales o centros rurales con conectividad limitada.
- Evaluacion de modelos medicos en portatiles y mini-PCs: el tamano del fichero (4,7 GB) permite cargarlo en equipos con 8-16 GB de RAM/VRAM, aunque el runtime soportado debe ser LiteRT-LM, no llama.cpp ni vLLM.
- Pruebas de integracion en pipelines LiteRT: util para desarrolladores que ya trabajan con el runtime de Google y necesitan un modelo medico de instrucciones empaquetado.
- Linea base para investigacion sobre modelos medicos en el borde: al ser una replica exacta de un modelo oficial, sirve como referencia para comparar variantes cuantizadas o ajustadas.
- Verificacion de integridad de artefactos: el SHA-256 publicado permite auditar el fichero descargado antes de desplegarlo, algo relevante en contextos regulados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamano del fichero: 4,7 GB (4.692.606.976 bytes); la memoria necesaria en ejecucion dependera del runtime LiteRT-LM y no esta documentada.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponibles (el runtime LiteRT-LM esta orientado a ejecucion en dispositivo, incluyendo aceleracion por hardware movil/NPU y GPU compatibles con LiteRT).
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; el fichero de ~4,7 GB puede caber en GPU con 6-8 GB de VRAM si el runtime lo soporta, pero no hay datos oficiales.
- Opciones de despliegue: exclusivamente LiteRT-LM (el formato `.litertlm` no es compatible directamente con llama.cpp, Ollama, vLLM ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones detalladas en la informacion proporcionada para realizar una comparativa cuantitativa con otros modelos medicos. Como referencia cualitativa, se puede mencionar el propio modelo base `google/medgemma-2-E4B-it` (presumiblemente en formato safetensors, apto para runtimes como vLLM o Transformers) y el repositorio original `litert-community/medgemma-2-e4b-it-litert-lm`, del que este repo es una copia. La comparativa cuantitativa con alternativas del mismo tamano (por ejemplo, modelos medicos de la familia MedGemma, BioMistral o Meditron) no se puede hacer con la informacion disponible.

## Limitaciones y advertencias
- Licencia restrictiva: el modelo se distribuye bajo los Health AI Developer Foundations Terms of Use, que incluyen restricciones de uso en la seccion 3.2 y una Prohibited Use Policy adicional. Cualquier redistribucion del modelo obliga a que el receptor acepte los mismos terminos.
- No es un dispositivo medico: los terminos y la naturaleza del modelo no permiten usarlo como sustituto de diagnostico o decision clinica sin supervision profesional.
- Ausencia de metricas: no hay benchmarks publicados en la model card, por lo que no se puede validar el rendimiento en tareas medicas concretas.
- Riesgo de alucinacion: como modelo generativo de lenguaje, puede producir contenido plausible pero incorrecto; en contexto clinico esto es especialmente critico.
- Idiomas: no se especifica soporte multilingue en la documentacion disponible.
- Formato propietario: el empaquetado `.litertlm` solo funciona con LiteRT-LM, lo que limita su integracion con el ecosistema habitual de comunidades de inferencia (vLLM, llama.cpp, Ollama).
- Repositorio duplicado: este repo no anade valor respecto a `litert-community/medgemma-2-e4b-it-litert-lm`; conviene descargar siempre desde el repositorio original y verificar el SHA-256.
- Sin datos de contexto: se desconoce la longitud maxima de contexto soportada, relevante para conversaciones largas.
- Sin fecha de revision documentada mas alla de la publicacion (2026-12-28).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/vitorcardim/medgemma-2-e4b-it-litert-lm
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Repositorio original en LiteRT Community: https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Prohibited Use Policy: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
