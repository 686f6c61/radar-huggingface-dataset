# proofbird/gector-bert-ru

## Resumen

`gector-bert-ru` es un modelo de corrección gramatical del ruso basado en la arquitectura GECToR (sequence tagging) y construido sobre el encoder `ai-forever/ruBert-base` (ruBERT-base) de SberDevices. Lo desarrolla proofbird como componente on-device de su asistente de escritura Proofbird, y lo publica en Hugging Face para que cualquiera pueda auditar qué se ejecuta en su máquina. En lugar de reescribir texto, el modelo predice etiquetas de edición token a token (mantener, borrar, reemplazar, cambiar mayúsculas, cambiar terminación, cambiar forma verbal, alternar `-тся`/`-ться`, añadir guion, unir dos palabras) y aplica las ediciones iterativamente hasta cinco pasadas.

El modelo se exporta a ONNX en fp32 para ejecutarse en CPU, sin GPU ni clave de API, con un tamaño de repositorio de 0,7 GB. Se entrenó exclusivamente con datos sintéticos: 3,0 millones de frases (2 999 656 tras limpieza) procedentes de Wikipedia en ruso, documentos de Naciones Unidas y Tatoeba, corrompidas con reglas de error escritas a mano (una a cuatro erratas por frase, con un 10 % de texto limpio para que aprenda a no tocar lo correcto). La versión actual es la 1.0.1 (run `2026-12-11-1952`, tag `v1.0.1`), con licencia Apache-2.0 y soporte únicamente para ruso.

