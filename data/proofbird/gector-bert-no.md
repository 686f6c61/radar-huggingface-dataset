# proofbird/gector-bert-no

## Resumen

`gector-bert-no` es un modelo de corrección gramatical para noruego bokmål desarrollado por Proofbird, pensado para ejecutarse en local sobre CPU mediante ONNX. Se basa en `NbAiLab/nb-bert-base` (NB-BERT, de la Biblioteca Nacional de Noruega) y sigue el enfoque GECToR: en lugar de reescribir texto, etiqueta cada token con una edición (mantener, borrar, sustituir, añadir, cambiar mayúsculas, cambiar terminación) y aplica esas ediciones de forma iterativa hasta cinco veces. No parafrasea ni reformula: solo propone correcciones locales.

El modelo está entrenado exclusivamente con datos sintéticos generados a partir de 3 millones de frases de Wikipedia en bokmål y 9 157 frases de Tatoeba, corrompidas con reglas de error escritas a mano. Tiene 506 etiquetas de edición y una cabeza adicional de detección de errores. Su relevancia práctica radica en que es un corrector ligero, sin API ni GPU, distribuible dentro de una aplicación de escritorio o móvil, con salida de sugerencias posicionadas por carácter para subrayar y ofrecer la corrección.

La versión actual es la 2.1.3 (run `2026-12-03-0714`), con licencia CC BY 4.0 y cobertura limitada a bokmål; no cubre nynorsk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NB-BERT base) con cabeza de etiquetado de secuencia GECToR (506 etiquetas de edición) y cabeza de detección de errores |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Exportación ONNX en fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | Noruego bokmål (`nb`, `no`); no cubre nynorsk |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo es un etiquetador de secuencia estilo GECToR construido sobre el encoder `NbAiLab/nb-bert-base`. Para cada token predice una etiqueta de edición entre 506 posibles: mantener, eliminar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas/minúsculas, modificar la terminación de una palabra o restaurar diacríticos (æ, ø, å). Las ediciones se aplican y la frase se vuelve a etiquetar hasta un máximo de cinco iteraciones. Adicionalmente incorpora una cabeza de detección de errores.

El entrenamiento es completamente sintético. Las fuentes son 3 000 000 de frases de Wikipedia en bokmål (`wikimedia/wikipedia`, `20231101.no`) y 9 157 frases de Tatoeba (noruego cotidiano que pasa el filtro de longitud, menos las reservadas para validación). Las frases se corrompen con reglas de error escritas a mano, normalmente un error por frase, y aproximadamente el 10 % se dejan limpias para que el modelo aprenda a no tocar texto correcto. Las reglas se validaron sobre texto real para descartar "errores" que también son noruego correcto (por ejemplo, `får` sin marca es `far`, otra palabra, por lo que ese par no se enseña) y los datos se comprobaron para evitar contradicciones. Las listas de palabras usadas por las reglas incluyen el género de 14 719 sustantivos. No se documenta uso de RLHF ni DPO.

## Capacidades

- Corrección de concordancia de género y número en artículos y adjetivos (`en hus` → `et hus`, `Bilen var rødt` → `rød`, `Barna var rolig` → `rolige`).
- Corrección de formas adjetivales tras `en`/`et`, tras palabra definida y ante sustantivo (`et stor hus` → `stort`, `De gammel husene` → `gamle`).
- Corrección de tiempo presente e infinitivo (`Jeg lære norsk` → `lærer`, `Jeg vil gjerne lærer` → `lære`).
- Distinción `og`/`å` en contextos claros (`Hun prøver og lese` → `å lese`).
- Unión de compuestos escritos separados (`bok hylle` → `bokhylle`, `jern bane stasjon` → `jernbanestasjon`).
- Corrección de un conjunto cerrado de palabras confundidas: `hvert`/`vært`, `vær`/`hver`, `ligger`/`legger` en marcos claros.
- Restauración de diacríticos ausentes (`kjore` → `kjøre`, `pa` → `på`).
- Eliminación de palabras duplicadas y mayúscula al inicio de frase.
- Salida de sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, apta para interfaz de subrayado.
- Procesamiento de frases sin punto final igual que con punto final.
- No realiza paráfrasis ni reescritura global; solo ediciones locales.

