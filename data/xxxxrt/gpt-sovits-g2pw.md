# XXXXRT/GPT-SoVITS-G2PW

## Resumen

GPT-SoVITS-G2PW es un componente de pronunciación para mandarín publicado por el usuario XXXXRT, consistente en una conversión a PyTorch del modelo g2pW (grapheme-to-phoneme) orientada a resolver la polifonía de caracteres chinos: es decir, seleccionar la pronunciación correcta de caracteres que tienen varias lecturas posibles según el contexto. El repositorio incluye el tokenizador, las tablas de pronunciación y un checkpoint en formato safetensors, con un total de 158.784.485 parámetros y un tamaño de repositorio de 0,3 GB.

No es un modelo generativo de texto ni un TTS completo, sino una pieza de frontend lingüístico que se integra en el pipeline de GPT-SoVITS dentro de SGLang-Omni. Su relevancia radica en que elimina la dependencia del runtime ONNX que utilizaba la implementación original de g2pW, facilitando el despliegue en el servidor de inferencia `sgl-omni serve`. Está publicado con licencia Apache 2.0 y se distribuye como componente compartido de las variantes v2Pro, v2ProPlus, v5turbo y v5dev del ecosistema GPT-SoVITS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (modelo g2pW de etiquetado de pronunciación, según tags del Hub) |
| Parametros totales | 158.784.485 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a mandarín según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una conversión a PyTorch del g2pW original (G2PWModel-v2), un modelo basado en BERT cuyo propósito es la desambiguación de pronunciaciones de caracteres polifónicos del chino mandarín. La conversión reproduce el layout de inferencia de SGLang-Omni y se acompaña del tokenizador y las tablas de pronunciación necesarias para el frontend, de modo que el pipeline no requiera un runtime ONNX.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card únicamente documenta el origen de los artefactos (G2PWModel-v2.zip y el fichero PyTorch de la conversión) junto con sus hashes SHA-256 y el listado de digests en `SHA256SUMS`.

## Capacidades

- Selección de pronunciación para caracteres polifónicos del chino mandarín (grapheme-to-phoneme).
- Integración como frontend lingüístico en el pipeline GPT-SoVITS de SGLang-Omni.
- Ejecución sin runtime ONNX, al estar convertido a PyTorch y safetensors.
- Inclusión de tokenizador y tablas de pronunciación en el propio repositorio.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente.
- No se documentan capacidades multilingües más allá del mandarín.

## Casos de uso

- Síntesis de voz en mandarín con GPT-SoVITS: el modelo resuelve la lectura correcta de caracteres polifónicos antes de la conversión a fonemas, evitando errores de pronunciación en el audio generado.
- Despliegue con SGLang-Omni: se carga automáticamente al pasar un repositorio de entrada completo a `sgl-omni serve --model-path`, ya que el loader mapea los ficheros a `g2pw/` en el checkpoint local.
- Pipelines de TTS sin ONNX: equipos que quieran eliminar dependencias de ONNX Runtime en producción pueden sustituir el frontend original por esta conversión PyTorch.
- Normalización lingüística previa a la síntesis: uso como paso intermedio para generar transcripciones fonéticas correctas en sistemas de lectura de texto en voz alta.
- Evaluación de calidad de pronunciación: sirve como referencia para comparar la desambiguación de polifonía frente a otras implementaciones de g2pW.
- Integración en servicios de voz para atención al cliente en mandarín: al reducir errores de lectura de nombres propios y términos con caracteres polifónicos, mejora la inteligibilidad percibida del TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 158,8 M de parámetros en safetensors, el checkpoint en precisión completa ocuparía del orden de 0,6 GB, aunque no se confirma el tipo de dato almacenado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de parámetros sería viable en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: SGLang-Omni (`sgl-omni serve --model-path`) como vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-SoVITS-G2PW (este) | 158.784.485 | no disponible | G2P / desambiguación de polifonía en mandarín | apache-2.0 | Hugging Face |
| g2pW original (G2PWModel-v2) | no disponible | no disponible | G2P / desambiguación de polifonía en mandarín | no disponible en la información | Hugging Face (YC-Chen/g2pW) |
| GPT-SoVITS v2Pro / v2ProPlus / v5turbo / v5dev | no disponible | no disponible | Pipelines TTS completos que consumen este componente | no disponible | Hugging Face (XXXXRT) |

## Limitaciones y advertencias

- Es un componente auxiliar de pronunciación, no un modelo de propósito general: no genera texto ni audio por sí solo.
- La model card no documenta sesgos, tasas de error ni cobertura léxica; el riesgo de desambiguación incorrecta en caracteres polifónicos poco frecuentes no está cuantificado.
- No se especifican idiomas soportados en los metadatos del Hub; la documentación lo orienta exclusivamente al mandarín.
- La licencia Apache 2.0 del repositorio convive con las licencias de las fuentes originales (G2PWModel-v2 y el fichero PyTorch de conversión), cuyos términos se conservan en los ficheros de licencia adjuntos; conviene revisarlos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día: no hay evidencia de uso en producción ni validación comunitaria.
- Depende de un commit fijado por el repositorio de entrada en SGLang-Omni; cambios en ese pin pueden afectar a la carga.
- No se dispone de datos de latencia, throughput ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/XXXXRT/GPT-SoVITS-G2PW
- Repositorio g2pW original: https://github.com/GitYCC/g2pW
- G2PWModel-v2.zip (fuente): https://huggingface.co/YC-Chen/g2pW/blob/fb4784f7dce8466a53dd4f3552f5a4c5b657b90c/G2PWModel-v2.zip
- SGLang-Omni (PR de integración): https://github.com/sgl-project/sglang-omni/pull/5263
- GPT-SoVITS v2Pro: https://huggingface.co/XXXXRT/GPT-SoVITS-v2Pro
- GPT-SoVITS v2ProPlus: https://huggingface.co/XXXXRT/GPT-SoVITS-v2ProPlus
- GPT-SoVITS v5turbo: https://huggingface.co/XXXXRT/GPT-SoVITS-v5turbo
- GPT-SoVITS v5dev: https://huggingface.co/XXXXRT/GPT-SoVITS-v5dev
- Digests de ficheros: ./SHA256SUMS (incluido en el repositorio)
