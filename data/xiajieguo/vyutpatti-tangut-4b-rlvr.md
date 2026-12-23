# XiajieGuo/vyutpatti-tangut-4b-rlvr

## Resumen

Vyutpatti-Tangut-4B-RLVR es la cuarta etapa de una familia de modelos especializados en linguistica historica del tangut (xixia), una lengua moribunda del siglo XI-XIV documentada en escritura logografica propia. Lo desarrolla XiajieGuo como fine-tuning del modelo base Qwen/Qwen3-4B, pasando por un continual pretraining nativo de tangut (etapa 2) y un SFT multi-tarea (etapa 3) antes de llegar a esta etapa 4 de aprendizaje por refuerzo con recompensas verificables filologicas (RLVR / GRPO).

El modelo resuelve un problema concreto: los LLM generalistas tienen un rendimiento practicamente nulo sobre tangut (1,98 % de media macro en el benchmark propio Tangut-Bench), mientras que esta variante alcanza un 43,57 % de media macro en cinco tareas filologicas, incluyendo traduccion paralela de textos budistas (55,68 %) y parsing de dependencias en formato CoNLL-U (24,43 %). La clave tecnica es una ampliacion del vocabulario con 6.176 ideogramas tangut Unicode atomicos, que reduce la tokenizacion de 3,975 a 1,000 tokens por caracter y acelera la inferencia 1,84x.

