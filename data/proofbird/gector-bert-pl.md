# proofbird/gector-bert-pl

## Resumen

`gector-bert-pl` es un modelo de corrección gramatical del polaco desarrollado por Proofbird, diseñado para ejecutarse en el dispositivo del usuario (on-device) mediante exportación a ONNX en fp32. Se basa en el encoder `dkleczek/bert-base-polish-cased-v1` (Polbert, Apache-2.0) y sigue la arquitectura GECToR, un enfoque de etiquetado de secuencias que predice ediciones locales token a token en lugar de reescribir el texto completo.

El modelo resuelve errores gramaticales frecuentes en polaco: concordancia de número y género en verbos y adjetivos, omisión de diacríticos (ą, ę, ł, ó, ż, ś, ć, ń), confusiones entre ó/u, rz/ż y ch/h, errores ortográficos comunes y duplicación de palabras. Es relevante porque ofrece corrección gramatical de calidad en local, sin GPU ni conexión a la nube, integrable en asistentes de escritura y editores.

La versión actual es la 1.0.1 (run `2026-12-11-1322`), con 2 643 208 frases de entrenamiento sintético y un tamaño de repositorio de 0,5 GB. El autor ha anunciado un reentrenamiento futuro para cubrir confusiones de palabras pequeñas (pronombres relativos, `dwa/dwie`, género en pasado, `to` frente a `ten/ta`) que la versión actual no detecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GECToR sobre encoder BERT (Polbert base) con cabeza de etiquetado de 1 352 etiquetas de edición y cabeza de detección de errores |
| Parametros totales | no disponible (base BERT base, ~110 M estimado, no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (exportación ONNX); no se mencionan otras cuantizaciones |
| Idiomas soportados | pl (polaco) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (fp32) |
| Pipeline | token-classification |
| Libreria | onnx |
| Modelo base | dkleczek/bert-base-polish-cased-v1 |
| Tamano del repo | 0,5 GB |
| Version | 1.0.1 (run 2026-12-11-1322, tag v1.0.1) |

## Arquitectura y entrenamiento

El modelo es un etiquetador de secuencias estilo GECToR construido sobre el encoder Polbert (`dkleczek/bert-base-polish-cased-v1`). Sobre el encoder se sitúan dos cabezas: una de etiquetado con 1 352 etiquetas de edición (conservar, borrar, reemplazar por una palabra, cambiar mayúsculas, cambiar terminación, cambiar forma verbal, restaurar letras polacas, intercambiar ó/u, rz/ż o ch/h) y otra de detección de errores. GECToR no reescribe el texto: predice una etiqueta de edición por token, aplica las ediciones y vuelve a etiquetar la frase hasta cinco iteraciones. El modelo solo propone ediciones locales y nunca parafrasea.

El entrenamiento es exclusivamente sintético, con 2 643 208 frases de tres fuentes: 2 000 000 de frases de Wikipedia en polaco (`wikimedia/wikipedia`, `20231101.pl`), 549 413 frases de los procedimientos del Parlamento Europeo (Europarl v10, sesiones hasta mayo de 2011) y 93 795 frases de Tatoeba. El texto se corrompió con reglas de error escritas a mano, en su mayoría un error por frase independientemente de su longitud, dejando aproximadamente un 10 % de frases limpias para que el modelo aprenda a no tocar texto correcto. Las reglas se validaron sobre texto real y se comprobó que los datos de entrenamiento no tuvieran contradicciones. No se menciona RLHF ni DPO.

## Capacidades

- Corrección de concordancia de número y género en verbos en presente y pasado con sujeto visible (`Chłopcy gra` → `grają`, `Dziewczynka pracowały` → `pracowała`).
- Corrección de género y número en el pasado (`Dziewczynka wybuchły płaczem` → `wybuchła`).
- Corrección de persona verbal tras `ja`, `on`, `ona` (`Ja pisze` → `piszę`, `On kocham` → `kocha`).
- Concordancia de adjetivos y demostrativos con el sustantivo (`Ta dom` → `Ten dom`, `ładny oczy` → `ładne`).
- Restauración de letras polacas omitidas (`sie` → `się`, `Dziekuje` → `Dziękuję`, `zostal` → `został`).
- Corrección de grafías ó/u, rz/ż y ch/h (`curka` → `córka`, `potżebuje` → `potrzebuje`, `Hleb` → `Chleb`).
- Corrección de errores ortográficos comunes (`poszłem` → `poszedłem`, `wziąść` → `wziąć`, `włanczać` → `włączać`).
- Eliminación de palabras duplicadas y mayúscula al inicio de frase.
- Salida con sugerencias posicionales (posición de carácter, longitud, original y reemplazo) para subrayar y ofrecer la corrección.
- Ejecución en CPU mediante ONNX Runtime, sin GPU ni clave de API.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un corrector gramatical especializado.

## Casos de uso

- Asistente de escritura en navegador: el modelo se ejecuta en ONNX Runtime sobre la CPU del usuario y devuelve sugerencias con posición de carácter, lo que permite subrayar errores y aplicar correcciones en un editor web sin enviar texto a la nube.
- Corrección en aplicaciones de escritorio: al ser un único archivo ONNX de 0,5 GB y no requerir GPU, se integra en editores de texto, clientes de correo o procesadores de documentos para revisar textos en polaco en local.
- Revisión de correos y mensajes: corrige concordancia verbal, diacríticos y errores ortográficos frecuentes en textos cotidianos, aprovechando el entrenamiento con frases de Tatoeba y Europarl para registros coloquiales y de discurso.
- Procesamiento por lotes de textos en polaco: se puede ejecutar sobre corpus de Wikipedia o documentos para normalizar diacríticos y errores ortográficos antes de indexar o analizar.
- Integración en pipelines de publicación editorial: como paso previo a la revisión humana, detecta errores locales de concordancia y ortografía en artículos y notas de prensa.
- Herramienta de apoyo a la enseñanza del polaco: muestra qué palabra cambia y por qué (original y reemplazo), útil para estudiantes que necesitan ver la forma correcta junto a la incorrecta.
- Filtrado de calidad de datos: al incluir una cabeza de detección de errores, puede señalar frases sospechosas en corpus antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB de VRAM; el modelo está exportado a ONNX en fp32 y se ejecuta en CPU. El repositorio ocupa 0,5 GB.
- GPU recomendadas: no requiere GPU. Funciona en cualquier CPU con ONNX Runtime.
- Cabe en consumer GPU: sí, aunque no es necesario; puede ejecutarse en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (librería principal), con `quickstart.py` y `quickstart.ipynb` como ejemplos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| proofbird/gector-bert-pl | GECToR sobre BERT (ONNX, CPU) | no disponible (~110 M estimado) | no disponible | apache-2.0 | Hugging Face, ONNX |
| dkleczek/bert-base-polish-cased-v1 | Encoder BERT base (Polbert) | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otros correctores GECToR para polaco | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Polbert (`dkleczek/bert-base-polish-cased-v1`) es el encoder sobre el que se construye `gector-bert-pl`; no es un corrector gramatical por sí mismo, sino la representación lingüística que alimenta las cabezas de edición. No se dispone de información sobre otros modelos comparables de corrección gramatical del polaco en la documentación consultada.

## Limitaciones y advertencias

- El autor advierte que la versión 1.0.1 falla en confusiones de palabras pequeñas que no vio en entrenamiento: género de pronombres relativos (`który / która / które`), `dwa / dwie`, género de verbos en pasado (`był / była`, `byli / były`) y `to` frente a `ten / ta`.
- El entrenamiento es exclusivamente sintético con reglas escritas a mano; los errores que no cubren esas reglas no se corrigen.
- GECToR solo propone ediciones locales y nunca parafrasea; no corrige problemas de estilo, coherencia global ni reescritura de frases.
- El modelo está especializado únicamente en polaco (`pl`); no es multilingüe.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar el procesamiento de textos largos.
- Riesgo de alucinación: al ser un etiquetador de ediciones, el riesgo se limita a ediciones incorrectas sobre texto correcto; el entrenamiento incluye un ~10 % de frases limpias para mitigarlo, pero no hay métricas publicadas.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación del aviso de licencia; no se indican restricciones adicionales.
- El modelo está pensado para ejecutarse en el dispositivo; no se documentan latencias ni throughput en producción.
- La versión está etiquetada como `v1.0.1`; el autor recomienda fijar la revisión con `revision="v1.0.1"` para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-pl
- Modelo base Polbert: https://huggingface.co/dkleczek/bert-base-polish-cased-v1
- Dataset Wikipedia en polaco: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Aplicación Proofbird: https://proofbird.app
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pl/blob/main/quickstart.ipynb
- Archivo quickstart.py: https://huggingface.co/proofbird/gector-bert-pl/blob/main/quickstart.py
- Tag v1.0.1: https://huggingface.co/proofbird/gector-bert-pl/tree/v1.0.1
