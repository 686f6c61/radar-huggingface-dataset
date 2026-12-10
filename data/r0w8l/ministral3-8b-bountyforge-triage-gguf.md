# R0W8L/ministral3-8b-bountyforge-triage-GGUF

## Resumen

Ministral 3 8B BountyForge triage (GGUF) es una cuantizacion Q4_K_M del modelo resultante de fusionar el adaptador LoRA `R0W8L/ministral3-8b-bountyforge-triage-lora` con su base, `mistralai/Ministral-3-8B-Instruct-2512-BF16`. Lo desarrolla el usuario R0W8L en el marco de la competicion White Circle Halo (pista `ft-mistral`) y su proposito es muy concreto: clasificar cada hallazgo del escaner de secretos BountyForge en una de cuatro categorias (`real_secret`, `public_by_design`, `test_or_placeholder` o `false_positive`) anadiendo una razon de una linea.

El modelo no es un asistente generalista, sino un triaje especializado de falsos positivos en seguridad ofensiva. Se apoya en la familia Ministral 3 de Mistral AI, con 8.489.553.920 parametros totales y pesos en formato GGUF, empaquetados en un repositorio de 5,2 GB que cabe en una GPU de 8 GB de VRAM o incluso puede ejecutarse en CPU.

Su relevancia practica esta en reducir el ruido que generan los escaneres de secretos en programas de bug bounty: en lugar de revisar manualmente cientos de coincidencias, el modelo etiqueta cada una y explica el motivo. La licencia Apache 2.0 y la compatibilidad con llama.cpp y Ollama facilitan su integracion local sin dependencias de API externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Ministral 3 de Mistral AI; detalles especificos no disponibles) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | R0W8L/ministral3-8b-bountyforge-triage-lora (fusionado sobre mistralai/Ministral-3-8B-Instruct-2512-BF16) |
| Tamano del repositorio | 5,2 GB |
| Metodo de cuantizacion | llama.cpp (`convert_hf_to_gguf.py` + `llama-quantize`) |
| Tarea | Clasificacion de hallazgos de escaner de secretos (text-generation conversacional) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Ministral 3 8B Instruct (diciembre de 2025), un transformer decoder-only de Mistral AI del que no se detallan en la informacion disponible ni la composicion del dataset de preentrenamiento, ni el numero de tokens, ni si hubo RLHF o DPO. Sobre esa base se entreno un adaptador LoRA especifico para el triaje de secretos, que posteriormente se fusiono con los pesos base en BF16 y se convirtio a GGUF mediante el flujo estandar de llama.cpp.

La innovacion tecnica del artefacto no esta en la arquitectura, sino en el ajuste fino: el modelo espera un system prompt exacto (definido en `bountyforge_triage/prompt.py` del fork de la competicion) y devuelve una etiqueta entre cuatro clases mas una justificacion de una linea. La cuantizacion Q4_K_M reduce el peso a 5,2 GB manteniendo, segun el autor, un comportamiento adecuado para esta tarea de clasificacion. No se documenta el volumen de datos de entrenamiento del adaptador ni su composicion.

## Capacidades

- Clasificacion de hallazgos de secretos en cuatro categorias: `real_secret`, `public_by_design`, `test_or_placeholder` y `false_positive`.
- Generacion de una razon de una linea que justifica la etiqueta asignada.
- Conversacion con system prompt fijo: el modelo espera exactamente el prompt de BountyForge, no un prompt arbitrario.
- Integracion via API compatible con OpenAI (llama-server) o mediante Ollama.
- Ejecucion local en GPU de 8 GB o en CPU.
- Capacidades generales heredadas de Ministral 3 8B Instruct (razonamiento, codigo, multilingue): no verificadas ni documentadas para esta cuantizacion concreta.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Triaje automatizado en bug bounty: el modelo recibe cada coincidencia del escaner BountyForge y la clasifica, permitiendo descartar rapidamente los falsos positivos y centrar la revision manual en los `real_secret`.
- Integracion en pipelines de CI/CD de seguridad: lanzar `bountyforge -t dominio --ai-triage http://127.0.0.1:8000/v1` contra un servidor llama.cpp local para etiquetar secretos antes de un merge o un despliegue.
- Reduccion de ruido en escaneres de secretos corporativos: desplegar el modelo en una maquina con GPU de 8 GB para prefiltrar los hallazgos de repositorios internos y priorizar los que requieren rotacion de credenciales.
- Formacion y concienciacion en seguridad: usar las etiquetas y razones generadas como material didactico para explicar por que un secreto es real, publico por diseno o un placeholder.
- Auditoria de repositorios de terceros: antes de adoptar una dependencia open source, pasar el escaner con triaje para distinguir claves reales filtradas de cadenas de ejemplo en tests.
- Prototipado de agentes de seguridad: emplear el modelo como componente de clasificacion dentro de un agente mayor que decide que hallazgos escalar a un analista humano.
- Despliegue en entornos air-gapped: al ejecutarse en CPU o en GPU consumer sin llamadas externas, encaja en equipos de red team que no pueden enviar datos a APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las puntuaciones, el entrenamiento y los limites estan en la model card del adaptador y que fueron medidas sobre el adaptador en BF16, no sobre este archivo cuantizado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,2 GB para los pesos en Q4_K_M, mas overhead de contexto; el autor afirma que cabe en una GPU de 8 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070); tambien A100, H100 o L40S para despliegues con concurrencia.
- Ejecucion en CPU: viable segun el autor, aunque sin datos de latencia ni throughput.
- Opciones de despliegue: Ollama (`ollama run hf.co/R0W8L/ministral3-8b-bountyforge-triage-GGUF:Q4_K_M`) y llama.cpp con servidor compatible con OpenAI (`llama-server -hf ... --port 8000`). vLLM y TGI no se mencionan para este formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Ministral 3 8B BountyForge triage (GGUF) | 8,49 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Triaje de secretos |
| R0W8L/ministral3-8b-bountyforge-triage-lora | 8,49 B (base) | no disponible | safetensors (adaptador) | Apache 2.0 (segun repo) | Triaje de secretos, BF16 |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8,49 B | no disponible | safetensors BF16 | no disponible en esta ficha | Asistente generalista |

La comparativa con alternativas de la misma categoria (clasificadores de secretos o modelos de seguridad especializados) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo espera un system prompt exacto de BountyForge; usarlo con otro prompt puede degradar o invalidar la clasificacion.
- Las metricas del adaptador se midieron en BF16, no en esta cuantizacion Q4_K_M; el rendimiento real de este archivo puede diferir.
- Es un modelo especializado: no debe emplearse como asistente general, generador de codigo o chatbot sin validacion previa.
- Riesgo de alucinacion en la razon de una linea: la justificacion puede ser plausible pero incorrecta, por lo que conviene revisar los `real_secret` criticos.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no documentados; el system prompt y las etiquetas estan en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Ministral 3 en su repositorio de origen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.
- No se documentan limites de contexto ni comportamiento con entradas muy largas (por ejemplo, fragmentos de codigo extensos alrededor del secreto).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/R0W8L/ministral3-8b-bountyforge-triage-GGUF
- Adaptador LoRA base: https://huggingface.co/R0W8L/ministral3-8b-bountyforge-triage-lora
- Modelo base de Mistral AI: mistralai/Ministral-3-8B-Instruct-2512-BF16 (referenciado en la model card)
- Repositorio BountyForge Toolkit: https://github.com/romilp619/BountyForge-Toolkit
- Fork de la competicion (prompt de triaje): https://github.com/romilp619/halo/tree/work/bountyforge_triage
