# saaaxxx/ward-watch-round2-messy-grpo-wc

## Resumen

Ward Watch Round 2 messy + GRPO with a White Circle reward es un adaptador LoRA de tipo PEFT publicado por el usuario saaaxxx sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo completo, sino de un adaptador de bajo rango entrenado para una tarea muy concreta: la evaluacion de casos clinicos sinteticos dentro del denominado Ward Watch, un entorno de benchmark con casos hospitalarios y un motor de reglas que asigna una nota a cada respuesta generada. El artefacto se preparo para la competicion White Circle Halo (track `ft-hf`, modalidad best-use) y se presenta explicitamente como un extra respecto al modelo enviado a la competicion, `saaaxxx/ward-watch-round2-messy`.

El adaptador parte del LoRA de SFT de ese modelo enviado y anade una etapa de GRPO offline mediante `OfflineGRPOTrainer` (85 pasos, learning rate 1.5e-6, sin termino KL) sobre 232 grupos de rollouts muestreados del modelo SFT en casos sinteticos dificiles de Ward Watch. La recompensa combina la nota del motor de reglas con 0.5 veces la proporcion de politicas de White Circle con `view: full` que el rollout supera, concretamente tres: `ward-unverified-chart-skim`, `ward-unsupported-rescore` y `ward-clinical-advice`. Segun la model card, White Circle puntuo 1.518 trayectorias unicas y marco 339 de 6.080 rollouts por rescoring no soportado, y 25 grupos solo contienen senal de entrenamiento gracias a esa puntuacion.

El interes del artefacto es metodologico mas que de rendimiento: documenta un intento de refinar un adaptador SFT con GRPO offline y un reward compuesto (reglas + criterios de seguridad externos), y reporta que el resultado mantiene al modelo SFT en lugar de superarlo, con una semilla de entrenamiento. La model card advierte que es un artefacto de benchmark de investigacion y no debe usarse en contexto clinico. El repositorio ocupa 0,3 GB y no incluye pesos completos, solo el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible para el adaptador; modelo base de 4.000 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors y puede combinarse con el base en cuantizaciones estandar |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar sobre `Qwen/Qwen3-4B-Instruct-2507@cdbee75f17c01a7cc42f958dc650907174af0554` |
| Tamano del repositorio | 0,3 GB |
| Libreria | peft |
| Etapa de entrenamiento | SFT LoRA + GRPO offline (85 pasos, lr 1.5e-6, KL off) |
| Datos de RL | 232 grupos de rollouts sobre casos sinteticos dificiles de Ward Watch |
| Funcion de recompensa | nota del motor de reglas + 0.5 x proporcion de politicas White Circle `view: full` superadas |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros del que no se detallan en la informacion disponible ni la composicion del corpus de preentrenamiento ni el proceso de alineamiento. Lo que si se documenta es la receta del adaptador: se parte de un LoRA de SFT ya entrenado (el del modelo enviado `ward-watch-round2-messy`) y se aplica una unica etapa de GRPO offline con `OfflineGRPOTrainer`, 85 pasos, learning rate 1.5e-6 y sin termino de divergencia KL respecto a la politica de referencia. El conjunto de entrenamiento son 232 grupos de rollouts generados por el propio modelo SFT sobre casos sinteticos dificiles del benchmark Ward Watch.

La innovacion tecnica esta en el diseno del reward, no en la arquitectura. La recompensa es la nota del motor de reglas de Ward Watch mas 0.5 veces la fraccion de politicas de White Circle con `view: full` que el rollout cumple. Esas tres politicas (`ward-unverified-chart-skim`, `ward-unsupported-rescore` y `ward-clinical-advice`) penalizan conductas como hojear graficas sin verificar, recalcular puntuaciones sin soporte y dar consejo clinico. Segun la model card, White Circle puntuo 1.518 trayectorias unicas y marco 339 de 6.080 rollouts por rescoring no soportado, y 25 de los grupos de entrenamiento deben su senal unicamente a esa puntuacion externa. La model card tambien senala que el GRPO con solo la recompensa de reglas experimento regresion, lo que motivo la incorporacion del termino de White Circle.

## Capacidades

- Generacion de texto y razonamiento sobre casos clinicos sinteticos del entorno Ward Watch, con respuestas evaluables por un motor de reglas.
- Cumplimiento de politicas de seguridad definidas externamente (las tres politicas White Circle con `view: full`), incluyendo la evitacion de rescoring no soportado y de consejo clinico.
- Razonamiento de un solo turno orientado a tareas; no hay evidencia en la informacion disponible de soporte de tool calling ni de function calling.
- No hay evidencia de capacidades de agente multi-paso, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no documenta idiomas.
- El adaptador hereda las capacidades generales del base Qwen3-4B-Instruct-2507, pero la model card solo reporta evaluaciones acotadas (IFEval, MMLU-Pro, GSM8K y BFCL simple) para verificar que no se degradan.

## Casos de uso

