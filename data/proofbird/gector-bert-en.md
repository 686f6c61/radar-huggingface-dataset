# proofbird/gector-bert-en

## Resumen

`gector-bert-en` es un modelo de corrección gramatical del inglés desarrollado por Proofbird, pensado para ejecutarse en local (on-device) sobre CPU. Se trata de un tagger secuencial de estilo GECToR construido sobre el encoder `google-bert/bert-base-cased`, exportado a ONNX en fp32. En lugar de reescribir o parafrasear el texto, el modelo predice para cada token una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas o cambiar forma verbal) y aplica esas ediciones de forma iterativa hasta cinco pasadas. Esta filosofía de edición local lo hace predecible y auditable, algo relevante para una herramienta de escritura que debe mostrar sugerencias puntuales al usuario.

El modelo forma parte de Proofbird, un asistente de escritura que funciona allí donde el usuario escribe, y se publica en Hugging Face para que cualquiera pueda inspeccionar qué se ejecuta en su máquina. La versión actual es la 2.4.0 (run `2026-12-04-2102`), con licencia Apache-2.0 y un tamaño de repositorio de 1,3 GB. Está entrenado exclusivamente con datos sintéticos generados a partir de Wikipedia en inglés, Europarl y Tatoeba, corrompidos con reglas de error escritas a mano.

Su relevancia actual radica en que ofrece corrección gramatical de calidad sin GPU, sin clave de API y sin enviar texto a un servidor, un requisito creciente en aplicaciones de escritura sensibles a la privacidad. El autor ha anunciado un reentrenamiento para cubrir confusiones de palabras pequeñas (`this/these`, `much/many`, `its/it`, entre otras) que la versión actual no detecta bien.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) con cabeza de etiquetado de ediciones GECToR y cabeza de detección de errores |
| Parametros totales | no disponible (el modelo base `bert-base-cased` tiene 108 M; el total con cabezas no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitado por BERT base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (exportación en fp32; no se documentan otras) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT base al que se añaden dos cabezas, una de etiquetado con 1 457 etiquetas de edición y otra de detección de errores. Para cada token se predice una etiqueta (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas o cambiar forma verbal); las ediciones se aplican, la frase se re-etiqueta y el proceso se repite hasta cinco veces. El tagger solo propone ediciones locales y nunca parafrasea.

El entrenamiento es exclusivamente sintético, con tres fuentes: 1 500 000 frases de Wikipedia en inglés (`wikimedia/wikipedia`, `20231101.en`), frases de los proceedings del Parlamento Europeo (Europarl v10, sesiones anteriores a junio de 2011) y frases de Tatoeba. Las frases se corrompen con reglas de error escritas a mano, con mayoritariamente un error por frase independientemente de su longitud; alrededor del 10 % permanece limpio para que el modelo aprenda a no tocar texto correcto. Las reglas solo reemplazan o duplican palabras, ninguna elimina palabras. No se documenta uso de RLHF ni DPO.

## Capacidades

- Corrección de concordancia sujeto-verbo, incluso con el sujeto alejado del verbo (`The results shows` → `show`).
- Corrección de tiempos y formas participiales (`have went` → `have gone`).
- Uso de `a`/`an`, plurales tras número (`two touchdown` → `touchdowns`) y plurales irregulares (`mouses` → `mice`, `knifes` → `knives`).
- Detección de confundibles (`their`/`there`/`they're`, `your`/`you're`, `its`/`it's`, `then`/`than`, `to`/`too`).
- Detección de palabras duplicadas y capitalización al inicio de frase.
- Corrección de errores de registro cotidiano en preguntas, imperativos y primera y segunda persona (`Does the machines work` → `Do`, `Opens the window` → `Open`).
- Funciona con texto sin punto final y detecta errores en frases largas con frecuencia similar a las cortas.
- Compatible con inglés americano y británico: deja la ortografía al corrector ortográfico y conserva el verbo plural con sustantivos colectivos (`The team are playing`).
- Salida con posiciones de carácter (`start`, `length`), texto original y reemplazo, apta para subrayar sugerencias en una interfaz.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un corrector, no un generador.

## Casos de uso

- Asistente de escritura en el navegador: el modelo corre en CPU vía ONNX Runtime y devuelve sugerencias con posiciones de carácter, lo que permite subrayar errores en un editor web sin enviar texto a un servidor.
- Corrección en aplicaciones de escritorio o móviles con requisitos de privacidad: al ejecutarse on-device, el texto del usuario nunca sale del dispositivo, adecuado para entornos sanitarios, legales o corporativos.
- Preprocesado de textos antes de un pipeline de NLP: normalizar concordancias y plurales en reseñas o formularios antes de pasarlos a un clasificador o a un motor de búsqueda.
- Revisión de documentación técnica en inglés: detectar errores de concordancia y confundibles en READMEs y manuales generados por equipos no nativos.
- Corrección de textos de estudiantes: sugerencias puntuales y auditables que el alumno puede aceptar o rechazar, sin reescrituras que oculten el error original.
- Filtrado de calidad en datasets: marcar frases con errores gramaticales evidentes en corpus recolectados de la web antes de usarlos para entrenamiento.
- Integración en CI/CD documental: ejecutar el corrector sobre documentación Markdown en un paso de validación y fallar el build si se detectan errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo está exportado a ONNX fp32 y está diseñado para ejecutarse sin GPU; el quickstart usa ONNX Runtime.
- VRAM estimada: no aplica en despliegue CPU; en GPU, el modelo base BERT ronda los 0,4 GB en fp32, aunque no se documenta el tamaño total.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna podría ejecutarlo, pero el diseño apunta a CPU.
- Cabe en GPU consumer: sí, con margen amplio, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| proofbird/gector-bert-en | no disponible (base 108 M) | no disponible | GECToR sobre BERT, ONNX on-device | Apache-2.0 | Hugging Face |
| grammarly/coedit-large | no disponible | no disponible | Seq2seq de edición (T5) | no disponible | Hugging Face |
| vennify/t5-base-grammar-correction | no disponible (T5 base) | no disponible | Seq2seq de corrección | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- No detecta confusiones de palabras pequeñas no vistas en entrenamiento: `this/these`, `that/those`, `much/many`, `few/little`, `its/it`, `you/your`, `were/where`, `of/off`, `been/being`, `did/done`.
- Maneja peor de lo deseable una palabra repetida al inicio de frase (`The the`).
- Solo corrige inglés; no soporta otros idiomas.
- No parafrasea ni reescribe: si el problema requiere reformulación, el modelo no lo resuelve.
- Entrenado solo con datos sintéticos, lo que puede dejar sin cubrir errores reales no representados por las reglas de corrupción.
- Riesgo de falsos positivos en texto correcto, aunque el 10 % de frases limpias en entrenamiento mitiga este efecto.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre precisión en dominios especializados.
- El modelo se actualiza por versiones etiquetadas; conviene fijar `revision="v2.4.0"` para reproducibilidad.
- No hay benchmarks publicados que permitan estimar su precisión frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-en
- Versión etiquetada v2.4.0: https://huggingface.co/proofbird/gector-bert-en/tree/v2.4.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-en/blob/main/quickstart.ipynb
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Proofbird: https://proofbird.app
