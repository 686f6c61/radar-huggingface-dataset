# proofbird/gector-bert-da

## Resumen

`gector-bert-da` es un modelo de corrección gramatical del danés desarrollado por Proofbird, pensado para ejecutarse en local (on-device) sobre CPU. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder NB-BERT del National Library of Norway y exportado a ONNX en fp32. En lugar de reescribir texto, el modelo predice para cada token una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación, restaurar diacríticos) y aplica las ediciones de forma iterativa hasta cinco pasadas.

El modelo resuelve un problema acotado pero frecuente: errores locales de gramática danesa como la concordancia de género en `en`/`et`, la forma del adjetivo tras artículo definido o cópula, el tiempo verbal, compuestos escritos separados, confusión entre `-ene`/`-ende`, pares léxicos habitualmente confundidos (`ligger`/`lægger`, `nogen`/`nogle`, `af`/`ad`) y omisión de `æ`, `ø` y `å`. Su relevancia radica en que se distribuye abiertamente (CC BY 4.0) con los mismos pesos que descarga la aplicación Proofbird, lo que permite auditar qué se ejecuta en la máquina del usuario.

El repositorio ocupa 1,4 GB y la versión publicada es la 2.1.1 (run `2026-12-01-2311`). El modelo base es `NbAiLab/nb-bert-base` y la única lengua soportada es el danés. No se trata de un modelo generativo: no parafrasea ni produce texto libre, solo propone ediciones locales sobre el texto de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NB-BERT) con cabeza de etiquetado de ediciones (391 etiquetas) y cabeza de detección de errores; esquema GECToR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Exportación fp32 en ONNX (no se documentan otras) |
| Idiomas soportados | Danés (`da`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder transformer (NB-BERT, `NbAiLab/nb-bert-base`) sobre el que se montan dos cabezas, una de etiquetado de ediciones con 391 etiquetas y otra de detección de errores. La inferencia es iterativa: se etiqueta la frase, se aplican las ediciones y se vuelve a etiquetar hasta cinco veces. El encoder se eligió por medición: sobre 1 200 pares de frases danesas (una correcta y otra con error) prefirió la correcta el 99,0 % de las veces, el mejor resultado entre los encoders probados.

El entrenamiento es exclusivamente sintético, con 3 047 281 frases de tres fuentes: 1 500 000 de Wikipedia danesa (`wikimedia/wikipedia`, `20231101.da`), 1 500 000 de los proceedings del Parlamento Europeo (Europarl v8 vía OPUS, sesiones anteriores a junio de 2011) y 47 281 de Tatoeba. Las frases se corrompieron con reglas de error escritas a mano, en su mayoría un error por frase, dejando cerca del 10 % limpias para que el modelo aprenda a no tocar texto correcto. Las reglas se validaron sobre texto real y se ajustaron cuando el "error" generado también aparecía como danés correcto; además se añadieron 150 000 frases de plantilla y se reinyectaron frases reales con el error colocado en el patrón relevante. Las listas léxicas usadas por las reglas (género de 11 605 sustantivos, 1 862 adjetivos y sus formas, 13 089 compuestos, 1 024 pares `-ende`/`-ene`, palabras con `æ`, `ø` y `å`) se contaron sobre las tres fuentes.

## Capacidades

- Corrección de errores gramaticales locales en danés: concordancia de `en`/`et`, forma del adjetivo tras artículo definido, tras cópula (`er`/`var`/`bliver`) y en plural.
- Corrección de tiempo presente e infinitivo (`Jeg lære` → `lærer`, `at læser` → `læse`).
- Unión de compuestos escritos separados (`jern banen` → `jernbanen`).
- Distinción `-ene`/`-ende` y de pares léxicos confundidos (`ligger`/`lægger`, `nogen`/`nogle`, `af`/`ad`, `end`/`en`, `I`/`i`).
- Restauración de `æ`, `ø` y `å` omitidos (`kore` → `køre`, `pa` → `på`).
- Detección de palabras duplicadas y de mayúscula inicial de frase.
- Devuelve sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para subrayado en interfaz.
- No soporta tool calling, agentes, visión ni audio; no es un modelo generativo.
- Capacidad multilingüe: ninguna más allá del danés.

## Casos de uso

- Asistente de escritura integrado en navegador o editor: el modelo corre en CPU vía ONNX Runtime y devuelve sugerencias con posiciones de carácter, lo que permite subrayar y ofrecer la corrección sin enviar texto a un servidor.
- Revisión de textos administrativos y periodísticos en danés: detecta concordancias de género y número y compuestos separados, errores frecuentes en textos redactados rápido.
- Preprocesado de corpus daneses: limpiar errores locales antes de alimentar pipelines de NLP o de entrenamiento de otros modelos.
- Herramientas de aprendizaje de danés: señalar errores típicos de estudiantes (infinitivo tras modal, `en`/`et`, diacríticos omitidos) con reemplazos concretos.
- Corrección en aplicaciones de mensajería o correo: al ser on-device y sin GPU, puede ejecutarse en el cliente y preservar la privacidad del texto.
- Filtrado de calidad en datasets: usar la cabeza de detección de errores para marcar frases sospechosas antes de incluirlas en un corpus.
- Integración en correctores existentes: al devolver ediciones locales y no reescrituras, se puede combinar con diccionarios o reglas adicionales sin conflictos de parafraseo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la medición interna de selección del encoder: preferencia por la frase correcta en el 99,0 % de 1 200 pares daneses.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX fp32 y está diseñado para ejecutarse sin GPU.
- VRAM estimada: no aplica en el caso CPU; para GPU no se documenta.
- GPU recomendadas: no disponible (el diseño es on-device en CPU).
- Cabe en GPU consumer: no se documenta; el uso previsto es CPU.
- Despliegue: ONNX Runtime; el repositorio incluye `quickstart.py` y un notebook de Colab. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 1,4 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia de categoría, el modelo se apoya en `NbAiLab/nb-bert-base` (encoder base, CC BY 4.0) y sigue el esquema GECToR, pero no se aportan comparaciones cuantitativas con otros correctores daneses.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `proofbird/gector-bert-da` | no disponible | no disponible | CC BY 4.0 | Hugging Face, ONNX |
| `NbAiLab/nb-bert-base` (base) | no disponible | no disponible | CC BY 4.0 | Hugging Face |
| Otros correctores daneses | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo corrige errores locales; no parafrasea ni reescribe frases completas, por lo que no arregla errores de estructura discursiva.
- Entrenado exclusivamente con datos sintéticos generados por reglas: los errores no cubiertos por esas reglas pueden no detectarse.
- Solo soporta danés; no hay capacidades multilingües.
- Riesgo de falsos positivos en construcciones correctas que se parezcan a un patrón de error, aunque el entrenamiento incluyó un 10 % de frases limpias y validación de reglas sobre texto real.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera de las fuentes de entrenamiento (Wikipedia, Europarl, Tatoeba).
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar los términos de la licencia del modelo base (`NbAiLab/nb-bert-base`).
- La versión publicada es la 2.1.1; para producción conviene fijar `revision="v2.1.1"` y no depender de `main`.
- No hay benchmarks públicos ni métricas de latencia, lo que dificulta estimar calidad en dominios concretos sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-da
- Versión fijada v2.1.1: https://huggingface.co/proofbird/gector-bert-da/tree/v2.1.1
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-da/blob/main/quickstart.ipynb
- Aplicación Proofbird: https://proofbird.app
- Modelo base NB-BERT: https://huggingface.co/NbAiLab/nb-bert-base
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
