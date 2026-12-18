# proofbird/gector-bert-pt-br

## Resumen

`gector-bert-pt-br` es un modelo de correccion gramatical del portugues de Brasil desarrollado por Proofbird, una herramienta de asistencia de escritura. Se trata de un etiquetador de secuencias al estilo GECToR construido sobre el encoder BERTimbau (`neuralmind/bert-base-portuguese-cased`), exportado a ONNX en fp32 para ejecutarse en CPU sin GPU. El modelo no reescribe texto: predice etiquetas de edicion locales (mantener, borrar, reemplazar, anadir, cambiar mayusculas, corregir forma verbal, restaurar acento) que se aplican de forma iterativa hasta cinco veces.

Su relevancia radica en que ofrece correccion gramatical de calidad en el dispositivo (on-device), sin depender de APIs externas, con un peso de repositorio de 1,8 GB y licencia Apache 2.0. Esta entrenado exclusivamente con datos sinteticos (3 245 199 frases) y cubre errores frecuentes del portugues brasileno: concordancia sujeto-verbo, genero y numero, articulos, crasis, homofonos, acentos y ortografia anterior al acuerdo de 2009.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERTimbau) con cabeza de etiquetado GECToR de 378 etiquetas de edicion y cabeza de deteccion de errores |
| Parametros totales | No disponible (modelo base: BERT-base, ~110 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (exportacion en ONNX fp32) |
| Idiomas soportados | Portugues (variante de Brasil) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT-base en portugues (BERTimbau, con casing) sobre el que se anaden una cabeza de etiquetado con 378 etiquetas de edicion y una cabeza de deteccion de errores. En inferencia, para cada token se predice una etiqueta de edicion (mantener, borrar, reemplazar por una palabra, anadir una palabra, cambiar mayusculas, cambiar la forma de un verbo, restaurar un acento); las ediciones se aplican y la frase se vuelve a etiquetar hasta cinco iteraciones. El modelo solo propone ediciones locales y nunca parafrasea.

El entrenamiento es exclusivamente sintetico, con 3 245 199 frases procedentes de tres fuentes: 1 500 000 frases de Wikipedia en portugues (`wikimedia/wikipedia`, `20231101.pt`), filtradas para conservar articulos con ortografia y uso brasilenos; 1 500 000 frases de discursos plenarios de la Camara de Diputados de Brasil (corpus hablado); y pares de entrenamiento dirigidos, en su mayoria con un error por frase. La version 2.2.0 corresponde a la ejecucion `2026-12-17-2048` y al tag `v2.2.0`.

## Capacidades

- Correccion de concordancia sujeto-verbo, tambien con sujeto nominal, en presente y pasado.
- Correccion de la persona verbal tras pronombre en presente, preterito, imperfecto, futuro y condicional.
- Correccion del subjuntivo futuro escrito como infinitivo.
- Concordancia de genero y numero en adjetivos y participios, y participio tras el verbo `ter`.
- Correccion de articulos, cuantificadores, demostrativos y posesivos; numero del sustantivo tras ellos; contracciones (`de o` → `do`, `em a` → `na`) y crasis.
- Correccion de homofonos y palabras escritas juntas o separadas (`a dez` → `há`, `porisso` → `por isso`).
- Correccion de acentos ausentes o sobrantes y de ortografia anterior al acuerdo de 2009 (`idéia` → `ideia`).
- Correccion de mayusculas en meses y al inicio de frase, y de palabras duplicadas.
- Funciona con texto sin punto final.
- Salida con sugerencias posicionadas por caracter (`start`, `length`, `original`, `replacement`) para resaltar y ofrecer la correccion.
- Ejecucion on-device en CPU con ONNX Runtime; no requiere GPU ni clave de API.
- No soporta tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Asistente de escritura integrado en el navegador o en un editor: el modelo puede corregir frases en tiempo real en el dispositivo gracias a su ejecucion ONNX en CPU y a su salida con posiciones de caracter, lo que permite subrayar el error y ofrecer la sustitucion sin enviar texto a un servidor.
- Revision de correos y mensajes corporativos: adecuado para detectar concordancias, acentos y crasis en textos informales de usuarios brasilenos, con baja latencia al no depender de red.
- Procesamiento por lotes de articulos o documentos: puede aplicarse a corpus de Wikipedia o documentos internos para normalizar ortografia anterior al acuerdo de 2009 y errores tipicos de escritura rapida.
- Integracion en pipelines de edicion de contenido: al devolver sugerencias estructuradas (`start`, `length`, `original`, `replacement`), se puede conectar a un sistema de revision humana que acepte o rechace cada cambio.
- Correccion de transcripciones de voz: entrenado con 1 500 000 frases de discursos plenarios, es adecuado para limpiar transcripciones con errores de concordancia y homofonos tipicos del habla.
- Filtrado de calidad en plataformas de publicacion de texto: puede marcar frases con errores gramaticales antes de su publicacion, usando la cabeza de deteccion de errores.
- Aplicaciones educativas de aprendizaje de portugues: las sugerencias posicionadas permiten explicar al estudiante que palabra cambiar y por cual, sin reescribir la frase completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU con ONNX Runtime en fp32.
- GPU recomendadas: no necesaria; el modelo esta disenado para ejecucion en CPU.
- Cabe en consumer GPU: si, aunque no es su objetivo; el repositorio ocupa 1,8 GB.
- Opciones de despliegue: ONNX Runtime (via `quickstart.py` del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia, el modelo se basa en `neuralmind/bert-base-portuguese-cased` (BERTimbau, licencia MIT), pero no se dispone de resultados comparativos de rendimiento frente a otras herramientas de correccion gramatical en portugues.

## Limitaciones y advertencias

- El modelo esta entrenado solo con datos sinteticos; puede no cubrir errores o construcciones ausentes en ese corpus.
- Esta especializado en portugues de Brasil: deja intacta la ortografia y el uso de portugues europeo (`facto`, `equipa`, `autocarro`, `está a trabalhar`) en lugar de corregirlos.
- Solo propone ediciones locales; no parafrasea ni reescribe frases completas.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni evaluacion en dominios fuera de Wikipedia y discursos plenarios.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base BERTimbau tiene licencia MIT, que debe respetarse.
- No se especifica la longitud maxima de contexto soportada; el etiquetado iterativo hasta cinco veces puede limitar el rendimiento en frases muy largas.
- El modelo no soporta tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/proofbird/gector-bert-pt-br
- Tag de version: https://huggingface.co/proofbird/gector-bert-pt-br/tree/v2.2.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pt-br/blob/main/quickstart.ipynb
- Modelo base: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Dataset: https://huggingface.co/datasets/wikimedia/wikipedia
- Aplicacion Proofbird: https://proofbird.app
