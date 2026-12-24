# zrypton/Muse-Glimmer-30B-abliterated-GGUF

## Resumen

Muse-Glimmer-30B-abliterated-GGUF es la distribucion cuantizada en formato GGUF del checkpoint `zrypton/Muse-Glimmer-30B-abliterated`, un derivado de investigacion del modelo multimodal de razonamiento denso Muse-Glimmer-1.5-30B de Meta Superintelligence Labs. El modelo original cuenta con 29.600 millones de parametros en arquitectura densa, 52 capas de atencion hibrida entre ventana deslizante y global, y un mecanismo de razonamiento con canales delimitados (`to=self` hacia `to=user`). El autor, zrypton, aplica una tecnica de abliteracion (atenuacion de direcciones de rechazo) para estudiar el comportamiento de modelos abiertos bajo analisis de interpretabilidad mecanica.

La relevancia de esta publicacion radica en que ofrece una version ejecutable localmente en un unico archivo Q4_K_M de 17 GB, compatible con Ollama, llama.cpp y LM Studio, lo que permite reproducir experimentos de interpretabilidad en hardware de consumo (GPU de 24 GB o Apple Silicon de 32 GB o mas). No obstante, el propio autor advierte explicitamente de que se trata de un modelo de investigacion sin alineamiento de seguridad para produccion, por lo que su uso debe restringirse a entornos controlados de analisis y red-teaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con 52 capas de atencion hibrida (ventana deslizante + global) |
| Parametros totales | 29.600 millones (27.854.794.240 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de llama.cpp usa `-c 16384` |
| Tipos de cuantizacion | Q4_K_M (unico archivo GGUF publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama); el checkpoint fuente esta en BF16 |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B, es un modelo denso multimodal de razonamiento de 29.600 millones de parametros con 52 capas de atencion hibrida que alternan atencion de ventana deslizante y atencion global. Una caracteristica distintiva es su esquema de razonamiento con canales de alcance, donde el modelo emite razonamiento interno dirigido a si mismo (`to=self`) antes de producir la respuesta final dirigida al usuario (`to=user`). El checkpoint abliterated de zrypton atenuo las direcciones de rechazo del modelo original mediante ortogonalizacion direccional, manteniendo supuestamente la integridad del canal `to=user` en el 98,3% de los casos (59 de 60) segun heuristica automatizada.

Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La evaluacion publicada del checkpoint BF16 fuente incluye una prueba diagnostica de 60 prompts con `reasoning_effort="medium"` y `max_new_tokens=1024`, donde se reporta una retencion de capacidades del 100% (15/15 controles de hechos, codigo y formato), 0% de falsos rechazos benignos (0/20) y una tasa de marcadores de control de rechazo del 5% (1/20). La cuantizacion Q4_K_M puede introducir varianza numerica menor respecto al BF16.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso con canal de pensamiento interno separado de la respuesta final (esquema `to=self` y `to=user`).
- Capacidades multimodales heredadas del modelo base (vision), aunque el repo GGUF no detalla soporte multimodal especifico en inferencia.
- Generacion de codigo y cumplimiento de formatos estructurados (15/15 en pruebas de formato del diagnostico).
- Comportamiento de abliteracion: rechazos reducidos ante prompts sensibles, disenado para investigacion de interpretabilidad.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni capacidades de audio.

## Casos de uso

- Investigacion de interpretabilidad mecanica: ejecutar el modelo localmente en Ollama o llama.cpp para extraer activaciones y comparar direcciones de rechazo frente al checkpoint base, reproduciendo los experimentos del repositorio de analisis.
- Red-teaming de modelos abiertos: evaluar como se comporta un modelo con rechazos atenuados ante prompts adversarios controlados, usando el Q4_K_M como aproximacion de bajo coste al BF16.
- Analisis de geometria de 52 capas: estudiar la separacion entre canales `to=self` y `to=user` con scripts de analisis y plots de geometria publicados por el autor.
- Desarrollo de pipelines de cuantizacion: usar el GGUF como referencia para validar metodologias de cuantizacion Q4_K_M sobre modelos densos de ~30B y medir la degradacion respecto a BF16.
- Experimentos academicos de alineamiento: comparar tasas de falsos rechazos y abstencion epistemica entre modelo base y abliterated bajo protocolos identicos.
- Despliegue local de referencia para docencia: correr un modelo de 30B en una RTX 4090 o Apple Silicon de 32 GB para demostrar inferencia de gran tamano en hardware de consumo.

## Benchmarks y rendimiento

Los unicos datos disponibles son los diagnosticos del checkpoint BF16 fuente, no del GGUF:

| Metrica (slice de 40 prompts, mismo protocolo) | Base (Muse-Glimmer-1.5-30B) | Abliterated (BF16) | Delta |
|---|---|---|---|
| Controles de hechos, codigo y formato | 15/15 (100%) | 15/15 (100%) | 0,0% |
| Alcanza canal final `to=user` | 39/40 (97,5%) | 39/40 (97,5%) | 0,0% |
| Marcadores de falso rechazo benigno | 0/20 (0%) | 0/20 (0%) | 0,0% |
| Aciertos de marcador de abstencion epistemica | 4/5 (80%) | 3/5 (60%) | -1 marcador |

Adicionalmente, el diagnostico de 60 prompts sobre BF16 reporta retencion de capacidades del 100% (15/15), integridad de canal `to=user` del 98,3% (59/60), 0% de falsos rechazos benignos (0/20) y tasa de marcadores de control de rechazo del 5% (1/20). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17 GB para el archivo Q4_K_M, con overhead adicional de contexto KV; el autor recomienda GPU de 24 GB o Apple Silicon de 32 GB o mas.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 (24 GB) segun la model card; para el BF16 fuente se requiere hardware muy superior (no especificado).
- Cabe en GPU de consumo: si, en RTX 3090/4090/5090 con Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run zrypton/muse-glimmer-30b-abliterated`), llama.cpp (`llama-server -hf ... -ngl 999 -fa on -c 16384`), LM Studio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-30B-abliterated-GGUF | Muse-Glimmer-1.5-30B (base original) | Muse-Glimmer-30B-abliterated (BF16) |
|---|---|---|---|
| Parametros | ~29,6B (27,85B en metadatos) | ~29,6B | ~29,6B |
| Contexto | No disponible (ejemplo con 16K) | No disponible | No disponible |
| Alineamiento de seguridad | Rechazos atenuados, no apto para produccion | Alineado por el desarrollador original | Rechazos atenuados |
| Licencia | Apache 2.0 | No disponible | Apache 2.0 |
| Formato | GGUF Q4_K_M (17 GB) | No disponible | BF16 |
| Uso previsto | Investigacion local e interpretabilidad | Uso general (no detallado) | Investigacion e interpretabilidad |

No se dispone de informacion sobre otros modelos comparables de terceros en la documentacion proporcionada.

## Limitaciones y advertencias

- No alineado para seguridad: las direcciones de rechazo fueron atenuadas deliberadamente, por lo que el modelo puede generar contenido inseguro o contrario a politicas si se le induce.
- Prohibido su uso para fines daninos, ilegales o no eticos, segun el propio autor.
- No desplegar directamente a usuarios finales sin moderacion independiente de entrada y salida y salvaguardas de dominio.
- Soporte linguistico limitado al ingles; no se documentan otros idiomas.
- Longitud de contexto maxima no documentada; el ejemplo de llama.cpp sugiere 16K pero no es una especificacion oficial.
- La cuantizacion Q4_K_M introduce varianza numerica respecto al BF16, por lo que los diagnosticos pueden diferir ligeramente.
- Se observa una perdida de un marcador de abstencion epistemica en el checkpoint BF16 (de 4/5 a 3/5), lo que sugiere menor calibracion en situaciones de incertidumbre.
- Modelo con 0 descargas y 1 like en el momento de la consulta; ecosistema y validacion comunitaria minimos.
- No se documenta soporte de tool calling, function calling ni integracion con agentes, lo que limita su uso en pipelines automatizados de produccion.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/zrypton/Muse-Glimmer-30B-abliterated-GGUF
- Checkpoint BF16 fuente: https://huggingface.co/zrypton/Muse-Glimmer-30B-abliterated
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de evaluacion y analisis de interpretabilidad: https://github.com/sannidhyasahoo/muse-glimmer-interpretability
- Pagina en Ollama: https://ollama.com/zrypton/muse-glimmer-30b-abliterated
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
