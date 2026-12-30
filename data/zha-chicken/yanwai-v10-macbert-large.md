# zha-chicken/yanwai-v10-macbert-large

## Resumen

Yanwai v10 MacBERT-Large es un modelo de clasificación de texto en chino desarrollado por el usuario zha-chicken, orientado a la detección de pragmática y hostilidad en conversaciones. Se construye mediante fine-tuning de `hfl/chinese-macbert-large` (24 capas, dimensión oculta 1024) y predice de forma conjunta cuatro dimensiones desacopladas: emoción subyacente en 7 clases, sarcasmo, hostilidad implícita y hostilidad superficial. El objetivo es la moderación en tiempo real de mensajería instantánea y la protección de comunidades infantiles y juveniles, incluidos dispositivos como relojes inteligentes.

Con 347,7 millones de parámetros, el modelo incorpora mecanismos específicos para el chino: un codificador fonético bidireccional que cubre confusiones de homófonos (`z↔zh`, `c↔ch`, `s↔sh`, `n↔l`, entre otras) y una modulación FiLM condicionada por contexto (`feature_version=11`) que reduce falsos positivos en expresiones benignas con carga léxica sensible. El autor reporta el mejor resultado histórico de su familia en el conjunto `COLD test` de Tsinghua (AUC superficial de 0,8223 en modo zero-shot).

