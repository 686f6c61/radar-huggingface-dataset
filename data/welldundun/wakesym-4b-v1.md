# WellDunDun/wakesym-4b-v1

## Resumen

WakeSym-4B v1 es un adaptador LoRA de PEFT, publicado bajo licencia Apache-2.0, que se monta sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla WellDunDun y su funcion concreta es actuar como modelo de decision: dado un mensaje entrante de Slack o correo electronico y una lista de agentes especialistas candidatos, decide para cada candidato si debe "despertar" (recibir el mensaje) o permanecer en silencio. Es, por tanto, un enrutador de activacion para sistemas multiagente, no un modelo generativo de proposito general.

La propuesta tecnica se centra en la invariancia de permutacion: cada candidato se evalua en una posicion focal canonica frente a las descripciones del resto de candidatos ordenadas canonicamente, y la decision se lee de la probabilidad calibrada de dos tokens (`choice#A` frente a `choice#B`). El autor reporta 0/616 cambios de decision en barreras de permutacion y una precision del 94,93 % en paridad binaria entre MLX 4 bits y BF16 alojado.

Es relevante ahora porque los sistemas multiagente con muchos especialistas necesitan un mecanismo barato y determinista para decidir a quien se dirige cada mensaje sin invocar a un modelo frontera en cada turno. El adaptador ocupa 123,8 MiB con rango 16 y se apoya en un modelo base de 4B, lo que permite ejecutarlo en portatiles Apple Silicon o GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rango 16, `lora_alpha=32`, escala efectiva 2.0) sobre Qwen/Qwen3.5-4B |
| Parametros totales | 248 pares de tensores LoRA sobre un modelo base de 4B; parametros del adaptador no disponibles en detalle |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | BF16 (adaptador), 4 bits MLX fusionado, Q4_K_M GGUF |
| Idiomas soportados | No disponible (heredados del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con `lora_alpha=32` (escala efectiva 2.0) y 248 pares de tensores, montado sobre el transformer Qwen/Qwen3.5-4B. La innovacion central no esta en la arquitectura de la red, sino en el esquema de prompting y lectura de salida: cada agente candidato se coloca en una ranura focal canonica frente a las descripciones del resto de candidatos ordenadas de forma canonica, y el modelo produce una probabilidad calibrada sobre dos tokens (`choice#A` para despertar y `choice#B` para permanecer en silencio). Ese diseno garantiza invariancia exacta a la permutacion de la lista de candidatos.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. Si se documenta que el entrenamiento se realizo con `K = 2` candidatos y que el modelo generaliza a tamanos de plantilla no vistos (`K = 3` en correos archivados reales). El adaptador tiene un SHA-256 que empieza por `b48522dcaffd1442`.

## Capacidades

- Decision binaria de activacion (despertar o permanecer en silencio) por agente candidato ante un mensaje entrante.
- Invariancia exacta de permutacion: 0/616 cambios de decision y `max |Δp| = 0.0000` bit a bit en cuatro suites de prueba.
- Generalizacion a tamanos de plantilla `K` no vistos durante el entrenamiento (entrenado con `K = 2`, evaluado con `K = 3`).
- Procesamiento de mensajes de correo electronico y de Slack.
- Calibracion de probabilidad de dos tokens con umbral binario a 0,5.
- Compatibilidad con despliegue local en 4 bits (MLX) y en GGUF (Ollama), con paridad cercana al BF16 alojado.
- No disponible: generacion de texto libre, codigo, matematicas, vision, audio, tool calling generico o modo de razonamiento extendido mas alla de la tarea de decision.

## Casos de uso

- Enrutamiento de incidencias en sistemas multiagente: el modelo recibe cada mensaje entrante y la lista de especialistas disponibles y decide que subconjunto de agentes debe activarse, evitando invocar a todos en cada turno.
- Buzon de soporte con triaje por especialista: cada correo entrante se evalua contra los agentes de soporte (facturacion, red, cuentas) y solo se despierta al que corresponde, lo que reduce coste de inferencia frente a un modelo frontera por mensaje.
- Orquestacion de bots de Slack: el adaptador decide si un agente silencioso debe intervenir en un hilo, con la garantia de que el orden en que se listan los agentes no altera la decision.
- Despliegue en portatil con MLX 4 bits: el adaptador fusionado ocupa 3,064 GiB y consume 3,83 a 4,78 GiB de memoria Metal, con 401,6 ms por candidato y 805,7 ms por turno con `K = 2`, lo que permite prototipar enrutadores localmente sin coste de API.
- Servicio en servidor con Ollama y Q4_K_M: el GGUF pesa 2,523 GiB e incluye Modelfile de Ollama, adecuado para entornos on-premise con requisitos de privacidad.
- Evaluacion de regresion de enrutadores: las pruebas de minimal pairs (96 turnos retenidos, 50/50 correo y Slack) sirven como suite de referencia para comparar estrategias de enrutamiento en produccion.
- Ahorro de coste en pipelines de agentes: el autor reporta 2,5 veces mas recall a 0 falsos despertares que modelos zero-shot de 397B y 594B, con 3,3 veces menos coste.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| Invariancia de orden | 0/616 cambios de decision, `max |Δp| = 0.0000` | 4 suites, 616 turnos permutados |
| Correos archivados reales (`K = 3`) | 16/32 positivos detectados en las 3 ranuras; 3/76 falsos despertares; 88/108 exactos | 120 correos de confirmacion retenidos, 32 positivos reales, zero-shot desde entrenamiento con `K = 2`, MLX 4 bits |
| Correos archivados reales (BF16 alojado) | 4/76 falsos despertares | Mismas 120 muestras |
| Minimal pairs 4 vias | 35-36/48 recall con 0 falsos despertares | 96 turnos retenidos, 50/50 correo y Slack |
| Baseline flat-prompt | 0/14 en la ranura 2 | Misma tarea |
| Paridad MLX 4 bits frente a BF16 | 94,93 % paridad binaria a 0,5; deriva mediana de 3,05 pp | 216 turnos, 552 evaluaciones de candidato |
| Latencia y memoria MLX 4 bits | 401,6 ms/candidato; 805,7 ms/turno (`K = 2`); 3,83-4,78 GiB VRAM Metal | Apple Silicon, coste 0 USD por 1.000 llamadas |

## Requisitos de hardware

- Adaptador PEFT: 123,8 MiB en disco; requiere cargar el modelo base Qwen/Qwen3.5-4B en BF16 (VRAM no disponible en la informacion proporcionada, pero el adaptador se aplica sobre los pesos del base).
- Fusionado 4 bits Apple Silicon MLX: 3,064 GiB en disco y 3,83 a 4,78 GiB de VRAM Metal en ejecucion.
- GGUF Q4_K_M: 2,523 GiB en disco, compatible con Ollama mediante el Modelfile incluido.
- GPU recomendadas: Apple Silicon con Metal para la version MLX; GPU NVIDIA y AMD no documentadas para este adaptador en la informacion disponible.
- Cabe en GPU de consumo: si, en Apple Silicon mediante MLX 4 bits; para el modelo base en BF16 no hay datos publicados de requisitos.
- Opciones de despliegue: PEFT, MLX 4 bits fusionado, llama.cpp/Ollama con GGUF. No se documenta soporte de vLLM ni TGI.
- Latencia: 401,6 ms por candidato y 805,7 ms por turno con `K = 2` en MLX 4 bits en Metal. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento en minimal pairs | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WakeSym-4B v1 | Adaptador LoRA sobre 4B | 123,8 MiB (adaptador), 3,064 GiB MLX 4 bits, 2,523 GiB GGUF | No disponible | 35-36/48 recall con 0 falsos despertares | Apache-2.0 | PEFT, MLX, GGUF |
| Qwen/Qwen3.5-4B | Modelo base | 4B | No disponible | No disponible como enrutador zero-shot | No disponible | Hugging Face |
| Qwen3.5-397B-A17B | Modelo frontera | 397B | No disponible | Peor que WakeSym con 2,5 veces menos recall a 0 falsos despertares; coste 3,3 veces mayor | No disponible | No disponible |
| Inkling-2-Small | Modelo frontier | 594B | No disponible | Peor que WakeSym con 2,5 veces menos recall a 0 falsos despertares; coste 3,3 veces mayor | No disponible | No disponible |

## Limitaciones y advertencias

- Es un adaptador de decision binaria, no un modelo generativo; no admite otros usos sin reentrenamiento o sin emplear solo el modelo base.
- El alcance documentado se limita a correo electronico y Slack; no hay datos de generalizacion a otros formatos de mensaje.
- Los datos de idiomas no estan publicados; no se garantiza el comportamiento fuera del ingles observado en los ejemplos.
- Los positivos detectados en el conjunto real de `K = 3` son 16 de 32, es decir, se escapa la mitad de los despertares reales; los falsos despertares son bajos (3/76 en MLX, 4/76 en BF16), por lo que el sistema favorece el silencio.
- Existe una deriva de 3,05 pp de mediana entre MLX 4 bits y BF16 alojado; en produccion conviene fijar un entorno y calibrar el umbral.
- La latencia de 401,6 ms por candidato crece linealmente con el numero de agentes candidatos.
- No hay informacion sobre sesgos, alucinaciones ni restricciones adicionales de licencia mas alla de Apache-2.0.
- El modelo depende totalmente de Qwen/Qwen3.5-4B; los cambios de licencia o retirada del modelo base afectarian al despliegue.
- Repositorio con 45 descargas y 0 likes en el momento de la consulta, lo que indica validacion externa escasa.

## Enlaces

- Hugging Face (adaptador PEFT): https://huggingface.co/WellDunDun/wakesym-4b-v1
- Hugging Face (MLX 4 bits fusionado): https://huggingface.co/WellDunDun/wakesym-4b-v1-4bit-mlx
- Hugging Face (GGUF Q4_K_M): https://huggingface.co/WellDunDun/wakesym-4b-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub y CLI: https://github.com/WellDunDun/wakesym
- Blog del autor: https://danielpetro.dev/blog/wakesym-order-invariant-wake-routing/
- Preprint: https://danielpetro.dev/assets/blog/wakesym/wakesym_paper.pdf
