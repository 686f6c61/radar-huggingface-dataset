# vovy-ai/cue-v1-0.6b-mlx

## Resumen

CUE v1 (0.6B) es un modelo de seleccion de candidatos para agentes de macOS desarrollado por Vovy AI (Eli Serrano) y publicado en Hugging Face con licencia Apache-2.0. Se trata de un fine-tuning de `vllm-sr/Decision-2.0-Kai-0.6B`, a su vez derivado de `Qwen/Qwen3-0.6B`, orientado a ejecucion nativa en Apple Silicon mediante la libreria `mlx` y `mlx-swift`. Su funcion no es generar texto ni coordenadas de forma autorregresiva, sino realizar un unico pase de prefill sobre un maximo de K = 32 candidatos de accesibilidad (AX) proporcionados por el host, junto con una ranura neuronal dedicada de abstención, y devolver unicamente un indice de candidato o una abstención.

El modelo resuelve el problema de seleccionar el siguiente objetivo de interaccion en un entorno de escritorio macOS con latencia local baja, actuando como "System 1" bajo una frontera de host sin autoridad de ejecucion. Segun la model card, en un piloto de macOS con 3 aplicaciones (n = 19 tareas) se midieron aceleraciones de 1,6 a 2,5 veces sobre el paso completo, una reduccion de aproximadamente el 95% de tokens en la nube y unos 33 ms de inferencia local con Metal en Apple M6. El autor advierte explicitamente de que el modelo falla de forma severa (0/10) en aplicaciones web dinamicas no vistas.

La relevancia actual reside en su enfoque de "candidate selector" con abstención calibrada y empaquetado AWQ selectivo para Apple Silicon, pero tambien en sus advertencias de alcance: el 98,2% del corpus de entrenamiento es sintetico y el umbral de abstención se recalibro a posteriori.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-0.6B (fine-tuning de vllm-sr/Decision-2.0-Kai-0.6B); selector de un solo pase con ranura de abstención |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta K <= 32 candidatos AX por pase (longitud de contexto textual no disponible) |
| Tipos de cuantizacion | AWQ 8-bit con group size 32 (g32); politica de precision selectiva: FP16 en capas L0-L4 y proyecciones q/k/o y up/down (bundle canonico), FP16 en q_proj y down_proj con 141 modulos cuantizados (bundle de contingencia) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX / safetensors (bundles firmados con Ed25519, manifiesto `cue-artifact-manifest-v1`) |

## Arquitectura y entrenamiento

CUE v1 parte de `Qwen/Qwen3-0.6B` a traves del checkpoint intermedio `vllm-sr/Decision-2.0-Kai-0.6B`. En lugar de generar texto libre o coordenadas, el modelo ejecuta un unico pase de prefill sobre una lista de hasta 32 candidatos de accesibilidad suministrados por el host, mas una ranura neuronal de abstención, y produce una distribucion enmascarada con temperatura calibrada. La salida es unicamente un indice de candidato o una abstención, lo que elimina el coste de decodificacion autorregresiva.

El entrenamiento se realizo mediante SFT en FP32 sobre el corpus `vovy-ai/cue-v1-corpus-v3_1` (Apache-2.0), con una plantilla de prompt compacta (`cue-choice-slot-compact-v1`). Segun la model card, el corpus es mayoritariamente sintetico (98,2%) y el checkpoint reporta un 98,69% de precision en dev. La calibracion se aplico sobre logits enmascarados; el umbral de abstención final, theta = 0,80, se selecciono mediante recalibracion post-hoc despues de que el umbral preregistrado de 0,70 fallase la puerta de error UCB del 2,0% en el test bloqueado (2,95%). El modelo se distribuye en dos bundles firmados con Ed25519: `canonical-928m-awq/` (928,4 MiB) y `contingency-777m-awq/` (777,1 MiB).

## Capacidades

- Seleccion de candidatos de interfaz: elige un indice entre hasta 32 candidatos AX aportados por el host, sin decodificacion autoregresiva.
- Abstención calibrada: dispone de una ranura neuronal dedicada de abstención con umbral theta = 0,80 y temperatura tau = 1,859043 (bundle canonico).
- Ejecucion local en Apple Silicon via MLX / mlx-swift con Metal.
- Integracion con `CUENativeWorker` para captura nativa de accesibilidad en macOS (verificado en Apple M5 y M6).
- Capacidad de "tool calling" en sentido estricto: no disponible; el modelo devuelve solo un indice o una abstención, no llamadas libres a herramientas.
- Razonamiento multi-paso: no lo realiza internamente; se plantea como componente "System 1" bajo un planificador externo en la nube.
- Multilingue: solo ingles (en).
- Capacidades especiales: politica de precision selectiva con AWQ 8-bit g32, paridad `matrix_3x3` verificada (9/9 PASS, max delta p = 0,003935 en el bundle canonico), y verificacion criptografica de manifiesto Ed25519 antes de cargar pesos.
- Generacion de texto libre, codigo, matematicas o vision: no disponibles en este checkpoint.

