# OpenMOSS-Team/ETA-RL-27B

## Resumen

ETA-RL-27B es un modelo multimodal de 27.356 millones de parametros desarrollado por OpenMOSS-Team, disenado como agente robotico encarnado que combina percepcion visual multi-vista (RGB y RGB-D), propriocepcion cruda del robot y razonamiento de horizonte largo para ejecutar tareas de manipulacion. Se obtiene por ajuste fino de Qwen3.8-27B y se entrena con refuerzo verificable de extremo a extremo (RLVR), lo que permite usar verificadores deterministas de exito en simulacion como senal de recompensa sin anotaciones humanas.

El checkpoint publicado corresponde al paso 436 de RL, en precision BF16 sin cuantizar, repartido en 8 shards de Safetensors (54,7 GB en el repositorio). La configuracion declara `Qwen3_5ForConditionalGeneration` con 48 capas de atencion lineal GDN y 16 capas de atencion completa, y una longitud de contexto maxima de 262.144 tokens. La interfaz de control frente a entornos de simulacion y robots reales se articula mediante una capa Clean MCP y un `robot_sdk/` opcional, integrable en arneses de codigo como `pi`, `codex`, `kimi_code`, `opencode` y `deepseek_harness`.

Su relevancia actual radica en que es un modelo de codigo abierto (Apache 2.0) que unifica vision, lenguaje, llamada a herramientas y control de robot en un unico peso, con resultados medidos en seis benchmarks de manipulacion (79,27% de exito agregado en 2.190 episodios) y una mejora sustancial en generalizacion fuera de dominio (VLABench: de 23,89% en el modelo base a 76,00% tras el RL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal `Qwen3_5ForConditionalGeneration` (48 capas de atencion lineal GDN + 16 capas de atencion completa) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible en el repositorio; el checkpoint publicado es BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (8 shards numerados + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y adopta una topologia hibrida en la que la mayoria de capas usan atencion lineal (GDN, 48 capas) y solo 16 capas emplean atencion completa, lo que permite sostener ventanas de 262.144 tokens con un coste de atencion reducido. La entrada es multimodal: imagenes RGB y RGB-D de varias vistas junto con propriocepcion cruda del robot, procesadas mediante `processor_config.json`, y la salida se canaliza a traves de llamadas a herramientas estructuradas.

El entrenamiento se realiza con RLVR (refuerzo verificable) sobre verificadores deterministas offline ejecutados en simulacion, y se evalua en pure BF16 sobre cinco arneses de codigo abierto. El checkpoint publicado es el paso 436 de RL. Como complemento de decodificacion especulativa se publica el modelo borrador alineado ETA-RL-27B-DSpine, que permite decodificacion sin perdida con ejecucion especulativa. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Percepcion visual multi-vista con RGB y RGB-D, ademas de entradas de propriocepcion cruda del robot.
- Razonamiento de horizonte largo sobre tareas de manipulacion secuenciales.
- Llamada a herramientas (tool calling) multimodal, con plantilla obligatoria `chat_template.jinja`.
- Integracion con entornos de simulacion y robots reales mediante la interfaz Clean MCP y `robot_sdk/`.
- Ejecucion dentro de arneses de programacion: `pi`, `codex`, `kimi_code`, `opencode` y `deepseek_harness`.
- Aprendizaje por refuerzo verificable (RLVR) como esquema de entrenamiento, util para agentes con recompensa verificable.
- Decodificacion especulativa mediante el modelo borrador ETA-RL-27B-DSpine.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de agentes roboticos en simulacion: el modelo recibe observaciones RGB-D multi-vista y ejecuta episodios completos en LIBERO, RoboSuite, RoboTwin 2.0 o RoboCasa a traves de Clean MCP, lo que permite comparar politicas con verificadores deterministas sin infraestructura adicional.
- Generalizacion fuera de dominio: con 262.144 tokens de contexto y entrenamiento RLVR, es adecuado para tareas con perturbaciones no vistas (LIBERO-Pro, VLABench), donde el modelo base cae al 23,89% y este alcanza el 76,00%.
- Orquestacion de tareas de manipulacion de doble brazo: RoboTwin 2.0 (50 tareas dual-arm, 66,00% de exito) muestra su uso en planificacion y control coordinado de dos efectores con entradas visuales sincronizadas.
- Cocina domestica simulada: RoboCasa (47 tareas, 60,85% de exito) lo situa como candidato para generacion de trayectorias de horizonte largo en entornos con muchos objetos y estados parcialmente observables.
- Bucle de agente con herramientas en arneses de codigo: al integrarse en `codex`, `opencode` o `deepseek_harness`, el modelo puede alternar entre razonamiento textual, inspeccion de imagenes del entorno y llamadas al SDK del robot.
- Generacion de datos y evaluacion automatizada: los verificadores offline y la plantilla de chat permiten usarlo como policy de referencia para etiquetar episodios o filtrar trayectorias antes de entrenar otros modelos.
- Decodificacion acelerada en produccion: emparejado con el borrador DSpine, sirve para reducir latencia en inferencia de agentes que requieren muchas llamadas por episodio.

## Benchmarks y rendimiento

Resultados de simulacion en BF16 puro con verificadores deterministas offline (Full-Bench 438t, 2.190 episodios):

| Benchmark | Regimen | Episodios exitosos / validos | Tasa de exito |
|---|---|---:|---:|
| LIBERO-Std (130 tareas) | In-domain (`LIBERO-40` + `libero_90`) | 565 / 650 | 86,92% |
| LIBERO-Pro (160 tareas) | OOD (4 perturbaciones) | 650 / 800 | 81,25% |
| LIBERO-Pro2 (40 tareas) | OOD | 172 / 200 | 86,00% |
| RoboSuite (11 tareas) | Mixto (6 vistas / 5 no vistas) | 41 / 55 | 74,55% |
| RoboTwin 2.0 (50 tareas dual-arm) | Mixto (33 vistas / 17 no vistas) | 165 / 250 | 66,00% |
| RoboCasa (47 tareas de cocina) | Mixto (34 vistas / 13 no vistas) | 143 / 235 | 60,85% |
| Total (438 tareas) | — | 1.736 / 2.190 | 79,27% |

Ablaciones con la misma semilla sobre las 438 tareas: eliminar los criterios del verificador de espacio de trabajo (`no_criteria`) da 79,73% (+0,46 pp); volver a los prompts originales del benchmark (`raw_prompt`, sin criterios) da 68,24%, incluido un 84,50% en `LIBERO-40`.

Generalizacion entre benchmarks no vistos (VLABench, 5 pistas oficiales, 100% OOD):

| Modelo | Episodios exitosos / validos | Tasa de exito |
|---|---:|---:|
| Modelo base (Step 0) | 59 / 247 | 23,89% |
| ETA-RL-27B (Step 436) | 190 / 250 | 76,00% |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Peso en BF16: 54,7 GB de repositorio en 8 shards; la huella de VRAM en inferencia BF16 se situa por encima de los 55 GB solo para pesos, mas activaciones y cache KV para 262.144 tokens.
- GPU recomendadas: no se indican modelos concretos en la documentacion proporcionada; por tamano, el perfil encaja con aceleradores de 80 GB (A100/H100) en BF16.
- GPU de consumo: no cabe en tarjetas de 24 GB en BF16; no se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ) que permitan reducirla.
- Opciones de despliegue: `transformers` (libreria declarada), con inclusion obligatoria de `chat_template.jinja` y `processor_config.json`; no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Decodificacion especulativa: disponible emparejando el checkpoint con el borrador ETA-RL-27B-DSpine para decodificacion sin perdida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA-RL-27B | 27,36 B | 262.144 tokens | 79,27% en Full-Bench 438t; 76,00% en VLABench | Apache 2.0 | Hugging Face (OpenMOSS-Team) |
| Qwen3.8-27B (modelo base) | no disponible | no disponible | 23,89% en VLABench (Step 0) | no disponible | referenciado como origen del ajuste |
| ETA-RL-27B-DSpine | borrador para decodificacion especulativa | no disponible | no disponible | no disponible | Hugging Face, coleccion OpenETA |

No hay datos suficientes en la informacion proporcionada para comparar con otros modelos encarnados de tamano equivalente.

## Limitaciones y advertencias

- Las tareas de manipulacion de horizonte largo, con mucho contacto fisico y tolerancias estrechas siguen siendo dificiles (RoboCasa, el peor resultado, queda en 60,85%).
- Las cifras de exito provienen de simulacion con verificadores deterministas y un setup concreto (Clean MCP); el autor advierte explicitamente de que no garantizan rendimiento equivalente en robots fisicos ni en exportaciones cuantizadas.
- Riesgo de acciones incorrectas en hardware real: devem validarse siempre en simulacion antes del despliegue fisico, con envolventes de seguridad independientes y supervision humana.
- La evaluacion mezcla tareas vistas y no vistas en varios benchmarks (RoboSuite, RoboTwin 2.0, RoboCasa), por lo que las tasas agregadas no son comparables directamente con resultados solo OOD.
- Las ablaciones muestran dependencia de los criterios del verificador: sin ellos, el rendimiento cae a 68,24%, lo que implica sensibilidad a la formulacion del prompt.
- Idiomas soportados no documentados; no consta analisis de sesgos.
- La cuantizacion no esta soportada oficialmente en la documentacion: no hay pesos GGUF ni formatos reducidos publicados.
- Licencia Apache 2.0: uso comercial permitido; no consta restriccion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMOSS-Team/ETA-RL-27B
- Proyecto y demos: https://openmoss.ai/OpenETA/
- Coleccion OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Modelo borrador DSpine: https://huggingface.co/OpenMOSS-Team/ETA-RL-27B-DSpine
- Licencia Apache 2.0: https://huggingface.co/OpenMOSS-Team/ETA-RL-27B/blob/main/LICENSE
- Descarga: `hf download OpenMOSS-Team/ETA-RL-27B --local-dir ./ETA-RL-27B`