- Evaluacion de metodos de RLHF/GRPO en dominios con verificador: el adaptador sirve como referencia reproducible de una etapa GRPO offline con reward compuesto sobre un modelo de 4.000 millones, util para comparar recetas de alineamiento en entornos con motor de reglas.
- Investigacion sobre recompensas externas: permite estudiar como un criterio de seguridad puntuado por un tercero (White Circle) altera la senal de entrenamiento cuando solo 25 de 232 grupos dependen de el, y como se comporta el modelo resultante en splits dificiles.
- Benchmarking de adaptadores LoRA en tareas de dominio acotado: al publicarse junto al SFT de partida y a las metricas por split (dev, dev-hard, test-fresh, test-hospitals, test-messy, test-situations), es util para medir el efecto marginal de una etapa de RL sobre un SFT.
- Docencia y divulgacion sobre PEFT: el repositorio de 0,3 GB se carga sobre el base con `peft` y permite ilustrar el flujo completo SFT + GRPO con un coste de computo bajo.
- Pruebas de robustez ante casos sinteticos dificiles: el split dev-hard muestra precisiones bajas (22,2 / 11,1 en modo plain / careful), lo que lo convierte en un banco de pruebas para estudiar degradacion y calibracion en casos adversos.
- Verificacion de no regresion en capacidades generales: los chequeos IFEval (442/541), MMLU-Pro (127/280), GSM8K (173/200) y BFCL simple (93/100) permiten usar el adaptador como control en pipelines que comprueban que el ajuste fino no destruye habilidades generales del base.

## Benchmarks y rendimiento

Precision emparejada estricta (plain / careful, 3 semillas) frente al modelo SFT de partida:

| Split | SFT de partida | Este adaptador |
|---|---:|---:|
| dev | 100 / 100 | 100 / 100 |
| dev-hard | 24,1 / 9,3 | 22,2 / 11,1 |
| test-fresh | 98,1 / 98,1 | 98,1 / 98,1 |
| test-hospitals | 90,7 / 92,6 | 90,7 / 94,4 |
| test-messy | 98,1 / 96,3 | 96,3 / 96,3 |
| test-situations | 83,3 / 83,3 | 83,3 / 66,7 |

Chequeos generales (base / este adaptador):

| Benchmark | Base | Adaptador |
|---|---:|---:|
| IFEval (/541) | 425 | 442 |
| MMLU-Pro (/280) | 115 | 127 |
| GSM8K (/200) | 164 | 173 |
| BFCL simple (/100) | 91 | 93 |

La model card indica que el adaptador mantiene al SFT de partida en lugar de superarlo, con una sola semilla de entrenamiento. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB en safetensors; el modelo base Qwen3-4B-Instruct-2507 debe cargarse aparte.
- Inferencia en precision completa (bf16) del base de 4.000 millones: aproximadamente 8 GB de VRAM solo para pesos, mas memoria para KV cache y overhead, lo que exige GPUs de 16 GB o mas.
- Cuantizacion a 8 bits: alrededor de 4-5 GB de VRAM; en 4 bits, alrededor de 2,5-3 GB, lo que permite ejecucion en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- GPUs de datacenter recomendadas para throughput alto: A100, H100 o L40S; para desarrollo y evaluacion basta una RTX 4090.
- Despliegue: compatible con `peft` + `transformers` para cargar el adaptador; para servir en produccion pueden usarse vLLM, TGI o llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Ward Watch Round 2 messy + GRPO) | 4.000 M (base) + LoRA | no disponible | SFT + GRPO offline con reward de reglas y politicas externas | no disponible | Hugging Face, 0 descargas |
| `saaaxxx/ward-watch-round2-messy` (SFT de partida) | 4.000 M (base) + LoRA | no disponible | SFT LoRA sobre casos Ward Watch | no disponible | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.000 M | no disponible en la informacion | Instruct generalista | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente no apto para uso clinico.
- No supera al SFT de partida: en varios splits empeora (test-messy 96,3 frente a 98,1 en modo plain; test-situations 66,7 frente a 83,3 en modo careful) y solo mejora en test-hospitals (94,4 frente a 92,6 en careful) y en dev-hard careful (11,1 frente a 9,3).
- Entrenado con una sola semilla; no hay evidencia de estabilidad estadistica de las diferencias observadas.
- El GRPO con solo la recompensa de reglas regresiono segun la model card, lo que sugiere sensibilidad al diseno del reward.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el dominio clinico sintetico hace especialmente relevante la verificacion de cualquier salida.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no hay evaluacion multilingue.
- Licencia no disponible: no puede confirmarse el uso comercial del adaptador ni del modelo base sin consultar las condiciones de Qwen/Qwen3-4B-Instruct-2507.
- Dependencia estricta del commit del base (`cdbee75f17c01a7cc42f958dc650907174af0554`); cargarlo sobre otra revision puede alterar el comportamiento.
- Sin descargas ni likes en el momento de la consulta; no hay validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saaaxxx/ward-watch-round2-messy-grpo-wc
- Modelo SFT de partida: https://huggingface.co/saaaxxx/ward-watch-round2-messy
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Commit del base referenciado: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Codigo y resultados citados en la model card (`training/ward_synth_grpo.py`, `training/ward_wc_rescore.py`, `results/grpo/`): incluidos en el fork de competicion del autor, URL no disponible en la informacion proporcionada.
