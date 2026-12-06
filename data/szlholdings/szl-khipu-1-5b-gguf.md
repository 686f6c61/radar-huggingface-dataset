# SZLHOLDINGS/SZL-Khipu-1.5B-GGUF

## Resumen

SZL-Khipu-1.5B-GGUF es la versión cuantizada en formato GGUF de SZL-Khipu-1.5B, un ajuste fino de Qwen2.5-1.5B-Instruct desarrollado por SZL Holdings. El modelo está diseñado para una tarea muy concreta: proponer un plan de recuperación (retrieval plan) en formato JSON sobre un conjunto de identificadores candidatos (handles) que le proporciona un controlador externo. No ejecuta el plan ni autoriza acceso a ningún grafo privado; su función es exclusivamente propositiva.

La relevancia de esta ficha es limitada y acotada: se trata de un artefacto de investigación con promoción a producción bloqueada por el propio autor. La model card advierte explícitamente de que el resultado de abstención del modelo padre es de 2/6, lo que constituye un bloqueante de publicación no resuelto por la cuantización. No se han establecido evaluaciones comparativas de calidad post-cuantización ni de memoria en tiempo de ejecución.

Arquitectónicamente hereda la estructura transformer densa de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parámetros totales y licencia Apache 2.0. El repositorio incluye cuatro cuantizaciones (F16, Q4_K_M, Q5_K_M y Q8_0) con hashes SHA-256 registrados, aunque el autor indica que no verificó los bytes de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | SZLHOLDINGS/SZL-Khipu-1.5B (fine-tune de Qwen/Qwen2.5-1.5B-Instruct) |
| Etapa | Research, promocion a produccion bloqueada |
| Tamano del repo | 7,8 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base SZLHOLDINGS/SZL-Khipu-1.5B, que a su vez deriva de Qwen/Qwen2.5-1.5B-Instruct (revision upstream 989aa7980e4cf806f80c7fef2b1adb7bc71aa306). La arquitectura subyacente es un transformer denso de 1.500 millones de parametros, sin componentes MoE ni mecanismos de atención lineal. La tarea de ajuste fino es la generación de planes de recuperación estructurados en JSON: dado un query y un conjunto de handles candidatos, el modelo debe emitir un plan NAVIGATE o ABSTAIN.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el ajuste. La model card menciona un "curriculum, schema y receipt tree" alojados en el repositorio szl-forge (commit cddba1ad9887211d6fd87386e98bb6707f16dbf5) y firmas Ed25519 sobre JSON canónico de los recibos de entrenamiento y evaluación del modelo pre-cuantizado. La evaluación held-out registrada del modelo pre-cuantizado reporta plan-validity 11/11, grounding 4/5 y abstención 2/6. Estos resultados pertenecen al artefacto evaluado y no establecen el comportamiento de los ficheros GGUF.

## Capacidades

- Generación de planes de recuperación en JSON sobre handles candidatos (contrato definido en khipu.schema.json).
- Emisión de decisiones estructuradas NAVIGATE o ABSTAIN.
- Generación de texto conversacional (heredada del modelo base Instruct).
- Soporte de tool calling: no documentado explícitamente para esta variante.
- Soporte de agentes multi-paso: no; el modelo es proposal-only y el controlador retiene la autorización y ejecución.
- Capacidades multilingües: limitadas a inglés según la model card.
- Capacidades especiales: ninguna adicional documentada (sin visión, audio ni modo thinking).
- No contiene ni autoriza acceso a ningún grafo privado; no ejecuta planes ni emite recibos firmados de confianza.

## Casos de uso

- Investigación sobre planificación de recuperación: el modelo propone planes NAVIGATE/ABSTAIN sobre handles que un controlador externo le pasa, lo que permite estudiar la calidad de las propuestas sin otorgar permisos de ejecución.
- Evaluación de contratos de esquema JSON: sirve para validar pipelines que verifiquen la conformidad de la salida con khipu.schema.json antes de cualquier acción posterior.
- Prototipado de sistemas de retrieval con separación de responsabilidades: el modelo actúa como proponente y el controlador como autorizador, un patrón útil para arquitecturas con separación estricta de privilegios.
- Docencia y demostraciones de cuantización GGUF: los cuatro ficheros (F16, Q4_K_M, Q5_K_M, Q8_0) permiten ilustrar el efecto del tamaño de fichero en el despliegue, aunque el autor no avala comparativas de calidad.
- Pruebas de integración con llama.cpp: el modelo se puede cargar en runtimes compatibles con llama.cpp para verificar el contrato de prompt y la validación de esquema.
- Experimentos sobre abstención: dado que el resultado de abstención del padre es 2/6, el modelo es útil como caso de estudio de fallos de abstención en tareas de planificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para los ficheros GGUF. La model card registra únicamente la evaluación held-out del modelo pre-cuantizado:

