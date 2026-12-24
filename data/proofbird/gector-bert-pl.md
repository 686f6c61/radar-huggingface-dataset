# proofbird/gector-bert-pl

## Resumen

`gector-bert-pl` es un etiquetador de secuencias de estilo GECToR para correccion gramatical del polaco, desarrollado por proofbird como motor gramatical on-device de su asistente de escritura Proofbird. Se construye sobre el encoder Polbert (`dkleczek/bert-base-polish-cased-v1`) y se distribuye exportado a ONNX en fp32 para ejecutarse en CPU sin GPU ni clave de API.

En lugar de reescribir texto, el modelo predice una etiqueta de edicion por token (mantener, borrar, anadir coma, reemplazar palabra, cambiar mayusculas o desinencia, restaurar letras polacas, intercambiar o/u, rz/z y ch/h) y las ediciones se aplican y re-etiquetan hasta cinco iteraciones. Opuso sobre datos puramente sinteticos (2,64 millones de frases de Wikipedia en polaco, Europarl v10 y Tatoeba) con una cabeza de deteccion de errores adicional. Resulta relevante porque ofrece correccion gramatical polaca de calidad util en local, con anotaciones de posicion de caracter para subrayar sugerencias, y sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (bert-base-polish-cased-v1) con cabeza de etiquetado GECToR de 778 etiquetas de edicion y cabeza de deteccion de errores |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX fp32 (sin cuantizacion publicada) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ejecutado con ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo parte de Polbert (`dkleczek/bert-base-polish-cased-v1`, arquitectura tipo BERT base, licencia Apache-2.0) y le anade una cabeza de token classification con 778 etiquetas de edicion y una cabeza de deteccion de errores. El esquema GECToR funciona como un tagger iterativo: se predice una edicion por token, se aplica y se vuelve a etiquetar la frase hasta un maximo de cinco pasos, de modo que el modelo solo propone ediciones locales y no parafrasea.

El entrenamiento se hiza exclusivamente con datos sinteticos procedentes de tres fuentes que suman 2.643.208 frases: 2.000.000 de frases de Wikipedia en polaco (`wikimedia/wikipedia`, volcado `20231101.pl`), 549.413 frases de actas del Parlamento Europeo (Europarl v10, sesiones hasta mayo de 2011) y 93.795 frases de Tatoeba. El texto se corrompio con reglas de error escritas a mano para el polaco, con aproximadamente un error por frase con independencia de su longitud y en torno a un 10% de frases mantenidas sin corrupcion para que el modelo aprenda a no sobrecorregir. No se menciona uso de RLHF ni DPO.

## Capacidades

- Correccion de concordancias verbales: numero respecto al sujeto en presente, pasado y futuro (`Chłopcy gra` -> `grają`), genero en pasado (`Mama zrobił obiad` -> `zrobiła`) y persona tras `ja`, `ty`, `on`, `ona`, `my` (`Ja pisze` -> `piszę`).
- Concordancias con el sustantivo: adjetivos antes del nombre y tras `jest` o `był`, demostrativos `ten`/`ta`/`to`, `który` segun el nombre anterior a la coma, `dwa`/`dwie`, `oba`/`obie` y caso del nombre tras preposicion (`do szkoła` -> `szkoły`).
- Puntuacion: insercion de comas ante `że`, `który`, `ale`, `bo` y otros conectores, y eliminacion de la coma sobrante en `mimo, że`.
- Ortografia: restauracion de letras diacriticas (`sie` -> `się`, `Dziekuje` -> `Dziękuję`), confusiones ó/u, rz/ż, ch/h (`Curka` -> `Córka`), faltas frecuentes (`Poszłem` -> `Poszedłem`), unir o separar palabras (`Na prawdę` -> `Naprawdę`, `nie dobry` -> `niedobry`) y `w`/`we`, `z`/`ze`.
- Mayusculas y minusculas: meses, dias de la semana, idiomas y nacionalidades en minuscula, paises con mayuscula; duplicacion de palabras; mayuscula al inicio de frase.
- Salida accionable: devuelve sugerencias con posicion y longitud de caracteres en el texto del usuario, el original y el reemplazo, listo para subrayar y ofrecer la correccion.
- Funciona sobre texto sin punto final.
- No soporta tool calling, agentes, vision ni audio: su tarea es local y acotada a la edicion gramatical.

