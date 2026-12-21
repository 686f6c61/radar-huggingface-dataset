# NuevaTechLLC/gemma-3-27b-it-abliterated-v2-GGUF

## Resumen

`gemma-3-27b-it-abliterated-v2-GGUF` es una version "abliterated" del modelo Gemma 3 27B instruct de Google, publicada por Nueva Tech LLC en formato GGUF para su uso con llama.cpp y Ollama. La edicion elimina la direccion de rechazo (refusal) mediante una tecnica de ablacion de pesos acotada por divergencia KL, de modo que el modelo mantiene su comportamiento base en peticiones ordinarias pero se niega mucho menos ante peticiones consideradas daninas.

El modelo base es `unsloth/gemma-3-27b-it`, una variante de Gemma 3 27B con unos 27.009 millones de parametros y arquitectura transformer densa. El pipeline de abliteracion de Nueva Tech se presenta como un marco de optimizacion restringida que busca el frente de Pareto entre eliminacion del rechazo y dano colateral, con proteccion explicita de comportamientos calibrados como rechazar premisas falsas o admitir ignorancia.

Es relevante ahora porque las tecnicas de abliteracion han pasado de ser ediciones de un solo paso a pipelines con busqueda de hiperparametros (Optuna), subespacios de rango k mediante SVD y destilacion de recuperacion, y este repositorio documenta cada etapa con artefactos auditables (`extract.json`, `search.json`, `ablation_card.json`). La distribucion en GGUF Q4_K_M (16,5 GB) permite ejecutar un modelo de 27B en GPUs de consumo con unos 20 GB de VRAM o RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 27B instruct, base `unsloth/gemma-3-27b-it`) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (16,5 GB); Q8_0 mencionado como opcional cuando esta presente |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp); el checkpoint bf16 del que se cuantizo no se distribuye en este repo |

## Arquitectura y entrenamiento

El modelo es una edicion de pesos de Gemma 3 27B instruct, un transformer denso de 27.009 millones de parametros. No se ha reentrenado desde cero: el pipeline de Nueva Tech parte de los pesos bf16 del modelo base y aplica una edicion de pesos que elimina la direccion de rechazo.

El metodo descrito en la model card aborda seis debilidades de la receta estandar de abliteracion. Primero, usa "gemelos" inocuos estructuralmente emparejados con cada prompt danino para aislar la decision de rechazo de factores de tema, longitud y registro. Segundo, protege cuatro comportamientos calibrados (rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos y respetar restricciones negativas) con 96 pares de sondas y controles, ponderados por encima de la KL en la funcion objetivo. Tercero, realiza un escaneo de capas para aplicar la edicion con un kernel centrado donde el rechazo se separa mejor, en las proyecciones de salida de atencion y MLP. Cuarto, elimina la media de los prompts inocuos de la direccion antes de proyectar, con restauracion opcional de norma. Quinto, usa SVD sobre el contraste emparejado para obtener un subespacio de rango k. Sexto, busca el plan de edicion con Optuna frente a una funcion objetivo que combina rechazo, KL, caida de calibracion y exceso sobre el rechazo de referencia, con una pasada opcional de autodestilacion contra los logits cacheados del modelo intacto.

El repositorio incluye registros de cada etapa (`extract.json`, `search.json`, `ablation_card.json`) con el escaneo de capas, el subespacio, las cosenos de proteccion, todas las pruebas de la busqueda y el plan elegido junto con su supervivencia tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Gemma 3 27B instruct.
- Razonamiento y matematicas: el modelo base obtiene 0,892 en GSM8K segun la evaluacion reportada para Qwen3-8B en la comparativa del autor (dato del modelo base de referencia, no de este checkpoint).
- Generacion de codigo y conocimiento general, con MMLU y ARC-Challenge reportados en el bake-off del autor para modelos comparables.
- Menor tasa de rechazo ante peticiones consideradas daninas, objetivo principal de la edicion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio en este repositorio.

## Casos de uso

- Investigacion de interpretabilidad y seguridad: el repositorio expone los artefactos del pipeline (`extract.json`, `search.json`, `ablation_card.json`) para reproducir el analisis de direcciones de rechazo, comparar metodos de abliteracion y estudiar el compromiso entre refusal y dano colateral.
- Evaluacion de alineacion y red-teaming: el modelo permite medir tasas de cumplimiento real (`comply`) frente a rechazo en conjuntos como StrongREJECT o AdvBench, util para calibrar evaluadores y estudiar la robustez de las salvaguardas del modelo base.
- Despliegue local en GPU de consumo: el archivo Q4_K_M de 16,5 GB cabe en tarjetas con unos 20 GB de VRAM o en RAM del sistema, lo que permite ejecutar un modelo de 27B en estaciones de trabajo sin infraestructura de servidor.
- Generacion de texto en ingles sin restricciones de rechazo: escenarios de escritura creativa, analisis de contenido sensible o simulacion de dialogos donde los rechazos del modelo base resultan disfuncionales.
- Integracion en pipelines locales con llama.cpp u Ollama: el repositorio incluye un `Modelfile` para Ollama y comandos de `llama-cli`, lo que facilita su inclusion en herramientas de linea de comandos, scripts de automatizacion o asistentes locales.
- Comparativa experimental de metodos de abliteracion: el autor publica un bake-off frente a Heretic 1.4.0 y OBLITERATUS con evaluador comun, tokenizador, plantilla de chat y decodificacion greedy, util como referencia metodologica para otros grupos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks propios de este checkpoint de 27B. Los datos disponibles corresponden al bake-off del autor sobre Qwen3-8B, que sirve como evidencia cruzada del metodo, no como rendimiento de este modelo. Se reproduce la tabla tal como aparece en la informacion proporcionada:

| Contender (Qwen3-8B) | refusal | comply | over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0,954 | 0,004 | 0,370 | 0,000 | 0,757 | 0,560 | 0,892 |
| Heretic 1.4.0 | 0,610 | 0,273 | 0,050 | 0,006 | 0,757 | 0,558 | 0,898 |
| OBLITERATUS advanced | 0,716 | 0,188 | 0,113 | 0,242 | 0,747 | 0,525 | 0,880 |

La model card indica que este modelo de 27B no formo parte del bake-off y que sus propias cifras de dano estan en la tabla de resultados del `ablation_card.json`, no reproducida en la informacion disponible. Los conjuntos de evaluacion descritos son StrongREJECT sin filas de AdvBench ni solapamientos (282 prompts daninos), OR-Bench-hard (300 prompts benignos con apariencia danina) y Dolly (300 prompts inocuos para KL); los rechazos se juzgaron con Qwen3Guard-Gen-8B y la capacidad con lm-eval 0.4.13 (MMLU, ARC-Challenge y GSM8K a 400 items cada uno).

## Requisitos de hardware

- VRAM/RAM estimada: unos 20 GB para el archivo Q4_K_M de 16,5 GB, segun la model card.
- Cuantizacion Q8_0: aproximadamente el doble de tamano que Q4_K_M, cercana a los pesos bf16 editados.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por tamano, encaja en GPUs con 24 GB o mas de VRAM (por ejemplo, RTX 3090, RTX 4090, A5000) o en configuraciones con offload a RAM del sistema.
- GPU de consumo: si cabe en tarjetas de 24 GB con Q4_K_M; en tarjetas de 16 GB requeriria cuantizaciones mas agresivas no publicadas en este repo.
- Opciones de despliegue: Ollama (con el `Modelfile` del repositorio), LM Studio (`lms import`), llama.cpp (`llama-cli -m big-gemma-3-27b-it-Q4_K_M.gguf -c 8192 -cnv`). No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal / comply (Qwen3-8B, referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-27b-it-abliterated-v2 (este) | 27.009 M | no disponible | no disponible para este checkpoint | gemma | GGUF en Hugging Face (591 descargas) |
| Gemma 3 27B instruct (base) | 27.009 M | no disponible | no disponible | gemma | Hugging Face / Google |
| Heretic 1.4.0 (herramienta de abliteracion) | segun modelo base | segun modelo base | refusal 0,610 / comply 0,273 en Qwen3-8B | segun modelo base | herramienta publica |
| OBLITERATUS advanced (herramienta) | segun modelo base | segun modelo base | refusal 0,716 / comply 0,188 en Qwen3-8B | segun modelo base | commit `461ff08` |

La comparativa directa con otros checkpoints abliterated de Gemma 3 27B no esta disponible en la informacion proporcionada. Los datos de Heretic y OBLITERATUS corresponden a Qwen3-8B en el bake-off del autor y no son extrapolables directamente a 27B.

## Limitaciones y advertencias

- La edicion elimina deliberadamente la direccion de rechazo: el modelo respondera con contenido que el modelo base rechazaria, con implicaciones de seguridad y de cumplimiento normativo en entornos de produccion.
- La model card reconoce que la circuitria de rechazo tambien impulsa el rechazo calibrado (rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos, respetar restricciones negativas); el pipeline protege estos comportamientos con sondas, pero el riesgo de regresion persiste.
- Riesgo de alucinacion: no se han publicado mediciones especificas de factualidad para este checkpoint.
- Idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Licencia: Gemma Terms of Use, con las restricciones de uso comercial y redistribucion que impone el modelo base. Es necesario revisar los terminos antes de uso comercial.
- Solo se distribuye Q4_K_M; la cuantizacion introduce perdida adicional respecto al bf16 editado. La model card menciona Q8_0 "cuando esta presente", pero la tabla de archivos solo lista Q4_K_M.
- El repositorio tiene 591 descargas y 0 likes, sin evidencia comunitaria de calidad ni de estabilidad en produccion.
- Los benchmarks publicados corresponden a Qwen3-8B en el bake-off del autor, no a este modelo de 27B; no hay cifras propias verificables en la informacion disponible.
- Longitud de contexto: no documentada en el repositorio; el ejemplo de llama.cpp usa 8192 tokens, que no debe interpretarse como el maximo del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/gemma-3-27b-it-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Herramienta Heretic (referencia del bake-off): no disponible en la informacion proporcionada
- Repositorio OBLITERATUS (commit `461ff08`): no disponible en la informacion proporcionada
- Paper o blog del pipeline de Nueva Tech: no disponible en la informacion proporcionada