Su relevancia ahora radica en que ofrece corrección gramatical de calidad en local, con latencia de CPU y sin dependencia de servicios en la nube, algo poco común para el ruso y útil para editores, correctores integrados y pipelines de normalización de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GECToR (sequence tagging) sobre encoder transformer `ai-forever/ruBert-base`; cabeza de etiquetado con 842 etiquetas de edición y cabeza de detección de errores |
| Parametros totales | no disponible (el repo pesa 0,7 GB en fp32; el encoder base es ruBERT-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportación ONNX en fp32 (no se documentan otras cuantizaciones) |
| Idiomas soportados | ruso (`ru`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32); librería `onnx` / ONNX Runtime |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT ruso (`ai-forever/ruBert-base`, Apache-2.0, que preserva mayúsculas, `й` y `ё`) al que se añaden dos cabezas, una de etiquetado con 842 etiquetas de edición y otra de detección de errores. La inferencia es iterativa: para cada token se predice una etiqueta de edición local, se aplican las ediciones y se vuelve a etiquetar la frase hasta cinco veces. El modelo no parafrasea ni reescribe globalmente; solo propone ediciones locales, lo que facilita ofrecer sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo.

El entrenamiento es exclusivamente sintético con 3,0 millones de frases (2 999 656 tras limpieza): 1,5 millones de Wikipedia en ruso (`wikimedia/wikipedia`, `20231101.ru`), 750 000 de documentos de Naciones Unidas (United Nations Parallel Corpus v1.0, registro formal) y 750 000 de Tatoeba (ruso cotidiano, excluyendo las frases reservadas para las comprobaciones). Las frases se corrompieron con reglas de error escritas a mano, entre una y cuatro erratas por frase (habitualmente una), dejando aproximadamente un 10 % de texto limpio para que el modelo aprenda a no modificar texto correcto. No se documenta uso de RLHF ni DPO.

## Capacidades

- Corrección de concordancia verbo-sujeto en presente y futuro (`Дети играет` → `играют`, `Ты хочу` → `хочешь`) y en pasado en género y número (`Девочка пошёл` → `пошла`, `Они был` → `были`), incluso con sujetos inanimados (`туман рассеялось` → `рассеялся`).
- Alternancia `-тся` / `-ться` (`Мне нравиться` → `нравится`, `Она хочет учится` → `учиться`).
- Concordancia de adjetivo y sustantivo (`в большой городе` → `большом`, `красивый девушка` → `красивая`).
- Régimen de caso tras preposición (`о погода` → `погоде`, `без сахар` → `сахара`, `После выходу` → `выхода`).
- Forma de la preposición (`в вторник` → `во`, `с всеми` → `со`, `о этом` → `об`).
- Unión de palabras escritas por separado (`Так же он сказал` → `Также`, `что бы ты пришёл` → `чтобы`, `Не смотря на дождь` → `Несмотря`).
- Inserción de guion ausente (`что то` → `что-то`, `из за` → `из-за`, `по прежнему` → `по-прежнему`, `всё таки` → `всё-таки`).
- Distinción de formas homófonas (`В течении года` → `В течение`, `По приезду` → `По приезде`, `По окончанию школы` → `По окончании`).
- Eliminación de palabras duplicadas y mayúscula al inicio de frase.
- Salida estructurada con sugerencias por posición de carácter, apta para subrayar y ofrecer correcciones en interfaces.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un corrector puramente de etiquetado secuencial.

## Casos de uso

- Corrección ortográfica y gramatical integrada en editores de texto en ruso: el modelo devuelve sugerencias con `start`, `length`, `original` y `replacement`, de modo que el editor puede subrayar el fragmento y aplicar el cambio con un clic, todo en CPU y sin conexión.
- Asistentes de escritura on-device: al ejecutarse en ONNX Runtime sin GPU, encaja en aplicaciones de escritorio o móviles que priorizan privacidad y funcionamiento offline, como el propio Proofbird.
- Normalización de corpus en pipelines de NLP: antes de entrenar modelos o indexar documentos en ruso, se pueden corregir erratas sistemáticas (`-тся`/`-ться`, concordancia, preposiciones) para reducir ruido en los datos.
- Revisión de textos formales y administrativos: el modelo cubre registro formal (entrenado con documentos de la ONU) y errores frecuentes en informes, traducciones y comunicaciones oficiales.
- Control de calidad en plataformas de contenido generado por usuarios: filtrado y sugerencia automática de correcciones en comentarios, foros o reseñas en ruso, con latencia baja en CPU.
- Enseñanza de ruso como lengua extranjera: las sugerencias explícitas por token permiten mostrar al estudiante qué palabra falla y qué forma es correcta, útil en ejercicios interactivos.
- Preprocesado para motores de búsqueda y chatbots en ruso: corregir la consulta del usuario antes de la recuperación mejora la coincidencia con documentos bien escritos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo previsto; el modelo se exporta en ONNX fp32 para ejecutarse en CPU. El repositorio ocupa 0,7 GB, por lo que la memoria RAM necesaria para cargarlo ronda ese orden de magnitud (no se documenta una cifra exacta).
- GPU recomendadas: no se requieren; el autor indica explícitamente "no GPU".
- Cabe en GPU de consumo: sí, en cualquier GPU con memoria suficiente para el encoder ruBERT-base, aunque el diseño apunta a CPU.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py` con `onnxruntime`, `tokenizers` y `huggingface_hub`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencias de la misma categoría (corrección gramatical del ruso), cabría considerar correctores basados en reglas o en modelos de lenguaje grandes, pero no hay cifras comparables en la documentación del modelo.

| Modelo | Enfoque | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `proofbird/gector-bert-ru` | GECToR sobre ruBERT-base, ONNX fp32 | ruso | Apache-2.0 | Hugging Face, on-device |
| Correctores basados en reglas (p. ej. LanguageTool) | Reglas lingüísticas | multilingüe | variable | software/servicio |
| LLM generalistas para corrección | Generación y reescritura | multilingüe | variable | API o local |

## Limitaciones y advertencias

- El propio autor advierte de que la versión 1.0.1 falla en confusiones de palabras pequeñas no vistas en entrenamiento: género de pronombres relativos (`который / которая / которое`), `два / две`, género y número de verbos en pasado, y `это` frente a `этот / эта`. Hay un reentrenamiento planificado.
- Solo cubre ruso; no es multilingüe.
- Al ser un etiquetador local, no parafrasea ni corrige errores de estilo o estructura global; su alcance son ediciones locales.
- El entrenamiento es exclusivamente sintético con reglas escritas a mano, por lo que puede no generalizar a errores reales fuera de esas reglas.
- Riesgo de falsos positivos en texto correcto: aunque se dejó un 10 % de frases limpias, el modelo podría modificar construcciones válidas; conviene revisar las sugerencias antes de aplicarlas automáticamente.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft; aun así, conviene conservar el aviso de licencia y el aviso de cambios.
- No se documentan sesgos específicos ni límites de longitud de contexto; el modelo procesa frases y no se especifica ventana máxima.
- Versión fijada por tag (`v1.0.1`); el autor indica que las versiones posteriores se publicarán bajo sus propias etiquetas, por lo que en producción conviene fijar la revisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-ru
- Aplicación Proofbird: https://proofbird.app
- Modelo base: https://huggingface.co/ai-forever/ruBert-base
- Dataset de Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-ru/blob/main/quickstart.ipynb
- Paper referenciado (arXiv:2309.10931): https://arxiv.org/abs/2309.10931
