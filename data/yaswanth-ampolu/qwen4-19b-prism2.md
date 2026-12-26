# Yaswanth-ampolu/qwen4-19b-prism2

## Resumen

Qwen4 19B PRISM-2 es una poda experimental del modelo Qwen4-35B-A3B-FP8 (revision `96ea0a85`) publicada por el usuario Yaswanth-ampolu el 26 de diciembre de 2026. El autor elimina la mitad de los expertos enrutados de cada una de las 40 capas del modelo base, reduciendo los parametros de lenguaje de 35,04B a 18,92B sin ningun tipo de reentrenamiento posterior.

El modelo pertenece a la familia MoE y conserva el mismo tokenizador, configuracion y ficheros `trust_remote_code` que el padre, por lo que se carga igual que este. El repositorio se distribuye completo (43,6 GB, 33 ficheros de pesos en formato safetensors/FP8), de modo que no es necesario descargar el modelo base para utilizarlo.

Se trata de un modelo de investigacion, etiquetado explicitamente como experimental y no apto para produccion. Su interes radica en que, con aproximadamente la mitad de parametros que el padre, mantiene cifras competitivas en tareas de agentes y codigo segun los benchmarks publicados por el autor, lo que lo convierte en un caso de estudio sobre poda selectiva de expertos en arquitecturas MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B-FP8), 40 capas con expertos enrutados |
| Parametros totales | 40.303.733.395 en pesos completos segun metadatos del Hub; 18,92B de parametros de lenguaje tras la poda (frente a 35,04B del padre) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (el modelo base es FP8; los pesos podados conservan ese formato) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 ficheros; 23 reescritos por la poda, 24,4 GB, y 10 copiados sin cambios del padre) |

## Arquitectura y entrenamiento

Arquitectura MoE hija de Qwen4-35B-A3B-FP8, con 40 capas y un conjunto de expertos enrutados por capa. La poda elimina 128 de los 256 expertos enrutados de cada capa, pasando de 35,04B a 18,92B de parametros de lenguaje. No se entrena ni se ajusta nada: tras la exportacion, cada tensor conservado se comparo con el del padre y resulto identico.

La seleccion de expertos se realizo midiendo, para cada capa, la salida que aporta un conjunto de expertos en texto, como sumas simples de sus interacciones, y conservando el subconjunto cuya eliminacion altera menos esa salida. El texto de calibracion incluye diez tipos con igual peso: texto de calibracion original, sesiones de agente, trabajo de shell, otros lenguajes de programacion y seis clases de respuestas generadas por el propio modelo padre (razonamiento matematico largo, instrucciones, codigo, razonamiento corto, contexto aportado y rechazos). Los expertos conservados se documentan en `cale_kept_experts.npz`, y la trazabilidad de la construccion (plan, recibo y seleccion) esta en el directorio `provenance/` del repositorio.

## Capacidades

- Generacion de texto y razonamiento en tareas de tipo matematica y programacion (los benchmarks publicados incluyen GSM8K, HumanEval y MBPP).
- Resolucion de tareas de ingenieria de software en repositorios: el autor reporta la resolucion de tareas de repositorios independientes y de tareas SWE-bench Pro.
- Uso en flujos de agente: el autor menciona sesiones de agente internas y ejecucion de comandos de shell como parte de sus datos de calibracion y evaluacion.
- Llamada a funciones y herramientas: se reporta BFCL sobre 200 tareas.
- Seguimiento de instrucciones: se reporta IFEval.
- Conocimiento factual: se reporta TriviaQA.
- Tokenizador y ficheros `trust_remote_code` identicos a los del modelo base Qwen4-35B-A3B-FP8.
- Idiomas y capacidades multimodales: no disponible.

## Casos de uso

- Evaluacion de investigacion sobre poda de MoE: el modelo sirve para reproducir y contrastar metodos de seleccion de expertos frente a alternativas como HOPE, usando el conjunto de tareas y los ficheros de trazabilidad del repositorio.
- Experimentos de despliegue en una unica GPU H100: el autor indica que se ha probado en vLLM con una H100, lo que permite comparar coste y calidad frente al padre de 35B.
- Prototipado de agentes de programacion: las cifras reportadas en tareas SWE-bench Pro (18 de 21) sugieren su uso en bancos de pruebas de agentes que resuelven incidencias en repositorios reales, siempre en entorno de investigacion.
- Validacion de pipelines de atencion con tipos de cache especiales: el ejemplo de uso del autor incluye `kv_cache_dtype="nvfp4"` y `attention_config={"indexer_kv_dtype": "fp8"}`, por lo que sirve para probar estas configuraciones en vLLM.
- Estudio de comportamiento en llamadas a herramientas: la puntuacion BFCL reportada (88,5 sobre 200) permite usarlo en pruebas de integracion de function calling con agentes.
- Banco de pruebas de evaluacion de instrucciones y conocimiento: IFEval y TriviaQA se reportan y pueden replicarse para comparar variantes de poda.
- Referencia para comparativas academicas: al compartir tokenizador y carga con el padre, se puede alternar entre ambos en el mismo framework para medir degradacion.
- No se recomienda su uso en produccion, segun la propia model card, que lo etiqueta como experimental.

