# RX5950XT/silicon-based-girlfriend-v2

## Resumen

Silicon-based-girlfriend-v2 es un adaptador LoRA en tres etapas para generacion de texto en chino tradicional, orientado a roleplay conversacional adulto. Lo desarrolla el usuario RX5950XT y se monta sobre el modelo base huihui-ai/Huihui-Qwen3.5-9B-abliterated, una variante "abliterated" (sin rechazos de seguridad) de Qwen3.5-9B. El repositorio contiene unicamente los pesos del adaptador (PEFT/safetensors, 0,3 GB), no el modelo completo; para uso directo el autor recomienda descargar la version cuantizada en GGUF.

El modelo resuelve un problema muy concreto: mantener coherencia multi-turno y evitar la repeticion de contenido propio entre turnos en conversaciones de rol en chino tradicional. La relevancia tecnica no esta en el dominio (roleplay adulto) sino en la trazabilidad del entrenamiento: el autor documenta tres etapas encadenadas (SFT + dos rondas de GRPO), con curvas, evidencia de entrenamiento y un analisis honesto de como el SFT degrada la coherencia y el razonamiento matematico, y como el RL posterior recupera parte de ello.

Se trata de un modelo de investigacion con 0 descargas y 1 like en el momento de la consulta, pensado para quien quiera continuar el entrenamiento o estudiar la trayectoria de ajuste fino, no como un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B) con adaptadores LoRA PEFT en tres etapas encadenadas |
| Parametros totales | ~9B en el modelo base; adaptador LoRA de 87 MB por etapa (496 tensores / 248 modulos, bf16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens durante el entrenamiento SFT (`max_seq_len` 16384 con ventana por limite de turno); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible en este repositorio; el autor publica GGUF en el repo hermano `silicon-based-girlfriend-v2-GGUF` |
| Idiomas soportados | Chino (zh), con enfasis en chino tradicional de Taiwan |
| Licencia | Apache-2.0 (heredada del base) |
| Formato de pesos | PEFT/safetensors (adaptador); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de huihui-ai/Huihui-Qwen3.5-9B-abliterated, un Qwen3.5-9B con rechazos de seguridad eliminados. Sobre ese base se aplican tres adaptadores LoRA encadenados, no superpuestos: cada etapa se entrena sobre los pesos ya fusionados de la anterior. La secuencia es `sft` -> `grpo-v1` -> `grpo-v2`, y el orden importa (el autor advierte que invertirlo produce resultados incorrectos).

La etapa SFT usa LoRA r16, alpha 16, learning rate 1e-4, 1 epoca y 576 pasos, con `max_seq_len` 16384 y ventana por limite de turno. Aprende el formato y el estilo de roleplay, pero degrada la coherencia multi-turno (de 4,50 a 0,42 en la metrica del autor) y el razonamiento matematico. Las dos etapas GRPO usan LoRA r16, alpha 32, learning rate 2e-5 y KL 0,04, con 117 pasos cada una; la segunda incorpora preguntas multi-turno con contexto previo y una penalizacion por copiarse a si mismo entre turnos. El resultado: la repeticion larga baja del 18,8 % al 0 %, GSM8K sube del 57 % al 82 %, y la copia entre turnos pasa de 1-7 veces a 0. Solo se entrena la torre de lenguaje; la torre visual permanece congelada. El autor senala un coste aproximado de 26 USD en dos rondas de GRPO para recuperar el nivel del base que el SFT habia degradado, y atribuye la causa raiz a que el 9,9 % de las conversaciones del corpus contenian repeticion entre turnos.

## Capacidades

- Generacion de texto en chino tradicional dentro de conversaciones de rol multi-turno.
- Roleplay de personaje con continuidad entre turnos y sin copia literal de respuestas previas (objetivo principal del entrenamiento GRPO).
- Razonamiento matematico basico recuperado tras GRPO (GSM8K del 57 % al 82 % segun el autor).
- Capacidad multimodal heredada del base Qwen3.5-9B (torre visual congelada, no adaptada).
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de pensamiento ni etiquetas think en la model card.
- Capacidades de agente multi-paso: no disponibles.

## Casos de uso

- Investigacion de trayectorias de ajuste fino: el repositorio incluye `training-evidence/` por etapa (`trainer_state.json`, `run.log.gz`, `hardware_env.txt`, `requirements-lock.txt`, `remote_grpo.sh`), lo que permite reproducir y auditar el pipeline SFT + GRPO paso a paso.
- Estudio de mitigacion de repeticion en RL: la penalizacion por copia entre turnos y su efecto medible (-0,93 a -0,58 en recompensa) sirven como caso de referencia para disenar recompensas contra degeneracion en otros dominios.
- Base para continuar entrenamiento: al ser un adaptador PEFT ligero (87 MB por etapa), es adecuado para experimentar con nuevas rondas de RL o SFT sin partir del modelo completo.
- Roleplay conversacional en chino tradicional: uso directo mediante la version GGUF del repo hermano, con personajes y continuidad multi-turno.
- Analisis de compromisos SFT frente a RL: el autor documenta explicitamente que el SFT degrada coherencia y matematicas, y que dos rondas de GRPO recuperan parte; util para disenar curricula de entrenamiento.
- Evaluacion de modelos "abliterated": permite estudiar el comportamiento de un base sin rechazos de seguridad tras ajuste de dominio, con evidencia de entrenamiento publicada.
- Prototipado de filtros de datos: el hallazgo de que el 9,9 % de conversaciones con repeticion entre turnos causo el problema sugiere usar el dataset como caso de prueba para disenar guardianes de calidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible. El autor reporta metricas internas de entrenamiento:

| Metrica | Antes | Despues |
|---|---|---|
| Repeticion larga | 18,8 % | 0 % |
| GSM8K | 57 % | 82 % |
| Copia entre turnos | 1-7 veces | 0 veces |
| Coherencia multi-turno (metrica del autor) | 4,50 (base) -> 0,42 (tras SFT) -> 4,44 (tras GRPO v2) | — |
| Recompensa por copia propia (v2) | -0,93 | -0,58 |
| Longitud de respuesta (v2) | 662 tokens | 418 tokens |
| KL respecto al modelo de referencia | 0 | 0,012-0,016 |

El autor advierte que la curva de recompensa de GRPO no debe interpretarse como curva de aprendizaje, porque cada pregunta aparece una sola vez por epoca y la variacion mezcla dificultad y progreso; la metrica fiable es la reduccion de la penalizacion por copia entre turnos.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, un modelo de ~9B en bf16 requiere aproximadamente 18-20 GB de VRAM; en cuantizacion de 4 bits, del orden de 6-8 GB, aunque estos valores no los publica el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor menciona entrenamiento en "租卡机" (alquiler de GPU) sin especificar modelo; `hardware_env.txt` por etapa contiene GPU, driver y version de CUDA.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion GGUF del repo hermano, que no se detalla aqui.
- Opciones de despliegue: el autor recomienda GGUF (compatible con llama.cpp/Ollama y similares) para uso directo; los adaptadores PEFT se cargan con `transformers` + `peft` y se fusionan secuencialmente (`merge_and_unload`). vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.
- Advertencia de fusion: `transformers` no carga los 15 tensores `mtp.*` y `save_pretrained` los omite silenciosamente; hay que comparar la lista de tensores tras guardar.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (adaptadores LoRA de roleplay en chino sobre Qwen3.5-9B) ni benchmarks cruzados. El propio autor referencia versiones de la misma familia (v1 de 4B, v2.1 de 9B y v3 de 12B), pero sin tabla comparativa de rendimiento.

## Limitaciones y advertencias

- Contenido adulto: el autor declara explicitamente que es un modelo de roleplay para adultos, entrenado con datos sinteticos y destinado solo a investigacion.
- Version obsoleta: la model card indica que v2 es una version antigua y recomienda usar v3 (12B) para uso general.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el dominio de roleplay y el base "abliterated" (sin rechazos de seguridad) aumentan el riesgo de respuestas no veraces o inapropiadas.
- Sesgos: no documentados; el corpus es sintetico y en chino tradicional de Taiwan, lo que limita la generalizacion a otros registros o variantes del chino.
- Idioma: solo chino (zh); no hay soporte declarado para castellano ni otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el contenido adulto y la naturaleza "abliterated" del base pueden incumplir politicas de plataformas o legislacion local; el autor restringe a investigacion.
- Caveat de produccion: el orden de fusion de las tres etapas es critico; fusionar mal o saltarse una etapa produce resultados incorrectos. Ademas, la omision silenciosa de tensores `mtp.*` al guardar puede romper la carga en motores de inferencia.
- El SFT degrada coherencia multi-turno y matematicas; solo tras dos rondas de GRPO se recupera parcialmente, por lo que el adaptador tal cual no es apto para tareas de razonamiento general.
- Repositorio con 0 descargas y 1 like: sin validacion de la comunidad ni soporte mantenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2
- Dataset: https://huggingface.co/datasets/RX5950XT/silicon-based-girlfriend-dataset
- Coleccion de la serie: https://huggingface.co/collections/RX5950XT/silicon-based-girlfriend-6af8ba11a81fe397ad47da0d
- GGUF v2: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2-GGUF
- GGUF v2.1: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2.1-GGUF
- GGUF v3: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v3-GGUF
- Adapter v2.1: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2.1
- Adapter v3: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v3
- Adapter v1: https://huggingface.co/RX5950XT/silicon-based-girlfriend
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Apoyo al autor: https://ko-fi.com/rx5950xt