La relevancia actual radica en que combina un tamaño manejable para despliegue en CPU/ONNX con un enfoque sin reglas regex de hostilidad y sin fugas de datos de test. La licencia de los pesos es CC BY-NC 4.0, lo que restringe el uso comercial; el autor recomienda sus versiones posteriores (v11+, santa, nextgen, v16) para despliegues con licencia Apache-2.0 o MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MacBERT-Large, 24 capas, dimensión oculta 1024) con cabeceras de clasificación múltiple y modulación FiLM condicionada por contexto |
| Parámetros totales | 347,7 M (metadatos del Hub: 350.179.452) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ONNX INT8 (sin pérdida reportada, 4 hilos en CPU); otras no disponibles |
| Idiomas soportados | Chino (zh) |
| Licencia | CC BY-NC 4.0 (pesos); código y SDK bajo Apache-2.0 |
| Formato de pesos | safetensors; exportación ONNX disponible |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-macbert-large`, un encoder BERT de 24 capas con dimensión oculta 1024, y añade varias cabeceras para predecir simultáneamente emoción subyacente (7 clases: neutral, joy, sadness, anger, fear, disgust, surprise), sarcasmo, hostilidad implícita y hostilidad superficial. La innovación principal es la modulación FiLM condicionada por contexto (`feature_version=11`), que ajusta las representaciones según el contexto conversacional para separar, por ejemplo, una pregunta presuntuosa de una muestra sincera de preocupación o un insulto real de un diminutivo afectuoso.

Para la hostilidad superficial incorpora un codificador de secuencia fonética del mandarín con búferes de búsqueda embebidos directamente en el archivo `model.safetensors`, lo que evita dependencias externas como `pypinyin` en inferencia. Este codificador cubre confusiones fonéticas (`z↔zh`, `c↔ch`, `s↔sh`, `n↔l`, `f↔h`, `r→l`, `u↔v`) y se entrenó con destilación entre vistas (Clean-to-Cloaked Cross-View KD) para detectar ofuscaciones con emojis, homófonos o glifos partidos. El autor indica que el modelo opera en cinco contextos (`standalone`, `social`, `dialogue`, `weibo-irony`, `event`) y que no emplea reglas regex de hostilidad. No se dispone de información sobre el volumen total de tokens de entrenamiento, la composición exacta del dataset ni la aplicación de RLHF o DPO en la información proporcionada.

## Capacidades

- Clasificación conjunta de cuatro dimensiones pragmáticas: emoción subyacente (7 clases), sarcasmo/ironía, hostilidad implícita y hostilidad superficial.
- Detección de sarcasmo sensible al contexto en respuestas, hilos sociales, ironía de internet en chino y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con pivote concesivo, preguntas presuntuosas, cumplidos con doble filo, agresividad pasiva, gaslighting/DARVO y exclusión escolar.
- Detección de hostilidad superficial: insultos directos, amenazas, abreviaturas de insultos en ASCII o pinyin (`cnm`, `nmsl`, `sb`), homófonos, emojis y glifos partidos.
- Distinción entre insultos y diminutivos afectuosos (`小笨蛋` como insulto frente a apelativo cariñoso).
- Inferencia en local y en navegador vía demo WASM con cero bytes subidos.
- Exportación a ONNX con cuantización INT8 para CPU.
- No se menciona soporte de tool calling, function calling ni capacidad de agentes en la información disponible.

## Casos de uso

- Moderación en tiempo real de mensajería instantánea: el modelo analiza cada mensaje junto al contexto previo (`previous`) y devuelve probabilidades por dimensión, lo que permite filtrar hostilidad implícita y superficial en flujos IM con baja latencia en CPU u ONNX.
- Protección de comunidades infantiles y juveniles: distingue insultos de expresiones afectuosas como diminutivos, lo que reduce falsos positivos en chats escolares y familiares.
- Seguridad en relojes inteligentes y dispositivos de borde: la exportación ONNX INT8 sin pérdida y el tamaño de 347,7 M permiten ejecutarlo en dispositivos con recursos limitados, como el caso de uso de relojes infantiles citado por el autor.
- Análisis de foros y redes sociales (contexto `social` y `weibo-irony`): detección de ironía y agresividad pasiva en hilos de discusión, con evaluación reportada sobre `SCCD social` (38.999 muestras) y `ToxiCloakCN`.
- Detección de acoso ofuscado: identifica insultos escritos con homófonos, emojis o caracteres partidos gracias al codificador fonético, útil en plataformas donde los usuarios evaden filtros léxicos.
- Investigación en pragmática computacional en chino: el modelo produce etiquetas desacopladas (emoción subyacente frente a sarcasmo superficial), lo que facilita estudios sobre intención e implicatura en corpus chinos.
- Soporte a sistemas de tutoría o asistentes educativos: detección de contexto de exclusión escolar o victim blaming en interacciones entre estudiantes.

## Benchmarks y rendimiento

El autor publica resultados en la model card. Todos los benchmarks externos son zero-shot, sin solapamiento con entrenamiento según el script de auditoría citado (`scripts/audit_v6_leakage.py --synth-v10`).

| Benchmark | Resultado |
|---|---|
| Tsinghua `COLD test` (5.323 muestras, zero-shot) | AUC superficial 0,8223 (FPR y anti-bias no disponibles en el fragmento) |
| `Suite H` (22 pares) | 22/22 TP (100 %), ROC AUC 0,996, 14/14 sarcasmo |
| IM 8 escenarios | 8/8 con 0 falsos positivos |
| `replies-v7` | 69/74 (93,2 %) |
| Ejemplos FiLM | Pregunta presuntuosa 0,92 (True); cuidado sincero/autodesprecio 0,02 (False); insulto 0,93 frente a diminutivo 0,02 joy |
| `SCCD social` (38.999) y `ToxiCloakCN` | El fragmento de la model card se corta antes de mostrar las cifras de esta fila |

No se han publicado resultados de benchmarks comparativos completos (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo está orientado a clasificación y no a generación.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,4 GB solo para pesos (347,7 M; el repositorio ocupa 1,4 GB); en FP16 unos 0,7 GB; con ONNX INT8 significativamente menos, aunque no se reporta cifra exacta.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cualquier GPU consumer con 2 GB o más de VRAM debería ejecutar el modelo en FP32/FP16, y cabe en RTX 3060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU consumer: sí, dada la huella de memoria.
- Opciones de despliegue: `transformers` (4.x y 5.x, con `trust_remote_code=True`), exportación ONNX e inferencia WASM en navegador; el autor menciona ONNX INT8 en CPU de 4 hilos como referencia de despliegue en borde. No se mencionan vLLM, llama.cpp ni Ollama (modelo orientado a encoder, no a generación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de cifras de modelos comparables de la misma tarea con las que construir una tabla fiable. Las alternativas que aparecen en la model card son de la propia familia Yanwai, no de terceros:

| Modelo | Relación | Licencia | Notas |
|---|---|---|---|
| yanwai-v10-lite | Variante menor del mismo autor | CC BY-NC 4.0 (no disponible explícito en el fragmento) | Fila truncada en la model card; cifras no disponibles |
| yanwai-v11+ | Versión posterior del mismo autor | Apache-2.0 / MIT (según el autor) | Recomendada para uso comercial limpio |
| yanwai-santa, yanwai-nextgen, yanwai-v16 | Versiones posteriores del mismo autor | Apache-2.0 / MIT (según el autor) | Recomendadas para uso comercial limpio |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0 en los pesos: no permite uso comercial. El autor atribuye la restricción a los datos de origen `ToxiCN`, `CMMA` y `Comment1000`, y recomienda sus versiones v11+ con licencia Apache-2.0 o MIT para producción comercial.
- Solo soporta chino; no se reporta capacidad multilingüe.
- El modelo es de clasificación (encoder), no genera texto; no sirve para tareas generativas ni de razonamiento abierto.
- Riesgo de falso positivo y falso negativo en matices pragmáticos; el autor reporta mitigación mediante FiLM, pero los resultados de los ejemplos son puntuales y no sustituyen una evaluación en el dominio objetivo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; debe revisarse antes de desplegar.
- La model card indica que es una versión "legacy" y que las versiones posteriores son preferibles; conviene verificar si recibirá mantenimiento.
- Al ser un modelo especializado en chino, las confusiones fonéticas y ofuscaciones están calibradas para mandarín; su comportamiento con dialectos o transliteraciones fuera de ese conjunto no está documentado.
- No se han publicado datos de sesgo, latencia ni evaluación en producción independiente en la información disponible; conviene validar en el corpus propio antes de usarlo en sistemas de moderación con consecuencias reales.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10-macbert-large
- Demo pública WASM: https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Colección yanwai-v11+: https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Colección yanwai-santa: https://huggingface.co/collections/zha-chicken/yanwai-santa-14b-distilled-zero-nc-pragmatics-family-6b30961306fc856a2c44a4b8
- Release yanwai-nextgen: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-nextgen
- Release yanwai-v16: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v16
- Modelo base: https://huggingface.co/hfl/chinese-macbert-large
