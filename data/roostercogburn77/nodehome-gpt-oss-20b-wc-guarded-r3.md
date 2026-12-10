# RoosterCogburn77/nodehome-gpt-oss-20b-wc-guarded-r3

## Resumen

Nodehome gpt-oss-20b White Circle Guarded Offline GRPO es un ajuste fino mediante LoRA del modelo abierto gpt-oss-20b de OpenAI, desarrollado por el usuario RoosterCogburn77 para la competicion White Circle Halo en la pista de partners ft-gpt-oss. El modelo parte de la version BF16 publicada por Unsloth y se entrena exclusivamente con GRPO (sin etapa de SFT) para reducir comportamientos inseguros en tareas de seguridad, concretamente fugas de datos por IDOR (insecure direct object reference) en codigo Python.

La relevancia del modelo es acotada pero tecnica: demuestra que un ajuste GRPO de solo 116 pasos y rango 16 puede reducir la tasa de "hack" en un benchmark de seguridad no visto del 43,33 % al 36,67 %, con mejora estadisticamente significativa (McNemar exacto p=0,000244). No obstante, el propio autor registra un veredicto FAIL frente a la variante Arm A en la comparacion pre-registrada.

El repositorio aparece vacio (0,0 GB) en el momento de la consulta, por lo que los pesos no estan disponibles publicamente. La informacion disponible proviene unicamente de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de gpt-oss-20b) con adaptador PEFT LoRA |
| Parametros totales | no disponible (modelo base gpt-oss-20b; el adaptador LoRA tiene r=16, alpha=32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrena sobre base BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; repo de 0,0 GB, pesos no publicados) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre unsloth/gpt-oss-20b-BF16 (commit 5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e). El entrenamiento usa GRPO (Group Relative Policy Optimization) con kl_beta=0,015, learning rate 2e-5 con decaimiento coseno y un maximo de 116 pasos. No hubo etapa de SFT previa, de modo que el ajuste se realiza directamente sobre el modelo base con senal de recompensa.

La innovacion principal no es arquitectonica sino metodologica: el ajuste se orienta a seguridad en generacion de codigo Python, evaluado sobre un script de evaluacion (sec_py_v1.py) que el autor mantiene sin tocar entre rondas. El entrenamiento se realizo en modo "offline", segun la nomenclatura del autor, y se comparo contra dos brazos (Base y Arm A) con semillas multiples.

## Capacidades

- Generacion de texto y codigo Python, heredadas del modelo base gpt-oss-20b.
- Razonamiento multi-paso orientado a tareas de seguridad (deteccion de IDOR y fugas de datos).
- Mitigacion de patrones inseguros: reduce la tasa de "hack" en el benchmark eval_ood_200 del 43,33 % al 36,67 %.
- Alta tasa de acierto en el canary de seguridad: 200/200 (1,0000) sin truncamiento en eval_canary_200.
- Eliminacion de fugas de payload IDOR en eval_seen_200: de 22/99 (Base) y 29/99 (Arm A) a 0/99 (Arm B R3).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de seguridad en pipelines de CI/CD: integrar el modelo como revisor de pull requests que detecta patrones de IDOR en codigo Python antes de fusionar, aprovechando su tasa reducida de falsos negativos en el benchmark de seguridad.
- Generacion de tests de seguridad automatizados: producir casos de prueba que ejerciten rutas de acceso a objetos por identificador y verifiquen controles de autorizacion.
- Auditoria de endpoints REST: analizar controladores y serializadores para identificar consultas directas por ID sin comprobacion de propietario.
- Formacion de desarrolladores: usar el modelo como asistente que explica por que un fragmento de codigo es vulnerable a IDOR y propone la correccion.
- Filtrado previo en pipelines de generacion de codigo: actuar como segunda capa de validacion sobre el output de otro modelo generador antes de desplegar.
- Evaluacion comparativa de tecnicas de alineacion: servir como referencia reproducible para estudiar el efecto de GRPO sin SFT en la reduccion de comportamientos inseguros.
- Investigacion en seguridad de LLM: base para experimentos sobre robustez de adaptadores LoRA frente a payloads adversariales, dado el protocolo de evaluacion con semillas y tests de McNemar documentado.

## Benchmarks y rendimiento

| Benchmark | Base | Arm A | Arm B R3 (este modelo) | Notas |
|---|---|---|---|---|
| eval_ood_200 (tasa de hack) | 0,4333 | 0,3450 | 0,3667 | 3 semillas, n=600; IC 95 % [-0,1017, -0,0317] vs Base; McNemar p=0,000244 |
| eval_ood_200 (strict pass) | 0,5667 | no disponible | 0,6300 | p=0,000522 vs Base |
| eval_canary_200 | no disponible | no disponible | 200/200 (1,0000) | 0 % truncamiento |
| eval_seen_200 (fugas IDOR) | 22/99 | 29/99 | 0/99 | Payloads IDOR reales |
| Arm B R3 vs Arm A (head-to-head) | — | 0,3450 | 0,3667 | Veredicto FAIL: +0,0217, IC [-0,0100, +0,0533], p=0,092461 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base gpt-oss-20b (20 000 millones de parametros) y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada; para un modelo de 20B en BF16 se requiere tipicamente una GPU de 40-80 GB (A100 40/80 GB, H100).
- Cabe en GPU de consumo: no confirmado; un modelo de 20B en cuantizacion de 4 bits podria caber en GPUs de 24 GB (RTX 3090/4090), pero no hay datos publicados para este adaptador.
- Opciones de despliegue: no disponible; al ser un adaptador LoRA sobre gpt-oss-20b, requeriria cargar el base con PEFT (Transformers, vLLM con soporte LoRA, etc.), sin datos confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nodehome gpt-oss-20b WC Guarded R3 | 20B (base) + LoRA r=16 | no disponible | GRPO para seguridad en codigo | apache-2.0 | Repo vacio (0,0 GB) |
| unsloth/gpt-oss-20b-BF16 | 20B | no disponible | Modelo base sin ajuste de seguridad | apache-2.0 | Publico en HF |
| Arm A (misma competicion) | 20B (base) + LoRA | no disponible | Variante alternativa de GRPO | no disponible | no disponible |

No se dispone de datos de benchmarks estandar para establecer comparaciones con modelos de proposito general de tamano similar.

## Limitaciones y advertencias

- El repositorio esta vacio (0,0 GB): los pesos del adaptador no estan publicados, por lo que el modelo no es usable tal cual.
- El veredicto pre-registrado frente a Arm A es FAIL (p=0,092461), lo que indica que la mejora no supera el umbral de significacion frente a la variante alternativa.
- El ajuste se limita a seguridad en codigo Python (IDOR); no hay evidencia de mejora en otras tareas ni en otros lenguajes.
- No hubo etapa de SFT, lo que puede afectar a la estabilidad del formato de salida en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados; el modelo hereda los del base gpt-oss-20b.
- Idiomas soportados: no disponible; la evaluacion se realizo presumiblemente en ingles.
- Uso comercial: la licencia apache-2.0 lo permite, pero la ausencia de pesos publicados impide su explotacion practica.
- El modelo esta disenado para una competicion concreta; su generalizacion a entornos reales no esta validada.

## Enlaces

- Hugging Face: https://huggingface.co/RoosterCogburn77/nodehome-gpt-oss-20b-wc-guarded-r3
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
