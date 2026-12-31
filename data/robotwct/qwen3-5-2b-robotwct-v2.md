# RobotWCT/Qwen3.5-2B-RobotWCT-v2

## Resumen

Qwen3.5-2B-RobotWCT-v2 es un ajuste fino supervisado del modelo Qwen/Qwen3.5-2B (revision `15852e8`, licencia Apache-2.0) realizado por Linzhan Mou para el banco de pruebas RobotWCT, un entorno de persecucion ("chase-tag") con dos robots humanoides. El modelo recibe cada 0,5 s el estado textual de la partida y devuelve el punto del arena al que debe dirigirse su robot, en unas 14 tokens por respuesta. No emplea modo de razonamiento: esta pensado para jugar a este juego concreto y para nada mas.

El ajuste se hizo sobre 75.668 situaciones de entrenamiento (de 104.825 iniciales) generadas por dos redes Q pequenas entrenadas con Double Q-learning en un simulador rapido en C, con un modelo de movimiento en lugar de fisica. El entrenamiento completo son 1.100 pasos de 32 muestras (menos de media pasada), learning rate 2e-5, en cuatro NVIDIA A100 durante 44 minutos. El resultado es un modelo de 2.213.241.664 parametros en BF16 (fichero `model.safetensors` de 4.426.558.864 bytes) que, segun el autor, obtiene un margen de +20,4 s en el examen del benchmark frente a las reglas fijas.

