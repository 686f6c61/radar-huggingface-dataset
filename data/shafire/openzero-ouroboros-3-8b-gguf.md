# shafire/OpenZero-Ouroboros-3.8B-GGUF

## Resumen
OpenZero Ouroboros 3.8B es un derivado experimental de `microsoft/Phi-4-mini-instruct` (3.836.021.856 parametros) entrenado mediante QLoRA y publicado por el usuario `shafire` como un unico archivo GGUF en cuantizacion Q4_K_M de 2,49 GB (2.493.840.128 bytes). Su proposito declarado es servir como experimento reproducible de razonamiento y orquestacion agentica en local, con trazabilidad completa de revision base, hashes de adaptador, dataset y artefacto final.

El autor insiste en que no se trata de una mejora demostrada de capacidades: solo se ejecuto un QLoRA smoke de dos pasos con perdida finita de 1,9480341076850891 y 2.452 registros de entrenamiento separados de 130 de validacion. La model card advierte explicitamente de que el modelo emite datos de entrenamiento, se habla a si mismo y realiza acciones autonomas no deseadas, y lo marca como no apto para produccion.

En el contexto actual de modelos locales en formato GGUF para `llama.cpp`, LM Studio o KoboldCpp, esta ficha interesa sobre todo como caso de estudio de ingenieria reproducible (hashes, rollback, evaluacion congelada, licencia MIT, distribucion por BitTorrent) mas que como candidato de despliegue real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Phi-4 Mini (base `microsoft/Phi-4-mini-instruct`, revision `cfbefacb99257ffa30c83adab238a50856ac3083`); detalles de capas y atencion no disponibles |
| Parametros totales | 3.836.021.856 (3,8 B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (`OpenZero-Ouroboros-3.8B-Q4_K_M.gguf`); origen en QLoRA sobre FP16 con `safe_merge=True` |

## Arquitectura y entrenamiento
El modelo parte de `microsoft/Phi-4-mini-instruct` y se ajusta con QLoRA en dos pasos (smoke de entrenamiento), con 2.452 registros de entrenamiento y 130 de validacion verificados sin solapamiento exacto de filas (hashes SHA-256 documentados: entrenamiento `18e803cd06105aaa9c2279501408093ef8d941ad7d4ce22d8c50a7b0abaa933d`, validacion `04cf96f35c065413d37395161a8d5a6c8ee3adca1a5b4fcb402684dc884caecf`). Se excluyeron de las entradas de entrenamiento fuentes de fusion, salidas de profesor, evaluacion bloqueada, candidatos rechazados, Ministral y Gemma 31B fallidos.

La innovacion declarada no es algorítmica sino de proceso: seleccion de candidatos reproducible con revision padre, hashes de adaptador y dataset, resultados de evaluador, versiones anteriores inmutables y puntero de rollback. El adaptador tiene hash SHA-256 `72f1644402e773ca9db12f9a3ccf76e9d362348d8e312cc84758e465c45cf024` y la fusion se hizo en FP16. La cuantizacion se genero con `llama.cpp` b10451 (commit `10bf611e533d81f739128304991c5e133c6aebd8`). El autor aclara que el modelo no sobrescribe autonomamente sus pesos base, evaluador, reglas de gobierno ni releases previos; el termino "self-improving" describe el flujo de generacion de candidatos, no autoactualizacion autonoma.

## Capacidades
- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`).
- Razonamiento e instrucciones basicas heredadas de Phi-4-mini-instruct, con etiquetas think heredadas del modelo base (segun referencias de Phi-4).
- Soporte anunciado de function calling y orquestacion agentica en prototipos, siempre con validacion externa.
- Integracion con `llama-cli` en modo conversacional (`-cnv --single-turn --simple-io`).
- Ejecucion local en CPU y GPU mediante builds de `llama.cpp` compatibles con GGUF.
- Reproducibilidad verificable del artefacto (SHA-256 del GGUF, procedencia, ficheros de evidencia).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio ni tool calling en produccion.

## Casos de uso
- Prototipos locales de razonamiento y seguimiento de instrucciones: sirve para experimentar con un modelo de 3,8 B en Q4_K_M en estaciones de trabajo sin GPU dedicada, usando `llama.cpp` con `-ngl 0`.
- Estudios de reproducibilidad de QLoRA: permite replicar el pipeline (adaptador, hashes, fusion FP16, cuantizacion GGUF) y auditar cada paso frente al base oficial `Phi-4-mini-instruct`.
- Evaluacion comparativa frente al base: el autor recomienda evaluarlo siempre contra el base oficial para el workload concreto; util como control en experimentos de ajuste fino a pequena escala.
- Prototipos de orquestacion agentica con validacion externa: apto para probar esquemas tipados y controladores deterministas alrededor de la generacion de texto, nunca conectado directamente a actuadores.
- Demostracion de distribucion descentralizada: el release incluye torrent, magnet URI y web seed, util para ejercicios de publicacion reproducible de pesos fuera de CDN.
- Investigacion de fallos de ajuste fino: por su comportamiento documentado (emision de datos de entrenamiento, autocharla), es util como caso negativo en estudios de sobreajuste con pocos pasos.

## Benchmarks y rendimiento
La model-index del autor declara `OpenZero Ouroboros 3.8B` con lista de resultados vacia (`results: []`). La model card no publica MMLU, HumanEval, GSM8K ni otros benchmarks; el unico dato de evaluacion mencionado es que el base exacto obtuvo 0/10 en una suite estrecha de conformidad de control tipado de OpenZero, y el autor afirma que este release requiere evaluacion independiente posterior a la fusion.

| Benchmark | OpenZero Ouroboros 3.8B | Base oficial Phi-4-mini-instruct |
|---|---|---|
| Resultados publicados | No disponible (lista vacia) | No incluidos en esta ficha |
| Suite OpenZero de control tipado | Requiere evaluacion post-fusion | 0/10 |

Unico dato de rendimiento medido en la model card: 12,2 tok/s de prompt y 5,2 tok/s de generacion en una ejecucion registrada en CPU sobre Kaggle con `llama.cpp`. No hay mediciones de GPU.

## Requisitos de hardware
- VRAM estimada: al ser un unico GGUF Q4_K_M de 2,49 GB, cabe en GPUs con 3-4 GB de VRAM; en CPU pura la huella es de aproximadamente 2,5 GB de RAM mas overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para descarga completa con `-ngl`; no se han publicado mediciones especificas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en el rango de 4 GB o superior (por ejemplo, series RTX x050 y superiores en memoria); con `-ngl 0` funciona integramente en CPU.
- Opciones de despliegue: `llama.cpp` (probado en b10451), LM Studio, KoboldCpp y runtimes compatibles con GGUF; el tag `transformers` figura en metadatos, aunque el repo solo publica pesos GGUF.
- Latencia y throughput: 12,2 tok/s de prompt y 5,2 tok/s de generacion en CPU (Kaggle); sin cifras de GPU ni de memoria de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenZero Ouroboros 3.8B (Q4_K_M GGUF) | 3,836 B | No disponible | Experimental, no para produccion | MIT | HF, torrent/magnet |
| microsoft/Phi-4-mini-instruct (base) | Aprox. 3,8 B (misma base) | No disponible en esta ficha | Oficial | MIT | HF |
| Ministral (familia) | No disponible para comparacion directa | No disponible | Referenciado solo como fuente excluida del entrenamiento | No disponible en esta ficha | No disponible en esta ficha |
| Gemma 31B | 31 B | No disponible | Referenciado como candidato fallido excluido | No disponible en esta ficha | No disponible en esta ficha |

No se dispone de datos comparativos de rendimiento entre estos modelos; la model card solo recomienda comparar directamente contra el base oficial.

## Limitaciones y advertencias
- Solo se ejecuto un QLoRA smoke de dos pasos; no se ha demostrado ninguna mejora material de capacidades respecto al base.
- Aviso explicito del autor: el modelo emite datos de entrenamiento, se habla a si mismo y realiza acciones autonomas no deseadas; marcado como no apto para produccion.
- Riesgo alto de alucinacion en hechos, acciones, herramientas y estados de finalizacion; no conectar la salida directamente a actuadores criticos para la seguridad.
- Solo soporta ingles; el contexto maximo no esta documentado.
- El base exacto obtuvo 0/10 en una suite estrecha de control tipado, y este release carece de evaluacion independiente post-fusion.
- Licencia MIT heredada del base, sin clausulas adicionales conocidas; el autor declara no contar con respaldo de MOD, UKRI, Microsoft, OpenAI ni otras instituciones.
- Excluye explicitamente fuentes de entrenamiento adicionales (fusion, profesor, evaluacion bloqueada, Ministral, Gemma 31B fallidos), lo que limita su generalidad fuera del proposito de experimento.
- Recomendacion del autor: validacion con esquemas tipados, controladores deterministas, autorizacion, limites, monitorizacion y parada de emergencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shafire/OpenZero-Ouroboros-3.8B-GGUF
- Archivo GGUF (revision fijada): https://huggingface.co/shafire/OpenZero-Ouroboros-3.8B-GGUF/resolve/e058e5891c8e9c6001c4dcd20f79ff5bec6f2b30/OpenZero-Ouroboros-3.8B-Q4_K_M.gguf
- Torrent: https://huggingface.co/shafire/OpenZero-Ouroboros-3.8B-GGUF/resolve/main/OpenZero-Ouroboros-3.8B-Q4_K_M.gguf.torrent?download=true
- Magnet URI: https://huggingface.co/shafire/OpenZero-Ouroboros-3.8B-GGUF/raw/main/OpenZero-Ouroboros-3.8B-Q4_K_M.magnet.txt
- Ficha en Academic Torrents: https://academictorrents.com/details/4633acd1017d761607c6bf622556c89470f130d2
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Revision base fijada: `cfbefacb99257ffa30c83adab238a50856ac3083`
- Ficheros de evidencia del repo: `SHA256SUMS`, `OpenZero-Ouroboros-3.8B-GGUF-Evidence.json`, `OpenZero-Ouroboros-3.8B-hero.png`
- SHA-256 del GGUF: `37bc691d36db8ab664dc740aaa030fab3520339bc646608377e4e52e5db5f51f`
- Runtime: `llama.cpp` b10451, commit `10bf611e533d81f739128304991c5e133c6aebd8`
