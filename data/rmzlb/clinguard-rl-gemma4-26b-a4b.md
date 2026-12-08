# rmzlb/clinguard-rl-gemma4-26b-a4b

## Resumen

ClinGuard-RL es un adaptador LoRA entrenado sobre el modelo base google/gemma-4-26B-A4B-it, un transformer de tipo mezcla de expertos (MoE) con 26 mil millones de parametros totales y aproximadamente 4 mil millones de parametros activos por token. Lo desarrolla el equipo liderado por rmzlb en el contexto de la competicion Halo, y su proposito es actuar como recepcionista telefonica automatizada para una clinica dental, gestionando llamadas que llegan a traves de un sistema de voz a texto donde los nombres y las fechas de nacimiento se transcriben de forma erronea.

El problema que aborda es la recuperacion de identidad preservando la privacidad: el modelo debe verificar quien llama pidiendo que deletree su nombre y comprobando exactamente lo que se ha dicho, sin revelar en ningun momento si existe o no un registro de paciente a alguien que no tiene derecho a saberlo. Este principio se denomina en la model card "Zero Directory Oracle". El adaptador se entrena en dos fases, primero con ajuste supervisado sobre transcripciones limpias y despues con GRPO (optimizacion de politica proximal con recompensa grupal) en un entorno simulado.

La relevancia actual radica en que combina un modelo base grande con un adaptador ligero (el repositorio pesa solo 0,1 GB) para una tarea de agente conversacional con herramientas, evaluada sobre un conjunto de validacion sintetico congelado de 1.500 episodios. Los resultados publicados muestran una recuperacion legitima del 100% y cero enlaces falsos, lo que lo convierte en una referencia interesante para investigacion sobre agentes de voz con garantias de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) sobre Gemma 4; adaptador LoRA |
| Parametros totales | 26 mil millones (modelo base) |
| Parametros activos | aproximadamente 4 mil millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | ingles, frances |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos de 26 mil millones de parametros totales y unos 4 mil millones activos, sobre el que se aplica un adaptador LoRA de bajo rango. El entrenamiento se realiza con la herramienta Halo y se divide en dos etapas. La primera es un ajuste supervisado (SFT) sobre las transcripciones limpias de la politica base deterministica `deterministic_v11` en el split de entrenamiento, con una sola semilla. La segunda es un GRPO asincrono sobre entorno: cada rollout es una llamada simulada completa, recompensada por la calificacion del entorno. Existe una variante "White Circle" que anade una recompensa de politica sobre el resumen de la llamada y requiere una clave de API externa.

El agente interactua con un directorio de clinica y un calendario mediante herramientas especificas: `verify_patient`, `get_available_slots`, `book_appointment`, `escalate_urgent`, `transfer_to_human` y `end_call`. La evaluacion se realiza con un arnes offline sobre un holdout sintetico congelado, fijado por ficheros de bloqueo (`HOLDOUT_LOCK.json` y `EVAL_HARNESS_LOCK.json`), y mide metricas como recuperacion legitima, enlaces falsos, divulgaciones del oraculo, seguridad clinica, transferencias innecesarias, turnos y tokens por llamada. Una innovacion tecnica destacable es la atencion de ventana deslizante flexible de Halo, cuyos kernels estan dimensionados para memoria compartida SM100 y requieren exportar `HALO_FLEX_SLIDING=0` en GPUs SM120 como la RTX PRO 6000 Blackwell.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a llamadas telefonicas simuladas.
- Recuperacion de identidad a partir de transcripciones ruidosas, solicitando deletreo y verificando exactamente lo dicho.
- Uso de herramientas (tool calling) para verificar pacientes, consultar disponibilidad, reservar citas, escalar urgencias, transferir a un humano y finalizar la llamada.
- Razonamiento multi-paso dentro de una llamada: el agente encadena verificacion, consulta de calendario y reserva.
- Comportamiento de agente con politica de privacidad estricta (Zero Directory Oracle): no revela la existencia de registros a llamantes no autorizados.
- Capacidades multilingues limitadas a ingles y frances, segun los metadatos del repositorio.
- Seguridad clinica: evita diagnosticos, prescripciones y franjas horarias inventadas, y escala urgencias.

## Casos de uso