Su relevancia es acotada pero clara: demuestra que un VLM de 2B ajustado con SFT sobre respuestas de profesores tabulares puede sustituir a planificadores clasicos en una tarea de control continuo, manteniendo un formato de salida valido en 2.324 respuestas sin ninguna invalida. Es, sin embargo, un modelo de nicho, sin datos publicados de rendimiento fuera de RobotWCT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, `qwen3_5`, image-text-to-text); solo la parte de lenguaje se ajusto en esta version |
| Parametros totales | 2.213.241.664 (metadatos del Hub); 1.880 millones en la parte de lenguaje, que es la modificada |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 8192` |
| Tipos de cuantizacion | no se publican pesos cuantizados; los pesos del repo estan en BF16. La arquitectura base permite cuantizaciones GGUF/AWQ/GPTQ con el flujo estandar de Qwen3.5, pero el autor no las distribuye |
| Idiomas soportados | no disponible (la model card no enumera idiomas; el uso previsto es texto en ingles del benchmark) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (BF16, 4.426.558.864 bytes, SHA-256 `c45483caa3e505b361e02f8f95ffc0c8012b0024ef9314ed06280e3f2e311bf8`) |
| Tamano del repo | 4,4 GB |
| Modo de pensamiento | desactivado por diseno (`enable_thinking: false`) |
| Salida esperada | ~14 tokens por turno, temperatura 0, maximo 64 tokens |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-2B: un codificador de vision mas un decodificador de lenguaje con atencion estandar. En este ajuste fino solo se modifico el bloque de lenguaje (1,88 millones de parametros segun la model card), dejando intacta la parte de vision. La tarea se presenta como `image-text-to-text` en las etiquetas del Hub, aunque la model card describe el turno como texto puro (mensaje `system` + `input`).

El entrenamiento combina dos fases. Primero se entrenaron dos profesores con Double Q-learning en un simulador reescrito en C del benchmark, con un modelo de movimiento en lugar de la fisica real: uno para el rol de evasor y otro para el de perseguidor. Los profesores aprendieron unicamente contra las reglas fijas del benchmark, que son tambien el oponente del examen. En fisica real, el profesor evasor aguanta 27,96 s sin ser atrapado (inicios 21000 a 21127) y el perseguidor atrapa en 8,53 s, practicamente igual que correr directamente hacia el otro robot (8,61 s). El dataset reune 104.825 situaciones: 1.800 partidas como evasor y 700 como perseguidor en el simulador, con errores introducidos deliberadamente, mas 1.024 partidas reales de un estudiante anterior (inicios 30000 a 30255). Cada situacion incluye la respuesta del profesor; se conserva el objetivo del turno anterior cuando su coste para el profesor es de como maximo 0,1 s. Se descartan la mitad de los turnos cuya respuesta repite la anterior, quedando 75.668.

Segundo, se hizo SFT sobre las respuestas de esos profesores: 1.100 pasos de 32 muestras, learning rate 2e-5, cuatro A100, 44 minutos. El punto de partida fue un estudiante previo entrenado en tres rondas para la version 1 del juego, con respuestas de los programas del benchmark (Planner, MPC brain y Map-based MPC brain); el MPC brain habia sido ajustado a su vez en las ocho posiciones iniciales fijas del examen.

## Capacidades

- Generacion de texto breve con formato fijo: devuelve el punto objetivo del robot en unas 14 tokens, con temperatura 0 y sin razonamiento intermedio.
- Control de comportamiento en ambos roles del juego: actua como evasor y como perseguidor dentro de la misma politica.
- Decision bajo reloj de simulacion: la model card reporta resultados tanto en un mundo que espera la respuesta como con un reloj de 1.000 tokens por segundo.
- Cumplimiento estricto de formato: sin respuestas invalidas en 2.324 turnos evaluados, sin caidas ni salidas del arena.
- Entrada multimodal declarada (`image-text-to-text`), aunque la parte de vision no se ajusto.
- Soporte conversacional generico del modelo base (tags `conversational`, `text-generation`), sin garantia de uso fuera de RobotWCT.
- Soporte de tool calling, function calling y comportamiento de agente: no disponible en la informacion proporcionada; la model card no los menciona y el modelo no esta entrenado para ello.
- Capacidad multilingue: no disponible; la model card no documenta idiomas ni evaluciones fuera del ingles del benchmark.

## Casos de uso

- Investigacion en robotica de persecucion-evitacion: el modelo se conecta como jugador en el banco RobotWCT mediante el cliente OpenAI-compatible (`examples/openai_player.py`) y sirve para comparar politicas neuronales frente a planificadores clasicos (Planner, MPC brain, Map-based MPC brain) en igualdad de condiciones.
- Linea base para nuevos ajustes en RobotWCT: al estar entrenado para los dos roles y con salida valida garantizada, es un punto de partida razonable para experimentar con otras inicializaciones, otros controladores de bajo nivel o variantes de la arena.
- Evaluacion de tecnicas de destilacion de profesores tabulares a un VLM: el caso ilustra un flujo completo (simulador C, Double Q-learning, generacion de datos con ruido inducido, SFT corto) reproducible con cuatro A100 en menos de una hora.
- Estudio de latencia en control con reloj limitado: el benchmark reporta el mismo modelo bajo un reloj de 1.000 tokens/s (+19,1 s de margen), lo que permite medir cuanto pierde un VLM de 2B cuando la respuesta debe llegar en una ventana de tiempo fija.
- Marlk de evaluacion offline de agentes embodied en entornos sinteticos: como el modelo solo necesita 8192 tokens de contexto y respuestas de 64 tokens, cabe en un servicio vLLM modesto para barrer cientos de semillas (el autor uso 256 inicios no vistos).
- Aprendizaje practico sobre benchmarking con control de fugas: los numeros publicados (examen con 32 persecuciones por rol frente a 256 inicios independientes) sirven como ejemplo metodologico de evaluacion con conjuntos no vistos y replicas de semillas.

## Benchmarks y rendimiento

El benchmark propio es RobotWCT. El autor distingue el "examen" del banco (32 persecuciones por rol, 16 inicios en ambos roles, la mitad sorteados por loteria publica tras registrar los pesos; jugado una vez el 30 de diciembre de 2026, PR 33) de una muestra mayor. Los resultados son:

| Prueba | Margen | Capturas | Tras captura | Sobrevive 30 s | Libre | N |
|---|---|---|---|---|---|---|
| Examen, mundo que espera (32) | +20,4 s (+17,9 a +22,8) | no indicado (16 de 16 en ambos roles) | no indicado | no indicado | no indicado | 32 |
| Examen, reloj de pensamiento (32) | +20,8 s (+18,3 a +22,8) | no indicado (16 de 16 en ambos roles) | no indicado | no indicado | no indicado | 32 |
| Muestra mayor, mundo que espera | +20,0 s (+19,2 a +20,8) | 254 de 256 | 8,1 s | 213 de 256 | 28,1 s | 256 |
| Muestra mayor, reloj de pensamiento (1.000 tokens/s) | +19,1 s (+18,3 a +19,9) | 252 de 256 | 9,1 s | 203 de 256 | 28,1 s | 256 |

En el examen, el autor reporta 16 de 16 capturas en ambos roles y escape de 14 y 12 de 16 respectivamente, sin caidas, salidas ni respuestas invalidas en 2.324. El margen se define como el tiempo que permanece libre como evasor menos el tiempo que las reglas permanecen libres frente a el.

Frente a otros programas del benchmark (64 inicios no usados, 40256 a 40319, ambos roles, mundo que espera, jugado una vez el 30 de diciembre de 2026; p < 0,001 para cada uno):

| Rival | Margen | Capturas | Sobrevive 30 s | El rival sobrevive |
|---|---|---|---|---|
| Planner | +15,3 s (+13,4 a +17,1) | 62 de 64 | 50 de 64 | 2 de 64 |
| MPC brain | +13,9 s (+12,0 a +15,8) | 62 de 64 | 32 de 64 | 2 de 64 |
| Map-based MPC brain | +6,9 s (+5,2 a +8,7) | 58 de 64 | 26 de 64 | 6 de 64 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. El resultado debe leerse con contexto: los dos primeros experimentos son contra las reglas fijas, el mismo oponente contra el que aprendieron los profesores; frente a un perseguidor que planifica con antelacion el modelo es atrapado mucho mas a menudo. Ademas, el estudiante base ya se habia entrenado con respuestas de esos tres programas, por lo que no son oponentes "desconocidos" para la politica.

## Requisitos de hardware

- VRAM en BF16: los pesos ocupan 4,43 GB; en la practica sin cuantizar, con cache KV y overhead de vLLM, se recomienda reservar 8 GB en adelante.
- GPU con Holgura para el checkpoint original: la model card indica que el entrenamiento se hizo en cuatro NVIDIA A100 (44 minutos); la inferencia con `vllm serve` no requiere grosor especial, cualquier GPU con 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080, RTX 4090, L40S, A100, H100) funciona.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16 con contexto acotado; con cuantizacion a 8 bits (INT8/FP8) o 4 bits (AWQ/GPTQ/GGUF Q4) cabe a partir de 4-6 GB de VRAM. El autor no distribuye cuantizaciones propias.
- Despliegue: el ejemplo oficial usa vLLM 0.36.0 (`vllm serve RobotWCT/Qwen3.5-2B-RobotWCT-v2 --served-model-name qwen35-2b-sft --max-model-len 8192 --language-model-only --generation-config vllm`). Otras opciones compatibles con la familia Qwen3.5 (llama.cpp, Ollama, TGI) estan disponibles en el ecosistema pero no estan documentadas para este ajuste.
- Latencia y throughput: no se publican medidas directas; la model card menciona un "reloj de pensamiento" de 1.000 tokens por segundo como escenario de evaluacion, y un turno genera ~14 tokens, lo que en ese escenario da ~14 ms de generacion frente a un intervalo de decision de 0,5 s.
- Restriccion de despliegue: la orden recomendada usa `--language-model-only` y `enable_thinking: false`; el modo de razonamiento debe quedar desactivado y la temperatura a 0 para reproducir los resultados.

## Comparativa con modelos similares

No hay en la informacion proporcionada datos de modelos comparables de la misma tarea (no se han publicado otros ajustes de RobotWCT ni evaluaciones comparativas contra otros LLM/VLMs, algo que el autor menciona expresamente: "no ha conocido a otro modelo de lenguaje"). La comparativa posible se limita al modelo base y a los programas clasicos del benchmark:

| Modelo / sistema | Parametros | Contexto | Resultado en RobotWCT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-RobotWCT-v2 | 2,21 B | no disponible (ejemplo con 8.192) | +20,0 s de margen en 256 inicios (mundo que espera) | Apache-2.0 | Hugging Face (0 descargas, 0 likes a 31-12-2026) |
| Qwen/Qwen3.5-2B (base) | 2,21 B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Planner (benchmark) | n/a | n/a | +15,3 s a favor del v2 en 64 inicios | no disponible | repositorio Dynamics-Modeling |
| MPC brain (benchmark) | n/a | n/a | +13,9 s a favor del v2 en 64 inicios | no disponible | repositorio Dynamics-Modeling |
| Map-based MPC brain | n/a | n/a | +6,9 s a favor del v2 en 64 inicios | no disponible | repositorio Dynamics-Modeling |

## Limitaciones y advertencias

- Alcance minimo: el propio autor indica que el modelo "sirve solo para este juego". No debe esperarse calidad en generacion general, codigo, matematicas u otras tareas; es un ajuste para una unica tarea de control.
- Sobreajuste al oponente de entrenamiento: los profesores aprendieron contra las reglas fijas y esas mismas reglas son el oponente del examen. El margen se desploma frente a un perseguidor que planifica con antelacion (el autor lo reconoce).
- Un solo entorno y un solo controlador: todo se jugo en una arena (Quad de 12 m) y con `wct_moves_robust_s2`; no hay mediciones en otra arena ni con otro controlador de bajo nivel.
- Fuga potencial en la comparativa: un estudiante anterior se entreno con respuestas de Planner, MPC brain y Map-based MPC brain, por lo que las cifras frente a esos tres programas no son frente a oponentes totalmente desconocidos.
- Asimetria de roles: el margen frente a las reglas procede casi todo del escape como evasor; como perseguidor el modelo es aproximadamente igual de bueno que las reglas.
- Riesgo de alucinacion y formato: la model card reporta 0 respuestas invalidas en 2.324 turnos con temperatura 0 y sin modo de pensamiento, pero no garantiza ese comportamiento con otros prompts, plantillas o temperaturas.
- Sesgos: no hay informacion sobre sesgos sociodemograficos, linguisticos o culturales; el modelo solo se ha probado en un benchmark de control.
- Idiomas: no disponibles; no hay evidencia de calidad fuera del ingles del benchmark.
- Licencia: Apache-2.0 permite uso comercial sin restricciones significativas, pero las garantias de rendimiento fuera del benchmark son nulas.
- Madurez y soporte: 0 descargas y 0 likes en el Hub, creado el 30 de diciembre de 2026; sin issues, sin version de mantenimiento y sin cuantizaciones oficiales.
- Dependencias de ejecucion: requiere vLLM 0.36.0 (o equivalente) con `--language-model-only` y `enable_thinking: false`; usar el camino multimodal sin este ajuste puede dar resultados distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RobotWCT/Qwen3.5-2B-RobotWCT-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B (revision `15852e8`)
- Repositorio del benchmark RobotWCT: https://github.com/Frank-ZY-Dou/Dynamics-Modeling/tree/main/Benchmark_WCT
- Pull request con resultados del examen: https://github.com/Frank-ZY-Dou/Dynamics-Modeling/pull/33
- Autor del ajuste: https://github.com/Friedrich-M
- Papers, demos o blogs adicionales: no disponible en la informacion proporcionada.
