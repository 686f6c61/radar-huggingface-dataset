# Sorihon/Calming-Waters-26B-A4B

## Resumen

Calming-Waters-26B-A4B es un modelo de lenguaje multimodal (image-text-to-text) obtenido mediante fusión de pesos con mergekit, publicado por el usuario Sorihon en Hugging Face. No se trata de un entrenamiento desde cero, sino de un merge de tres modelos derivados de la familia Gemma 4 (etiqueta `gemma4` en los metadatos del Hub) con una arquitectura de mezcla de expertos: 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, según indica el sufijo A4B del nombre y el recuento de pesos del repositorio (25.999.063.326 parámetros).

El modelo se construye sobre Sorihon/Incandescent-Sunlight-26B-A4B como base, al que se incorporan Naphula/Erebus-RP-Engine-26B-A4B y Sorihon/Favorite-Picks-26B-A4B mediante el método DARE TIES. El resultado es un modelo orientado a conversación y roleplay, con soporte declarado de entrada de imagen y texto, y compatible con los endpoints de inferencia del Hub.

Su relevancia es limitada pero concreta: es un ejemplo de la práctica habitual en la comunidad de modelos de rol, donde se combinan checkpoints ajustados con distintas densidades de poda (density entre 0,68 y 0,86) para intentar conservar capacidades de los modelos originales mientras se modula el comportamiento estilístico. No hay información pública sobre entrenamiento adicional, evaluación o licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Gemma 4 segun la etiqueta `gemma4` del Hub; detalles de capas y atencion no disponibles |
| Parametros totales | 25.999.063.326 (aproximadamente 26B) |
| Parametros activos | Aproximadamente 4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en bfloat16 y el repositorio ocupa 52,0 GB, lo que permite cuantizacion posterior a GGUF, AWQ o GPTQ con herramientas externas |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado de forma convencional: es el resultado de un merge de pesos con mergekit aplicando el método DARE TIES (paper arXiv:2311.03099). DARE TIES combina dos ideas: la poda aleatoria con reescalado de deltas (DARE), que elimina una fracción de los cambios de cada modelo contribuyente y reescala los restantes para preservar la magnitud, y TIES (Trim, Elect Sign, Merge), que resuelve los conflictos de signo entre deltas antes de promediarlos. La configuración publicada usa `normalize: false` y `dtype: bfloat16`.

Los tres modelos fusionados y sus hiperparámetros son: Sorihon/Incandescent-Sunlight-26B-A4B como base, con density 0,86 y weight 0,76; Sorihon/Favorite-Picks-26B-A4B con density 0,68 y weight 0,68; y Naphula/Erebus-RP-Engine-26B-A4B con density 0,71 y weight 0,62. La densidad más alta del modelo base implica que se conserva una mayor proporción de sus deltas, mientras que los otros dos aportan aproximadamente dos tercios de sus parámetros modificados con pesos menores. No se documenta ningún entrenamiento posterior al merge, ni datos de preentrenamiento, ni fases de RLHF o DPO específicas de este checkpoint; cualquier ajuste de ese tipo procede de los modelos de origen, cuyas fichas no se incluyen en la información disponible.

Al tratarse de un modelo con etiqueta `gemma4` y pipeline `image-text-to-text`, cabe esperar una arquitectura multimodal con codificador de visión, aunque la model card no detalla el número de capas, la dimensión oculta, el mecanismo de atención ni el tokenizador.

## Capacidades