## Casos de uso

- Asistente de escritura de escritorio: integrar el modelo ONNX en un editor de texto para subrayar errores de concordancia y diacríticos en tiempo real, sin conexión y sin GPU, usando las posiciones de carácter de la salida de sugerencias.
- Corrección en navegador o aplicación web: ejecutar el modelo con ONNX Runtime Web o WASM para ofrecer revisión gramatical de bokmål en formularios y campos de texto sin enviar datos a un servidor.
- Procesamiento por lotes de textos noruegos: pasar corpus de reseñas, correos o documentación interna por el modelo para normalizar errores frecuentes (`og`/`å`, compuestos separados, diacríticos) antes de indexarlos o analizarlos.
- Herramienta de apoyo a estudiantes de noruego: mostrar sugerencias localizadas con explicación del cambio (género, tiempo verbal, diacrítico) para aprendizaje de bokmål.
- Filtro de calidad en pipelines de datos: usar la cabeza de detección de errores para marcar frases sospechosas en un corpus bokmål antes de entrenar otros modelos.
- Integración en extensiones de navegador o clientes de correo: el tamaño reducido y la ejecución en CPU permiten revisar borradores mientras se escriben, con latencia baja y sin dependencias de red.
- Corrección previa a traducción automática: limpiar errores locales de concordancia y diacríticos en texto bokmål antes de enviarlo a un sistema de traducción o de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta en ONNX fp32 precisamente para ejecutarse en CPU sin GPU; el repositorio ocupa 1,4 GB.
- VRAM estimada: no aplica en el modo previsto (CPU); no se documenta requisito de VRAM para ejecución en GPU.
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en GPU de consumo: sí, en principio, al ser un encoder BERT base, aunque no se publican requisitos concretos.
- Despliegue: ONNX Runtime (Python, con `onnxruntime`, `tokenizers` y `huggingface_hub`); el autor incluye `quickstart.py` y un notebook de Colab. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que no requiere GPU ni clave de API.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-no` | no disponible (base NB-BERT base) | no disponible | Corrección gramatical bokmål (GECToR, ONNX) | CC BY 4.0 | Hugging Face, ONNX |
| `NbAiLab/nb-bert-base` | no disponible | no disponible | Encoder de lenguaje bokmål (modelo base) | CC BY 4.0 | Hugging Face |
| Correctores GECToR para otras lenguas | no disponible | no disponible | Corrección gramatical | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre bokmål; no cubre nynorsk, que es otro estándar escrito.
- El autor advierte de que la versión actual falla en confusiones de palabras pequeñas no vistas en entrenamiento: `den`/`det`, `denne`/`dette`, `noen`/`noe`, `annen`/`annet`, `all`/`alt`, `og` por `å`, `de`/`dem`, `en`/`enn`.
- Maneja peor de lo debido la repetición de una palabra al inicio de frase (`Det det`).
- Hay un reentrenamiento planificado para corregir estos fallos; hasta entonces la versión 2.1.3 permanece sin cambios.
- No corrige `og`/`å` tras `med` (fallo conocido documentado por el autor).
- Al ser un etiquetador local, no parafrasea ni reescribe frases; errores que requieran reestructuración quedan fuera de su alcance.
- Entrenado solo con datos sintéticos: la distribución de errores cubierta depende de las reglas escritas a mano, por lo que errores reales fuera de ese conjunto pueden no detectarse.
- Licencia CC BY 4.0: permite uso comercial con atribución; hay que respetar las condiciones de la licencia y la atribución al modelo base NB-BERT.
- Riesgo de falsos positivos en texto correcto, mitigado parcialmente por el 10 % de frases limpias en entrenamiento, pero no eliminado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-no
- Versión etiquetada v2.1.3: https://huggingface.co/proofbird/gector-bert-no/tree/v2.1.3
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-no/blob/main/quickstart.ipynb
- Aplicación Proofbird: https://proofbird.app
- Modelo base NB-BERT: https://huggingface.co/NbAiLab/nb-bert-base
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