## Casos de uso

- Automatizacion de escritorio macOS con latencia local: el modelo selecciona el siguiente elemento accesible (boton, campo, menu) en aplicaciones como Finder o TextEdit a partir de candidatos AX, con unos 33 ms p50 en Apple M6 y sin coste de decodificacion.
- Reduccion de tokenes en la nube en flujos de agente: segun la model card, logra reducir aproximadamente el 95% de tokens enviados a la nube en el piloto de 3 aplicaciones, al resolver localmente la seleccion del objetivo en lugar de delegarla al planificador remoto.
- Filtro previo a la ejecucion de acciones: actua como paso de seleccion bajo una frontera `HostGate` sin autoridad de ejecucion, con confirmacion dwell de 600 ms y comprobaciones de morfologia del objetivo antes del despacho.
- Ruta de abstención en entornos no familiares: cuando la puntuacion no alcanza el umbral theta = 0,80, el modelo se abstiene y el enrutado de 3 niveles deriva la tarea a la nube o a reglas deterministas.
- Despliegue con restricciones de memoria en equipos Apple Silicon: el bundle de contingencia (777,1 MiB) reduce el suelo analitico de DRAM a unos 11,9 ms en un Apple M1 de 16 GB con 68,25 GB/s de ancho de banda, con un pico de soak de 1.085,4 MiB a 64 MiB de cache.
- Investigacion sobre selectores con abstención: el par de bundles y el corpus Apache-2.0 permiten reproducir el analisis de calibracion (tau, theta) y la paridad `matrix_3x3` frente al checkpoint FP32.
- Auditoria de seguridad de agentes: el manifiesto firmado con Ed25519 y la verificacion previa a la carga de pesos sirven como base para estudios de integridad de artefactos en pipelines de agentes locales.

## Benchmarks y rendimiento

| Metrica | Bundle canonico (928m-awq) | Bundle de contingencia (777m-awq) |
|---|---|---|
| Precisión en test bloqueado | 95,61% (0,00 pp frente a FP32) | 95,63% (-0,02 pp frente a FP32) |
| Precisión de abstención en test bloqueado | 90,82% | 90,94% |
| Error aceptado en test bloqueado (95% UCB, cobertura) | 1,52% (1,91% UCB, 74,1% cov) | 1,49% (1,89% UCB, 74,1% cov) |
| Tau calibrado / theta | 1,859043 / 0,80 | 1,859762 / 0,80 |
| Paridad `matrix_3x3` (max delta p) | 9/9 PASS (0,003935) | 8/9 (0,007926) |
| Pico de footprint en soak Metal de 1.000 pasos (Apple M6) | 1.167,2 MiB a 32 MiB de cache; 36,3 ms p50 | 1.085,4 MiB a 64 MiB de cache; 33,0 ms p50 |
| Precisión en dev | 98,69% | 98,69% |

Otras cifras reportadas en la model card: 0/10 en Realtime-Bench Web 10 (aplicaciones web no vistas), con un 30-54% de clics erroneos sobre señuelos lexicos con sobreconfianza (p entre 0,83 y 0,98); y 94,9% de precision offline en `app_disjoint` con aplicaciones web sinteticas. En el piloto de 3 aplicaciones se midio una aceleracion de 1,6-2,5 veces sobre el paso completo y un 18/19 de finalizacion explicita (19/19 pasiva). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: el bundle canonico ocupa 928,4 MiB en disco y alcanza 1.167,2 MiB de footprint con cache Metal de 32 MiB; el de contingencia ocupa 777,1 MiB en disco y 1.085,4 MiB con cache de 64 MiB.
- GPU probadas: Apple M6 (32 GiB de memoria unificada, macOS arm64) con Metal en vivo; captura AX nativa verificada tambien en Apple M5 (16 GiB).
- Apple M1 de 16 GB: a 68,25 GB/s de ancho de banda, la lectura de 928,4 MiB impone un suelo analitico de DRAM de >= 14,3 ms (55-90 ms p50 previstos bajo carga de escritorio concurrente); el bundle de contingencia reduce el suelo a >= 11,9 ms y el footprint de soak en 82 MiB.
- Compatibilidad con GPU de servidor (A100, H100, RTX 4090): no disponible; el checkpoint esta empaquetado para MLX / Apple Silicon.
- Opciones de despliegue: `mlx` (Python) y `mlx-swift` (nativo en macOS, con `CUENativeWorker`); vLLM, llama.cpp, Ollama y TGI no aparecen como soportados en la informacion disponible.
- Latencia y throughput: 33,0 ms p50 en Apple M6 con el bundle de contingencia y 36,3 ms p50 con el canonico; el throughput no esta reportado de forma explicita, aunque la ausencia de decodificacion implica un unico pase de prefill por paso.
- Recomendaciones obligatorias del autor: limitar la cache Metal con `--mlx-cache-limit-mib 32`, verificar el manifiesto Ed25519 antes de cargar pesos y mantener el modelo tras una frontera de host sin autoridad de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / candidatos | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CUE v1 0.6B (este modelo) | 0,6B | K <= 32 candidatos AX | 95,61% test bloqueado; 0/10 en Realtime-Bench Web 10; 33-36 ms p50 en M6 | Apache-2.0 | HF (vovy-ai/cue-v1-0.6b-mlx), 0 descargas |
| Qwen3-0.6B (base) | 0,6B | Longitud de contexto no disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face |
| Decision-2.0-Kai-0.6B (vllm-sr) | 0,6B | No disponible | No disponible | Apache-2.0 (indicada en la model card como derivada de Qwen3-0.6B) | Hugging Face |
| Modelos de computer use en la nube (referencia del piloto) | No disponible | No disponible | 17/19-19/19 en el piloto de 3 aplicaciones | No disponible | Servicio en la nube |

