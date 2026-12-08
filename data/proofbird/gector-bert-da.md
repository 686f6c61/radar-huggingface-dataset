# proofbird/gector-bert-da

## Resumen

`gector-bert-da` es un modelo de corrección gramatical del danés desarrollado por Proofbird, pensado para ejecutarse en el dispositivo del usuario (on-device) como parte de su asistente de escritura. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder NB-BERT del National Library of Norway, exportado a ONNX en fp32 para inferencia en CPU. No reescribe texto: predice una etiqueta de edición por token (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación o restaurar diacríticos) y aplica las ediciones de forma iterativa hasta cinco veces.

El modelo resuelve un problema acotado pero frecuente: errores locales de gramática danesa como la concordancia de género en `en`/`et`, la forma del adjetivo tras cópula o artículo definido, el presente y el infinitivo verbal, compuestos escritos separados, confusión entre `-ene`/`-ende`, pares léxicos habitualmente confundidos (`ligger`/`lægger`, `nogen`/`nogle`, `af`/`ad`, `end`/`en`, `I`/`i`), omisión de `æ`, `ø` y `å`, palabras duplicadas y mayúscula inicial. Su relevancia actual radica en que ofrece corrección gramatical privada y sin GPU, con pesos abiertos bajo CC BY 4.0, lo que permite auditar exactamente qué se ejecuta en la máquina del usuario.

La versión publicada es la 2.1.0 (run `2026-12-01-2311`), etiquetada como `v2.1.0` en el repositorio, que es la que descarga la aplicación Proofbird. El repositorio ocupa 1,4 GB y acumula 138 descargas. El modelo base es `NbAiLab/nb-bert-base`, elegido por medición frente a otros encoders: en 1 200 pares de frases danesas (una correcta y otra con error) prefirió la correcta el 99,0 % de las veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NB-BERT) con cabeza de etiquetado de ediciones GECToR y cabeza de detección de errores |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportación ONNX en fp32 (no se documentan otras) |
| Idiomas soportados | danés (`da`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32); repo de 1,4 GB |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder transformer (NB-BERT, del National Library of Norway) sobre el que se montan dos cabezas, una de etiquetado con 391 etiquetas de edición y otra de detección de errores. La inferencia es iterativa: se predicen ediciones por token, se aplican, se vuelve a etiquetar la frase resultante y se repite hasta cinco veces. Las ediciones son locales (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas, cambiar terminación, restaurar marcas diacríticas), de modo que el modelo nunca parafrasea ni reescribe libremente.

El entrenamiento es exclusivamente sintético, con 3 047 281 frases de tres fuentes: 1 500 000 de Wikipedia danesa (`wikimedia/wikipedia`, `20231101.da`), 1 500 000 de los proceedings del Parlamento Europeo (Europarl v8 vía OPUS, sesiones anteriores a junio de 2011) y 47 281 de Tatoeba. Las frases se corrompieron con reglas de error escritas a mano en danés, en su mayoría un error por frase, dejando cerca del 10 % limpias para que el modelo aprenda a no tocar texto correcto. Cada regla se validó sobre texto real y se ajustó cuando el "error" generado también era danés correcto; se añadieron frases reales con el patrón necesario y 150 000 frases de plantilla para patrones poco frecuentes en los corpus. Las listas léxicas usadas por las reglas (género de 11 605 sustantivos, 1 862 adjetivos y sus formas, 13 089 compuestos, 1 024 pares `-ende`/`-ene`, palabras con `æ`, `ø` y `å`) se contaron sobre las tres fuentes y se revisaron antes de usarse. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Corrección de concordancia de género en `en`/`et` (`en hus` → `et hus`).
- Corrección de la forma del adjetivo tras `en`/`et`, tras palabra definida y ante sustantivo (`et stor hus` → `stort`, `De gammel huse` → `gamle`).
- Corrección de adjetivo tras `er`/`var`/`bliver` en género y número (`Børnene var rolig` → `rolige`, `Huset er gammel` → `gammelt`).
- Corrección de presente e infinitivo verbal (`Jeg lære dansk` → `lærer`, `Jeg vil gerne lærer` → `lære`).
- Unión de compuestos escritos separados (`jern banen` → `jernbanen`, `skatte lettelse` → `skattelettelse`).
- Distinción `-ene`/`-ende` (`drengende` → `drengene`, `en spændene film` → `spændende`).
- Corrección de un conjunto cerrado de pares confundidos (`ligger`/`lægger`, `nogen`/`nogle`, `af`/`ad`, `end`/`en`, `I`/`i`).
- Restauración de `æ`, `ø` y `å` omitidos (`Vi skal kore` → `køre`, `pa` → `på`).
- Detección de palabras duplicadas y de mayúscula inicial de frase.
- Devuelve sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para subrayar y ofrecer la corrección en una interfaz.
- Procesa frases sin punto final igual que con él.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un etiquetador de tokens de propósito específico.

