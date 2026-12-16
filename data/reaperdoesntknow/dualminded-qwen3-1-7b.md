# reaperdoesntknow/DualMinded-Qwen3-1.7B

## Resumen

DualMinded-Qwen3-1.7B es un modelo de lenguaje de 1.700 millones de parametros publicado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) sobre la base de Qwen3-1.7B. Su rasgo diferencial es un bucle cognitivo de tres fases —explorar, examinar y responder— implementado mediante generacion condicionada por rol sobre los mismos pesos, sin parametros adicionales ni enrutamiento. El modelo fue entrenado con destilacion de conocimiento desde Qwen3-30B-A3B (variantes Instruct, Thinking y Coder) y un ajuste supervisado final sobre trazas de razonamiento de Opus 4.6.

El modelo resuelve un problema concreto: incorporar auto-critica adversarial y refinamiento estructural en un modelo de menos de 2.000 millones de parametros, apto para entornos de borde y despliegue con recursos limitados. La ficha tecnica publicada documenta un pipeline de cuatro etapas (destilacion multi-profesor, refinamiento DISC, destilacion topologica y SFT), lo que lo convierte en un caso de estudio sobre tecnicas de destilacion mas que en un modelo generalista de proposito amplio.

Su relevancia actual reside en el interes por modelos pequenos con razonamiento estructurado y por metodologias de destilacion que preservan la estructura de la distribucion del profesor. La licencia Apache 2.0 y la disponibilidad de cuantizaciones GGUF facilitan su evaluacion y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con generacion condicionada por rol en tres fases |
| Parametros totales | 2.031.739.904 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (base Qwen3; max seq length de entrenamiento: 2048) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (GGUF); BF16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-1.7B, un transformer decoder-only denso. Sobre esa base, el autor implementa lo que denomina "DualMinded": un esquema de generacion en el que el modelo alterna entre tres modos cognitivos marcados por etiquetas de rol (exploracion libre, auto-critica adversarial y sintesis final). No hay parametros adicionales ni mecanismos de enrutamiento: los mismos pesos producen comportamientos distintos segun la fase activada en el prompt.

El entrenamiento consta de cuatro etapas documentadas. La primera es destilacion multi-profesor desde Qwen3-30B-A3B en sus variantes Instruct, Thinking y Coder hacia Qwen3-1.7B, con destilacion ponderada por prueba y amplificacion de perdida de 2,25x en tokens de razonamiento. La segunda aplica un refinamiento denominado DISC (Discrepancy Calculus) para detectar y preservar fronteras estructurales en la distribucion del profesor. La tercera es destilacion topologica de flujo continuo desde Qwen3-30B-A3B-Thinking, con ventanas guiadas por topologia, amplificacion de posiciones de salto a 3 sigma y un curriculo de cuatro fases de facil a dificil. La cuarta etapa es un SFT sobre el dataset Opus-4.6-Reasoning-3000x-filtered, donde la columna `thinking` se mapea a la fase de exploracion y la columna `solution` se divide entre las fases de examen y respuesta.

La configuracion de entrenamiento reportada incluye: checkpoint base TKD checkpoint-512, longitud maxima de secuencia 2048, batch size efectivo 16 (2 x 8 de acumulacion), tasa de aprendizaje 5e-6 con decaimiento coseno, 32 pasos de calentamiento, 1024 pasos maximos, precision BF16 y hardware NVIDIA H100. El autor describe tambien un fenomeno denominado "ghost imprinting", atribuido a la destilacion secuencial de multiples profesores, que segun la model card produce capacidades emergentes no presentes en ningun profesor individual. Esta afirmacion no cuenta con validacion independiente en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento extendido mediante un bucle de tres fases (exploracion, auto-critica, sintesis).
- Auto-critica adversarial y deteccion de errores dentro del propio proceso de razonamiento.
- Razonamiento matematico y derivaciones formales, con enfasis en la preservacion de estructura de pruebas.
- Generacion de codigo, heredada de la destilacion desde Qwen3-30B-A3B-Coder.
- Escritura de contenido largo, con influencia del dataset LongWriter-6k presente en los metadatos.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de vision, audio ni modo thinking nativo de Qwen3 (el bucle de tres fases lo sustituye).

## Casos de uso

