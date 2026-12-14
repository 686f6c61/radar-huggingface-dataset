# proofbird/gector-bert-da

## Resumen

`gector-bert-da` es un modelo de corrección gramatical del danés desarrollado por Proofbird, el equipo detrás de la aplicación de asistencia de escritura del mismo nombre. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder NB-BERT del National Library of Norway (NbAiLab/nb-bert-base) y exportado a ONNX en fp32 para ejecutarse en CPU, lo que permite corrección ortográfica y gramatical en el propio dispositivo sin GPU ni conexión a la nube.

El modelo no reescribe texto: para cada token predice una etiqueta de edición (mantener, borrar, sustituir por una palabra, añadir una palabra, cambiar mayúsculas, cambiar la terminación, restaurar diacríticos) y aplica las ediciones de forma iterativa hasta cinco pasadas. Su ámbito es acotado y explícito: concordancia de género y número en artículos y adjetivos, formas verbales, compuestos escritos separados, confusión de palabras cerradas y diacríticos daneses (æ, ø, å).

La versión actual es la 2.1.3 (ejecución `2026-12-01-2311`), con licencia CC BY 4.0 y un tamaño de repositorio de 1,4 GB. Es relevante porque publica abiertamente el modelo que se ejecuta en la máquina del usuario en la app Proofbird, lo que permite auditar qué procesa localmente, y porque demuestra un caso práctico de GEC en un idioma de recursos medios con despliegue en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NB-BERT base) con cabeza de etiquetado de secuencias estilo GECToR (391 etiquetas de edición) y cabeza de detección de errores |
| Parametros totales | no disponible (el encoder base es NB-BERT base; el número exacto de parámetros del modelo completo no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo opera a nivel de frase; no se especifica el máximo de tokens) |
| Tipos de cuantizacion | fp32 (exportación ONNX indicada); no se documentan otras cuantizaciones |
| Idiomas soportados | danés (da) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32) |
| Modelo base | NbAiLab/nb-bert-base |
| Librería | onnx |
| Pipeline | token-classification |
| Versión | 2.1.3 (run `2026-12-01-2311`, tag `v2.1.3`) |
| Tamaño del repo | 1,4 GB |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder transformer (NB-BERT base) con una cabeza de etiquetado que clasifica cada token en una de 391 etiquetas de edición y una cabeza adicional de detección de errores. En inferencia, las ediciones propuestas se aplican y la frase se re-etiqueta hasta cinco veces, de modo que las correcciones se componen sin que el modelo genere texto libre ni parafrasee. La exportación a ONNX fp32 está pensada para ejecución en CPU en el dispositivo.

El encoder base se eligió por medición: sobre 1 200 pares de frases danesas (una correcta y otra con error) prefirió la correcta el 99,0 % de las veces, el mejor resultado entre los encoders probados. Los datos de entrenamiento son exclusivamente sintéticos, 3 047 281 frases en total: 1 500 000 de Wikipedia danesa (`wikimedia/wikipedia`, `20231101.da`), 1 500 000 de los procedimientos del Parlamento Europeo (Europarl v8 vía OPUS, sesiones anteriores a junio de 2011) y 47 281 de Tatoeba (danés cotidiano, con 5 674 reservadas fuera del entrenamiento). La corrupción se aplicó con reglas de error escritas a mano para el danés, en su mayoría un error por frase, dejando cerca del 10 % de frases limpias para que el modelo aprenda a no tocar texto correcto. Cada regla se validó sobre texto real y se ajustó cuando el "error" generado también era danés correcto (por ejemplo, `en` → `end` solo se enseña en contextos de comparación), y los datos se revisaron para evitar contradicciones entre frases.

## Capacidades

- Corrección de concordancia de género en artículos: `en hus` → `et hus`, `et bil` → `en bil`.
- Corrección de la forma del adjetivo tras `en`/`et`, tras palabra definida y ante sustantivo: `et stor hus` → `stort`, `De gammel huse` → `gamle`, `Min nyt bil` → `nye`.
- Corrección del adjetivo tras `er`/`var`/`bliver` en género y número: `Bilen er nyt` → `ny`, `Børnene var rolig` → `rolige`, `Huset er gammel` → `gammelt`.
- Corrección de presente e infinitivo: `Jeg lære dansk` → `lærer`, `Jeg vil gerne lærer` → `lære`, `at læser` → `læse`.
- Unión de compuestos escritos separados: `jern banen` → `jernbanen`, `skatte lettelse` → `skattelettelse`.
- Distinción de terminaciones `-ene` y `-ende`: `drengende` → `drengene`, `en spændene film` → `spændende`.
- Corrección de un conjunto cerrado de palabras confundidas: `ligger`/`lægger` en contextos claros, `nogen`/`nogle`, `af`/`ad`, `end`/`en`, `I`/`i` (`større en mig` → `end`, `en ting af gangen` → `ad`).
- Restauración de diacríticos ausentes: `Vi skal kore` → `køre`, `pa` → `på`.
- Detección de palabra duplicada y de minúscula al inicio de frase.
- Tratamiento equivalente de frases sin punto final y con punto final.
- Salida con sugerencias posicionadas: cada corrección incluye `start`, `length`, `original` y `replacement` sobre el texto del usuario, apta para subrayado e inserción de la corrección.
- No soporta tool calling, agentes, visión, audio ni generación libre de texto: es un etiquetador de ediciones locales.

