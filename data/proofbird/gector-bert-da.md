# proofbird/gector-bert-da

## Resumen

`gector-bert-da` es un modelo de corrección gramatical del danés desarrollado por Proofbird, el equipo detrás de la aplicación de asistencia de escritura del mismo nombre. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder NB-BERT (`NbAiLab/nb-bert-base`) de la Biblioteca Nacional de Noruega, exportado a ONNX en fp32 para ejecutarse en CPU. Su propósito es corregir errores locales de gramática y ortografía en texto danés sin reescribir ni parafrasear el original.

La relevancia del modelo reside en su carácter on-device: está diseñado para correr en el navegador o en el dispositivo del usuario sin GPU ni claves de API, lo que lo hace adecuado para asistentes de escritura que priorizan la privacidad. En lugar de generar texto nuevo, predice etiquetas de edición por token (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación, restaurar diacríticos) y aplica esas ediciones de forma iterativa hasta cinco veces.

La versión actual es la 2.0.0 (run `2026-12-01-2311`), publicada bajo licencia CC BY 4.0 y entrenada exclusivamente con datos sintéticos generados a partir de reglas de error escritas a mano sobre corpus reales. El modelo solo soporta danés y su ventana de contexto efectiva es la de una oración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NB-BERT base) con cabeza de etiquetado de secuencias tipo GECToR (391 etiquetas de edición) y cabeza de detección de errores |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa una oración por pasada) |
| Tipos de cuantizacion | fp32 (exportación ONNX oficial); no se documentan otras |
| Idiomas soportados | danés (`da`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: no genera texto, sino que etiqueta cada token con una de 391 posibles ediciones (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas, cambiar terminación, restaurar marcas diacríticas). Las ediciones se aplican, la oración se re-etiqueta y el proceso se repite hasta cinco iteraciones. Sobre el encoder NB-BERT se sitúan dos cabezas: una de etiquetado de ediciones y otra de detección de errores.

El entrenamiento es puramente sintético, con 3 047 281 oraciones de tres fuentes: 1 500 000 de Wikipedia danesa (`wikimedia/wikipedia`, `20231101.da`), 1 500 000 de los proceedings del Parlamento Europeo (Europarl v8 vía OPUS, sesiones anteriores a junio de 2011) y 47 281 de Tatoeba. Las oraciones se corrompieron con reglas de error danesas escritas a mano, en su mayoría un error por oración, dejando aproximadamente un 10 % limpias para que el modelo aprenda a no tocar texto correcto. Las listas de palabras usadas por las reglas (género de 11 605 sustantivos, 1 862 adjetivos y sus formas, 13 089 compuestos, 1 024 pares de formas `-ende`/`-ene`, palabras con `æ`, `ø` y `å`) se contaron sobre las tres fuentes y se revisaron antes de usarse. Además, se añadieron 150 000 oraciones de plantilla para patrones poco frecuentes en los corpus, y un 15 % de las oraciones de entrenamiento se reservó para validación. La selección del encoder se hizo por medición: sobre 1 200 pares de oraciones danesas (una correcta, una con error), NB-BERT prefirió la correcta el 99,0 % de las veces, el mejor de los encoders probados.

## Capacidades

- Corrección de errores locales de gramática y ortografía en danés, sin parafrasear ni reescribir el texto.
- Distinción de género `en`/`et` y concordancia del adjetivo tras `en`/`et`, tras palabra definida y ante sustantivo.
- Concordancia del adjetivo tras `er`/`var`/`bliver` en género y número.
- Corrección de presente e infinitivo (`Jeg lære` → `lærer`, `Jeg vil gerne lærer` → `lære`, `at læser` → `læse`).
- Unión de compuestos escritos separados (`jern banen` → `jernbanen`, `skatte lettelse` → `skattelettelse`).
- Distinción de `-ene` y `-ende` (`drengende` → `drengene`, `spændene` → `spændende`).
- Corrección de un conjunto cerrado de palabras confundidas (`ligger`/`lægger`, `nogen`/`nogle`, `af`/`ad`, `end`/`en`, `I`/`i`).
- Restauración de `æ`, `ø` y `å` ausentes (`kore` → `køre`, `pa` → `på`).
- Detección de palabras duplicadas y mayúscula al inicio de oración.
- Devuelve sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para subrayado en interfaces.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades de visión, audio ni modo de razonamiento explícito.
- No es multilingüe: solo danés.

## Casos de uso

- Asistente de escritura en el navegador: el modelo se ejecuta en ONNX Runtime sobre CPU y devuelve sugerencias con posiciones de carácter, lo que permite subrayar errores y ofrecer correcciones en un editor web sin enviar el texto a un servidor.
- Corrección de correos y mensajes en aplicaciones de escritorio: al ser on-device y no requerir GPU, puede integrarse en clientes de correo o mensajería para revisar concordancia de género y número en danés antes del envío.
- Revisión de textos académicos o periodísticos en danés: corrige errores locales frecuentes (compuestos separados, `-ene`/`-ende`, diacríticos) sin alterar el estilo del autor, algo crítico cuando no se desea parafraseo.
- Pretratamiento en pipelines de NLP: como paso previo a traducción automática o análisis sintáctico, normaliza errores ortográficos y de concordancia que degradan el rendimiento de modelos posteriores.
- Herramientas de aprendizaje de danés: las sugerencias con posición y reemplazo permiten mostrar al estudiante exactamente qué cambió y por qué, útil en plataformas de aprendizaje de lenguas.
- Corrección por lotes de corpus daneses: desde la línea de comandos (`quickstart.py`), puede procesar ficheros de texto para limpiar errores sistemáticos antes de usarlos como datos de entrenamiento o evaluación.
- Integración en correctores de código abierto: su licencia CC BY 4.0 y su formato ONNX permiten incorporarlo a correctores comunitarios o a extensiones de editores de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye en ONNX fp32 y está pensado para ejecutarse sin GPU mediante ONNX Runtime.
- VRAM estimada: no aplica en el caso de uso previsto (CPU); el repo ocupa 1,4 GB, lo que da una idea del orden de magnitud de los pesos.
- GPU recomendadas: no se documentan; el diseño on-device no las requiere.
- Cabe en GPU de consumo: sí, aunque no es el escenario objetivo; cualquier GPU con suficiente memoria para cargar los pesos en fp32 podría ejecutarlo.
- Opciones de despliegue: ONNX Runtime (Python y navegador), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|---|
| proofbird/gector-bert-da | NB-BERT + GECToR (ONNX) | no disponible | una oración | da | CC BY 4.0 | Corrección gramatical on-device |
| Modelos GECToR originales (grammarly) | BERT + GECToR | no disponible | una oración | en | MIT (repo) | Corrección gramatical en inglés |
| Correctores basados en mT5/T5 fine-tuned | Seq2seq | variable | variable | multilingüe | variable | Reescritura y corrección generativa |

No se dispone de datos de rendimiento comparables publicados para este modelo frente a alternativas, por lo que la comparación se limita a arquitectura, licencia y enfoque.

## Limitaciones y advertencias

- Solo corrige danés; no soporta otros idiomas ni cambios de registro.
- Solo propone ediciones locales: no parafrasea, no reordena cláusulas ni corrige errores que requieran reescritura global.
- Entrenado exclusivamente con datos sintéticos generados por reglas, lo que puede dejar sin cubrir errores reales no contemplados por esas reglas.
- Riesgo de falsos positivos en construcciones correctas que se parezcan a los patrones de error aprendidos, pese a los controles realizados sobre las reglas.
- La ventana de contexto efectiva es de una oración; no modela coherencia entre oraciones.
- No se han publicado benchmarks que permitan estimar su precisión en texto real fuera del conjunto de validación.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar los términos exactos antes de redistribuir.
- El modelo está pensado como componente de la app Proofbird; su API de sugerencias (posiciones de carácter) debe integrarse respetando esa interfaz.
- No dispone de mecanismos de tool calling ni de razonamiento multi-step, por lo que no es adecuado para tareas de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-da
- Versión fijada v2.0.0: https://huggingface.co/proofbird/gector-bert-da/tree/v2.0.0
- Aplicación Proofbird: https://proofbird.app
- Modelo base NB-BERT: https://huggingface.co/NbAiLab/nb-bert-base
- Dataset Wikipedia (danés): https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-da/blob/main/quickstart.ipynb
