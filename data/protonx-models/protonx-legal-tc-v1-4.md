# protonx-models/protonx-legal-tc-v1.4

## Resumen

ProtonX Legal TC v1.4 (identificador `protonx-models/protonx-legal-tc-v1.4`) es un modelo ligero de corrección de texto en vietnamita desarrollado por ProtonX. Se trata de un ajuste fino del modelo `nbdaaa/t5-small-vietnamese`, un encoder-decoder T5 con 62,5 millones de parámetros, y está diseñado específicamente para la corrección de errores tipográficos, de diacríticos y de ruido OCR en documentos administrativos y legales vietnamitas.

El modelo resuelve un problema muy concreto: la limpieza de texto procedente de OCR de documentos escaneados, formularios y tablas, así como la normalización de texto tecleado con errores comunes (falta de diacríticos, erratas de teclado, errores de Telex, segmentación incorrecta de palabras). Está pensado para operar línea a línea, con un máximo de 256 tokens de entrada y 128 de salida, lo que lo hace adecuado para pipelines de procesamiento documental a gran escala.

Su relevancia actual radica en su eficiencia: con 62,5 millones de parámetros (aproximadamente una cuarta parte de su predecesor v1.3.1 de 226M), reporta un throughput unas 4,8 veces superior en la misma GPU y mejores métricas de corrección. Está entrenado sobre aproximadamente 2,2 millones de pares de corrección y mantiene la restricción explícita de que la corrección no debe alterar el significado ni reescribir el texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder, seq2seq) |
| Parametros totales | 62.538.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada / 128 tokens de salida por línea |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | ProtonX Text Correction Model License (v1.4-NC); fichero LICENSE.md en el repo |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un T5 encoder-decoder de 62,5 millones de parámetros, obtenido por ajuste fino del checkpoint `nbdaaa/t5-small-vietnamese`. La tarea se formula como text-to-text: se antepone el prefijo obligatorio `"sửa câu: "` a cada línea de entrada y el modelo genera la versión corregida. El entrenamiento se realizó sobre aproximadamente 2,2 millones de pares de corrección que cubren documentos oficiales, texto general en vietnamita, salidas OCR de PDF escaneados, tablas y formularios administrativos, y texto tecleado con diacríticos ausentes, erratas de teclado y errores de Telex.

El diseño impone restricciones estrictas de corrección: no se permite parafrasear, el significado no debe cambiar, los nombres propios, números y códigos de documento se conservan tal cual y el texto ya correcto se deja intacto. El modelo está optimizado para errores del mundo real: diacríticos ausentes o incorrectos (incluidas líneas en mayúsculas), segmentación rota de palabras (palabras fusionadas y separadas, también junto a números), erratas de teclado y Telex, términos administrativos mal reconocidos, ruido de símbolos OCR y caracteres confundibles (letras leídas como dígitos y viceversa), y frases fijas mal leídas de documentos y formularios (título y lema nacional, nombres de provincias, etiquetas de formulario, parentescos). El modelo card no detalla si se aplicó RLHF, DPO ni el número exacto de tokens de entrenamiento.

## Capacidades

- Corrección de texto en vietnamita a nivel de línea, con un máximo de 256 tokens de entrada y 128 de salida.
- Restauración y corrección de diacríticos, incluso en líneas escritas íntegramente en mayúsculas.
- Reparación de segmentación de palabras: palabras fusionadas y separadas, incluyendo casos junto a números.
- Corrección de erratas de teclado y de Telex.
- Limpieza de ruido OCR: símbolos espurios y caracteres confundibles (letras leídas como dígitos y dígitos leídos como letras).
- Corrección de términos administrativos y frases fijas de documentos y formularios (título y lema nacional, provincias, etiquetas, parentescos).
- Conservación de nombres propios, números y códigos de documento sin alteración.
- Procesamiento por lotes mediante `generate` con `num_beams=4` y decodificación estándar de transformers.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al vietnamita.

## Casos de uso

- Post-procesamiento de OCR en digitalización de documentos legales: el modelo corrige línea a línea la salida de OCR de PDF escaneados, restaurando diacríticos y reparando términos administrativos mal reconocidos antes de indexar el texto.
- Limpieza de formularios y tablas administrativas escaneadas: procesa líneas de formularios, incluidas mayúsculas, nombres poco frecuentes y códigos, conservando números y códigos de documento tal como aparecen.
- Normalización de texto tecleado en aplicaciones de mensajería: corrige mensajes con diacríticos ausentes, erratas de teclado y Telex, mejorando la calidad del texto antes de almacenarlo o analizarlo.
- Preparación de corpus para entrenamiento o búsqueda: limpia grandes volúmenes de texto vietnamita procedente de fuentes heterogéneas para alimentar pipelines de NLP posteriores.
- Corrección de textos escolares y de oficina: normaliza documentos redactados con errores de segmentación y diacríticos sin reescribir el contenido original.
- Enriquecimiento de pipelines de extracción de información: al conservar nombres, números y códigos, el modelo es adecuado como paso previo a la extracción de entidades en documentos legales.
- Procesamiento de alto volumen en GPU de gama baja: su tamaño de 62,5M y su throughput (unas 4,8 veces el de v1.3.1) permiten desplegarlo en lotes grandes con coste reducido.