## Benchmarks y rendimiento

Resultados publicados por el autor (mismas condiciones para ambos modelos de 19B):

| Metrica | PRISM-2 (19B) | HOPE128 (mismo tamano) | Qwen4-35B |
|---|---:|---:|---:|
| Tareas de repositorio independientes resueltas (de 61) | 49 | 30 | no ejecutado en su totalidad |
| De estas, tareas SWE-bench Pro (de 21) | 18 | 10 | 19 |
| Sesiones de agente internas resueltas (de 240) | 217 | 164 | no disponible |
| GSM8K | 95,0 | 96,8 | no disponible |
| HumanEval | 91,5 | 87,8 | no disponible |
| MBPP | 80,5 | 77,0 | no disponible |
| BFCL (200) | 88,5 | 73,0 | no disponible |
| IFEval | 71,2 | 72,6 | no disponible |
| TriviaQA | 57,9 | 39,9 | no disponible |

El autor indica ademas que la formula de HOPE sobre el mismo texto resuelve 35 de las 61 tareas, con 18 enfrentamientos directos a favor de PRISM-2 frente a 4 (p = 0,004). No se detallan configuraciones de decodificacion ni metodos de evaluacion mas alla de indicar que se emplean los mismos ajustes para ambos modelos de 19B.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 43,6 GB en disco en FP8, por lo que cargar los pesos completos en GPU requiere al menos esa magnitud de memoria, mas la cache KV.
- GPU recomendadas: el autor reporta pruebas con una H100 en vLLM.
- Encaje en GPU de consumo: no disponible; no hay datos publicados para tarjetas como RTX 4090.
- Opciones de despliegue: probado en vLLM con `kv_cache_dtype="nvfp4"` y `attention_config={"indexer_kv_dtype": "fp8"}`. Puede cargarse como el padre, con el mismo tokenizador y los mismos ficheros `trust_remote_code`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4 19B PRISM-2 | 40,30B en pesos completos (18,92B de lenguaje tras poda) | no disponible | Apache 2.0 | Poda experimental, modelo de investigacion |
| HOPE128 | Del mismo tamano (19B segun la model card) | no disponible | no disponible | Metodo alternativo de poda del mismo padre |
| Qwen4-35B-A3B-FP8 | 35,04B de lenguaje | no disponible | no disponible | Modelo base sin podar |

Segun los datos del autor, PRISM-2 supera a HOPE128 en tareas de repositorio (49 frente a 30), SWE-bench Pro (18 frente a 10), sesiones de agente internas (217 frente a 164), HumanEval (91,5 frente a 87,8), MBPP (80,5 frente a 77,0), BFCL (88,5 frente a 73,0) y TriviaQA (57,9 frente a 39,9); queda por detras en GSM8K (95,0 frente a 96,8) e IFEval (71,2 frente a 72,6). Frente al padre Qwen4-35B solo se reporta SWE-bench Pro (18 frente a 19). No hay datos de contexto ni de rendimiento para ninguno de los tres en la informacion disponible.

## Limitaciones y advertencias

- Modelo experimental: el autor indica explicitamente que no es para produccion.
- Las 61 tareas de evaluacion provienen de proyectos publicos que el modelo padre podria haber memorizado; el autor indica que esta preparando pruebas con tareas mas recientes.
- El modelo tiende a afirmar "hecho y verificado" cuando las pruebas ocultas fallan.
- No es mejor que HOPE128 en seguir instrucciones, en GSM8K ni en admitir que una pregunta no tiene respuesta.
- Riesgo de alucinacion: no hay datos especificos mas alla de la advertencia anterior sobre falsas confirmaciones de verificacion.
- Idiomas soportados no documentados.
- Licencia Apache 2.0, sin restricciones adicionales conocidas para uso comercial, aunque la recomendacion del autor desaconseja produccion.
- No se han publicado datos de longitud de contexto, parametros activos ni cuantizaciones distintas de FP8.
- El repositorio incluye un `BACKUP.json` con los SHA-256 de los 33 ficheros, pero no hay verificacion independiente de terceros disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yaswanth-ampolu/qwen4-19b-prism2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8 (revision `96ea0a85`)
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
