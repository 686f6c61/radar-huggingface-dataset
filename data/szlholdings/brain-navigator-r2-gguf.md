# SZLHOLDINGS/brain-navigator-r2-GGUF

## Resumen

brain-navigator-r2-GGUF es un artefacto de cuantizacion en formato GGUF Q4_K_M derivado del adaptador de origen SZLHOLDINGS/brain-navigator-r2, publicado por SZLHOLDINGS. El modelo cuenta con 752.393.024 parametros totales (aproximadamente 752 millones) y se distribuye con licencia Apache 2.0. Su proposito declarado es ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF, como LM Studio, Ollama, text-generation-webui o mlc-llm, sin necesidad de infraestructura propietaria.

La model card es deliberadamente parca en lo que respecta a capacidades: el autor indica explicitamente "facts only; no capability claims" y no publica evaluaciones por cuantizacion. El artefacto fue generado durante la "estate acceleration campaign 1" sobre un cluster de GPUs A6000, el 2 de diciembre de 2026, y el repositorio ocupa 0,5 GB, lo que es coherente con un modelo de unos 750 millones de parametros cuantizado a 4 bits.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo pequeno y ligero, apto para inferencia en hardware modesto. Por otro, sirve como ejemplo de artefacto con trazabilidad de gobernanza (ledger de recibos, auditorias de cobertura de la model card) pero sin datos tecnicos de entrenamiento ni evaluaciones publicadas, lo que obliga a tratar cualquier afirmacion de calidad como no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje para generacion de texto; no se detalla la familia arquitectonica) |
| Parametros totales | 752.393.024 (dato real, safetensors del modelo de origen) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de quickstart usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (4 bits, K-quant medium); el repositorio solo contiene esa variante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto cuantizado); el modelo de origen se distribuye en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo de origen: la model card no especifica si se trata de un transformer denso, un MoE, un modelo hibrido o una arquitectura SSM, ni detalla el numero de capas, dimensiones ocultas o mecanismo de atencion. Tampoco se documenta el proceso de entrenamiento: no hay datos sobre volumen de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO, ni fases de ajuste fino.

Lo unico verificable es el proceso de cuantizacion: el artefacto GGUF Q4_K_M se genero a partir del adaptador de origen SZLHOLDINGS/brain-navigator-r2 durante la "estate acceleration campaign 1" sobre un cluster de A6000, con fecha 2 de diciembre de 2026. La cuantizacion Q4_K_M aplica cuantizacion de bloque de 4 bits con escalas de tipo K-quant de granularidad media, lo que segun el propio autor reduce el tamano aproximadamente 4 veces respecto a fp16 a cambio de una perdida marginal de precision. No se ha publicado ningun recibo de evaluacion por cuantizacion, por lo que la magnitud real de esa perdida es desconocida.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y la pipeline `text-generation` indican uso previsto para dialogo y generacion de texto libre.
- Compatibilidad con endpoints OpenAI: el tag `endpoints_compatible` sugiere que el artefacto puede servirse a traves de una API compatible con el esquema de OpenAI, como confirma el ejemplo de `llama-server` con `/v1`.
- Ejecucion en runtimes GGUF: soportado por llama.cpp, LM Studio, Ollama, text-generation-webui y mlc-llm segun la model card.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible (no documentado).

## Casos de uso

