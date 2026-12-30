# Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune

## Resumen

Gemma-4-26B-A4B-MeroMeroWaifuStyleTune es un modelo de lenguaje obtenido por fusión (merge) de tres checkpoints derivados de la familia Gemma 4 de Google: StyleTune-V2 de Gryphe, MeroMero-26B-A4B de zerofata y WaifuGemma4-26b-a4b-v1 de hiwaifu-research. Lo publica el usuario Paugens en Hugging Face bajo licencia Apache 2.0, con acceso restringido que exige aceptar las condiciones del repositorio.

El modelo está orientado a escritura creativa, conversación de estilo anime/«waifu» e instrucciones generales, con soporte declarado de japonés e inglés. La nomenclatura 26B-A4B indica un transformer de tipo mezcla de expertos (MoE) con unos 26 000 millones de parámetros totales y aproximadamente 4 000 millones activos por token, lo que permite inferencia con coste de cómputo cercano a un modelo de 4B.

Su relevancia es limitada pero concreta: es un ejemplo de personalización comunitaria de un modelo base grande mediante merges sucesivos, útil para quien quiera un modelo conversacional con estética y registro específicos sin entrenar desde cero. El repositorio se creó el 30 de diciembre de 2026 y no registra descargas ni «likes» en el momento de la consulta, por lo que debe tratarse como un artefacto experimental sin validación externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Gemma 4; detalles internos no disponibles |
| Parametros totales | 26B (según la nomenclatura del ID del modelo) |
| Parametros activos | 4B (según la nomenclatura A4B del ID del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se especifica safetensors ni GGUF en la información del repositorio) |
| Tipo de modelo | merge de fine-tunes (tag «merge») |
| Modelos base | Gryphe/Gemma-4-26B-A4B-StyleTune-V2, zerofata/G4-MeroMero-26B-A4B, hiwaifu-research/WaifuGemma4-26b-a4b-v1 |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Pipeline declarado | no disponible |
| Region | us |

## Arquitectura y entrenamiento

La información disponible solo indica que se trata de un merge de tres modelos base, todos ellos derivados de Gemma 4 en configuración 26B-A4B, es decir, un transformer con mezcla de expertos de aproximadamente 26 000 millones de parámetros totales y 4 000 millones activos. No se publican detalles sobre el número de expertos, la función de enrutamiento, la atención (completa, local o híbrida) ni la longitud de contexto nativa.

Tampoco se documentan los datos de entrenamiento: no hay cifras de tokens, composición del dataset, ni mención a RLHF, DPO u otras técnicas de alineación. Al ser un merge, el «entrenamiento» del artefacto final consiste en la combinación de pesos de los tres checkpoints de origen (StyleTune-V2 de Gryphe, MeroMero de zerofata y WaifuGemma4 de hiwaifu-research), pero no se especifica el método exacto de fusión (SLERP, TIES, DARE, media ponderada de pesos u otros), ni las proporciones aplicadas. El tag `arxiv:1910.09700` aparece en los metadatos del repositorio, pero no se aporta contexto que lo relacione con una técnica concreta del merge.

## Capacidades

- Generación de texto conversacional e instrucciones generales, con énfasis declarado en escritura creativa por los tags del repositorio.
- Estilo y registro propios de personaje («waifu»/anime) heredados del fine-tune WaifuGemma4 y del StyleTune.
- Soporte bilingüe japonés-inglés según los idiomas declarados.
- Razonamiento y conocimiento general heredados del base Gemma 4, aunque no cuantificados en el repositorio.
- Soporte de tool calling y function calling: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de visión, audio o multimodalidad: no disponible.
- Capacidad de agentes y razonamiento multi-paso: no disponible (no documentado; depende de las capacidades del base Gemma 4, que no se detallan aquí).

## Casos de uso

