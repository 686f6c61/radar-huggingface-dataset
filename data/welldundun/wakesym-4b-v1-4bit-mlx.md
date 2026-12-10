# WellDunDun/wakesym-4b-v1-4bit-mlx

## Resumen

WakeSym-4B v1 es un modelo de decisión especializado en enrutamiento de activación (wake routing) para sistemas multiagente, derivado del modelo base Qwen/Qwen3.5-4B mediante un adaptador LoRA de tipo "candidate-centric". Lo desarrolla WellDunDun y se distribuye aquí como pesos MLX cuantizados a 4 bits, ya fusionados y listos para ejecutar de forma totalmente offline en Apple Silicon a través de la librería mlx-lm. El problema que aborda es concreto: decidir, en un flujo multiagente, si un agente debe "despertar" ante un turno entrante, evaluando candidatos de forma invariante al orden.

El modelo tiene 4.205.751.296 parámetros totales (aproximadamente 4,2 mil millones) y un repositorio de 3,3 GB, con pesos de 3.064 GiB en formato 4-bit MLX. Su relevancia actual reside en que ofrece una alternativa local, sin coste de API, a modelos mucho más grandes para una tarea de clasificación/decisión acotada, con métricas publicadas de paridad frente a BF16 alojado y de invariancia al orden de los turnos.

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B) con adaptador LoRA de enrutamiento fusionado |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (pesos publicados); existe variante Q4_K_M GGUF en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 4-bit); GGUF Q4_K_M disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,2 mil millones de parámetros, sobre el que se aplica un adaptador LoRA de tipo "candidate-centric wake-routing" (WakeSym). El adaptador PEFT original pesa 123,8 MiB y aquí se distribuye ya fusionado con el modelo base y cuantizado a 4 bits para MLX. La innovación principal es el diseño de decisión invariante al orden: el modelo evalúa candidatos de forma que el resultado no depende de la permutación de los turnos, lo que la model card verifica con 616 turnos permutados en 4 suites y 0 cambios de decisión (máxima diferencia de probabilidad de 0,0000, bit a bit).

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La model card menciona entrenamiento con K = 2 (pocos ejemplos) y evaluación zero-shot con K = 3 sobre correos archivados, lo que sugiere un enfoque de aprendizaje con pocas muestras. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Decisión de activación (wake routing) en sistemas multiagente: determina si un agente debe responder ante un turno entrante.
- Evaluación de candidatos con invariancia al orden de los turnos (verificada bit a bit).
- Clasificación binaria de decisión con umbral (paridad binaria@0,5 frente a BF16).
- Aprendizaje con pocos ejemplos (K = 2 en entrenamiento, generalización zero-shot a K = 3).
- Procesamiento de turnos de distinto origen (correo electrónico y Slack, según los conjuntos de evaluación).
- Ejecución totalmente offline en Apple Silicon mediante mlx-lm.
- No se documentan capacidades de generación abierta, código, matemáticas, visión, audio, tool calling ni modo de razonamiento explícito; el modelo está orientado a la tarea de decisión.

## Casos de uso