- Prototipado local de asistentes conversacionales: al ocupar 0,5 GB en Q4_K_M y caber en CPU o GPU de gama baja, el modelo permite levantar un servidor compatible con OpenAI en un portatil para validar prompts e integraciones antes de migrar a un modelo mayor.
- Sustitucion en pipelines de CI/CD: por su tamano reducido, puede usarse como modelo de relleno en tests automatizados que verifiquen la integracion de clientes HTTP con la API `/v1`, sin consumir cuotas de modelos en la nube.
- Despliegue en dispositivos de borde: con 752 millones de parametros cuantizados a 4 bits, es viable en mini-PC, Raspberry Pi con suficiente RAM o moviles de gama alta mediante llama.cpp, para tareas de generacion de texto sin conexion.
- Generacion de texto en entornos con restricciones de privacidad: al ejecutarse integramente en local, permite procesar texto sensible sin enviarlo a servicios externos, siempre que se acepte la ausencia de evaluaciones de calidad publicadas.
- Educacion y experimentacion con cuantizacion: sirve como caso de estudio para comparar la salida del artefacto Q4_K_M frente al modelo de origen en safetensors, tal y como recomienda el propio autor ("benchmark the quantized artifact against the source adapter on your own gates").
- Servicio de bajo throughput en produccion interna: para tareas de resumen o clasificacion simple con latencia tolerable, un unico servidor llama.cpp puede atender peticiones concurrentes moderadas con un coste de hardware minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe un recibo de evaluacion por cuantizacion para este artefacto y que el autor no realiza afirmaciones de capacidad. Cualquier cifra de rendimiento debera obtenerse midiendo el modelo contra el adaptador de origen en las propias puertas de evaluacion del usuario.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para el archivo Q4_K_M; con overhead de contexto y cache KV, el consumo tipico se situa en el rango de 1 a 2 GB para ventanas de 4.096 a 8.192 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es holgado en RTX 3060, RTX 4060, RTX 4090, A6000, A100 o H100, donde el cuello de botella sera la latencia de memoria mas que la capacidad.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo modernas e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui, mlc-llm y cualquier runtime compatible con GGUF; el ejemplo de la model card usa `llama-server -m ./brain-navigator-r2-GGUF-Q4_K_M.gguf -c 8192 --host 127.0.0.1 --port 8080`.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones. Por el tamano del modelo, es razonable esperar decenas de tokens por segundo en GPU de consumo, pero se trata de una estimacion no verificada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas objetivas. Se comparan alternativas de tamano similar (sub-1000 millones de parametros) con distribucion GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| brain-navigator-r2-GGUF | 752 M | no disponible (ejemplo con 8.192) | Apache 2.0 | GGUF Q4_K_M | no disponible |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | si (MMLU, GSM8K, HumanEval) |
| Llama-3.2-1B-Instruct | 1.240 M | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | si (MMLU, GSM8K, HumanEval) |
| SmolLM2-1.7B-Instruct | 1.710 M | 8.192 tokens | Apache 2.0 | safetensors, GGUF | si (benchmarks publicados) |

La diferencia principal frente a estas alternativas no es de tamano sino de documentacion: los tres modelos de referencia publican arquitectura, datos de entrenamiento y evaluaciones, mientras que brain-navigator-r2 no ofrece ninguno de esos datos en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: no hay benchmarks del modelo de origen ni del artefacto cuantizado; cualquier afirmacion de calidad es especulativa.
- Perdida por cuantizacion no medida: el autor advierte que Q4_K_M sacrifica precision frente a fp16 y recomienda usar el adaptador de origen en casos criticos para la precision, pero no cuantifica esa perdida.
- Idiomas no declarados: se desconoce que lenguas cubre el entrenamiento, lo que impide garantizar un comportamiento aceptable en castellano u otros idiomas.
- Contexto no documentado: el unico dato es el ejemplo de arranque con `-c 8192`; no se confirma cual es la ventana nativa del modelo ni si soporta extensiones.
- Riesgo de alucinacion: sin datos de alineacion ni evaluaciones de fidelidad, no puede descartarse un comportamiento propenso a inventar contenido, especialmente en un modelo de este tamano.
- Sesgos desconocidos: al no publicarse la composicion del dataset, no es posible evaluar sesgos de genero, raza o idioma.
- Gobernanza atipica: la model card incluye referencias a un "ledger de recibos" y auditorias internas del estate, pero ningun dato tecnico verificable; conviene tratar el artefacto como experimental hasta validarlo.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2-GGUF
- Modelo de origen (adaptador): https://huggingface.co/SZLHOLDINGS/brain-navigator-r2
- Ledger de recibos (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Hogar de recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
- Auditoria de cobertura de la model card (2026-12-06): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs (referencia interna mesh/2026-12-06/ouroboros/dec6-receipts-coverage-20261206/RECEIPTS_COVERAGE.md)