## Casos de uso

- Corrección en el navegador o en el editor sin servidor: el modelo ONNX fp32 se ejecuta en CPU, de modo que una extensión o web app puede subrayar errores en el texto del usuario sin enviar contenido a la nube, con la salida `start`/`length`/`original`/`replacement` lista para pintar la sugerencia.
- Aplicación de escritorio de asistencia de escritura: es exactamente el caso de Proofbird; el modelo se descarga con `revision="v2.1.3"` y se ejecuta localmente en cualquier equipo sin GPU, lo que simplifica el despliegue y la privacidad.
- Pretratamiento de corpus daneses: normalizar concordancias de género y número, compuestos separados y diacríticos en textos generados por OCR o por usuarios antes de indexarlos o analizarlos, dado que las ediciones son locales y no alteran el contenido semántico.
- Revisión de textos de estudiantes de danés como lengua extranjera: el modelo cubre precisamente los errores típicos de aprendices (artículo `en`/`et`, forma del adjetivo, presente/infinitivo), y las sugerencias posicionadas permiten mostrar la corrección con explicación de la regla.
- Filtrado de calidad en pipelines de datos: aplicar el modelo a frases de un corpus para detectar y corregir errores sistemáticos antes de usarlas en entrenamiento o publicación, aprovechando que deja intacto cerca del 10 % de frases limpias con las que se entrenó.
- Integración en editores de código y documentación: corregir texto danés en comentarios, documentación y mensajes de interfaz dentro de un flujo de CI o de un pre-commit hook, ejecutando el ONNX en el propio runner sin dependencias de GPU.
- Corrección de subtítulos y transcripciones: el modelo se entrenó también con registro oral (Europarl, Tatoeba), por lo que es adecuado para limpiar transcripciones en primera y segunda persona con errores de concordancia y de formas verbales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una medición interna de selección del encoder: sobre 1 200 pares de frases danesas, NB-BERT prefirió la frase correcta el 99,0 % de las veces, el mejor resultado entre los encoders evaluados.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. El repositorio ocupa 1,4 GB y los pesos son ONNX fp32.
- GPU: no necesaria. Cualquier CPU moderna sirve; el modelo está pensado para ejecución en el dispositivo.
- GPU de consumo: irrelevante para este modelo; no requiere tarjeta gráfica.
- Despliegue: ONNX Runtime con `pip install onnxruntime tokenizers huggingface_hub`; el script `quickstart.py` descarga el modelo y lo ejecuta. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se apoya en NB-BERT base (NbAiLab/nb-bert-base, CC BY 4.0), un encoder BERT para lenguas escandinavas; no se conocen en la información disponible otros correctores GECToR para danés con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Errores conocidos no cubiertos: la model card advierte de que esta versión falla en confusiones de palabras pequeñas que no vio en entrenamiento: `den`/`det`, `denne`/`dette`, `nogen`/`noget`, `anden`/`andet`, `ingen`/`intet`, `hvilken`/`hvilket`, `al`/`alt`, `og`/`at`, `de`/`dem`, `af`/`ad`. También maneja peor de lo deseable una palabra repetida al inicio de frase (`Det det`).
- Reentrenamiento anunciado: el autor indica que la próxima versión se entrenará para detectar esos casos y se publicará cuando pase las comprobaciones; hasta entonces la 2.1.3 permanece sin cambios.
- Solo danés: no corrige otros idiomas ni mezclas de idiomas.
- Solo ediciones locales: no parafrasea, no reordena la frase ni reescribe el estilo; los errores que exigen cambios estructurales quedan fuera de su alcance.
- Datos de entrenamiento exclusivamente sintéticos: los errores se generaron con reglas escritas a mano, por lo que la distribución de errores reales puede diferir de la de entrenamiento.
- Riesgo de falsos positivos: aunque se dejó un 10 % de frases limpias y se validaron las reglas contra texto real, existe riesgo de que marque como error una construcción correcta poco frecuente.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar al autor y conservar el aviso de licencia.
- Sin cifras publicadas de latencia, throughput ni benchmarks de corrección, por lo que la evaluación en producción debe hacerse con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-da
- Versión fijada (tag v2.1.3): https://huggingface.co/proofbird/gector-bert-da/tree/v2.1.3
- Aplicación Proofbird: https://proofbird.app
- Modelo base NB-BERT: https://huggingface.co/NbAiLab/nb-bert-base
- Dataset de Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Script de inicio rápido: https://huggingface.co/proofbird/gector-bert-da/blob/main/quickstart.py
- Cuaderno Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-da/blob/main/quickstart.ipynb
