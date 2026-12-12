# proofbird/gector-bert-pl

## Resumen

`gector-bert-pl` es un modelo de corrección gramatical del polaco desarrollado por Proofbird, un asistente de escritura que funciona en local. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder Polbert (`dkleczek/bert-base-polish-cased-v1`) y exportado a ONNX en fp32 para ejecutarse en CPU, sin GPU ni clave de API. Su objetivo no es reescribir texto, sino proponer ediciones locales token a token: concordancia de número y género en verbos y adjetivos, recuperación de letras diacríticas polacas, corrección de ó/u, rz/ż y ch/h, faltas comunes y duplicaciones.

El modelo forma parte de la aplicación Proofbird y se publica para que cualquiera pueda inspeccionar lo que se ejecuta en su máquina. La versión 1.0.0 (run `2026-12-11-1322`, tag `v1.0.0`) es la que descarga la aplicación, y se recomienda fijar la revisión con `revision="v1.0.0"`. Está pensado para inferencia on-device en navegador o escritorio, con un tamaño de repositorio de 0,5 GB.

La relevancia actual reside en su enfoque de despliegue: un corrector gramatical especializado, ligero y ejecutable en CPU, con licencia Apache-2.0 y sin dependencia de servicios en la nube. No compite en parámetros con los grandes modelos generativos, sino en latencia, privacidad y precisión sobre un conjunto acotado de errores del polaco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GECToR: encoder transformer BERT (Polbert) con cabeza de etiquetado de ediciones y cabeza de detección de errores |
| Parámetros totales | no disponible (basado en `dkleczek/bert-base-polish-cased-v1`) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 (exportación ONNX); no se documentan otras |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: en lugar de generar una reescritura completa, predice para cada token una etiqueta de edición entre 1 352 posibles (mantener, borrar, reemplazar por una palabra, cambiar mayúsculas, cambiar terminación, cambiar forma verbal, restaurar letras polacas, intercambiar ó/u, rz/ż o ch/h). Sobre el encoder BERT se sitúan una cabeza de etiquetado de ediciones y una cabeza de detección de errores. Las ediciones se aplican y la frase se reetiqueta hasta cinco veces, de modo que el modelo solo propone cambios locales y nunca parafrasea.

El entrenamiento es exclusivamente sintético, con 2 643 208 frases de tres fuentes: 2 000 000 de Wikipedia polaca (`wikimedia/wikipedia`, `20231101.pl`), 549 413 de los procedimientos del Parlamento Europeo (Europarl v10, sesiones hasta mayo de 2011) y 93 795 de Tatoeba. El texto se corrompe con reglas de error escritas a mano, en su mayoría un error por frase, dejando aproximadamente un 10 % limpio para que el modelo aprenda a no tocar texto correcto. Las reglas se validaron sobre texto real y se comprobó que no hubiera contradicciones en los datos de entrenamiento; solo afectan a palabras que el propio texto escribe, y los intercambios ó/u, rz/ż y ch/h solo se aplican cuando el resultado no es una palabra válida. No se documenta RLHF ni DPO.

## Capacidades

- Corrección de concordancia de número y género en verbos en presente y pasado con sujeto visible.
- Corrección de género y número en el pretérito (`Dziewczynka wybuchły` → `wybuchła`).
- Corrección de persona verbal tras `ja`, `on`, `ona` y `ono`.
- Corrección de concordancia entre adjetivo o demostrativo y sustantivo.
- Restauración de letras diacríticas polacas omitidas (`sie` → `się`, `Dziekuje` → `Dziękuję`).
- Corrección de grafías ó/u, rz/ż y ch/h cuando el resultado no es palabra válida.
- Corrección de faltas comunes (`poszłem` → `poszedłem`, `wziąść` → `wziąć`).
- Detección de palabras duplicadas y de mayúscula inicial de frase.
- Salida con sugerencias posicionales (`start`, `length`, `original`, `replacement`) sobre el texto del usuario.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Corrección ortográfica en un editor web: el modelo se ejecuta en CPU vía ONNX Runtime y devuelve sugerencias con posición de carácter para subrayar y ofrecer la corrección, sin enviar el texto a un servidor.
- Asistente de escritura de escritorio: integrado en la aplicación Proofbird, corrige mientras el usuario escribe en cualquier aplicación, gracias a su ejecución on-device y a la licencia Apache-2.0.
- Procesamiento por lotes de textos polacos: se puede invocar desde línea de comandos (`python quickstart.py "..."`) para normalizar concordancias y diacríticos en corpus antes de su publicación.
- Preprocesado para pipelines de NLP: limpiar concordancias y diacríticos en textos de entrada antes de tareas posteriores como análisis sintáctico o traducción.
- Corrección de textos de estudiantes o aprendices de polaco: el modelo detecta errores típicos de concordancia y de omisión de diacríticos, adecuado por su enfoque en errores locales y no en paráfrasis.
- Verificación de contenido generado: aplicar el corrector a salidas de otros modelos para reducir errores gramaticales mecánicos en polaco antes de su entrega.
- Herramientas de accesibilidad: sugerencias posicionales que permiten interfaces de corrección paso a paso en aplicaciones ligeras sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime; no requiere GPU.
- Exportación en fp32; el repositorio ocupa 0,5 GB.
- Cabe en cualquier equipo de consumo, incluidos portátiles sin GPU dedicada.
- Despliegue mediante ONNX Runtime; el quickstart usa `onnxruntime`, `tokenizers` y `huggingface_hub`.
- No se documentan latencia ni throughput estimados.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo ONNX de token-classification.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Despliegue | Contexto |
|---|---|---|---|---|---|
| proofbird/gector-bert-pl | GECToR sobre BERT, ONNX | pl | Apache-2.0 | CPU / on-device | no disponible |
| Modelos GECToR multilingües (p. ej. variantes sobre XLM-R) | GECToR | varios | variable | GPU/CPU | no disponible |
| Correctores generativos basados en LLM | LLM decoder | varios | variable | GPU | varios miles de tokens |

No se dispone de datos de benchmarks ni de parámetros comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo corrige errores locales; no parafrasea ni reescribe frases completas.
- Entrenado exclusivamente con datos sintéticos generados por reglas; puede no cubrir errores reales fuera de esas reglas.
- Solo soporta polaco; no es multilingüe.
- No se documentan sesgos específicos, pero al entrenarse con Wikipedia, Europarl y Tatoeba puede heredar sesgos de registro y de dominio de esas fuentes.
- Riesgo de alucinación bajo en el sentido generativo, pero puede proponer ediciones incorrectas en contextos ambiguos.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda fijar la revisión `v1.0.0` para reproducibilidad.
- No se documentan límites de longitud de contexto ni de tokens de entrada.
- La versión publicada es la 1.0.0; versiones posteriores pueden cambiar el comportamiento y se publican bajo sus propias etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-pl
- Aplicación Proofbird: https://proofbird.app
- Modelo base Polbert: https://huggingface.co/dkleczek/bert-base-polish-cased-v1
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pl/blob/main/quickstart.ipynb
- Archivos de la versión v1.0.0: https://huggingface.co/proofbird/gector-bert-pl/tree/v1.0.0
