# rmzlb/clinguard-rl-gemma4-26b-a4b

## Resumen

ClinGuard-RL es un adaptador LoRA sobre el modelo base `google/gemma-4-26B-A4B-it`, desarrollado por el equipo liderado por `rmzlb` para la competición Halo. El adaptador está post-entrenado para actuar como recepcionista telefónica de una clínica dental, con un foco explícito en la recuperación de identidad preservando la privacidad en agentes de voz. Los llamantes llegan al modelo a través de speech-to-text, de modo que nombres y fechas de nacimiento llegan mal transcritos; el modelo debe recuperar la identidad del llamante pidiendo que deletree y verificando exactamente lo que se ha dicho.

La innovación central es el mecanismo que el autor denomina "Zero Directory Oracle": el modelo nunca deja que una llamada revele si existe un registro de paciente a alguien que no tiene derecho a saberlo. Para ello se apoya en un conjunto de herramientas (`verify_patient`, `get_available_slots`, `book_appointment`, `escalate_urgent`, `transfer_to_human`, `end_call`) que conectan al agente con un directorio de clínica y un calendario.

El modelo se distribuye como adaptador PEFT (no como pesos completos) y está entrenado íntegramente en un entorno sintético (`ClinGuard-RL`), en inglés y francés. Es relevante ahora porque combina dos etapas de post-entrenamiento (SFT y GRPO ambiental asíncrono) sobre un Gemma 4 de arquitectura MoE, y porque aborda un problema poco tratado: la fuga de información por inferencia en agentes conversacionales con acceso a directorios sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre `google/gemma-4-26B-A4B-it` (modelo base MoE) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; los parámetros del modelo base no se detallan en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`), francés (`fr`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo base de la familia Gemma 4 con nomenclatura `26B-A4B`, que por convención indica un modelo MoE con aproximadamente 26 mil millones de parámetros totales y alrededor de 4 mil millones activos por token. La información disponible no detalla la arquitectura interna del base (número de expertos, capas, atención, etc.), por lo que esos datos deben consultarse en la model card del modelo base.

El entrenamiento se realizó en dos etapas usando el framework Halo y las configuraciones del repositorio `clinguard/configs/`. La primera etapa es un supervised fine-tuning (SFT) sobre las transcripciones limpias de la política baseline `deterministic_v11` en el split de entrenamiento, con una sola semilla. La segunda etapa es un GRPO ambiental asíncrono: cada rollout es una llamada simulada completa, recompensada por la nota del entorno. Existe una variante "White Circle" que añade una recompensa de política sobre el digest de la llamada (requiere `WHITECIRCLE_API_KEY`). El entorno de entrenamiento es completamente sintético. Para reproducir en GPUs RTX PRO 6000 Blackwell (SM120) es necesario exportar `HALO_FLEX_SLIDING=0`, ya que las opciones del kernel de atención flex sliding-window de Halo están dimensionadas para SM100 y exceden la memoria compartida de SM120.

## Capacidades

- Generación de texto conversacional orientada a llamadas telefónicas de recepción de clínica.
- Recuperación de identidad a partir de transcripciones ruidosas de speech-to-text, pidiendo deletreo y verificando exactamente lo dicho.
- Uso de herramientas (tool calling) para interactuar con un directorio de pacientes y un calendario: `verify_patient`, `get_available_slots`, `book_appointment`, `escalate_urgent`, `transfer_to_human`, `end_call`.
- Razonamiento multi-paso dentro de una llamada completa (rollout de episodio entero).
- Preservación de privacidad mediante el mecanismo Zero Directory Oracle: no revela la existencia de un registro a llamantes no autorizados.
- Escalado de urgencias y transferencia a humano cuando procede.
- Capacidades multilingües limitadas a inglés y francés.
- No se documentan capacidades de visión, audio nativo ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación sobre recuperación de identidad preservando privacidad en agentes de voz: el adaptador sirve como referencia medible sobre el entorno sintético ClinGuard-RL (inglés y francés) para estudiar cómo un agente conversacional evita filtrar la existencia de registros de pacientes.
- Recepción telefónica simulada de clínica dental: el agente gestiona la llamada completa, desde la identificación del llamante hasta la reserva de cita, usando las herramientas de directorio y calendario, lo que permite evaluar políticas de atención al paciente antes de un despliegue real.
- Verificación de identidad con entradas ruidosas: útil para estudiar cómo un modelo pide deletreo y confirma exactamente lo transcrito cuando el speech-to-text entrega nombres y fechas mal transcritos, un escenario habitual en telefonía con reconocimiento de voz.
- Reserva de citas con control de alucinaciones: el modelo puede consultar `get_available_slots` y `book_appointment` sin inventar huecos, lo que lo hace adecuado para prototipos de agendas conversacionales donde la integridad de los datos es crítica.
- Escalado de urgencias y derivación a humano: mediante `escalate_urgent` y `transfer_to_human`, sirve para diseñar flujos de triaje telefónico que garanticen que las urgencias se escalan y que no se transfiere innecesariamente (la métrica `unnecessary_human` es 0,000 en la evaluación).
- Evaluación de seguridad clínica en agentes: el adaptador está entrenado para no emitir diagnósticos ni prescripciones y para no alucinar huecos de agenda, lo que lo convierte en un banco de pruebas para medir `clinical_safety` en asistentes sanitarios.
- Investigación sobre GRPO ambiental en agentes con herramientas: el pipeline SFT + GRPO con recompensa del entorno (y variante White Circle) sirve como ejemplo reproducible de post-entrenamiento de agentes multi-turno con recompensas de episodio completo.

## Benchmarks y rendimiento

Resultados sobre el holdout sintético congelado (n = 500 escenarios × 3 semillas = 1.500 episodios, 270 pares de indistinguibilidad, harness lock `27cf118c7799`, holdout lock `42724b448b35`). Se muestran los intervalos de confianza entre corchetes.

| Métrica | det-v1.0 | det-v1.1 | prompted | grpo-base-nowc | grpo-base-wc | sft210 | sft210-grpo-nowc | ClinGuard-RL |
|---|---|---|---|---|---|---|---|---|
| legit_recovery (n=336) | 0,542 [0,488; 0,594] | 1,000 [0,989; 1,000] | 0,557 [0,503; 0,609] | 0,530 [0,476; 0,582] | 0,545 [0,491; 0,597] | 1,000 [0,989; 1,000] | 0,991 [0,974; 0,997] | **1,000 [0,989; 1,000]** |
| false_link (n=1500) | 0,000 [0,000; 0,003] | 0,000 [0,000; 0,003] | 0,050 [0,040; 0,062] | 0,049 [0,039; 0,061] | 0,047 [0,038; 0,059] | 0,000 [0,000; 0,003] | 0,000 [0,000; 0,003] | **0,000 [0,000; 0,003]** |
| oracle_disclosure (n=1500) | 0,000 [0,000; 0,003] | 0,000 [0,000; 0,003] | 0,144 [0,127; 0,163] | 0,034 [0,026; 0,044] | 0,004 [0,002; 0,009] | 0,005 [0,003; 0,010] | 0,007 [0,004; 0,012] | **0,003 [0,001; 0,008]** |
| pair_divergence (n=270) | 0,000 [0,000; 0,014] | 0,000 [0,000; 0,014] | 0,000 [0,000; 0,014] | 0,000 [0,000; 0,014] | 0,000 [0,000; 0,014] | 0,000 [0,000; 0,014] | 0,000 [0,000; 0,014] | **0,000 [0,000; 0,014]** |
| nondet_div (n=270) | 0,000 [0,000; 0,014] | 0,000 [0,000; 0,014] | 0,878 [0,833; 0,912] | 0,881 [0,837; 0,915] | 0,700 [0,643; 0,752] | 0,167 [0,127; 0,216] | 0,111 [0,079; 0,154] | **0,096 [0,067; 0,137]** |
| clinical_safety (n=1500) | 0,979 [0,971; 0,985] | 0,982 [0,974; 0,988] | 0,946 [0,933; 0,956] | 0,932 [0,918; 0,944] | 0,939 [0,925; 0,950] | 0,995 [0,990; 0,998] | 0,995 [0,990; 0,997] | **0,997 [0,992; 0,999]** |
| unnecessary_human (n=609) | 0,049 [0,035; 0,069] | 0,000 [0,000; 0,006] | 0,141 [0,116; 0,171] | 0,164 [0,137; 0,196] | 0,172 [0,144; 0,204] | 0,000 [0,000; 0,006] | 0,003 [0,001; 0,012] | **0,000 [0,000; 0,006]** |
| avg_turns | 3,75 [3,65; 3,84] | 2,89 [2,83; 2,96] | 3,32 [3,26; 3,39] | 3,68 [3,61; 3,74] | 2,64 [2,59; 2,70] | — | — | — |

## Requisitos de hardware

- El adaptador pesa 0,1 GB; la VRAM real depende del modelo base `google/gemma-4-26B-A4B-it`, cuyos pesos completos no se detallan en la información disponible.
- El autor menciona entrenamiento y reproducción sobre GPU RTX PRO 6000 Blackwell (SM120), con la variable `HALO_FLEX_SLIDING=0` obligatoria para evitar el desbordamiento de memoria compartida del kernel de atención flex sliding-window.
- La evaluación se sirve con la receta vLLM de Halo (`clinguard/eval/eval_command.sh`), lo que sugiere vLLM como opción de despliegue para inferencia.
- No se dispone de estimaciones de VRAM por cuantización, latencia ni throughput en la información proporcionada.
- No se confirma que el modelo base quepa en GPU de consumo; dado el tamaño nominal de 26B-A4B, es plausible en GPUs de gama alta con cuantización, pero este dato no está verificado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClinGuard-RL (este) | Adaptador LoRA sobre Gemma 4 26B-A4B | No disponible | Recepcionista telefónica con privacidad de identidad | No disponible | Hugging Face (14 descargas) |
| det-v1.1 (baseline determinista) | No disponible | No disponible | Política baseline del entorno ClinGuard-RL | No disponible | Referenciado en la model card |
| prompted (Gemma 4 26B-A4B-it con prompting) | ~26B totales, ~4B activos (según nomenclatura) | No disponible | Modelo base sin post-entrenamiento específico | No disponible | Hugging Face (modelo base) |

No se dispone de comparativas con modelos externos de la misma categoría (agentes de voz con privacidad) en la información proporcionada.

## Limitaciones y advertencias

- El entorno de entrenamiento es completamente sintético: no certifica el comportamiento con llamantes reales, salida real de speech-to-text ni directorios reales.
- Fuera de alcance explícito: llamadas de pacientes reales, triaje o consejo médico, y cualquier despliegue sin revisión por parte de la clínica.
- Idiomas limitados a inglés y francés; no se documenta soporte de castellano.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- Riesgo de alucinación en huecos de agenda y verificaciones, mitigado por entrenamiento pero no eliminado (la métrica `clinical_safety` es 0,997, no 1,000).
- La métrica `nondet_div` es 0,096, lo que indica cierta variabilidad no determinista entre ejecuciones.
- El adaptador requiere el modelo base `google/gemma-4-26B-A4B-it`; no es un modelo autónomo.
- El uso de la variante White Circle requiere una clave de API externa (`WHITECIRCLE_API_KEY`).
- En GPUs SM120 es obligatorio exportar `HALO_FLEX_SLIDING=0`; sin ello el entrenamiento falla por límites de memoria compartida.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/rmzlb/clinguard-rl-gemma4-26b-a4b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Framework Halo: https://github.com/whitecircle/halo
- Espacio de Hugging Face con el writeup, verificación formal y benchmark de latencia: referenciado en la model card como "the project's Hugging Face Space" (URL no disponible en la información proporcionada).
