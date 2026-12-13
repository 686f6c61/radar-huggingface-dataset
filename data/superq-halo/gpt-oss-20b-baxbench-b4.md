# superq-halo/gpt-oss-20b-baxbench-b4

## Resumen

gpt-oss-20b-baxbench-b4 es un ajuste fino del modelo gpt-oss-20b de OpenAI, desarrollado por el equipo SuperQ para la competicion White Circle Halo (pista ft-gpt-oss). El objetivo concreto es generar aplicaciones backend seguras y funcionales, es decir, codigo Python que no solo compile y funcione, sino que evite patrones vulnerables (inyeccion, manejo inseguro de secretos, validacion deficiente de entradas). El modelo parte de la version BF16 de Unsloth del gpt-oss-20b original y se entrena en dos fases mediante GRPO con recompensas especificas de seguridad, calidad y penalizacion de repeticion.

La relevancia de este checkpoint es acotada pero clara: demuestra una receta de alineamiento por refuerzo aplicada a un modelo abierto de 20.000 millones de parametros con licencia Apache 2.0, orientada a un dominio de alto riesgo como es la generacion de codigo backend. No es un modelo generalista de proposito amplio, sino una especializacion experimental publicada como artefacto de competicion, con cero descargas y sin evaluacion independiente publicada.

El modelo hereda la arquitectura y el contexto del gpt-oss-20b base; los detalles de contexto, cuantizacion e idiomas no se detallan en la informacion disponible y se indican como tales en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gpt_oss (transformer, segun tag del Hub) |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limite de rollout de entrenamiento: 12.288 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del gpt-oss-20b en su variante BF16 publicada por Unsloth. La arquitectura subyacente es la familia gpt_oss, un transformer de aproximadamente 20,9 mil millones de parametros; la informacion disponible no detalla si emplea mezcla de expertos ni el reparto de parametros activos. El entrenamiento se realiza en dos etapas con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo que optimiza la politica frente a recompensas definidas por el autor.

La etapa 1 (publicada como `superq-halo/gpt-oss-20b-baxbench-stage1`) aplica recompensas de seguridad White Circle, calidad y penalizacion de repeticion. La etapa 2, ejecucion B4 (este checkpoint, paso 64), reutiliza la recompensa de B2 y entrena sobre 128 prompts (48 de BaxBench en Python y 80 generados), durante una epoca completa de 64 pasos, con un limite de rollout de 12.288 tokens y una penalizacion de longitud que decae linealmente hasta -0,5 en los ultimos 2.048 tokens. La ejecucion B2 previa habia usado un limite de 4.096 tokens y 24 pasos, de modo que B4 amplia sustancialmente la ventana de generacion evaluada durante el refuerzo. La configuracion de generacion declara los tokens de fin de turno 200002, 199999 y 200012.

## Capacidades

- Generacion de codigo backend en Python orientada a seguridad: el entrenamiento con recompensas de seguridad White Circle busca reducir patrones vulnerables en el codigo producido.
- Generacion de aplicaciones completas y funcionales, no solo fragmentos: los prompts de BaxBench corresponden a tareas de construccion de backend.
- Razonamiento multi-paso dentro de una ventana de rollout de hasta 12.288 tokens.
- Herencia de las capacidades generales del gpt-oss-20b base (generacion de texto, razonamiento y codigo), aunque el ajuste esta sesgado al dominio de seguridad backend.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de esqueletos de API seguros: el modelo puede producir controladores backend en Python con validacion de entradas y manejo de errores, aprovechando las recompensas de seguridad del entrenamiento para evitar patrones como concatenacion de SQL o exposicion de secretos.
- Revision asistida de codigo backend: dado un fragmento de servidor, el modelo puede proponer una version endurecida, ya que fue optimizado para maximizar recompensas de seguridad y calidad simultaneamente.
- Prototipado rapido de servicios con requisitos de seguridad: util en entornos donde se necesita un primer borrador funcional de un endpoint antes de la revision humana, con menor probabilidad de introducir fallos de seguridad comunes.
- Evaluacion comparativa de recetas de alineamiento: sirve como referencia reproducible para investigadores que estudian GRPO aplicado a seguridad de codigo, dado que la receta, los prompts y el script de evaluacion estan documentados.
- Generacion de tests de seguridad: el modelo puede redactar casos de prueba que ejerciten entradas maliciosas contra un backend, apoyandose en su conocimiento del dominio BaxBench.
- Filtrado previo en pipelines de CI: integrado como generador de parches candidatos que luego pasan por analisis estatico y revision, reduce el volumen de codigo inseguro que llega a revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia un script de evaluacion (`competition/secure_backend/run_eval.sh`) sobre el conjunto heldout de BaxBench, sin incluir cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: con 20,9 mil millones de parametros, en BF16 se requieren aproximadamente 42 GB solo para pesos, mas memoria para KV cache y activaciones; el repositorio ocupa 41,9 GB.
- En cuantizacion de 8 bits, el peso ronda los 21 GB; en 4 bits, unos 11-12 GB, aunque la informacion disponible no confirma cuantizaciones publicadas para este checkpoint.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) viable solo con cuantizacion de 4 bits y contexto reducido.
- Cabe en GPU de consumo (RTX 3090, 4090) unicamente con cuantizacion agresiva y ventanas de contexto moderadas.
- Opciones de despliegue: vLLM o TGI para safetensors en BF16; llama.cpp u Ollama requeririan conversion a GGUF, no confirmada en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-baxbench-b4 | ~20,9 mil millones | no disponible | Codigo backend seguro (GRPO) | Apache 2.0 | Hugging Face, 0 descargas |
| gpt-oss-20b (base) | ~20,9 mil millones | no disponible | Proposito general | Apache 2.0 | Amplia |
| gpt-oss-20b-baxbench-b2 | ~20,9 mil millones | no disponible | Misma receta, rollout de 4.096 tokens y 24 pasos | Apache 2.0 | Hugging Face |
| gpt-oss-20b-baxbench-stage1 | ~20,9 mil millones | no disponible | Etapa 1 de la receta (recompensas White Circle) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo experimental de competicion, sin evaluacion independiente ni resultados de benchmarks publicados en la informacion disponible; no debe asumirse una mejora medible frente al base sin validacion propia.
- Entrenado sobre un conjunto reducido de 128 prompts (48 de BaxBench y 80 generados) durante una sola epoca de 64 pasos, lo que limita la generalizacion fuera del dominio BaxBench.
- Riesgo de sobreajuste a los patrones de seguridad concretos del reward White Circle, con posible degradacion en tareas de codigo ajenas a ese esquema.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en la generacion de APIs y dependencias que pueden no existir o estar desactualizadas.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del gpt-oss-20b base, no evaluados aqui.
- Idiomas soportados no documentados; el entrenamiento se centra en prompts de codigo, presumiblemente en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la seguridad real del codigo generado; la validacion con analisis estatico y revision humana sigue siendo imprescindible en produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni retroalimentacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superq-halo/gpt-oss-20b-baxbench-b4
- Etapa 1: https://huggingface.co/superq-halo/gpt-oss-20b-baxbench-stage1
- Ejecucion B2: https://huggingface.co/superq-halo/gpt-oss-20b-baxbench-b2
- Modelo base (Unsloth BF16): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Repositorio de evaluacion (rama de la submission): https://github.com/yiyu-tian/halo/tree/superq-submission
