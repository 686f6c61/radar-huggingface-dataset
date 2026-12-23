# proofbird/gector-bert-da

## Resumen

`gector-bert-da` es un modelo de corrección gramatical del danés desarrollado por Proofbird, una empresa que lo integra como motor "on-device" en su asistente de escritura. Se trata de un etiquetador de secuencias al estilo GECToR construido sobre el encoder `NbAiLab/nb-bert-base` (NB-BERT, de la Biblioteca Nacional de Noruega) y exportado a ONNX en fp32 para ejecutarse en CPU sin GPU ni API externa.

El modelo no reescribe ni parafrasea: para cada token predice una etiqueta de edición (mantener, borrar, sustituir, añadir, cambiar mayúsculas/minúsculas, cambiar terminaciones o formas verbales, restaurar diacríticos) y aplica esas ediciones de forma iterativa hasta cinco pasadas. Cubre errores típicos del danés como concordancia de género (`en`/`et`), flexión de adjetivos y sustantivos, formas verbales, `de`/`dem`, `at`/`og`, compuestos separados, diacríticos ausentes (`æ`, `ø`, `å`) y mayúsculas en meses, días e idiomas.

Su relevancia radica en que demuestra que una corrección gramatical de calidad puede publicarse como artefacto inspeccionable y ejecutable localmente (173 descargas, licencia CC BY 4.0), algo poco común en herramientas comerciales de escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NB-BERT) con cabeza de etiquetado de secuencias tipo GECToR (249 etiquetas de edición) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX fp32 (sin cuantizaciones publicadas) |
| Idiomas soportados | danés (`da`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (modelo principal); repo de 2,7 GB con `quickstart.py` y `quickstart.ipynb` |
| Modelo base | NbAiLab/nb-bert-base |
| Version | v2.2.1 (run `2026-12-21-1925`) |
| Pipeline | token-classification |
| Dataset | wikimedia/wikipedia |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT (NB-BERT) al que se añade una cabeza de clasificación por token con 249 etiquetas de edición, más una cabeza de detección de errores. En inferencia, el texto se tokeniza, se predice una etiqueta por token, se aplican las ediciones y se vuelve a etiquetar la frase resultante hasta un máximo de cinco iteraciones. Las ediciones son locales: no hay generación libre ni paráfrasis.

El encoder base se eligió por medición: en 1.200 pares de frases danesas (una correcta y otra con error), NB-BERT prefirió la correcta el 99,0 % de las veces, el mejor resultado entre los encoders probados. El dataset declarado es `wikimedia/wikipedia`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicó RLHF, DPO u otro ajuste por preferencias. Tampoco se especifica la longitud máxima de secuencia del encoder.

## Capacidades

- Corrección gramatical del danés mediante ediciones locales por token, sin reescritura ni paráfrasis.
- Concordancia de género y número: `en`/`et` (también a través de adjetivos), `den`/`det`, `denne`/`dette`, `nogen`/`noget`, `ingen`/`intet`, `hvilken`/`hvilket`, `anden`/`andet`, `min`/`mit`, `sin`/`sit`.
- Flexión de adjetivos tras `en`/`et`, tras palabra definida y tras `er`, `var` o `bliver`; adverbios en `-t` tras verbo.
- Forma del sustantivo: forma desnuda tras palabra definida y adjetivo, plural tras numeral.
- Formas verbales: presente tras sujeto, infinitivo tras `at` o verbo auxiliar, participio pasado tras `har`, infinitivo tras modal.
- Confusiones léxicas frecuentes: `de`/`dem`, `at`/`og`, `end`/`som`, `mange`/`meget`, `ligger`/`lægger`, `ad` en locuciones fijas.
- Ortografía: compuestos escritos separados, terminaciones `-ene`/`-ende`, diacríticos ausentes (`æ`, `ø`, `å`), mayúsculas en meses, días, idiomas y nacionalidades, palabras duplicadas y mayúscula inicial.
- Funciona con texto sin punto final.
- Devuelve sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para subrayar y ofrecer la corrección en una interfaz.
- No dispone de tool calling, modo de razonamiento, visión, audio ni capacidades de agente multi-paso.

## Casos de uso

- Asistente de escritura en el navegador o en el escritorio: el modelo se ejecuta en CPU vía ONNX Runtime y devuelve sugerencias con posiciones de carácter, lo que permite subrayar el error y ofrecer el reemplazo sin enviar el texto a un servidor.
- Corrección en tiempo real en editores de texto y formularios web: al ser un etiquetador de ediciones locales y no un generador, la latencia es baja y el texto del usuario no se reescribe, lo que reduce el riesgo de cambios no deseados.
- Revisión de documentos daneses en entornos con requisitos de privacidad: al ejecutarse on-device, el contenido no sale de la máquina, adecuado para administraciones, sanidad o despachos legales que no pueden usar APIs externas.
- Normalización de texto en pipelines de datos: limpieza de mayúsculas, diacríticos y compuestos separados en corpus daneses antes de indexar o entrenar otros modelos.
- Herramientas educativas de danés como segunda lengua: las sugerencias explican qué palabra sustituir por cuál, útil para ejercicios de concordancia de género y flexión verbal.
- Integración en extensiones de navegador o plugins de IDE mediante el script `quickstart.py` y ONNX Runtime, con la versión fijada por tag (`revision="v2.2.1"`) para reproducibilidad.
- Filtrado de calidad en plataformas de contenido generado por usuarios: detección y corrección automática de errores gramaticales básicos en comentarios y publicaciones en danés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica proporcionada es la evaluación del encoder base: en 1.200 pares de frases danesas (una correcta y otra con error), NB-BERT prefirió la correcta el 99,0 % de las veces, el mejor resultado entre los encoders probados. No hay datos de precisión, recall ni F1 del corrector completo.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime (fp32); no requiere GPU ni API key.
- El repo ocupa 2,7 GB, aunque el tamaño exacto del archivo ONNX no se detalla en la información disponible.
- Al ser un encoder BERT de tamaño base, cabe en cualquier equipo de sobremesa o portátil moderno; no se especifican GPU recomendadas porque el despliegue previsto es en CPU.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py` o `quickstart.ipynb`), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni parámetros, ni benchmarks, ni contexto de alternativas GECToR para danés). No disponible.

## Limitaciones y advertencias

- Solo cubre danés (`da`); no hay soporte multilingüe.
- Realiza ediciones locales y no parafrasea, por lo que no corrige errores de estilo, estructura de frase ni coherencia discursiva.
- El límite de cinco pasadas de re-etiquetado puede dejar sin corregir errores que requieran más iteraciones.
- No se han publicado métricas de precisión, recall ni tasa de falsos positivos del corrector completo; el 99,0 % corresponde solo al encoder base en una prueba de preferencia entre pares.
- Riesgo de alucinación bajo en el sentido generativo (no produce texto libre), pero puede proponer ediciones incorrectas en construcciones válidas; la model card indica que deja intactas frases aceptables como `Lav en til til mig` o `Det er mere en teknisk sag`.
- Licencia CC BY 4.0: permite uso comercial con atribución; no hay restricciones adicionales declaradas, pero conviene verificar los términos del modelo base `NbAiLab/nb-bert-base`, también CC BY 4.0.
- La versión activa es v2.2.1; fijar la revisión por tag para evitar cambios entre versiones.
- No hay información sobre sesgos del modelo ni sobre el tamaño y composición exactos del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-da
- Tag de versión v2.2.1: https://huggingface.co/proofbird/gector-bert-da/tree/v2.2.1
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-da/blob/main/quickstart.ipynb
- Script `quickstart.py`: https://huggingface.co/proofbird/gector-bert-da/blob/main/quickstart.py
- Modelo base NB-BERT: https://huggingface.co/NbAiLab/nb-bert-base
- Aplicación Proofbird: https://proofbird.app
- Dataset: https://huggingface.co/datasets/wikimedia/wikipedia