| Metrica | Resultado (modelo pre-cuantizado) |
|---|---|
| Plan-validity | 11/11 |
| Grounding | 4/5 |
| Abstencion | 2/6 |

El autor indica explícitamente que no se ha establecido ningún resultado comparativo de calidad post-cuantización ni de memoria en tiempo de ejecución, y que los resultados anteriores no establecen el comportamiento de los ficheros GGUF. Se registra además una sonda histórica de servicio en CPU con dos ejecuciones y latencia mediana de 1467,5 ms, que el autor califica como observación puntual no representativa de SLA, benchmark ni reproducibilidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el autor no publica memoria pico en tiempo de ejecución. Como referencia de tamaño de fichero: Q4_K_M 986 MB, Q5_K_M 1125 MB, Q8_0 1647 MB, F16 3094 MB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer con al menos 4-8 GB de VRAM podría alojar las cuantizaciones Q4/Q5/Q8, pero no hay validación publicada.
- Cabe en GPU consumer: previsiblemente sí para las cuantizaciones Q4_K_M y Q5_K_M, aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp (librería declarada) y runtimes compatibles con GGUF; el autor exige usar una revisión exacta y verificada del runtime.
- Latencia y throughput: solo se registra una sonda histórica en CPU con mediana de 1467,5 ms; no hay mediciones instrumentadas de energía ni memoria pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SZL-Khipu-1.5B-GGUF | 1.543.714.304 | no disponible | apache-2.0 | Proposal-only, research, promoción bloqueada |
| Qwen2.5-1.5B-Instruct | 1.500 millones (aprox.) | no disponible en esta ficha | apache-2.0 | Modelo base upstream; propósito general |
| SZL-Khipu-1.5B (padre) | 1.543.714.304 | no disponible | apache-2.0 | Modelo pre-cuantizado del que derivan los GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente propositivo: el controlador retiene la autorización, la ejecución y la firma de recibos de confianza.
- El resultado de abstención del modelo padre es 2/6, un bloqueante de publicación que la cuantización no resuelve; el autor pide mantener visible este fallo.
- No se ha establecido ningún resultado comparativo de calidad post-cuantización ni de memoria en tiempo de ejecución.
- Los resultados de evaluación (plan-validity 11/11, grounding 4/5, abstención 2/6) pertenecen al modelo pre-cuantizado, no a los ficheros GGUF.
- No hay recibo de publicación firmado por el propietario que cubra los bytes GGUF; la firma del padre no cubre los derivados salvo que el digest exacto esté incluido.
- La verificación de firmas Ed25519 no fue repetida por el revisor; la identidad externa del firmante no está establecida de forma independiente.
- Idioma limitado a inglés.
- Riesgo de alucinación en la generación de planes: no se ha evaluado la tasa de planes inválidos en los GGUF.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado "research" y la promoción bloqueada desaconsejan su uso en producción.
- No se debe interpretar la sonda de latencia de 1467,5 ms como SLA ni como benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF
- Revisión revisada del Hub: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF/tree/7c39154b22ccb5e2151b4dd53e0d36965dfbc920
- Registro de publicación: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF/blob/7c39154b22ccb5e2151b4dd53e0d36965dfbc920/publication.json
- Esquema de prompt: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF/blob/7c39154b22ccb5e2151b4dd53e0d36965dfbc920/khipu.schema.json
- Modelo base: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Modelo upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Demo Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Build en szl-forge: https://github.com/szl-holdings/szl-forge/tree/main/khipu-gguf
- Evidencia de la model card: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu-gguf/card/README.md
- Curriculum y receipts: https://github.com/szl-holdings/szl-forge/tree/cddba1ad9887211d6fd87386e98bb6707f16dbf5/khipu