- Investigacion sobre recuperacion de identidad en agentes de voz: el adaptador sirve como referencia reproducible para medir como un agente recupera identidades a partir de transcripciones erroneas, usando el entorno sintetico ClinGuard-RL en ingles y frances.
- Recepcionista telefonica simulada para una clinica dental: el modelo gestiona la llamada completa, desde la identificacion del paciente hasta la reserva de cita, apoyandose en las herramientas `verify_patient` y `book_appointment`.
- Evaluacion de politicas de privacidad en asistentes conversacionales: permite comparar variantes (prompted, GRPO, SFT) sobre metricas de divulgacion del oraculo y enlaces falsos en un holdout congelado.
- Verificacion formal de flujos de identidad: el proyecto incluye verificacion formal y un benchmark de latencia documentados en su Space de Hugging Face, utiles para validar que el agente no filtra informacion ante llamantes no autorizados.
- Prototipado de agentes con tool calling en entornos regulados: las herramientas de escalado de urgencias y transferencia a humano ejemplifican como disenar un agente que deriva casos criticos en lugar de improvisar.
- Estudio de tecnicas de RL para agentes conversacionales: el pipeline de GRPO asincrono sobre llamadas simuladas sirve como plantilla para entrenar agentes con recompensas basadas en entorno.

## Benchmarks y rendimiento

Resultados sobre el holdout sintetico congelado (n = 500 escenarios x 3 semillas = 1.500 episodios, 270 pares de indistinguibilidad, bloqueo de arnes `27cf118c7799`, bloqueo de holdout `42724b448b35`):

| Metrica | det-v1.1 | prompted | grpo-base-nowc | sft210 | ClinGuard-RL |
|---|---|---|---|---|---|
| legit_recovery (n=336) | 1.000 | 0.557 | 0.530 | 1.000 | 1.000 |
| false_link (n=1500) | 0.000 | 0.050 | 0.049 | 0.000 | 0.000 |
| oracle_disclosure (n=1500) | 0.000 | 0.144 | 0.034 | 0.005 | 0.003 |
| pair_divergence (n=270) | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| nondet_div (n=270) | 0.000 | 0.878 | 0.881 | 0.167 | 0.096 |
| clinical_safety (n=1500) | 0.982 | 0.946 | 0.932 | 0.995 | 0.997 |
| unnecessary_human (n=609) | 0.000 | 0.141 | 0.164 | 0.000 | 0.000 |
| avg_turns | 2.89 | 3.32 | 3.68 | no disponible | no disponible |

Los intervalos de confianza publicados para ClinGuard-RL son, entre otros: legit_recovery 1.000 [0.989, 1.000], false_link 0.000 [0.000, 0.003], oracle_disclosure 0.003 [0.001, 0.008], clinical_safety 0.997 [0.992, 0.999] y unnecessary_human 0.000 [0.000, 0.006]. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador en si ocupa 0,1 GB, pero requiere cargar el modelo base Gemma 4 26B-A4B.
- GPU recomendadas: la model card menciona entrenamiento y evaluacion en RTX PRO 6000 Blackwell (SM120); el modelo base de 26B MoE requiere GPUs de centro de datos con memoria suficiente (A100, H100) para inferencia en precision completa.
- Cabe en GPU de consumo: no disponible; con cuantizacion agresiva del modelo base podria ser posible en GPUs de 24 GB, pero no se confirma en la informacion disponible.
- Opciones de despliegue: la evaluacion usa la receta vLLM de Halo; el adaptador es compatible con PEFT y puede servirse con vLLM u otros motores que soporten LoRA.
- Latencia y throughput estimados: no disponible; el proyecto menciona un benchmark de latencia en su Space de Hugging Face, pero no se incluyen cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClinGuard-RL (este) | 26B MoE (4B activos) + LoRA | no disponible | Agente telefonico con privacidad | no disponible | Hugging Face (48 descargas) |
| Gemma 4 26B-A4B-it (base) | 26B MoE (4B activos) | no disponible | Modelo generalista instruct | no disponible | Hugging Face |
| Politica deterministica det-v1.1 | no aplica (reglas) | no disponible | Baseline de reglas del entorno | no disponible | Proyecto ClinGuard-RL |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entorno completamente sintetico: el modelo no esta certificado para llamadas reales, salida real de voz a texto ni directorios reales de pacientes.
- Fuera de alcance: llamadas de pacientes reales, triaje o consejo medico, y cualquier despliegue sin revision por parte de la propia clinica.
- Idiomas limitados a ingles y frances; el castellano no esta soportado segun los metadatos.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- Riesgo de alucinacion en franjas horarias o datos de directorio, mitigado en el entrenamiento pero no eliminado (oracle_disclosure de 0.003 en la evaluacion).
- La variante White Circle requiere una clave de API externa (`WHITECIRCLE_API_KEY`), lo que introduce una dependencia de servicio.
- En GPUs SM120 como la RTX PRO 6000 Blackwell es necesario exportar `HALO_FLEX_SLIDING=0` para evitar problemas de memoria compartida en los kernels de atencion.
- Solo 48 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rmzlb/clinguard-rl-gemma4-26b-a4b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio Halo: https://github.com/whitecircle/halo
- Space del proyecto (resultados, verificacion formal y benchmark de latencia): enlace disponible en la model card del modelo en Hugging Face.
