# SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2-GGUF

## Resumen

khipu-abstain-retrain-1.5b-r2-GGUF es la version cuantizada en formato GGUF (concretamente Q4_K_M) del modelo base SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2, publicado por el usuario SZLHOLDINGS. Se trata de un modelo de generacion de texto de aproximadamente 1.543 millones de parametros (1,5B), orientado a tareas conversacionales y distribuido como artefacto listo para ejecutarse en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).

El modelo se presenta como un "retrain" con la etiqueta "abstain" en su nombre, lo que sugiere un entrenamiento orientado a la abstencion o rechazo controlado de respuestas, aunque la model card no detalla la metodologia ni los datos de entrenamiento. La cuantizacion fue producida el 2 de diciembre de 2026 en la "estate acceleration campaign 1" sobre un cluster de GPUs A6000, y el repositorio ocupa aproximadamente 1,0 GB.

Su relevancia practica radica en que ofrece un artefacto de 1,5B en 4 bits que puede ejecutarse en hardware de consumo, con una ventana de contexto operativa de 8192 tokens segun el ejemplo de arranque de llama-server incluido en la model card. No obstante, el autor advierte explicitamente de que no se ha publicado ninguna evaluacion por cuantizacion y que no deben hacerse afirmaciones de calidad sin validar el artefacto contra el adaptador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto tipo transformer, no confirmado en la model card) |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (segun el ejemplo de llama-server con `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del banner original, sin detalle de terminos) |
| Formato de pesos | GGUF (archivo `khipu-abstain-retrain-1.5b-r2-GGUF-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base (no se especifica si es un transformer denso, MoE, SSM o hibrido), ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO. El nombre "abstain-retrain" sugiere un reentrenamiento orientado a la capacidad de abstenerse o declinar responder, pero no hay documentacion tecnica que lo confirme.

Lo unico documentado con precision es el proceso de cuantizacion: el artefacto se genero a partir del adaptador fuente SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2 mediante cuantizacion Q4_K_M, que segun la propia card reduce el tamano aproximadamente 4x respecto a fp16 a cambio de una pequena perdida de precision. El proceso se ejecuto el 2 de diciembre de 2026 en la "estate acceleration campaign 1" sobre un cluster de A6000. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal u otras.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecucion en llama.cpp y runtimes compatibles con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).
- Exposicion mediante API compatible con OpenAI a traves de `llama-server` en el puerto 8080 (`/v1`).
- Ventana de contexto de 8192 tokens en la configuracion de ejemplo.
- Capacidad de abstencion o rechazo controlado (inferida del nombre del modelo, no documentada tecnicamente).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o modo "thinking": no disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: el modelo puede desplegarse con `llama-server -c 8192` y consumirse desde cualquier cliente compatible con OpenAI, lo que permite integrarlo en aplicaciones de chat sin depender de APIs externas.
- Prototipado rapido de aplicaciones de texto en GPU de consumo: al ocupar aproximadamente 1 GB en Q4_K_M, cabe en tarjetas graficas modestas y permite iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Filtrado o moderacion con abstencion: si la orientacion "abstain" del reentrenamiento se confirma, el modelo podria emplearse para declinar responder ante consultas fuera de dominio, aunque esta capacidad debe validarse empiricamente antes de usarla en produccion.
- Evaluacion comparativa de cuantizaciones: el propio autor recomienda benchmarkear el artefacto cuantizado frente al adaptador fuente, por lo que este GGUF sirve como objeto de estudio en pipelines de evaluacion de perdida de calidad por cuantizacion.
- Despliegue en entornos con recursos limitados (edge, portatiles, contenedores pequenos): el formato GGUF Q4_K_M y el tamano de 1 GB lo hacen adecuado para entornos donde no cabe un modelo de mayor tamano.
- Integracion en pipelines de generacion de texto por lotes: mediante llama.cpp en modo servidor o CLI, puede procesarse texto de forma local para tareas de resumen, reescritura o generacion asistida, siempre que se valide la calidad frente al modelo fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "no per-quant eval receipt has been published for this artifact" y que el autor no realiza afirmaciones de capacidad ("Facts only; no capability claims"). Se recomienda evaluar el artefacto cuantizado contra el adaptador fuente antes de emitir juicios de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB en Q4_K_M (el repositorio ocupa 1,0 GB y el archivo GGUF pesa en torno a 1 GB; el overhead de contexto de 8192 tokens anade una cantidad adicional no cuantificada en la card).
- GPU recomendadas: no especificadas en la card; el proceso de cuantizacion se ejecuto en A6000, pero el modelo es lo suficientemente pequeno para GPUs de consumo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 2-4 GB de VRAM o mas (GTX 1650, RTX 3050, RTX 4060, etc.), aunque no hay mediciones publicadas.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui, mlc-llm, y cualquier runtime compatible con GGUF. La card incluye el comando de arranque `llama-server -m ./khipu-abstain-retrain-1.5b-r2-GGUF-Q4_K_M.gguf -c 8192 --host 127.0.0.1 --port 8080`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria. A continuacion se ofrece una comparativa estructural basica con modelos de tamano similar en formato GGUF, marcando los campos no verificados como "no disponible":

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| khipu-abstain-retrain-1.5b-r2-GGUF | 1,5B | 8192 | other | GGUF Q4_K_M | no disponible |
| Qwen2.5-1.5B-Instruct (GGUF) | 1,5B | 32K | Apache 2.0 | GGUF | publicados por el autor |
| Llama-3.2-1B-Instruct (GGUF) | 1,2B | 128K | Llama 3.2 Community | GGUF | publicados por el autor |
| SmolLM2-1.7B-Instruct (GGUF) | 1,7B | 8K | Apache 2.0 | GGUF | publicados por el autor |

La comparativa de rendimiento real no esta disponible porque el autor no ha publicado evaluaciones del artefacto cuantizado ni del adaptador fuente.

## Limitaciones y advertencias

- No hay evaluacion publicada por cuantizacion: el autor advierte que no debe hacerse ninguna afirmacion de calidad de despliegue sin benchmarkear el artefacto frente al adaptador fuente.
- Q4_K_M introduce una perdida de precision frente a fp16; para casos criticos en exactitud, la card recomienda usar el adaptador fuente.
- Licencia "other" sin terminos detallados: no se especifican restricciones ni permisos de uso comercial, por lo que debe consultarse con el autor antes de un despliegue productivo.
- Idiomas soportados no documentados: no puede asumirse un buen rendimiento multilingue.
- Arquitectura, datos de entrenamiento y proceso de alineacion no documentados: dificulta evaluar sesgos conocidos y riesgo de alucinacion.
- La orientacion "abstain" del nombre no esta respaldada por documentacion tecnica; no debe asumirse que el modelo rechace consultas fuera de dominio sin validacion.
- Modelo de 1,5B: capacidad de razonamiento y conocimiento limitada en comparacion con modelos mayores; adecuado para tareas acotadas, no para razonamiento complejo.
- El repositorio tiene 652 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy baja y poca validacion comunitaria.

## Enlaces

- Hugging Face (artefacto GGUF): https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2-GGUF
- Adaptador fuente: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2
- Ledger de recibos (wave-logs mesh): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate (hub): https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
- Auditoria de cobertura de cards 2026-12-06: mesh/2026-12-06/ouroboros/dec6-receipts-coverage-20261206/RECEIPTS_COVERAGE.md