- Enrutamiento de activación en sistemas multiagente: el modelo decide, para cada turno entrante, qué agente candidato debe despertar; su invariancia al orden garantiza decisiones estables independientemente de la secuencia de turnos.
- Triaje de correo electrónico entrante: con K = 3 correos archivados como contexto, clasifica correos de confirmación; la model card reporta 16 de 32 positivos reales detectados en los 3 slots con 3 falsos despertares de 76 en MLX local 4-bit.
- Filtrado de notificaciones en Slack: los conjuntos de evaluación incluyen turnos de Slack al 50 %, por lo que el modelo es adecuado para decidir si una mención o mensaje requiere intervención de un agente.
- Despliegue local sin coste de API: con 0 USD por cada 1000 llamadas y ejecución offline, encaja en flujos donde la privacidad o el coste impiden usar APIs alojadas.
- Evaluación de pares mínimos en producción: útil para validar decisiones de enrutamiento con pares mínimos de 4 vías (recall de 35-36 de 48 con 0 falsos despertares exactos).
- Prototipado en portátiles Apple Silicon: con 3,83-4,78 GiB de VRAM Metal pico y 401,6 ms por candidato, permite iterar localmente sin GPU dedicada.
- Sustitución de modelos grandes en tareas acotadas: la model card indica un recall 2,5 veces mayor que Qwen3.5-397B-A17B e Inkling-2-Small en zero-shot, con un coste 3,3 veces menor, para la tarea de pares mínimos.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Invariancia al orden (616 turnos permutados, 4 suites) | 0/616 cambios de decisión; max abs(Δp) = 0,0000 |
| Correos archivados reales K = 3 (120 correos de confirmación held-out, 32 positivos reales, zero-shot desde K = 2) | 16/32 detectados en los 3 slots; 3/76 falsos despertares; 88/108 exactos en MLX local 4-bit; 4/76 falsos despertares en BF16 alojado |
| Pares mínimos de 4 vías (96 turnos held-out, 50/50 correo y Slack) | 35-36/48 de recall con 0 falsos despertares exactos (2,5 veces más que zero-shot Qwen3.5-397B-A17B e Inkling-2-Small, con coste 3,3 veces menor) |
| Paridad MLX 4-bit local (216 turnos de confirmación, 552 evaluaciones de candidatos) | 94,93 % de paridad binaria@0,5 frente a BF16 alojado; deriva mediana de 3,05 pp; 401,6 ms por candidato; 805,7 ms por turno para K = 2; 3,83-4,78 GiB de VRAM Metal pico; 0 USD por 1000 llamadas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,83-4,78 GiB de VRAM Metal pico en la variante 4-bit MLX local (medido en la model card).
- GPU recomendadas: Apple Silicon (requisito de la librería mlx); el repositorio GGUF Q4_K_M (2,523 GiB) permite otras plataformas.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos unos 5 GiB de memoria unificada disponibles; también en GPU de consumo vía GGUF Q4_K_M.
- Opciones de despliegue: mlx-lm (vía CLI wakesym con extra [mlx]), Ollama con el Modelfile del repositorio GGUF.
- Latencia y throughput: 401,6 ms por candidato y 805,7 ms por turno para K = 2 en MLX local 4-bit; el resto de plataformas no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WakeSym-4B v1 (este) | 4,2 B | no disponible | 35-36/48 recall con 0 falsos despertares en pares mínimos | apache-2.0 | MLX 4-bit, GGUF, LoRA PEFT |
| Qwen3.5-397B-A17B (zero-shot) | 397 B (17 B activos) | no disponible | Recall inferior (referencia: 2,5 veces menor que WakeSym) | no disponible | no disponible |
| Inkling-2-Small (zero-shot) | 594 B | no disponible | Recall inferior (referencia: 2,5 veces menor que WakeSym) | no disponible | no disponible |

La comparación se limita a los datos que la model card aporta; no hay cifras absolutas de los modelos de referencia ni de otras alternativas de 4 B.

## Limitaciones y advertencias

- Modelo especializado: está entrenado para la tarea de decisión de wake routing; no se documentan capacidades generales de generación, código o matemáticas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la model card; al tratarse de un clasificador de decisión, el riesgo se traduce en falsos despertares (3/76 en MLX local, 4/76 en BF16 alojado).
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen/Qwen3.5-4B.
- Caveat de producción: la paridad con BF16 es del 94,93 % (deriva mediana de 3,05 pp), por lo que las decisiones pueden diferir ligeramente de la versión alojada; conviene validar el umbral en el dominio propio.
- Dependencia de plataforma: la variante MLX requiere Apple Silicon; para otras plataformas debe usarse el GGUF.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/WellDunDun/wakesym-4b-v1-4bit-mlx
- Adaptador LoRA PEFT: https://huggingface.co/WellDunDun/wakesym-4b-v1
- GGUF Q4_K_M + Ollama Modelfile: https://huggingface.co/WellDunDun/wakesym-4b-v1-GGUF
- Repositorio GitHub y CLI: https://github.com/WellDunDun/wakesym
- Entrada de blog: https://danielpetro.dev/blog/wakesym-order-invariant-wake-routing/
- Preprint de investigación (PDF): https://danielpetro.dev/assets/blog/wakesym/wakesym_paper.pdf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
