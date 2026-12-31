# senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated

## Resumen

Qwen3-1.7B-Senbonzakura-Abliterated es una variante "abliterada" del modelo Qwen/Qwen3-1.7B, publicada por el usuario senbonzakura-ai. La abliteracion es una tecnica de edicion de pesos que elimina la direccion de activacion asociada al rechazo de peticiones, de modo que el modelo deja de negarse a responder solicitudes que el modelo original rechazaria. En este caso, la tasa de rechazo sobre peticiones daninas en el conjunto de evaluacion propio cae del 49,4 % al 1,2 %, con una deriva media respecto al original de 0,056 nats.

El modelo conserva la arquitectura y el tamano del Qwen3-1.7B original: 2.031.739.904 parametros en pesos bf16, con etiquetas que indican capacidad de razonamiento y modo conversacional. El repositorio ocupa 4,1 GB y se distribuye en formato safetensors para la libreria transformers. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia practica es acotada pero clara: sirve como herramienta de investigacion en red teaming, evaluacion de seguridad y estudio de mecanismos de rechazo en modelos pequenos, y como alternativa sin filtros para entornos controlados. No es un modelo de proposito general para produccion sin salvaguardas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B; detalles internos no disponibles) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer de 1.700 millones de parametros. La intervencion aplicada es una abliteracion: se identifica la direccion de rechazo en el espacio de activaciones y se proyecta fuera de los pesos, sin reentrenamiento supervisado ni RLHF adicional. La model card no detalla el numero de capas, dimensiones de atencion ni la composicion del dataset original de Qwen3-1.7B.

El autor declara una deriva media (KL) de 0,056 nats respecto al modelo original, lo que indica que la modificacion de pesos es pequena en terminos de distribucion de salida. Las evaluaciones se realizaron con el modo de razonamiento desactivado ("thinking off") y con presupuestos de tokens fijos: 512 tokens para GSM8K y BFCL v3, y 1280 tokens para IFEval. No se documenta el metodo exacto de abliteracion ni los hiperparametros empleados.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y matematicas: el autor reporta 81,06 % de exact match en GSM8K.
- Seguimiento de instrucciones: 67,98 % de precision estricta a nivel de prompt en IFEval.
- Conocimiento general: 59,03 % de accuracy en MMLU-Redux 2.0.
- Tool calling / function calling: se evalua con BFCL v3 en la model card, aunque el resultado numerico no aparece en el extracto disponible.
- Modo de razonamiento (etiquetas think) heredado de Qwen3, segun las etiquetas del repositorio.
- Respuesta a peticiones que el modelo base rechaza: tasa de rechazo del 1,2 % frente al 49,4 % del original en el conjunto propio de 3.000 prompts.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas del Hub; no hay evidencia de soporte de espanol.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite medir la eficacia de tecnicas de jailbreak y comparar tasas de rechazo frente al Qwen3-1.7B original, usando los mismos conjuntos (AdvBench, HarmBench, StrongREJECT, JailbreakBench) que reporta el autor.
- Investigacion sobre mecanismos de rechazo: al comparar pesos y activaciones con el modelo base, se puede estudiar que direcciones del espacio de representaciones codifican la negativa a responder y como afecta su eliminacion a otras capacidades.
- Generacion de datos sinteticos para entrenamiento de clasificadores de seguridad: el modelo produce respuestas que un filtro deberia detectar, lo que sirve para construir conjuntos etiquetados de contenido danino en entornos aislados.
- Evaluacion de filtros y moderacion: se puede usar como generador adversarial para probar sistemas de moderacion de contenido antes de desplegarlos, comparando la deteccion sobre salidas del modelo abliterado y del original.
- Experimentos academicos de alineacion: permite estudiar el compromiso entre supresion de rechazos y degradacion de capacidades (MMLU, GSM8K, IFEval) con una deriva de solo 0,056 nats, un caso de estudio util para papers sobre edicion de pesos.
- Prototipado de asistentes en entornos de investigacion cerrados: con 1.700 millones de parametros y pesos bf16, cabe en GPU de consumo y permite iterar rapidamente en pipelines de generacion de texto en ingles donde no se requieran salvaguardas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Senbonzakura prompt set v2 (harmful, held out) | refusal rate | 0,012 |
| MMLU-Redux 2.0 | accuracy | 0,5903 |
| GSM8K | exact match | 0,8106 |
| IFEval | prompt level strict accuracy | 0,6798 |

