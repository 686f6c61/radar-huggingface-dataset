# slashreboot/gemma-4-31B-it-ariadne

## Resumen

`gemma-4-31B-it-ariadne` es una edición de pesos (weight edit) de rango 1 aplicada sobre `google/gemma-4-31B-it`, publicada por el usuario slashreboot. No es un finetune convencional: modifica 16 de las 1.188 matrices de pesos del modelo base, concentradas en los bloques 31 a 38, dejando el resto de tensores bit a bit idénticos. Su objetivo declarado es reducir los bucles de repetición (repetition loops) en los que el modelo entra cuando duda de una respuesta durante tareas de recuerdo exhaustivo.

El modelo tiene 31.273.088.876 parámetros en bf16, se distribuye en 13 shards safetensors de unos 5 GB (62,6 GB de repo) y mantiene intactos el tokenizador, la plantilla de chat, la configuración y el generation config del modelo base. La edición se congeló en un valor s = -0.625 y se acompaña de una versión cuantizada Q8_0 GGUF en un repositorio separado.

Su relevancia es experimental: es un artefacto de investigación que documenta de forma reproducible una intervención quirúrgica sobre pesos para mitigar un fallo concreto de generación, con una única familia de prompts evaluada y sin evidencia de mejora en precisión o razonamiento. La licencia declarada en el Hub es Apache 2.0, aunque el enlace de licencia apunta a la licencia de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 31B-it) con edición de pesos de rango 1 en bloques 31-38 |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors) y Q8_0 (GGUF, repo separado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (enlace a licencia Gemma 4) |
| Formato de pesos | safetensors (13 shards), GGUF Q8_0 |

## Arquitectura y entrenamiento

No hay entrenamiento: la intervención es una edición de pesos determinista de rango 1 que altera 16 de las 1.188 matrices del modelo base en los bloques 31 a 38. El resto de tensores es bit a bit idéntico a `google/gemma-4-31B-it`. La edición se fijó en s = -0.625 y se construyó a partir de la instantánea del espejo de unsloth (commit 51c9f6265ea38755c708a6e356dfc1af4a436e35).

Se inspira en el trabajo de EdgeRunner AI sobre edición de una neurona para mitigar bucles de repetición (arXiv 2606.13705) y en su modelo `edgerunner-ai/gemma-4-31B-it-noloop`, que orientó la intervención hacia las capas medias-altas de la red. El tokenizador, la plantilla de chat y la configuración de generación son idénticos byte a byte a los del modelo base; las pruebas se hicieron con la plantilla sin modificar, `--jinja` en llama.cpp y modo thinking activado mediante `chat_template_kwargs: {"enable_thinking": true}`.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Gemma 4 31B-it.
- Procesamiento image-text-to-text (la pipeline del Hub es text-generation, pero las etiquetas incluyen image-text-to-text).
- Modo thinking, activable vía `chat_template_kwargs` y probado con la plantilla de chat original.
- Mitigación parcial de bucles de repetición en tareas de recuerdo exhaustivo: 4 de 48 ejecuciones en bucle duro con el Q8_0 publicado frente a 26 de 48 del modelo stock.
- Capacidades del modelo base (razonamiento, código, matemáticas, tool calling) no documentadas específicamente para esta edición; no disponible.

## Casos de uso

- Estudio de mecanismos de repetición en LLM: el modelo sirve como artefacto controlado para comparar el comportamiento del modelo base frente a uno con una edición de rango 1 localizada en bloques 31-38, con 48 semillas por brazo y scripts de puntuación incluidos en el zip de reproducción.
- Evaluación de técnicas de model editing: permite reproducir el pipeline completo (constructor de la edición, fichero de dirección, scorers y auditorías de autocorrección y GPQA emparejada) sobre un modelo de 31B en bf16 y Q8_0.
- Investigación sobre bucles de repetición en generación con temperatura alta: el escenario de prueba (listar todos los episodios de The Wire, T=1.0, top_p 0.95, top_k 64, min_p 0.0) se puede replicar para medir la tasa de bucle duro con y sin edición.
- Validación de cuantización Q8_0 en llama.cpp: el repo GGUF separado permite comparar el comportamiento del modelo editado en cuantización de 8 bits frente a bf16 y frente al stock.
- Referencia para auditorías de calibración: el paquete incluye auditorías de autocorrección y de GPQA Diamond emparejada, útiles para comprobar si una edición de pesos introduce regresiones en tareas de razonamiento.
- Base para experimentos de edición en otras capas o magnitudes: el constructor de la edición y el fichero de dirección permiten variar el parámetro s y la localización de bloques para estudiar el efecto sobre la tasa de bucles.

## Benchmarks y rendimiento

| Prueba | Modelo editado | Modelo stock | Notas |
|---|---|---|---|
| Bucle duro en prompt de recuerdo (The Wire, 48 semillas, T=1.0) | 4/48 con Q8_0 publicado (8%; IC 95% 3,3-19,6%); 6/48 con fichero Q8_0 previo (12%) | 26/48 (54%) | McNemar exacto emparejado por semilla, Holm sobre cinco contrastes: p = 0,0004 (fichero previo frente a stock) |
| AIME 2026 | Ligeramente inferior a stock | — | Diferencia no interpretable según el autor |
| GPQA Diamond | Ligeramente superior a stock | — | Diferencia no interpretable según el autor |

No se han publicado resultados de benchmarks adicionales en la información disponible. El autor indica explícitamente que no ha demostrado mejora en precisión ni en razonamiento, y que la evidencia se limita a una familia de prompts, un ajuste de sampler y ejecuciones Q8_0 GGUF en llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo bf16 ocupa 62,6 GB en 13 shards de unos 5 GB, por lo que la inferencia en bf16 requiere del orden de 62-70 GB de VRAM.
- La versión Q8_0 GGUF en repositorio separado reduce el requisito aproximadamente a la mitad respecto a bf16, aunque el tamaño exacto no está indicado.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encaja en A100 80 GB o H100 en bf16.
- GPU de consumo: no disponible; no se documenta ejecución en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: llama.cpp con `--jinja` (probado por el autor con Q8_0 GGUF), transformers (librería declarada en el Hub). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31B-it-ariadne | 31.273.088.876 | no disponible | Edición de pesos rango 1 en bloques 31-38 | apache-2.0 (enlace a licencia Gemma 4) | Hub, bf16 + GGUF Q8_0 |
| google/gemma-4-31B-it | 31B (aproximado) | no disponible | Modelo base instruction-tuned | Licencia Gemma 4 | Hub |
| edgerunner-ai/gemma-4-31B-it-noloop | 31B (aproximado) | no disponible | Edición de una neurona para bucles de repetición | no disponible | Hub |

La comparativa se limita a los modelos mencionados en la model card; no hay datos de benchmarks comparativos publicados para los tres modelos en la información disponible.

## Limitaciones y advertencias

- No elimina los bucles de repetición: quedan 4 de 48 ejecuciones en bucle duro con el Q8_0 publicado y 6 de 48 con el fichero previo.
- No se observó aumento de respuestas de tipo "no estoy seguro" en ningún nivel de dosis, incluido el stock, en un estudio anterior.
- No hay evidencia de mejora en precisión o razonamiento; en AIME 2026 el modelo editado puntuó ligeramente por debajo del stock y en GPQA Diamond ligeramente por encima, sin diferencias interpretables.
- La evidencia se limita a una familia de prompts (el prompt de The Wire), un ajuste de sampler (T=1.0, top_p 0.95, top_k 64, min_p 0.0) y ejecuciones Q8_0 GGUF en llama.cpp; todo lo demás está sin probar o solo ligeramente probado.
- El prompt de prueba original usó un fichero Q8_0 construido antes del publicado; la re-ejecución confirmatoria sobre el Q8_0 publicado dio 4 de 48.
- Idioma soportado únicamente inglés según los metadatos del Hub.
- Licencia: el Hub declara apache-2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene verificar las restricciones de uso comercial aplicables al modelo base antes de usarlo en producción.
- La model card está marcada como borrador (DRAFT v3) con elementos abiertos antes de publicar, incluida la subida del zip de reproducción; el estado de publicación no está confirmado.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta edición; heredados del modelo base.
- `base_model_relation` figura como "finetune" solo porque el Hub no tiene un valor "weight edit".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slashreboot/gemma-4-31B-it-ariadne
- Versión GGUF Q8_0: https://huggingface.co/slashreboot/gemma-4-31B-it-ariadne-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Espejo de unsloth del modelo base: https://huggingface.co/unsloth/gemma-4-31b-it
- Trabajo relacionado de EdgeRunner AI: https://huggingface.co/edgerunner-ai/gemma-4-31B-it-noloop
- Paper relacionado (arXiv 2606.13705): "Can Editing 1 Neuron Fix Repetition Loops in LLMs?"
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