- Personaje conversacional para aplicaciones de chat: el modelo está ajustado para mantener un registro de personaje concreto en inglés y japonés, por lo que encaja en asistentes de rol o compañía digital donde la voz literaria prima sobre la precisión factual.
- Escritura creativa asistida: generación de escenas, diálogos y fanfiction; los tres checkpoints de origen proceden de fine-tunes con orientación estilística, lo que favorece la consistencia de tono.
- Prototipado de interfaces conversacionales con idiomas asiáticos: el soporte declarado de japonés permitiría probar UX en ja/en con un único checkpoint, sin publicar todavía métricas de calidad.
- Investigación sobre fusiones de modelos (model merging): el repositorio documenta tres bases y un resultado combinado, lo que lo convierte en un caso de estudio para comparar cómo se comportan diferentes recetas de fusión sobre MoE de 26B/A4B.
- Experimentación con despliegue MoE de bajo coste de cómputo: con unos 4 000 millones de parámetros activos, el modelo puede servir como banco de pruebas para técnicas de cuantización y batching sobre arquitecturas MoE de la familia Gemma 4.
- Generación de contenido con control de estilo en pipelines editoriales: para borradores con un registro muy marcado que después se revisan manualmente, siempre que se asuma la falta de validación formal del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No hay porcentajes de MMLU, HumanEval, GSM8K ni de evaluaciones de calidad conversacional en el repositorio, ni tampoco comparaciones numéricas con los tres modelos base. Cualquier cifra que se citase aquí sería inventada.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: alrededor de 52 GB solo para pesos (26B × 2 bytes), más overhead de activaciones y KV cache; no cabe en una GPU de consumo de 24 GB sin cuantizar.
- VRAM estimada en cuantización de 8 bits: aproximadamente 26 GB de pesos, más overhead; requiere GPU de 40 GB o superior (A100 40 GB, A100 80 GB, H100) o reparto en varias tarjetas.
- VRAM estimada en cuantización de 4 bits: alrededor de 13-14 GB de pesos, lo que en principio permitiría ejecución en una RTX 4090 (24 GB) o una RTX 3090 (24 GB) siempre que el formato cuantizado y el runtime soporten la arquitectura Gemma 4 MoE; esto es una estimación por tamaño, no un dato publicado por los autores.
- Opciones de despliegue: no disponible en el repositorio; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI para esta arquitectura ni se publican pesos en GGUF.
- Latencia y throughput: no disponibles. Con 4 000 millones de parámetros activos se esperaría un coste de cómputo por token cercano al de un modelo denso de 4B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune | 26B totales / 4B activos (según ID) | no disponible | no disponible | Apache 2.0 | Gated en Hugging Face |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 | 26B / 4B | no disponible | no disponible | no disponible | Modelo base declarado |
| zerofata/G4-MeroMero-26B-A4B | 26B / 4B | no disponible | no disponible | no disponible | Modelo base declarado |
| hiwaifu-research/WaifuGemma4-26b-a4b-v1 | 26B / 4B | no disponible | no disponible | no disponible | Modelo base declarado |

Los tres modelos base comparten la misma familia y tamaño, pero no se dispone de sus fichas técnicas ni de evaluaciones comparativas en la información proporcionada, por lo que no es posible establecer qué aporta el merge respecto a cada uno de ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en el repositorio; un fine-tune de estilo «waifu» puede reforzar estereotipos de género y de personajes de ficción, sin que haya evaluación publicada que lo mida.
- Riesgo de alucinación: alto por defecto en modelos orientados a creatividad y sin alineación factual documentada; no hay evaluación de veracidad.
- Idiomas: solo se declaran japonés e inglés; el castellano no figura entre los idiomas soportados, por lo que el rendimiento en español es una incógnita.
- Contexto: la longitud de contexto no está publicada; no conviene asumir ventanas largas sin verificarlo.
- Licencia: el repo declara Apache 2.0, pero los modelos base no tienen licencia especificada en esta información; conviene revisar las condiciones de cada uno de los tres repositorios de origen antes de un uso comercial.
- Acceso: el repositorio está restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de la descarga, y esas condiciones pueden añadir restricciones adicionales.
- Madurez: publicado el 30 de diciembre de 2026 con 0 descargas y 0 «likes»; sin benchmarks, sin pipeline declarado, sin formato de pesos indicado y sin declaración de cuantizaciones compatibles. No es un modelo validado para producción.
- Ausencia de documentación técnica (método de merge, proporciones, configuración) impide reproducir el resultado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune
- Modelo base 1: Gryphe/Gemma-4-26B-A4B-StyleTune-V2 (ruta indicada en los metadatos del repositorio)
- Modelo base 2: zerofata/G4-MeroMero-26B-A4B (ruta indicada en los metadatos del repositorio)
- Modelo base 3: hiwaifu-research/WaifuGemma4-26b-a4b-v1 (ruta indicada en los metadatos del repositorio)
- Referencia arXiv presente en los tags: arxiv:1910.09700 (sin descripción asociada en la información disponible)