- Generación de texto conversacional en formato multi-turno, orientada a roleplay y personajes según el origen de los modelos fusionados (Erebus-RP-Engine y los checkpoints de Sorihon).
- Procesamiento de imagen y texto como entrada, de acuerdo con el pipeline declarado `image-text-to-text`; no se especifica el tipo de tareas visuales soportadas (descripción, VQA, OCR).
- Razonamiento y generación de código: capacidad heredada de la familia base Gemma 4, no verificada en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declara lista de idiomas.
- Modo de pensamiento con etiquetas think: no disponible.
- Compatibilidad con endpoints de inferencia del Hub (`endpoints_compatible` en los tags).

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está construido a partir de checkpoints especializados en RP (Erebus-RP-Engine), por lo que su uso principal es la generación de diálogo de personaje con consistencia de estilo en conversaciones multi-turno. La ventana de contexto no está documentada, así que la longitud de las sesiones debe validarse empíricamente.
- Asistente conversacional con entrada de imagen: al declarar el pipeline image-text-to-text, puede emplearse para responder preguntas sobre imágenes adjuntas en un chat, siempre que se confirme el soporte real de visión en pruebas propias.
- Generación creativa y escritura asistida: ficción, guiones y descripciones de escena, aprovechando el sesgo estilístico de los modelos fusionados.
- Prototipado de chatbots de personaje en entornos de investigación: su tamaño activo reducido (aproximadamente 4B) permite iterar con coste de inferencia menor que un modelo denso de 26B, útil para experimentar con prompts de sistema y temperaturas.
- Evaluación de técnicas de merge: el checkpoint sirve como caso de estudio reproducible de DARE TIES con densidades y pesos documentados, útil para investigar cómo afectan los hiperparámetros de fusión al comportamiento conversacional.
- Despliegue experimental en endpoints del Hub: la etiqueta `endpoints_compatible` permite probar el modelo mediante la infraestructura de inferencia de Hugging Face sin montar hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 52 GB solo para pesos, más overhead de activaciones y caché KV; no cabe en GPUs de consumo de 24 GB sin cuantización.
- En cuantización de 8 bits: aproximadamente 26-28 GB de pesos, viable en una A100 40 GB o H100 80 GB; en GPUs de consumo requiere reparto entre varias tarjetas.
- En cuantización de 4 bits: aproximadamente 13-15 GB de pesos, lo que permite ejecución en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen para contexto moderado.
- GPUs recomendadas para producción: A100 40/80 GB, H100 80 GB o L40S para bfloat16; para cuantizado, RTX 4090, RTX 3090 o A6000.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir en bfloat16 si la arquitectura MoE de Gemma 4 está soportada por esas herramientas; llama.cpp u Ollama para versiones GGUF cuantizadas, previa conversión. No hay confirmación de soporte en ninguna de estas herramientas en la información disponible.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con aproximadamente 4B activos, el coste por token debería acercarse al de un modelo denso de ese tamaño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sorihon/Calming-Waters-26B-A4B | 26B totales, ~4B activos (MoE) | No disponible | No disponible | Merge DARE TIES de tres checkpoints Gemma 4 orientados a RP |
| Sorihon/Incandescent-Sunlight-26B-A4B | 26B (MoE, segun nombre) | No disponible | No disponible | Modelo base del merge |
| Naphula/Erebus-RP-Engine-26B-A4B | 26B (MoE, segun nombre) | No disponible | No disponible | Checkpoint de RP fusionado con density 0,71 |
| Sorihon/Favorite-Picks-26B-A4B | 26B (MoE, segun nombre) | No disponible | No disponible | Checkpoint fusionado con density 0,68 |

No se dispone de datos de benchmarks ni de fichas completas de los modelos de origen en la información proporcionada, por lo que la comparación se limita a parámetros y relación genealógica.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita no se puede asumir permiso de uso comercial; debe consultarse la licencia de la familia base Gemma 4 y de los tres checkpoints de origen antes de cualquier despliegue productivo.
- Modelo de rol sin evaluación: al ser un merge orientado a roleplay, es probable que su rendimiento en tareas factuales, matemáticas o código sea inferior al de un modelo instructivo general del mismo tamaño; no hay benchmarks que lo confirmen.
- Riesgo de alucinación: los merges de checkpoints de RP no incluyen fases de alineación específicas para veracidad, por lo que la probabilidad de afirmaciones inventadas en contextos factuales es alta.
- Sesgos: no hay documentación sobre sesgos de género, idioma o contenido; los modelos de roleplay suelen reproducir estereotipos presentes en datos de ficción.
- Idioma: no se declara lista de idiomas soportados; el comportamiento en castellano no está verificado.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar sesiones largas o tareas de recuperación documental.
- Metadatos incompletos: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin discusión ni evaluaciones de la comunidad; se recomienda validar el modelo con pruebas propias antes de integrarlo.
- Compatibilidad de herramientas: no se confirma soporte en vLLM, llama.cpp ni Ollama para esta arquitectura MoE concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sorihon/Calming-Waters-26B-A4B
- Modelo base: https://huggingface.co/Sorihon/Incandescent-Sunlight-26B-A4B
- Modelo fusionado: https://huggingface.co/Sorihon/Favorite-Picks-26B-A4B
- Modelo fusionado: https://huggingface.co/Naphula/Erebus-RP-Engine-26B-A4B
- mergekit (repositorio): https://github.com/cg123/mergekit
- Paper DARE TIES: https://arxiv.org/abs/2311.03099
