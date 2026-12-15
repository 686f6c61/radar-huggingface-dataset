# slashreboot/gemma-4-31B-it-ariadne-GGUF

## Resumen

`slashreboot/gemma-4-31B-it-ariadne-GGUF` es la version cuantizada en Q8_0 del modelo experimental `slashreboot/gemma-4-31B-it-ariadne`, una edicion de pesos de Google Gemma 4 31B-it publicada por el usuario slashreboot. Se trata de un lanzamiento de investigacion que aplica una edicion de rango 1 sobre 16 de las 1.188 matrices de pesos del modelo base, concretamente en los bloques 31 a 38, con el objetivo de reducir los bucles de repeticion (repetition loops) que aparecen en tareas de recuperacion de memoria exigentes.

El modelo no cambia la arquitectura ni el entrenamiento del base: el tokenizador, la plantilla de chat, la configuracion y la configuracion de generacion son identicos byte a byte a los de Gemma 4 31B-it. La unica diferencia son esos 16 tensores editados. El repo contiene el archivo `gemma-4-31B-it-ariadne-Q8_0.gguf` (32,6 GB de tamano total de repo), pensado para ejecutarse con llama.cpp; los pesos bf16 en safetensors estan en el repositorio principal.

Su relevancia es metodologica: demuestra que una edicion de pesos muy pequena y quirurgica puede reducir de forma medible un fallo concreto (los bucles de repeticion) en un modelo de 31B, sin reentrenar. Los propios autores advierten que la evidencia se limita a un unico tipo de prompt, un unico ajuste de muestreo y ejecuciones Q8_0 en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 31B-it, editado en bloques 31-38) |
| Parametros totales | 30.697.345.596 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada; las inferiores no han sido probadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4) |
| Formato de pesos | GGUF (Q8_0); bf16 safetensors en el repo principal |

## Arquitectura y entrenamiento

El modelo parte de Google Gemma 4 31B-it en bf16. La edicion consiste en una modificacion de rango 1 aplicada a 16 de las 1.188 matrices de pesos, localizadas en los bloques 31 a 38, con un factor congelado de s = -0.625. Todos los demas tensores son identicos bit a bit al modelo base. No hay reentrenamiento ni fine-tuning: es una edicion de pesos (weight edit) que actua sobre la direccion de activacion asociada al bucle de repeticion.

El trabajo se inspira en el estudio de EdgeRunner AI "Can Editing 1 Neuron Fix Repetition Loops in LLMs?" (arXiv 2606.13705) y su modelo `edgerunner-ai/gemma-4-31B-it-noloop`. Los pesos bf16 se reempaquetaron en 13 shards safetensors de unos 5 GB cada uno, con tensores identicos byte a byte a los archivos anteriores de 2 shards. La plantilla de chat se usa tal cual la entrega el base, con `--jinja` en llama.cpp y thinking activado mediante `chat_template_kwargs: {"enable_thinking": true}`.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Gemma 4 31B-it.
- Modo thinking activable mediante la plantilla de chat oficial (etiquetas think).
- Recuperacion de memoria y listados largos con menor tendencia a entrar en bucles de repeticion que el modelo base, segun la unica prueba publicada.
- Capacidades del base (razonamiento, codigo, matematicas) no se han reevaluado en profundidad; en AIME 2026 el modelo editado puntuo ligeramente por debajo del stock y en GPQA Diamond ligeramente por encima, sin diferencias interpretables.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre edicion de pesos y mitigacion de bucles de repeticion: el modelo sirve como caso reproducible para estudiar como una edicion de rango 1 en bloques concretos afecta al comportamiento de generacion, con todos los materiales (builder de la edicion, fichero de direccion, scorers y las 48 ejecuciones por brazo) publicados en el zip de reproduccion.
- Generacion de listados largos y exhaustivos: en tareas como enumerar episodios, articulos o elementos de un catalogo, el modelo reduce la probabilidad de quedarse repitiendo el mismo candidato dudoso (4 de 48 ejecuciones con bucle frente a 26 de 48 del stock en la prueba publicada).
- Evaluacion comparativa de cuantizaciones: al ser un GGUF Q8_0 ejecutable en llama.cpp, permite medir el impacto de la cuantizacion en el comportamiento de un modelo editado frente a su version bf16.
- Despliegue local en equipos con GPU de gama alta: con 32,6 GB de repo y formato GGUF, encaja en estaciones de trabajo con 48 GB de VRAM o mas, y sirve para prototipar pipelines de generacion de texto en ingles sin depender de APIs.
- Auditoria de auto-correccion y refusal: el repo incluye auditorias de auto-correccion y de GPQA emparejada, utiles para estudiar si el modelo abandona respuestas dudosas en lugar de repetirlas.
- Base para experimentos de edicion de modelos en otros dominios: la metodologia (edicion de rango 1 sobre un subconjunto de bloques) es replicable y sirve de plantilla para atacar otros fallos especificos de generacion.

