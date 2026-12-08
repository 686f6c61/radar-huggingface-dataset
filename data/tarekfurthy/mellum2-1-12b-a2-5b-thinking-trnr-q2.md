# tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-Q2

## Resumen

Mellum2.1-12B-A2.5B-Thinking-trnr-Q2 es una cuantización experimental en formato GGUF de 2 bits del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, un transformer de tipo mixture-of-experts (MoE) con 12.155.231.488 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token. La ha publicado el usuario tarekfurthy en Hugging Face bajo licencia Apache 2.0, y su propósito declarado es servir como banco de pruebas de una técnica de cuantización extrema (contenedor Q2_0, tipo GGML 42) combinada con una rotación de pesos registrada por un fork de llama.cpp.

El interés técnico del artefacto es doble: por un lado documenta con detalle el proceso de construcción (340 tensores, GGUF v3, tensores de expertos y router byte a byte idénticos a los shards originales) y, por otro, publica mediciones de perplejidad que demuestran que la ruta de matmul de Q2_0 en llama.cpp está rota o no soportada. El propio autor marca el repositorio con la etiqueta `not-runnable` y un aviso explícito de "DO NOT USE": el fichero carga, pero genera basura (perplejidad 741.531 frente a 17,2394 del gemelo en PyTorch con los mismos pesos).