Con 4.000 millones de parametros, licencia Apache-2.0 y entrenamiento 100 % open-safe (sin monografias ni diccionarios modernos con derechos de autor), es relevante para investigadores en humanidades digitales, filologia comparada y linguistica historica que necesitan un modelo ligero, desplegable en GPU de consumo, para tareas de transliteracion, glossing interlinear y restauracion de manuscritos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con vocabulario extendido |
| Parametros totales | 4.000 millones (aproximado, heredado de Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16 (referencia); MLX 4-bit (~2,5 GB) documentado por el autor |
| Idiomas soportados | txg (tangut), zh (chino), en (ingles), bo (tibetano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato nativo de transformers); conversion a MLX documentada |

Datos adicionales de tokenizer: vocabulario de 157.845 tokens (padded a 157.888), con +6.176 ideogramas tangut Unicode atomicos respecto al Qwen3-4B original.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. Sobre esa base se ejecuta un pipeline de cuatro etapas documentado por el autor: continual pretraining nativo de tangut (7,11 millones de tokens open-safe, etapa 2), SFT de 7 tareas (etapa 3) y, en esta etapa 4, RLVR con GRPO mediante `trl.GRPOTrainer` inicializado desde el checkpoint SFT.

La innovacion principal del entrenamiento RLVR son cuatro verificadores deterministicos en Python puro que generan recompensas sin modelo de recompensa neuronal: alineacion Leipzig 1-a-1, consulta de tabla fonologica GX2024.11, restauracion de huecos `[□]` en manuscritos y validez de arbol sintactico CoNLL-U de raiz unica. El entrenamiento uso 320 prompts verificables balanceados y convergio con `grpo_loss = 0.0003` en 51,1 minutos sobre una A100 de 40 GB.

La higiene de datos es estricta: se excluyen todas las monografias modernas y prosa de diccionarios con derechos de autor, y se entrena exclusivamente con testigos tangut de dominio publico de los siglos XI-XIV (Leilin, Suijin, Ezang 15, Juyongguan 1345 CE, Wenhai, Heart Sutra, Sagara-nagaraja-pariprccha T599) y tablas academicas de licencia abierta (UD_Tangut-MiCA CC-BY-SA, semakosa/tangut-pronunciation-db GX2024.11, indice Wenhai de BabelStone, tinbreaker/tangut-text).

## Capacidades

- Generacion de texto en tangut, chino, ingles y tibetano, con soporte nativo de ideogramas tangut Unicode atomicos.
- Transliteracion y reconstruccion fonologica segun la tabla GX2024.11 y las clases de rima del Wenhai (82,33 % de acierto en Tangut-Bench).
- Traduccion paralela de textos budistas tangut a chino e ingles (55,68 % en Tangut-Bench, 14,2x sobre Qwen3-4B de serie).
- Glossing interlinear en formato Leipzig sin lexico externo (43,05 %).
- Parsing sintactico en formato Universal Dependencies CoNLL-U con arbol de raiz unica (24,43 %).
- Restauracion de huecos `[□]` en manuscritos clasicos danados (12,33 %).
- Modo de razonamiento: el entrenamiento RLVR/GRPO introduce cadenas de razonamiento verificables; la model card menciona etiquetas think propias de Qwen3.
- Soporte de chat template de transformers (`apply_chat_template`) con rol de sistema especializado en filologia tangut.
- Capacidades multilingues limitadas al cuarteto txg/zh/en/bo; no se documenta tool calling ni function calling.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Investigacion filologica asistida: el modelo puede recibir un ideograma tangut y devolver su lectura GX2024.11, clase de rima Wenhai y glosa, acelerando el trabajo de catalogacion de fragmentos en archivos y museos.
- Traduccion de corpus budistas tangut: dado un pasaje en tangut, genera una traduccion paralela a chino o ingles utilizable como primera pasada en proyectos de edicion critica de textos como el Heart Sutra o el Sagara-nagaraja-pariprccha.
- Glossing interlinear automatico: produce anotaciones en formato Leipzig para corpus de linguistica comparada, ahorrando la anotacion manual en proyectos de humanidades digitales.
- Parsing de dependencias para corpus historicos: genera arboles CoNLL-U de raiz unica que pueden integrarse en pipelines de Universal Dependencies para anadir el tangut a estudios tipologicos.
- Restauracion de manuscritos danados: completa huecos `[□]` en transcripciones de rollos y fragmentos, ofreciendo hipotesis de lectura para revision humana.
- Despliegue en portatil para trabajo de campo: la conversion a MLX 4-bit (~2,5 GB) permite ejecutar el modelo en Apple Silicon sin conexion, adecuado para investigadores que consultan textos en archivos sin infraestructura de servidor.
- Docencia universitaria de linguistica historica: el modelo sirve como herramienta interactiva en asignaturas de escritura logografica, con la ventaja de una licencia Apache-2.0 sin restricciones para uso academico y comercial.

## Benchmarks y rendimiento

Evaluacion estandarizada en Tangut-Bench (150 items held-out, A100 40GB):

| Tarea (Tangut-Bench) | Qwen/Qwen3-4B | vyutpatti-tangut-4b-sft | vyutpatti-tangut-4b-rlvr |
|---|---:|---:|---:|
| Fonologia GX2024.11 y Wenhai | 0,00 % | 84,67 % | 82,33 % |
| Traduccion paralela budista (Txg→Zh/En) | 3,92 % | 55,38 % | 55,68 % |
| Glossing Leipzig sin lexico | 0,00 % | 43,05 % | 43,05 % |
| Sintaxis Universal Dependencies (CoNLL-U) | 0,00 % | 24,09 % | 24,43 % |
| Restauracion de huecos `[□]` | 6,00 % | 12,33 % | 12,33 % |
| Media macro de 5 tareas | 1,98 % | 43,90 % (22,2x) | 43,57 % (22,0x) |
| Runtime de inferencia (150 items) | 3.062,7 s | 1.663,6 s (1,84x) | 1.665,8 s (1,84x) |

Nota: la etapa RLVR mejora la traduccion budista (55,68 % frente a 55,38 %) y el parsing UD (24,43 % frente a 24,09 %), pero retrocede ligeramente en fonologia (82,33 % frente a 84,67 %) y en la media macro (43,57 % frente a 43,90 %). El modelo SFT sigue siendo el mejor en fonologia y media macro; el RLVR es el mejor en traduccion budista y sintaxis.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8-9 GB para pesos mas overhead de activaciones, adecuada para GPU de 12-16 GB.
- VRAM estimada en MLX 4-bit: ~2,5 GB, segun la documentacion del autor para Apple Silicon.
- GPU recomendadas: A100 40GB (usada en entrenamiento y evaluacion), H100, RTX 4090, RTX 3090, y GPUs consumer de 12 GB o mas en bfloat16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bfloat16 y en cualquier GPU de 8 GB o mas con cuantizacion 4-bit.
- Opciones de despliegue: transformers (referencia), MLX para Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: el autor reporta 1.665,8 s para 150 items en A100 40GB (aproximadamente 11,1 s por item), frente a 3.062,7 s del Qwen3-4B de serie, gracias a la tokenizacion atomica de ideogramas tangut.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tangut-Bench (macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XiajieGuo/vyutpatti-tangut-4b-rlvr | 4B | no disponible | 43,57 % | Apache-2.0 | Hugging Face |
| XiajieGuo/vyutpatti-tangut-4b-sft | 4B | no disponible | 43,90 % | Apache-2.0 | Hugging Face |
| XiajieGuo/vyutpatti-tangut-4b-base | 4B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4B | no disponible | 1,98 % | Apache-2.0 | Hugging Face |

No se conocen en la informacion proporcionada otros modelos especializados en tangut comparables. Frente al Qwen3-4B de serie, la mejora es de 22x en media macro en Tangut-Bench, a costa de un vocabulario extendido y un pipeline de entrenamiento especifico.

## Limitaciones y advertencias

- Rendimiento absoluto moderado: la media macro de 43,57 % implica que mas de la mitad de las tareas se resuelven incorrectamente; el modelo no es fiable sin revision humana en produccion filologica.
- Parsing sintactico debil: 24,43 % en CoNLL-U, insuficiente para anotacion automatica sin post-edicion.
- Restauracion de huecos muy limitada: 12,33 %, apenas el doble que el Qwen3-4B base (6,00 %).
- Sesgos de dominio: entrenado solo con testigos de dominio publico de los siglos XI-XIV; puede degradarse en textos tangut posteriores o en generos no representados (administrativos, medicos, legales).
- Riesgo de alucinacion: como todo LLM, puede inventar lecturas fonologicas o glosas plausibles pero incorrectas; los verificadores deterministicos solo actuan durante el entrenamiento, no en inferencia.
- Cobertura idiomatica limitada a txg, zh, en y bo; no se garantiza calidad en otros idiomas.
- Longitud de contexto no documentada en la informacion disponible; heredada de Qwen3-4B pero sin confirmacion en la model card.
- Licencia Apache-2.0 permite uso comercial, pero el propio autor etiqueta el modelo como "open-safe" en datos; no se documentan restricciones adicionales de uso.
- Descargas y likes nulos en el momento de la consulta (0/0), lo que indica un modelo muy reciente sin validacion independiente de la comunidad.
- La model card esta redactada en ingles y chino tradicional; la documentacion en castellano no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-rlvr
- Repositorio de codigo, datasets y notebooks: https://github.com/LeonieGUO/vyutpatti-tangut
- Workbench de filologia digital: https://github.com/LeonieGUO/vyutpatti
- Aplicacion web online: https://leonieguo.github.io/vyutpatti/
- Modelo base de la familia (etapa 2): https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-base
- Modelo SFT (etapa 3): https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B