- Razonamiento matematico asistido en entornos educativos: el modelo puede generar derivaciones paso a paso y someterlas a una fase de auto-critica antes de emitir la respuesta final, lo que reduce errores en problemas de varios pasos y permite mostrar el proceso al estudiante.
- Generacion de codigo en pipelines de desarrollo: la fase de exploracion permite plantear varias aproximaciones y la fase de examen descarta las defectuosas, util en revisiones de codigo automatizadas o generacion de tests unitarios donde la verificacion interna aporta valor.
- Despliegue en dispositivos de borde: con 1.700 millones de parametros y cuantizaciones Q4_K_M, el modelo cabe en GPU de consumo y en equipos con poca memoria, lo que lo hace adecuado para asistentes locales sin conexion.
- Prototipado de agentes de razonamiento multi-paso: el esquema de tres fases puede integrarse en bucles de planificacion donde la auto-critica actua como mecanismo de verificacion intermedia antes de ejecutar acciones.
- Evaluacion de metodologias de destilacion: investigadores interesados en destilacion topologica, discrepancia estructural o destilacion multi-profesor pueden usar el modelo como referencia reproducible con pesos publicos y pipeline documentado.
- Generacion de documentacion tecnica y explicaciones largas: la combinacion de destilacion desde LongWriter-6k y el bucle de refinamiento permite producir textos extensos con estructura interna revisada.
- Analisis de argumentos y deteccion de falacias: la fase de examen adversarial es aplicable a tareas de revision de argumentos, identificacion de premisas debiles o comprobacion de consistencia logica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4 GB de pesos mas overhead de activaciones y cache KV (el repositorio ocupa 4,1 GB).
- VRAM estimada en cuantizacion Q4_K_M: aproximadamente 1,2-1,5 GB, apta para GPU de consumo.
- GPU recomendadas: NVIDIA H100 (usada en entrenamiento); para inferencia, cualquier GPU con al menos 6 GB de VRAM en BF16 o 2-4 GB en cuantizacion Q4.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con cuantizacion Q4_K_M o Q5_K_M.
- Opciones de despliegue: transformers (BF16), llama.cpp y Ollama mediante los GGUF publicados (`ollama run reaperdoesntrun/DualMinded-1.7B`). No se documenta soporte especifico para vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B | 2.031.739.904 | No disponible (entrenamiento a 2048) | Apache 2.0 | Hugging Face, GGUF, Ollama | Bucle de tres fases, destilacion multi-profesor |
| Qwen3-1.7B | 1.700 millones (aprox.) | No disponible en esta ficha | Apache 2.0 | Hugging Face, GGUF, Ollama | Base del modelo; sin bucle de auto-critica |
| DualMind | No disponible | No disponible | Apache 2.0 | Hugging Face | Variante entrenada con LogicInference_OA, orientada a logica formal |
| Qwen3-30B-A3B | 30.000 millones totales (MoE) | No disponible en esta ficha | Apache 2.0 | Hugging Face | Profesor utilizado en la destilacion; mucho mayor tamano |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al estar entrenado principalmente con datos en ingles y trazas de un profesor propietario, es previsible un sesgo hacia el estilo y los dominios de ese profesor.
- Riesgo de alucinacion: presente como en cualquier modelo de este tamano; la fase de auto-critica puede reducir pero no elimina las alucinaciones, y no hay evaluaciones publicadas que cuantifiquen el efecto.
- Limitaciones de contexto: la longitud de contexto nativa no se documenta; el entrenamiento SFT se realizo con secuencias de 2048 tokens, por lo que el rendimiento mas alla de esa longitud no esta garantizado.
- Limitaciones de idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; el modelo base Qwen3 tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para produccion: el modelo depende de etiquetas de rol especificas en el prompt (exploracion, examen, respuesta) para activar su comportamiento diferencial; sin ellas, el rendimiento puede degradarse al de la base. Las afirmaciones sobre "ghost imprinting" y capacidades emergentes no tienen validacion independiente. El autor es un particular o division de investigacion pequena, sin historial publico de soporte a largo plazo.
- El pipeline de entrenamiento se apoya en un marco matematico propio (Discrepancy Calculus) cuya revision por pares no se documenta en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Modelo base DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- Metodologia DualMind: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper de metodologia (DOI): https://doi.org/10.57967/hf/8184
- Paper "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