Por tanto, no es un modelo para producción ni para evaluación de capacidades: es un registro de ingeniería de cuantización que documenta un fallo reproducible y anuncia una reconstrucción con el contenedor estándar Q2_K. La relevancia actual reside en que expone una laguna real en el ecosistema llama.cpp (ningún GGUF publicado de Mellum usa Q2_0) y en que cuantifica el coste de esa laguna con números concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer; cuantización GGUF v3 con 340 tensores |
| Parametros totales | 12.155.231.488 |
| Parametros activos | Aproximadamente 2.500 millones (según el nombre del modelo base, A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits; tensores `gate_up` en Q2_0 (tipo GGML 42), `down_proj` en Q4_0 (ancho 32), más 255 tensores no-expertos copiados del fichero oficial de JetBrains |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como formato del modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un mixture-of-experts de JetBrains con 12.155 millones de parámetros totales y unos 2.500 millones activos, del que esta ficha solo cubre la cuantización. La model card no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la ficha de JetBrains/Mellum2.1-12B-A2.5B-Thinking.

La innovación de este artefacto es puramente de compresión: el autor construye un GGUF v3 de 340 tensores con tipos GGML estándar y añade un tensor `trnr.rot.weight` registrado por un fork de llama.cpp, que aplica una rotación a los pesos antes de cuantizar. Los tensores de expertos, router y rotación son byte a byte idénticos a los shards fuente, y los 255 tensores no-expertos son byte a byte idénticos al fichero oficial de JetBrains. La ganancia de escala fina medida con la rotación es de 1,339x. El problema detectado es que la ruta de matmul de Q2_0 en llama.cpp está rota o no soportada: la desquantización Q2_0 es correcta (`y = ((int)q - 1) * d`, bloque `{ggml_half d; uint8_t qs[16]}`), pero el producto matricial asociado no. El autor lo demuestra cuantizando un Mellum estándar a Q2_0 con `llama-quantize` sin fork ni rotación, obteniendo una perplejidad de 6.559.486, peor que una distribución uniforme aleatoria sobre un vocabulario de 98.000 tokens; con Q2_K en todo el modelo la perplejidad se sitúa en 11-15, un rango razonable. La reconstrucción anunciada sustituye `gate_up` por el contenedor estándar Q2_K (ancho 256, tiles 2304) y mantiene `down_proj` en Q4_0 porque 896 no es divisible entre 256.

## Capacidades

- No evaluables en este artefacto: el autor declara explícitamente "DO NOT USE" y la perplejidad medida (741.531) invalida cualquier uso generativo.
- El modelo base Mellum2.1-12B-A2.5B-Thinking incluye, según su nombre, un modo de razonamiento con etiquetas think; las capacidades concretas deben consultarse en su model card.
- Generación de texto conversacional: la etiqueta `conversational` del repositorio sugiere ese uso previsto para el modelo base, no verificado en esta cuantización.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Auditoría de la ruta Q2_0 en llama.cpp: el artefacto sirve como caso de prueba reproducible para desarrolladores del runtime que quieran implementar o corregir el matmul de Q2_0, con perplejidades de referencia ya publicadas.
- Validación de pipelines de cuantización: ingenieros que construyan cuantizadores GGUF pueden comparar sus tensores contra este fichero, cuyos expertos, router y rotación son byte a byte idénticos a los shards fuente.
- Estudio de técnicas de rotación de pesos: el tensor `trnr.rot.weight` y la ganancia de 1,339x documentada permiten evaluar si la rotación aporta ventaja en otros contenedores de 2 bits.
- Referencia negativa en benchmarks de compresión: útil para calibrar umbrales de perplejidad aceptable, dado que el autor publica valores de Q2_0 (6.559.486), Q2_K (11-15) y del gemelo en PyTorch (17,2394).
- Docencia sobre cuantización extrema: el contraste entre desquantización correcta y matmul roto es un ejemplo didáctico de que la corrección numérica de una etapa no garantiza la del pipeline completo.
- Base para la reconstrucción Q2_K anunciada: quien quiera anticipar el comportamiento del futuro fichero puede partir de las mediciones y del esquema de tiles descritos en la model card.
- No apto para inferencia, fine-tuning, evaluación de calidad ni despliegue en producción.

## Benchmarks y rendimiento

| Metrica | Este artefacto (Q2_0) | Gemelo PyTorch | Mellum estándar a Q2_0 | Mellum estándar a Q2_K | Mellum oficial Q2_K con fork parcheado |
|---|---|---|---|---|---|
| Perplejidad | 741.531 | 17,2394 (1,467x fp16) | 6.559.486 | 11-15 | 11,4474 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de perplejidad proceden de la model card del autor y no son comparables entre filas sin atender al contenedor y al build empleados.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 21,2 GB, aunque el modelo tiene 12.155 millones de parámetros; a 2 bits el peso teórico ronda los 3-4 GB, pero el tamaño del repo incluye múltiples ficheros y metadatos. No disponible un desglose por fichero.
- GPU recomendadas: no disponible; el artefacto no es ejecutable correctamente en ningún hardware con llama.cpp actual.
- Viabilidad en GPU de consumo: el tamaño nominal cabría en GPUs de 8-16 GB, pero la ruta Q2_0 rota impide cualquier uso real.
- Opciones de despliegue: llama.cpp (con el fork que registra `trnr.rot.weight`); vLLM, TGI y Ollama no soportan este contenedor según la información disponible.
- Latencia y throughput: no disponibles; las mediciones publicadas son de perplejidad, no de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-trnr-Q2 (este) | 12,16B totales / ~2,5B activos | no disponible | GGUF, Q2_0 + Q4_0 | Apache 2.0 | No ejecutable (perplejidad 741.531) |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking | 12,16B totales / ~2,5B activos | no disponible | safetensors (referencia) | Apache 2.0 | Modelo base oficial |
| Mellum estándar cuantizado a Q2_K | 12,16B totales / ~2,5B activos | no disponible | GGUF, Q2_K | Apache 2.0 | Ejecutable (perplejidad 11-15) |
| Mellum oficial Q2_K con fork parcheado | 12,16B totales / ~2,5B activos | no disponible | GGUF, Q2_K | Apache 2.0 | Ejecutable (perplejidad 11,4474) |

No se dispone de datos de benchmarks de tareas para establecer comparaciones de calidad con modelos de otros autores.

## Limitaciones y advertencias

- El autor marca el repositorio como `not-runnable` y advierte "DO NOT USE": el contenedor es válido y carga, pero genera texto basura.
- La perplejidad de 741.531 frente a 17,2394 del gemelo en PyTorch con los mismos pesos demuestra que el fallo está en el contenedor, no en los datos.
- La causa identificada es la ruta de matmul de Q2_0 (tipo GGML 42) en llama.cpp, rota o no soportada; ningún GGUF publicado de Mellum usa Q2_0, por lo que esa ruta carece de usuarios upstream.
- Riesgo de alucinación: irrelevante en la práctica porque la salida ya es degenerada; no debe evaluarse la calidad del modelo base a partir de este artefacto.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su no ejecutabilidad lo hace inútil para producción; la licencia del modelo base debe verificarse en su propio repositorio.
- El autor anuncia una reconstrucción con `gate_up` en Q2_K estándar (ancho 256, tiles 2304) y `down_proj` en Q4_0; hasta su publicación, este fichero no debe desplegarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-Q2
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
