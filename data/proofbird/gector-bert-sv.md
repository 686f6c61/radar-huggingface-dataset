# proofbird/gector-bert-sv

## Resumen

`gector-bert-sv` es un modelo de correccion gramatical del sueco desarrollado por Proofbird, el equipo detras de la aplicacion de escritura del mismo nombre. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder KB-BERT del National Library of Sweden (`KBLab/bert-base-swedish-cased`) y exportado a ONNX en fp32 para ejecutarse en CPU. Su proposito es detectar y corregir errores gramaticales locales en texto sueco sin reescribir ni parafrasear el contenido original.

El modelo no genera texto nuevo: para cada token predice una etiqueta de edicion (mantener, borrar, reemplazar, anadir, cambiar mayusculas, cambiar terminacion, restaurar diacriticos) de un vocabulario de 393 etiquetas, aplica las ediciones y vuelve a etiquetar la frase hasta cinco iteraciones. Esta arquitectura lo hace especialmente adecuado para integracion en editores y asistentes de escritura, ya que devuelve sugerencias con posiciones de caracter exactas sobre el texto del usuario.

La version 2.0.0 (run `2026-12-01-1017`) se entreno exclusivamente con datos sinteticos generados a partir de reglas de error escritas a mano sobre corpus reales suecos (Wikipedia, Europarl y Tatoeba), sin corpus de aprendices ni texto de usuario. Su licencia Apache 2.0 y su formato ONNX lo hacen desplegable en dispositivos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (KB-BERT) con cabeza de etiquetado GECToR (393 etiquetas de edicion) y cabeza de deteccion de errores |
| Parametros totales | no disponible (el modelo base es BERT-base; el repo ocupa 1.0 GB en fp32 ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada a nivel de frase) |
| Tipos de cuantizacion | fp32 (exportacion ONNX); no se documentan otras |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |
| Modelo base | KBLab/bert-base-swedish-cased (CC0-1.0) |
| Tarea | token-classification (correccion gramatical) |
| Version | 2.0.0, run 2026-12-01-1017, tag v2.0.0 |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT-base en sueco cased al que se anaden dos cabezas, una de etiquetado de ediciones con 393 etiquetas y otra de deteccion de errores. La inferencia es iterativa: se etiqueta la frase, se aplican las ediciones propuestas y se vuelve a etiquetar hasta un maximo de cinco pasadas. Las etiquetas cubren operaciones como mantener, borrar, reemplazar por una palabra, anadir una palabra, cambiar mayusculas, cambiar la terminacion de una palabra y restaurar diacriticos (å, ä, ö). El modelo nunca parafrasea; solo propone ediciones locales.

El entrenamiento uso exclusivamente datos sinteticos: 3.036.306 frases en total, compuestas por 1.500.000 frases de Wikipedia sueca (`wikimedia/wikipedia`, `20231101.sv`, excluyendo articulos esbozo generados por maquina), 1.500.000 frases de los proceedings del Parlamento Europeo (Europarl v8 via OPUS, sesiones anteriores a junio de 2011) y 36.306 frases de Tatoeba. Las frases se corrompieron con reglas de error suecas escritas a mano, aproximadamente un error por frase, dejando cerca del 10% limpias para que el modelo aprenda a no tocar texto correcto. Se anadieron frases reales con patrones especificos y 150.000 frases de plantilla, y un 15% de las frases de entrenamiento perdieron el punto final para que el modelo funcione con texto sin puntuacion terminal. El ajuste fue de una epoca (125.619 pasos, batch 64, learning rate 3e-5) sobre una NVIDIA L4. No se usaron corpus de aprendices ni datos no comerciales en el fine-tuning.

## Capacidades

- Correccion de errores gramaticales locales en sueco: concordancia de genero (`en`/`ett`), forma del adjetivo tras articulo definido, tras `en`/`ett` y tras `är`/`var`/`blir` en genero y numero.
- Distincion de `de` y `dem` segun funcion sintactica.
- Correccion de tiempo presente frente a infinitivo (`Jag spela` → `spelar`, `Jag vill spelar` → `spela`).
- Union de compuestos escritos separados (`musik duo` → `musikduo`).
- Restauracion de diacriticos ausentes (`å`, `ä`, `ö`).
- Deteccion de palabras duplicadas y de mayuscula inicial de frase.
- Devuelve sugerencias con posicion de caracter (`start`, `length`), texto original y reemplazo, aptas para subrayado en editores.
- Procesa frases sin punto final igual que con el.
- No soporta tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue limitada exclusivamente al sueco.

## Casos de uso

- Asistente de escritura integrado en navegador o editor: el modelo corre en CPU via ONNX Runtime y devuelve sugerencias con posiciones de caracter, lo que permite subrayar y ofrecer el arreglo sin enviar el texto a un servidor.
- Correccion en aplicaciones de escritorio o moviles sin GPU: al exportarse a ONNX fp32 y ejecutarse en CPU, encaja en entornos con recursos limitados donde no hay acelerador disponible.
- Revision de textos administrativos y academicos en sueco: corrige concordancia de adjetivos y articulos, errores frecuentes en documentacion formal.
- Preprocesado de corpus suecos: limpieza de errores de concordancia y diacriticos antes de alimentar pipelines de NLP o entrenamiento de otros modelos.
- Herramientas de aprendizaje de sueco: al devolver el error concreto y el reemplazo, sirve para generar ejercicios o explicar la regla gramatical subyacente.
- Correccion de subtitulos y transcripciones: detecta palabras duplicadas, mayusculas iniciales y compuestos separados en texto generado por ASR.
- Integracion en pipelines de publicacion: paso de control de calidad gramatical previo a la publicacion de contenido en sueco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye en ONNX fp32 y esta pensado para ejecutarse sin GPU mediante ONNX Runtime.
- VRAM estimada: 0 GB (inferencia en CPU); el repo ocupa 1.0 GB en fp32.
- GPU recomendadas: no requeridas; el entrenamiento se hizo en una NVIDIA L4, pero la inferencia no necesita acelerador.
- Cabe en cualquier GPU consumer, aunque no es necesario usarla.
- Opciones de despliegue: ONNX Runtime (documentado en el quickstart), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de correccion gramatical del sueco ni resultados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo corrige sueco; no soporta otros idiomas.
- Solo propone ediciones locales: no reescribe, parafrasea ni mejora el estilo.
- Entrenado exclusivamente con datos sinteticos generados por reglas; puede no cubrir errores reales de aprendices no contemplados en las reglas.
- Riesgo de falsos positivos en texto correcto, aunque se entreno con un 10% de frases limpias para mitigarlo.
- El modelo base KB-BERT puede arrastrar sesgos presentes en los corpus de entrenamiento (Wikipedia, Europarl, Tatoeba).
- No se documentan resultados de benchmarks que permitan estimar su precision real.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar el aviso de licencia y atribucion.
- La version debe fijarse con `revision="v2.0.0"` para reproducir el comportamiento exacto que descarga la aplicacion Proofbird.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-sv
- Aplicacion Proofbird: https://proofbird.app
- Modelo base KB-BERT: https://huggingface.co/KBLab/bert-base-swedish-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Paper GECToR (arxiv:2007.01658): https://arxiv.org/abs/2007.01658
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-sv/blob/main/quickstart.ipynb
- Tag v2.0.0: https://huggingface.co/proofbird/gector-bert-sv/tree/v2.0.0