## Benchmarks y rendimiento

Los unicos datos publicados son sobre el prompt de "The Wire" (listar todos los episodios), 48 semillas por brazo, T=1.0, top_p 0.95, top_k 64, min_p 0.0, con thinking activado en llama.cpp:

| Modelo | Ejecuciones con bucle duro | Porcentaje |
|---|---|---|
| Gemma 4 31B-it stock | 26 de 48 | 54% |
| Ariadne Q8_0 (archivo original) | 6 de 48 | 12% |
| Ariadne Q8_0 (archivo publicado, re-run confirmatorio) | 4 de 48 | 8% (IC 95%: 3,3-19,6%) |

Prueba McNemar exacta emparejada por semilla, con ajuste de Holm sobre cinco contrastes: p = 0,0004 para el archivo original frente al stock. En AIME 2026 el modelo editado puntuo ligeramente por debajo del stock y en GPQA Diamond ligeramente por encima, sin diferencias significativas. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa en torno a 32 GB, por lo que se necesita una GPU con 32-48 GB de VRAM para cargarlo completo; el repo pesa 32,6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB o RTX 6000 Ada. En GPUs consumer de 24 GB (RTX 4090) no cabe la cuantizacion Q8_0 completa; habria que usar cuantizaciones inferiores, que no han sido probadas.
- Cabe en consumer GPU: no en la cuantizacion publicada; si en GPUs de estacion de trabajo con 48 GB.
- Opciones de despliegue: llama.cpp (formato GGUF, con `--jinja` y thinking activado), y cualquier runtime compatible con GGUF como Ollama o LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| slashreboot/gemma-4-31B-it-ariadne-GGUF | 30,7B | no disponible | Edicion de pesos anti-bucle (Q8_0 GGUF) | apache-2.0 | Hugging Face, 0 descargas |
| slashreboot/gemma-4-31B-it-ariadne | 30,7B | no disponible | Edicion de pesos anti-bucle (bf16 safetensors) | apache-2.0 | Hugging Face |
| edgerunner-ai/gemma-4-31B-it-noloop | no disponible | no disponible | Edicion de 1 neurona anti-bucle (trabajo previo) | no disponible | Hugging Face |
| google/gemma-4-31B-it | 30,7B | no disponible | Modelo base sin editar | licencia Gemma 4 | Hugging Face |

## Limitaciones y advertencias

- La evidencia se limita a una familia de prompts (el prompt de The Wire), un ajuste de muestreo concreto (T=1.0, top_p 0.95, top_k 64) y ejecuciones Q8_0 en llama.cpp; todo lo demas esta sin probar o solo ligeramente probado.
- No elimina los bucles: quedan 4 de 48 en el archivo publicado y 6 de 48 en el archivo original.
- No se observo un aumento de respuestas prudentes del tipo "no estoy seguro" (cero en todas las dosis, incluido el stock, en un estudio anterior).
- No se ha demostrado que mejore la precision ni el razonamiento; en AIME 2026 puntua algo por debajo del stock y en GPQA Diamond algo por encima, sin diferencias interpretables.
- Las cuantizaciones inferiores a Q8_0 no han sido probadas.
- Solo se declara soporte de ingles.
- La licencia apache-2.0 del repo enlaza a la licencia de Gemma 4; conviene revisar las condiciones de uso comercial de la licencia base antes de desplegar en produccion.
- Es un lanzamiento de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni de soporte.
- El archivo Q8_0 publicado difiere del usado en la prueba original; los resultados del re-run confirmatorio (4 de 48) son los aplicables al archivo distribuido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/slashreboot/gemma-4-31B-it-ariadne-GGUF
- Repositorio principal (bf16 safetensors y zip de reproduccion): https://huggingface.co/slashreboot/gemma-4-31B-it-ariadne
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Trabajo previo de EdgeRunner AI: https://huggingface.co/edgerunner-ai/gemma-4-31B-it-noloop
- Paper de referencia: arXiv 2606.13705, "Can Editing 1 Neuron Fix Repetition Loops in LLMs?"
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