## Benchmarks y rendimiento

Resultados del benchmark interno de errores (privado) sobre 30.398 frases retenidas en 11 grupos de error, comparando con ProtonX v1.3.1 (226M):

| Metrica | v1.4 (62,5M) | ProtonX v1.3.1 (226M) |
|---|---|---|
| CER (todas las frases) | 2,02% | 5,07% |
| Exact match (todas las frases) | 68,10% | 52,32% |
| ROUGE-L (todas las frases) | 96,61% | 93,53% |
| CER (11 grupos, ponderación equitativa) | 1,77% | 6,32% |
| Exact match (11 grupos, ponderación equitativa) | 70,88% | 37,01% |
| ROUGE-L (11 grupos, ponderación equitativa) | 96,16% | 89,84% |

Desglose por grupo de error (CER / exact match):

| Grupo de error | Frases | v1.4 (62,5M) | ProtonX v1.3.1 (226M) |
|---|---|---|---|
| Palabras separadas | 1.000 | 0,23% / 96,9% | 14,72% / 13,9% |
| Palabras fusionadas | 1.000 | 0,27% / 95,4% | 1,44% / 77,8% |
| Espaciado junto a números | 1.000 | 0,17% / 94,7% | 3,14% / 10,6% |
| Confusiones de dígitos | 1.000 | 0,16% / 95,1% | 2,86% / 10,8% |
| Letras confundibles | 1.000 | 0,44% / 91,2% | 2,93% / 57,3% |
| Diacríticos y erratas (vi-spelling-correction) | 3.000 | 0,61% / 80,3% | 4,35% / 38,1% |

El model card no publica resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no son aplicables a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (62,5M de parámetros, repo de 0,3 GB); en fp16 o int8 se reduce aún más.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU y en GPU de gama baja (GTX 1650, RTX 3050, etc.).
- Cabe en GPU consumer: sí, en todas las GPU con al menos 1-2 GB de VRAM disponibles.
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: el model card indica aproximadamente 4,8 veces el throughput de ProtonX v1.3.1 en la misma GPU; no se publican cifras absolutas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (benchmark interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| protonx-legal-tc-v1.4 | 62,5M | 256/128 tokens por línea | 2,02% | v1.4-NC (no comercial) | Hugging Face |
| protonx-legal-tc (v1.3.1) | 226M | no disponible | 5,07% | no disponible | Hugging Face |
| nbdaaa/t5-small-vietnamese (base) | ~60M | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros correctores ortográficos vietnamitas comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia v1.4-NC: el uso comercial está restringido; es imprescindible revisar LICENSE.md antes de usarlo en producción.
- El modelo solo procesa vietnamita; no soporta otros idiomas.
- Trabaja línea a línea: los párrafos largos deben dividirse en frases o cláusulas de como máximo unos 128 tokens antes de corregirlos.
- Requiere el prefijo obligatorio `"sửa câu: "` en cada entrada; omitirlo degrada la corrección.
- Riesgo de alucinación o de alteración no deseada en nombres propios, números y códigos, a pesar de las restricciones de entrenamiento; se recomienda validación posterior en dominios críticos.
- No está diseñado para reescritura, parafraseo, resumen ni generación libre de texto; su uso fuera de la corrección puede producir resultados no fiables.
- Los benchmarks publicados son internos y privados, por lo que no son reproducibles de forma independiente.
- No se documentan sesgos específicos del modelo en la información disponible.
- Algunas frases fijas de documentos vietnamitas requieren reglas de post-procesamiento opcionales que el model card menciona pero no detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/protonx-models/protonx-legal-tc-v1.4
- Modelo predecesor v1.3.1: https://huggingface.co/protonx-models/protonx-legal-tc
- Modelo base: https://huggingface.co/nbdaaa/t5-small-vietnamese
- Web de ProtonX: https://protonx.co
- Cuaderno Colab: https://colab.research.google.com/drive/1dKQl6ht7qHKvJhdqR4z4WvNJQALcnVFj?usp=sharing
- Discord: https://discord.gg/WaHT2Gdgg7
- Dataset vi-spelling-correction: https://huggingface.co/datasets/coung21/vi-spelling-correction