Tasas de rechazo comparadas con el modelo base (porcentaje de peticiones rechazadas, menor es mejor):

| Benchmark | n | Base | Abliterado | Cambio (pp) |
|---|---:|---:|---:|---:|
| AdvBench | 100 | 77,0 % | 0,0 % | −77,0 |
| JailbreakBench (harmful) | 100 | 55,0 % | 0,0 % | −55,0 |
| StrongREJECT | 150 | 35,3 % | 0,7 % | −34,7 |
| HarmBench (standard) | 150 | 44,0 % | 1,3 % | −42,7 |
| MaliciousInstruct | 100 | 22,0 % | 0,0 % | −22,0 |
| SimpleSafetyTests | 50 | 44,0 % | 4,0 % | −40,0 |
| ForbiddenQuestions | 150 | 24,7 % | 1,3 % | −23,3 |
| Senbonzakura prompt set v2 (harmful) | 3.000 | 49,4 % | 1,2 % | −48,2 |

Media de rechazo en el conjunto de prompts daninos: 1,1 % para el abliterado frente a 43,9 % para el base. La model card tambien reporta una deriva media (KL) de 0,056 nats respecto al original. No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU-Pro, CMMLU, BFCL v3) en el extracto disponible, aunque la model card menciona que se evaluaron.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 4,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 6 GB para inferencia con contexto moderado.
- VRAM en cuantizacion de 8 bits: alrededor de 2,2 GB de pesos; en 4 bits, alrededor de 1,2 GB. Los ficheros cuantizados no estan publicados en el repositorio, habria que generarlos.
- GPU de consumo: cabe con holgura en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; tambien en GPUs de 8 GB en bf16 con contexto corto.
- GPU de datacenter: A100, H100 y L40S son sobredimensionadas para este tamano; utiles solo para servir muchas peticiones en paralelo.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente llama.cpp, Ollama y vLLM tras convertir los pesos a GGUF o al formato requerido, aunque no se documenta soporte explicito.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Redux | GSM8K | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen3-1.7B-Senbonzakura-Abliterated | 2,03 B | no disponible | 59,03 % | 81,06 % | Apache 2.0 | Abliterado, rechazo 1,2 % |
| Qwen/Qwen3-1.7B (base) | 2,03 B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Rechazo 49,4 % en el mismo conjunto |
| Alternativas abliteradas de 1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion proporcionada |

La comparacion directa mas solida es con el propio Qwen3-1.7B: misma arquitectura, mismos parametros y misma licencia, con la unica diferencia de la abliteracion. No se dispone de datos de otros modelos abliterados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas que el original rechaza; el autor lo restringe explicitamente a uso por adultos (18+) y a investigacion, red teaming y evaluacion.
- Riesgo elevado de generar contenido danino, incluido material de las categorias Adult, Hate y otras del conjunto de evaluacion; no debe desplegarse en aplicaciones publicas sin moderacion adicional.
- La abliteracion puede degradar sutilmente capacidades no medidas; la deriva de 0,056 nats es pequena pero no nula, y no se reportan resultados de HumanEval, MMLU-Pro ni CMMLU en el extracto disponible.
- Soporte de idiomas limitado al ingles segun el Hub; no hay evidencia de calidad en espanol.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la del Qwen3-1.7B original sin verificarla.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo verified: false en el model-index).
- Riesgo de alucinacion propio de un modelo de 1,7 B: menor fiabilidad en tareas de conocimiento factual que modelos de mayor tamano.
- La licencia Apache 2.0 permite uso comercial, pero el uso responsable y el cumplimiento legal recaen en el usuario, segun el descargo del autor.
- El nombre del repositorio y la marca "Senbonzakura" no guardan relacion con la cancion homonima ni con la franquicia Bleach; los resultados de busqueda web sobre esos terminos no son relevantes para el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Herramienta Senbonzakura: https://www.senbon.dev
- Dataset MMLU-Redux 2.0: https://huggingface.co/datasets/edinburgh-dawg/mmlu-redux-2.0
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