La model card compara el modelo con reglas deterministas (18/19 explicitas, 19/19 pasivas) y con modelos en la nube (17/19-19/19) en el mismo piloto, señalando que la finalizacion explicita uniforme ya estaba saturada por ambos. No se identifican en la informacion disponible otros selectores locales de 0,6B directamente comparables.

## Limitaciones y advertencias

- Regimen validado muy estrecho: las ganancias de latencia y tokens solo se midieron en un piloto de 3 aplicaciones macOS con n = 19 tareas, solapado con una porcion de entrenamiento de 41 filas de VM real.
- Fracaso severo en web dinamica no vista: 0/10 en Realtime-Bench Web 10, con un 30-54% de clics erroneos sobre señuelos lexicos con confianza entre 0,83 y 0,98 cuando el objetivo real queda fuera de la ventana de K <= 32 candidatos. El autor desaconseja explicitamente su uso como relé paso a paso bajo planificacion en la nube en aplicaciones web no vistas.
- Distribucion de entrenamiento con mayoria sintetica (98,2%): una precision offline del 94,9% en `app_disjoint` sintetico no predice la generalizacion en la web abierta.
- Recalibracion post-hoc: el umbral theta = 0,80 se eligio a posteriori tras fallar el umbral preregistrado de 0,70 la puerta UCB del 2,0% en el test bloqueado (2,95%).
- Frontera de seguridad obligatoria: el checkpoint no tiene autoridad de ejecucion y no debe conectarse directamente a APIs de entrada del sistema operativo. El autor exige un `HostGate` sin autoridad con `CommitLedger` HMAC en disco, dwell de confirmacion de 600 ms, comprobaciones de morfologia previas al despacho, un cortafuegos 0-S1 para credenciales y gestores de contraseñas, un prefiltro de colisiones lexicas (`detect_lexical_decoy_collision`), enrutado de derivacion conservador en 3 niveles y verificacion Ed25519 del manifiesto antes de cargar pesos.
- Idioma: solo ingles; el resto de idiomas no estan soportados de forma declarada.
- Salida restringida: no genera texto libre ni llamadas a herramientas; cualquier caso de uso que requiera generacion o razonamiento multi-paso debe resolverlo un componente externo.
- Carga operativa: se recomienda limitar la cache Metal a 32 MiB para evitar el crecimiento de la memoria unificada; en Apple M1 de 16 GB la latencia prevista puede llegar a 55-90 ms p50.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el sesgo hacia señuelos lexicos en ventanas truncadas esta documentado como modo de fallo.
- Riesgo de alucinacion: no aplica como generacion de texto, pero si como sobreconfianza en la seleccion de candidatos incorrectos (p entre 0,83 y 0,98 en señuelos).
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, con creacion y ultima actualizacion el 1 de enero de 2027; el paper asociado figura como preprint de arXiv pendiente de enlace.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vovy-ai/cue-v1-0.6b-mlx
- Modelo base intermedio: https://huggingface.co/vllm-sr/Decision-2.0-Kai-0.6B
- Modelo base original: https://huggingface.co/Qwen/Qwen3-0.6B
- Corpus de entrenamiento y auditoria: https://huggingface.co/datasets/vovy-ai/cue-v1-corpus-v3_1
- Repositorio de codigo: https://github.com/Vovy-AI/cue-v1
- Paper (arXiv preprint pendiente, enlace no disponible en la informacion proporcionada)
- Contacto del autor: research@vovy.ai
