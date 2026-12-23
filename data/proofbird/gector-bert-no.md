# proofbird/gector-bert-no

## Resumen

`gector-bert-no` es un modelo de corrección gramatical de errores (GEC) para noruego bokmål desarrollado por Proofbird, un asistente de escritura que funciona en local. Se trata de un etiquetador de secuencias al estilo GECToR construido sobre el encoder `NbAiLab/nb-bert-base` (NB-BERT, de la Biblioteca Nacional de Noruega) y exportado a ONNX en precisión fp32 para ejecutarse en CPU sin GPU ni clave de API.

El modelo no reescribe texto: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas o minúsculas, cambiar la terminación o la forma verbal) y aplica las ediciones iterativamente hasta cinco pasadas. La versión publicada es la 2.2.0 (run `2026-12-22-1849`), con el repositorio ocupando 2,5 GB y entrenado sobre `wikimedia/wikipedia`.

Su relevancia radica en que ofrece corrección gramatical de bokmål completamente en dispositivo, con una licencia permisiva (CC BY 4.0) y sin dependencia de servicios en la nube, lo que permite auditar exactamente qué se ejecuta en la máquina del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NB-BERT) con cabeza de etiquetado de 264 etiquetas de edición y cabeza de detección de errores |
| Parametros totales | no disponible (modelo base NbAiLab/nb-bert-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX fp32 (exportación oficial); no se documentan otras |
| Idiomas soportados | nb (bokmål), no |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue el enfoque GECToR: un encoder BERT (NB-BERT, de la Biblioteca Nacional de Noruega) sobre el que se montan dos cabezas, una de etiquetado con 264 etiquetas de edición y otra de detección de errores. En lugar de generar texto nuevo, el sistema predice ediciones locales token a token y las aplica de forma iterativa, re-etiquetando la frase hasta cinco veces. El cambio de forma verbal se codifica como una única edición para todos los verbos de su tabla, de modo que el modelo no se limita a los verbos más frecuentes vistos en entrenamiento.

El entrenamiento se realizó sobre `wikimedia/wikipedia` en bokmål. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se empleó RLHF o DPO (en un etiquetador de secuencias no es el enfoque habitual). El modelo se exporta a ONNX fp32 para inferencia en CPU. El control de versiones sigue un esquema semántico: cambios de receta o diseño suben el primer número; nuevas ejecuciones o cambios en reglas y guardas, el segundo; correcciones de tarjeta o reducción de tamaño de archivo, el tercero.

## Capacidades

- Corrección gramatical de bokmål: concordancia de género y número en `en`/`et`, `den`/`det`, `denne`/`dette`, `noen`/`noe`, `hvilken`/`hvilket`, `annen`/`annet`, `min`/`mitt`, `sin`/`sitt`, y concordancia de adjetivos tras `en`/`et`, palabras definidas, y tras `er`/`var`/`blir`.
- Formas verbales: presente tras sujeto, infinitivo tras `å` o verbo auxiliar, participio pasado tras `har`, infinitivo tras modal, y pasado cuando el participio aparece solo.
- Adverbios en `-t` tras verbo y plural de sustantivos tras numeral.
- Confusiones léxicas: `de`/`dem`, `å`/`og` ante infinitivo, `enn`/`som` en comparaciones, `mange`/`mye`, `vært`/`hvert`, `vær`/`hver`, `ligger`/`legger` en locuciones fijas.
- Ortografía y escritura: palabras compuestas separadas, `æ`/`ø`/`å` ausentes, meses, días, idiomas y nacionalidades en minúscula, países con mayúscula, palabras duplicadas (también al inicio de frase) y mayúscula inicial de frase.
- Funciona sobre texto sin punto final.
- Devuelve sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para subrayado en interfaz.
- No parafrasea ni reescribe: solo propone ediciones locales.
- No cubre nynorsk.
- No incluye tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Asistente de escritura en dispositivo: integrado en un editor (web, escritorio o móvil) gracias a su exportación ONNX fp32 y ejecución en CPU, permite ofrecer corrección gramatical sin enviar texto a la nube y sin clave de API.
- Revisión de correos y documentos administrativos en bokmål: detecta errores de concordancia de género (`en hus` → `et hus`) y de formas verbales (`Jeg lære norsk` → `Jeg lærer norsk`) en textos redactados por no nativos o por hablantes que escriben rápido.
- Corrección de textos educativos y de estudiantes: las sugerencias con posición de carácter permiten mostrar subrayados y explicar la corrección en herramientas de aprendizaje de noruego bokmål.
- Limpieza de contenido generado por usuarios: normaliza mayúsculas de meses, días, idiomas y países, corrige palabras duplicadas y compuestos separados en foros, comentarios o formularios.
- Preprocesado en pipelines de NLP: al corregir bokmål antes de tareas posteriores (clasificación, traducción, resumen), reduce el ruido gramatical en corpus de entrada.
- Verificación editorial en CMS: como paso previo a publicación, marca errores frecuentes (`de`/`dem`, `å`/`og`, `enn`/`som`) y deja las sugerencias para revisión humana sin reescribir el contenido.
- Aplicaciones sin conectividad: al ejecutarse en CPU con ONNX Runtime, es adecuado para entornos aislados o con requisitos de privacidad estrictos donde no se puede usar un servicio remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta en ONNX fp32 y está diseñado para ejecutarse en CPU sin GPU.
- VRAM: no aplica en el despliegue previsto; el repositorio ocupa 2,5 GB, aunque el archivo ONNX concreto no se detalla en la información disponible.
- GPU recomendadas: no disponibles; el diseño es on-device y CPU-first.
- Cabe en GPU de consumo: no es el escenario objetivo, aunque técnicamente podría ejecutarse con ONNX Runtime en GPU si se configura.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py` del propio repositorio), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `proofbird/gector-bert-no` | GECToR sobre NB-BERT | nb, no | CC BY 4.0 | ONNX fp32 | On-device, CPU, corrección local sin reescritura |
| `NbAiLab/nb-bert-base` | Encoder BERT | nb, no | CC BY 4.0 | safetensors | Modelo base; no es un corrector gramatical por sí mismo |
| Correctores GECToR para inglés (p. ej. sobre RoBERTa) | GECToR | en | variable | PyTorch/ONNX | Misma familia de enfoque, otro idioma; no directamente comparable en rendimiento |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo cubre bokmål; no corrige nynorsk.
- No reescribe ni parafrasea: solo propone ediciones locales, por lo que no mejora estilo ni fluidez más allá de la corrección puntual.
- Riesgo de falsos positivos en construcciones que el bokmål acepta; el autor documenta ejemplos que deja intactos (`Det er ikke bare bare`, `Vi skulle holdt oss hjemme`, `Han leder tre prosjekt`, `Vi kan arbeide med og dele de samme dataene`), pero no se detalla la tasa de error.
- No se han publicado métricas de precisión, recall ni benchmarks en la información disponible.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar los términos exactos antes de integrarlo en producto.
- El modelo base es NB-BERT (CC BY 4.0), por lo que la atribución debe cubrir también al modelo base.
- El repositorio pesa 2,5 GB; conviene fijar la revisión (`revision="v2.2.0"`) para reproducibilidad.
- No se documentan límites de longitud de contexto ni comportamiento con textos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-no
- Versión fijada v2.2.0: https://huggingface.co/proofbird/gector-bert-no/tree/v2.2.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-no/blob/main/quickstart.ipynb
- Aplicación Proofbird: https://proofbird.app
- Modelo base NB-BERT: https://huggingface.co/NbAiLab/nb-bert-base
