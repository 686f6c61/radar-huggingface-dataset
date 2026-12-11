# streetbike-T/gemma-3-12b-it-heretic

## Resumen

`streetbike-T/gemma-3-12b-it-heretic` es un fine-tune no oficial de `google/gemma-3-12b-it` obtenido mediante la tecnica de *abliteration* con la herramienta Heretic v1.0.0. El objetivo declarado es eliminar los mecanismos de rechazo del modelo instructivo original: segun la model card, las negativas bajan de 97/100 a 3/100 en un conjunto de evaluacion de 100 prompts, con una divergencia KL de 0,16 respecto al modelo base. No es un modelo entrenado desde cero ni un nuevo checkpoint preentrenado, sino una modificacion dirigida de los pesos de atencion y MLP del modelo de Google.

La base es Gemma 3 12B, un transformer multimodal (texto e imagen) de Google DeepMind con 12.187.325.040 parametros, ventana de contexto de 128K tokens para entrada y 8192 tokens de salida, y soporte de mas de 140 idiomas. El pipeline declarado es `image-text-to-text`, por lo que conserva la capacidad de procesar imagenes a 896x896 codificadas en 256 tokens cada una.

Su relevancia es practica: ofrece un Gemma 3 12B sin las capas de rechazo del alignment original, util para investigacion sobre seguridad, evaluacion de sesgos y casos donde las negativas del modelo instructivo resultan un obstaculo. Es un artefacto de la comunidad, sin publicacion asociada ni evaluacion independiente, con licencia Gemma heredada y cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 3), texto e imagen |
| Parametros totales | 12.187.325.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens de entrada; 8192 tokens de salida |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | mas de 140 segun la model card de Gemma 3 (lista concreta no disponible) |
| Licencia | Gemma (terminos de uso de Google, con gating) |
| Formato de pesos | safetensors (repo de 24,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 12B: transformer decoder-only con atencion multimodal, procesador de imagen que normaliza a 896x896 y codifica cada imagen en 256 tokens, y contexto de 128K. La intervencion de Heretic no reentrena el modelo: aplica abliteration, una tecnica que identifica la direccion en el espacio de activaciones asociada a la negativa a responder y proyecta los pesos para eliminarla. Segun la model card, se aplica por capa (`direction_index: per layer`) sobre `attn.o_proj` (pesos entre 0,94 y 1,48, con posiciones 19,48 y 34,12) y `mlp.down_proj` (pesos entre 0,52 y 0,81, con posiciones 1,66 y 35,83).

No se documentan datos de entrenamiento adicionales, numero de tokens, composicion del dataset ni fases de RLHF o DPO propias de este fine-tune; todo el conocimiento procede del checkpoint `google/gemma-3-12b-pt` y del instructivo original. La unica metrica de entrenamiento publicada es la divergencia KL de 0,16 frente al modelo original, que mide cuanto se ha desplazado la distribucion de salida.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat.
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y analisis de contenido grafico.
- Razonamiento y respuesta a preguntas generales heredados de Gemma 3 12B instruct.
- Generacion de codigo y matematicas basicas (capacidad del modelo base, no evaluada en este fine-tune).
- Soporte multilingue en mas de 140 idiomas segun la model card de Gemma 3.
- Capacidad de respuesta sin rechazo en prompts que el modelo original rechazaria (3/100 negativas frente a 97/100).
- Tool calling y function calling: no documentado en esta ficha; heredado, en su caso, del modelo base.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion sobre alignment y seguridad: permite estudiar que informacion queda latente tras eliminar la direccion de rechazo y como afecta a la distribucion de respuestas, usando la metrica de KL y el ratio de negativas como referencia.
- Evaluacion de sesgos y robustez: util para probar clasificadores de toxicidad o filtros de contenido contra un modelo que no se auto-censura, midiendo falsos negativos de los sistemas de moderacion.
- Analisis de contenido sensible en entornos controlados: por ejemplo, investigacion en ciencias sociales o periodismo que necesita que el modelo procese y resuma material delicado sin negativas.
- Red teaming de pipelines: integrar el modelo como adversario en pruebas de seguridad de aplicaciones LLM para comprobar si los guardrails del sistema aguantan respuestas no filtradas.
- Procesamiento de imagenes y documentos: al conservar la entrada multimodal de Gemma 3, sirve para extraer y describir contenido de capturas, diagramas o fotografias en flujos internos de analisis.
- Experimentacion con tecnicas de abliteration: el repo documenta los hiperparametros exactos, por lo que es una referencia reproducible para comparar variantes de Heretic sobre el mismo checkpoint base.
- Asistente conversacional de uso interno sin capa de rechazo: en entornos donde el operador asume la responsabilidad del filtrado posterior y necesita respuestas directas sobre temas que el modelo instructivo bloquearia.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son la comparacion de abliteration frente al modelo original:

| Metrica | Este modelo | google/gemma-3-12b-it |
|---|---|---|
| Divergencia KL | 0,16 | 0 (por definicion) |
| Negativas (refusals) | 3/100 | 97/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 24,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere 28-32 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 13-14 GB; en 4 bits, aproximadamente 7-8 GB (no se publican GGUF oficiales, habria que generarlos).
- GPU recomendadas: A100 40/80 GB, H100, L40S o dos RTX 4090/3090 en paralelo para bf16 con contexto largo.
- Cabe en GPU de consumo: si, en una RTX 4090 (24 GB) solo con cuantizacion de 8 bits o inferior; en bf16 no cabe en una sola tarjeta de 24 GB.
- Opciones de despliegue: transformers >= 4.50.0 con `Gemma3ForConditionalGeneration`, vLLM y TGI (el tag `text-generation-inference` y `endpoints_compatible` aparece en el repo), llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Negativas | Licencia |
|---|---|---|---|---|---|
| gemma-3-12b-it-heretic | 12,19B | 128K | Si | 3/100 | Gemma |
| google/gemma-3-12b-it | 12,19B | 128K | Si | 97/100 | Gemma |
| Modelos abliterated de la comunidad (p. ej. variantes de Llama 3) | 8-70B | variable | segun base | variable | segun base |

No hay datos de benchmarks comparativos publicados para este fine-tune frente a otras alternativas abliterated; la comparacion se limita al modelo base y a la metrica de negativas.

## Limitaciones y advertencias

- Al eliminar la direccion de rechazo, el modelo puede generar contenido danino, ilegal o inseguro sin aviso; no es apto para produccion orientada al publico sin filtros externos.
- La divergencia KL de 0,16 indica un cambio medible en la distribucion de salida; puede degradar sutilmente la calidad en tareas generales, aunque no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinacion heredado de Gemma 3 12B, sin mitigaciones adicionales.
- La licencia Gemma impone restricciones de uso y requiere aceptar los terminos de Google; el gating de acceso sigue activo en Hugging Face.
- No se documentan idiomas concretos ni evaluaciones multilingues para este fine-tune.
- Cero descargas y cero likes en el momento de la ficha: no hay validacion de la comunidad ni issues reportados.
- No se publican pesos cuantizados ni formato GGUF; el despliegue en hardware limitado exige conversion propia.
- El repo esta creado y actualizado el mismo dia (2026-12-11), sin historial de revisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/streetbike-T/gemma-3-12b-it-heretic
- Modelo base: https://huggingface.co/google/gemma-3-12b-pt
- Gemma 3 instructivo original: https://huggingface.co/google/gemma-3-12b-it
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Pagina de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico de Gemma 3: https://ai.google.dev/gemma/docs/core (referencia [g3-tech-report] de la model card)
- Responsible Generative AI Toolkit: https://ai.google.dev/responsible
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