## Casos de uso

- Asistente de escritura en el navegador: Proofbird integra el modelo en su app para corregir ortografia y gramatica mientras el usuario escribe, reetiquetando hasta cinco veces para resolver errores encadenados sin servidor.
- Revision de textos administrativos o academicos redactados por hablantes no nativos de polaco: la combinacion de correccion de concordancia y restauracion de diacriticos es especialmente util donde fallan los nativos (o/u, rz/z, personales verbales).
- Extension de IDE o editor para comentarios y documentacion en polaco: el modelo se ejecuta en CPU y devuelve rangos de caracteres que el editor puede subrayar directamente.
- Validacion automatica en formularios y CMS: admite sugerencias antes de publicar entradas, corrige comas y mayusculas de forma determinista sin depender de red.
- Preprocesado de texto polaco para pipelines de NLP: la restauracion de diacriticos y uniones de palabras (`Na prawdę` -> `Naprawdę`) mejora la normalizacion antes de tareas como clasificacion o extraccion de entidades.
- Correccion en sistemas de mensajes o chat de bajo coste: el modelo funciona sin API ni GPU, integrable en entornos de escritorio o dispositivos con CPU, manteniendo los datos en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime fp32; no se indica VRAM concreta. El repositorio ocupa 1,1 GB, lo que incluye pesos y ficheros auxiliares.
- Diseñado para ejecucion on-device: no necesita GPU y esta pensado para CPU, por lo que cabe en portatiles y dispositivos de escritorio corrientes.
- Opciones de despliegue: ONNX Runtime (via `quickstart.py` y `quickstart.ipynb` del repositorio) y el flujo de tokenizacion con la libreria `tokenizers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion facilitada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-pl` | no disponible (base Polbert) | no disponible | no disponible | Apache-2.0 | ONNX en Hugging Face |
| Alternativas de correccion gramatical polaca | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo admite polaco; no hay soporte multilingue.
- El modelo solo propone ediciones locales y no parafrasea ni reescribe oraciones completas, por lo que errores discursivos o de estructura quedan fuera.
- Entrenamiento exclusivamente sintetico con reglas de corrupcion escritas a mano: los tipos de error no cubiertos por esas reglas pueden pasar sin corregir, y la distribucion de errores no refleja necesariamente el texto real.
- Riesgo de falsos positivos en frases validas, mitigado parcialmente por el 10% de frases limpias del entrenamiento pero no eliminado; conviene presentar las sugerencias como propuestas y no aplicar cambios automaticamente.
- La longitud maxima de contexto no esta documentada, lo que dificulta fijar limites de seguridad en produccion para parrafos largos.
- Sin datos de evaluacion publicados: no se puede estimar precision, recall ni tasa de alucinacion con cifras.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los derechos de los datos fuente (Wikipedia, Europarl, Tatoeba) al redistribuir derivados.
- Version anotada como 1.1.0 con 55 descargas y 0 likes: proyecto joven, con cambios frecuentes; fijar `revision="v1.1.0"` para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-pl
- Modelo base: https://huggingface.co/dkleczek/bert-base-polish-cased-v1
- Dataset Wikipedia en polaco: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Aplicacion Proofbird: https://proofbird.app
- Quickstart: https://huggingface.co/proofbird/gector-bert-pl/blob/main/quickstart.py
- Notebook de inicio rapido: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pl/blob/main/quickstart.ipynb
- Tag de version: https://huggingface.co/proofbird/gector-bert-pl/tree/v1.1.0