## Casos de uso

- Asistente de escritura en el navegador o en el escritorio: el modelo se ejecuta en CPU vía ONNX Runtime y devuelve sugerencias con posiciones de carácter, lo que permite subrayar errores en un editor de texto sin enviar el contenido a un servidor.
- Corrección de textos administrativos y académicos en danés: al cubrir concordancia de adjetivo, género y compuestos, resulta adecuado para revisar documentos formales antes de su publicación.
- Revisión de correos y mensajes profesionales: la latencia en CPU y el tamaño manejable permiten corregir mientras se escribe en clientes de correo o chats internos.
- Preprocesado de corpus daneses: puede aplicarse por lotes para normalizar errores locales (compuestos separados, diacríticos omitidos) antes de entrenar otros modelos o de indexar contenido.
- Herramienta de aprendizaje de danés: las sugerencias con posición y reemplazo permiten mostrar al estudiante exactamente qué palabra cambia y por qué, sin reescrituras que oculten el error original.
- Filtrado de calidad en plataformas de contenido generado por usuarios: detección de errores gramaticales frecuentes en comentarios o foros para marcarlos o priorizar su revisión.
- Integración en pipelines de publicación: como etiquetador determinista y local, encaja en un paso de validación previa que no requiere GPU ni claves de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación proporcionado es la selección del encoder base: sobre 1 200 pares de frases danesas (una correcta y una con error), NB-BERT prefirió la correcta el 99,0 % de las veces, el mejor resultado entre los encoders probados.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX en fp32 y está diseñado para ejecutarse sin GPU; el repositorio ocupa 1,4 GB.
- VRAM estimada: no aplica en el caso CPU; no se documenta el consumo en GPU.
- GPU recomendadas: no disponibles; el diseño on-device no las requiere.
- Cabe en GPU de consumo: sí, en principio, al ser un encoder BERT base, aunque no se documentan requisitos ni rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py` del repositorio), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros correctores gramaticales del danés ni con modelos GECToR de otras lenguas.

## Limitaciones y advertencias

- Solo corrige danés; no hay soporte multilingüe.
- Solo propone ediciones locales: no parafrasea, no reordena cláusulas ni corrige errores que exijan reescritura.
- Entrenamiento exclusivamente sintético: los errores que el modelo aprende son los que generan las reglas escritas a mano, por lo que puede no cubrir fenómenos ausentes de esas reglas.
- Riesgo de falsos positivos en construcciones correctas que se parezcan a un patrón de error, pese a los controles aplicados durante la generación de datos.
- Riesgo de alucinación limitado al ámbito léxico: las ediciones se restringen a un conjunto de etiquetas, pero un reemplazo puede ser gramaticalmente plausible y semánticamente inadecuado.
- No se documentan sesgos específicos más allá de los derivados de las fuentes (Wikipedia, Europarl y Tatoeba) y de las listas léxicas empleadas.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar las condiciones de atribución al integrarlo en un producto.
- La versión recomendada para producción es la etiquetada `v2.1.0`; conviene fijar `revision="v2.1.0"` para evitar cambios inesperados.
- No se documentan la longitud de contexto ni el comportamiento con frases muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-da
- Versión etiquetada v2.1.0: https://huggingface.co/proofbird/gector-bert-da/tree/v2.1.0
- Aplicación Proofbird: https://proofbird.app
- Modelo base NB-BERT: https://huggingface.co/NbAiLab/nb-bert-base
- Dataset Wikipedia danés: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Cuaderno de inicio rápido (Colab): https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-da/blob/main/quickstart.ipynb
