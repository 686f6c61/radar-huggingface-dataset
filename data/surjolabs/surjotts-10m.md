# SurjoLabs/SurjoTTS-10M

## Resumen

SurjoTTS-10M es un modelo de síntesis de voz (text-to-speech) publicado por SurjoLabs en Hugging Face con acceso restringido (gated), lo que obliga a aceptar condiciones antes de descargar los pesos. El modelo combina extracción de características con *flow matching* y adaptación de voz, según las etiquetas declaradas en el repositorio, lo que apunta a un enfoque generativo basado en modelos de flujo continuo en lugar de los habituales modelos autorregresivos de tokens acústicos o los modelos GAN clásicos.

El tamaño declarado es modesto: los metadatos del Hub indican 10.287.446 parámetros totales (aproximadamente 10,3 millones), muy por debajo de los sistemas TTS neuronales de producción habituales, que suelen moverse en el rango de decenas a cientos de millones. Está etiquetado como monolingüe en inglés y con *pipeline* de tipo text-to-speech, librería `transformers` y pesos en `safetensors`, aunque incluye código personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code`.

Su relevancia es acotada pero identificable: se trata de una publicación muy reciente (creada el 20 de diciembre de 2026 y actualizada el 28 de diciembre de 2026), con 34 descargas y 0 *likes*, sin *model card* pública plenamente documentada en la información disponible. Resulta interesante como ejemplo de TTS compacto con flow matching, pero la ausencia de licencia, de benchmarks y de documentación de entrenamiento limita seriamente su evaluación objetiva para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con flow matching y adaptación de voz (según etiquetas del Hub); sin detalle arquitectónico en la información disponible |
| Parámetros totales | 10.287.446 (10,3 M) |
| Parámetros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (con código personalizado en la librería transformers) |
| Pipeline | text-to-speech / feature-extraction |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Tamaño del repositorio | 27,4 GB |
| Descargas / likes | 34 / 0 |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican `surjo_tts`, `flow-matching`, `voice-adaptation`, `feature-extraction` y `custom_code`. Esto sugiere una arquitectura que codifica texto y referencia de voz en representaciones intermedias y genera audio mediante flow matching (modelos de flujo continuo de tipo *velocity field*), con un componente específico de adaptación de voz que permitiría condicionar el timbre a partir de una muestra o embedding de hablante. Al no existir una *model card* detallada, no es posible determinar el número de capas, dimensiones ocultas, tipo de codificación acústica, ni si el vocoder está integrado o se delega a un módulo externo.

No hay información disponible sobre el número de tokens de entrenamiento, la composición o procedencia del dataset, si se aplicó *fine-tuning* con preferencias (RLHF/DPO) o sobre la duración total de audio utilizada. Tampoco se documentan innovaciones técnicas verificables más allá de las etiquetas mencionadas. Cualquier afirmación sobre calidad de audio, naturalidad o fidelidad de clonación requeriría evaluar demostraciones que la información disponible no aporta.

## Capacidades

- Síntesis de voz en inglés (pipeline text-to-speech): conversión de texto a audio.
- Extracción de características (etiqueta `feature-extraction`), presumiblemente embeddings de hablante o representaciones intermedias para condicionamiento.
- Adaptación de voz (etiqueta `voice-adaptation`): el nombre apunta a capacidades de estilización o adaptación de timbre, aunque su alcance exacto no está documentado.
- Generación mediante flow matching, un esquema de muestreo iterativo por integración del campo de velocidad.
- Carga con `transformers` y código personalizado (requiere `trust_remote_code=True`).
- Capacidades de *tool calling*, agentes, razonamiento multi-paso, visión o audio de entrada: no disponibles; el modelo es un sistema TTS y no se le atribuyen otras funciones.

## Casos de uso

- Síntesis de voz para lectura de contenidos: dado su tamaño (10,3 M de parámetros) y su naturaleza de TTS, permitiría generar narraciones en inglés para artículos, noticias o documentación técnica con huella de memoria reducida, siempre que la calidad verificada lo permita.
- Prototipado de interfaces de voz en aplicaciones web o móviles: integrable en el ecosistema `transformers` y desplegable en hardware modesto, útil para pruebas de concepto de asistentes conversacionales en inglés.
- Generación de audios de prueba en pipelines de accesibilidad: conversión de texto a voz para validar flujos de accesibilidad en aplicaciones internas antes de adoptar un proveedor comercial.
- Investigación sobre flow matching en audio: el repositorio etiqueta explícitamente `flow-matching`, por lo que puede servir como referencia académica para comparar muestreadores y calidad en modelos de flujo con muy pocos parámetros.
- Experimentos de adaptación de voz: la etiqueta `voice-adaptation` permite plantear escenarios de investigación sobre condicionamiento de hablante con pocos datos de referencia.
- Evaluación de despliegue con acceso controlado: el estado *gated* lo hace útil en entornos donde se exige control de trazabilidad sobre las copias descargadas y el uso aceptado, como laboratorios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MOS (Mean Opinion Score), WER, similitud de hablante, RTF ni comparaciones con otros sistemas TTS en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 10,3 M de parámetros el peso en precisión completa (FP32) rondaría los 40 MB, pero el repositorio ocupa 27,4 GB, lo que indica que el tamaño total incluye artefactos adicionales (posiblemente codificadores, vocoders, checkpoints intermedios o dependencias) y no es posible estimar VRAM real sin conocer su composición.
- GPU recomendadas: no disponible; un modelo de 10,3 M de parámetros en FP32 o FP16 debería ejecutarse en cualquier GPU moderna de gama baja o incluso en CPU, pero la dependencia de código personalizado y artefactos no documentados impide garantizarlo.
- Cabe en GPU de consumo: previsiblemente sí, por el tamaño de parámetros, aunque no está verificado ni documentado qué módulos adicionales requiere en ejecución.
- Opciones de despliegue: compatible con `transformers` (requiere `trust_remote_code=True`). No se documenta soporte de vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurjoTTS-10M | 10,3 M | No disponible | Sin benchmarks publicados | No disponible | Gated, Hugging Face |
| Alternativas de TTS neuronal de propósito general | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables concretos de flow matching TTS con los que realizar una comparación cuantitativa fiable. Cualquier listado de alternativas (por ejemplo, familia VITS, Bark, XTTS, Piper) requeriría datos no presentes en esta búsqueda y no se incluye para evitar afirmaciones no verificadas.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica permiso de uso comercial, redistribución ni atribución; en producción esto bloquea su adopción hasta que el autor publique términos legales claros.
- Acceso restringido (gated): el uso requiere aceptar condiciones en Hugging Face, lo que puede imponer restricciones adicionales no reflejadas en etiquetas de licencia.
- Idiomas: únicamente inglés; no hay evidencia de soporte multilingüe ni de adaptación a otros idiomas.
- Sin model card completa: no se documentan el dataset de entrenamiento, las métricas ni las condiciones recomendadas de uso, por lo que el riesgo de alucinación acústica (artefactos, pronunciación incorrecta, inestabilidad en textos largos) no puede cuantificarse.
- Código personalizado (`custom_code`): obliga a ejecutar código del autor con `trust_remote_code=True`, con el consiguiente riesgo de seguridad y de reproducibilidad.
- Repositorio de 27,4 GB frente a 10,3 M de parámetros: la composición del repositorio no está detallada y el espacio de almacenamiento necesario es desproporcionado respecto al tamaño del modelo.
- Riesgo de sesgos: procedentes del corpus de audio de entrenamiento (acento, género, edad, calidad de grabación), no auditados en la información disponible.
- Reutilización de voz: funciones de adaptación de voz implican riesgos legales y éticos de clonación sin consentimiento; deben aplicarse controles en cualquier despliegue.
- Bajo uso observado (34 descargas, 0 likes): no existe evidencia externa de estabilidad ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SurjoLabs/SurjoTTS-10M
