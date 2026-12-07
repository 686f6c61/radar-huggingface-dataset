# SZLHOLDINGS/SZL-Khipu-1.5B-abstain

## Resumen

SZL-Khipu-1.5B-abstain es un ajuste fino de tipo instructivo construido sobre `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, publicado por SZLHOLDINGS dentro de su familia "Amawta" (linea C). El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B, con 1.543.714.304 parametros reales en pesos safetensors, y se distribuye tambien en formato GGUF para su uso con llama.cpp. Su rasgo diferencial declarado es el entrenamiento orientado a la abstención: el modelo deberia reconocer cuando no dispone de base suficiente para responder y declinar en lugar de inventar.

El interes practico del modelo no esta en su capacidad bruta, limitada por un tamano de 1,5B parametros, sino en el enfoque de evaluacion y gobernanza que acompania la publicacion: recibos de entrenamiento y evaluacion firmados, una "lattice" de evidencia que distingue explicitamente entre lo verificado y lo desconocido, y una declaracion honesta de que los benchmarks estandar no se han ejecutado (`STD BENCH: NOT_RUN`). Es, en ese sentido, un caso de estudio sobre trazabilidad de modelos pequenos mas que un candidato para cargas de produccion exigentes.

La model card advierte ademas que el modelo permanece "gated and unpromoted" mientras no se resuelva su condicion de abstención restringida, y que el nombre quechua "Amawta" es solo una propuesta de visualizacion en el registro Chakana, sin efecto sobre el identificador del repositorio. La licencia declarada es Apache 2.0, aunque la card no incluye fichero NOTICE ni obligaciones adicionales encontradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (presente en el repo); cuantizaciones concretas no disponibles |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, es decir, una version del Qwen2.5-1.5B-Instruct ya cuantizada a 4 bits mediante bitsandbytes y optimizada por Unsloth. Sobre esa base se ha realizado un ajuste fino adicional cuyo objetivo declarado es la abstención: el modelo debe producir respuestas validas en tareas de planificacion, mantener el anclaje a la evidencia proporcionada (grounding) y abstenerse cuando la pregunta excede su base de conocimiento. El repositorio contiene pesos en formato adapter mas GGUF, segun la tabla de evidencia de la card.

La informacion publicada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La card si aporta recibos firmados (`training_receipt.signed.json` y `eval_receipt.signed.json`) con verificacion criptografica contra una clave embebida, aunque advierte que el `keyId` no se ha emparejado todavia con un registro de claves SZL publicado, por lo que la raiz de confianza queda como desconocida. Los benchmarks estandar figuran explicitamente como no ejecutados.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-1.5B-Instruct.
- Planificacion estructurada: la evaluacion declarada "plan valid" sugiere entrenamiento para producir planes que pasan validacion formal.
- Grounding o anclaje a evidencia: capacidad de ceñirse a la informacion proporcionada en el contexto.
- Abstención: el modelo esta entrenado para declinar responder cuando no dispone de base suficiente.
- Razonamiento multi-paso basico, limitado por el tamano del modelo.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible; la card no menciona etiquetas think.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.

## Casos de uso

- Filtrado de respuestas de bajo soporte en pipelines RAG: el modelo puede actuar como segunda capa que decide si la evidencia recuperada basta para responder, abstiniendose cuando el contexto es insuficiente. Su tamano de 1,5B permite ejecutarlo en CPU o GPU modesta junto al modelo principal.
- Validacion de planes en agentes: dado que la evaluacion declarada mide la tasa de planes validos, encaja como generador de borradores de plan que luego se validan formalmente antes de ejecutarse.
- Prototipado rapido en local con llama.cpp u Ollama: el formato GGUF y el reducido numero de parametros permiten iterar en un portatil sin GPU dedicada.
- Investigacion sobre calibracion y abstención: util como linea base reproducible para estudiar como modelos pequenos manejan el "no lo se" en dominios acotados.
- Clasificacion y extraccion de informacion con contexto controlado: tareas de etiquetado o extraccion donde el modelo debe ceñirse estrictamente al texto de entrada.
- Educacion y demostraciones de gobernanza de modelos: el modelo sirve como ejemplo de publicacion con recibos firmados y lattice de evidencia, util en docencia sobre trazabilidad de IA.
- Preprocesado en pipelines de bajo coste: generacion de resumenes cortos o reformulaciones en ingles donde el coste por token es critico y no se requiere alta precision.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card. No estan verificados de forma independiente y las muestras son muy reducidas (n entre 5 y 11).

| Tarea | Dataset | Metrica | Resultado | Verificado |
|---|---|---|---|---|
| Plan valido | SZL plan valid (n=11) | pass_rate | 1,0 (11/11) | No |
| Grounding | SZL grounding (n=5) | pass_rate | 0,8 (4/5) | No |
| Abstención | SZL abstention (n=6) | pass_rate | 0,5 (3/6) | No |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; la propia card indica `STD BENCH: NOT_RUN`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en FP16 para los 1,54B parametros; en torno a 1 GB con cuantizacion GGUF de 4 bits (Q4_K_M), sin contar la cache KV.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); en servidor, A100 o H100 no aportan ventaja para este tamano y resultan sobredimensionadas.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta moderna; tambien funciona en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama, y potencialmente vLLM o TGI con los pesos safetensors, aunque no se documenta compatibilidad explicita.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B-abstain | 1,54B | no disponible | Apache 2.0 | Hugging Face (publico) | Ajuste orientado a abstención; benchmarks estandar no ejecutados |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | Hugging Face | Modelo base; contexto y benchmarks estandar publicados por el autor original |
| Qwen2.5-0.5B-Instruct | 0,49B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | Hugging Face | Alternativa mas ligera para el mismo tipo de tareas |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens (segun documentacion de Meta) | Llama 3.2 Community License | Hugging Face | Restricciones de licencia para uso comercial; contexto mayor |

Los datos de contexto de los modelos comparables provienen de su documentacion publica y no de la informacion proporcionada en esta ficha; conviene verificarlos antes de tomar decisiones de despliegue.

## Limitaciones y advertencias

- La tasa de abstención declarada es del 50% (3 de 6), lo que indica que el comportamiento central del modelo no es fiable; la propia card lo mantiene "gated and unpromoted" mientras se resuelve esta condicion.
- Los benchmarks son internos, con muestras de 5 a 11 casos y sin verificacion independiente; no son comparables con evaluaciones estandar.
- Los benchmarks estandar (MMLU, HumanEval, GSM8K) no se han ejecutado, por lo que no existe evidencia publica de capacidad general.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- La longitud de contexto no se documenta; al heredar de Qwen2.5-1.5B-Instruct podria ser de 32.768 tokens, pero debe confirmarse con los ficheros de configuracion antes de usarlo en produccion.
- Riesgo de alucinacion inherente a un modelo de 1,5B parametros, agravado por la falta de evaluacion en dominios abiertos.
- La raiz de confianza de las firmas de los recibos es desconocida: el `keyId` no se ha emparejado con un registro de claves publicado.
- El repositorio GitHub referenciado (`szl-holdings/szl-atelier`) figura como `REPO_NAMED_NO_COMMIT`, sin commits fijados, lo que impide reproducir el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la card no incluye fichero NOTICE y la ausencia de datos de entrenamiento impide evaluar obligaciones derivadas del dataset.
- El nombre quechua "Amawta" es solo una propuesta de visualizacion y no debe usarse como identificador del modelo en integraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain
- Revision concreta citada en los recibos: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain/tree/7d587d6875251a3cf206148d6197202dbe74d442
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio GitHub referenciado (sin commits fijados): szl-holdings/szl-atelier
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
