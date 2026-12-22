# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent

## Resumen

SZL-Forge-1.5B-ReceiptAgent es un modelo de generacion de texto publicado por SZLHOLDINGS en Hugging Face, etiquetado en el Hub como adaptador (`szl-kind:adapter`) afinado sobre `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`. El nombre del repositorio indica una escala de 1,5B parametros, coherente con la familia Qwen2.5-1.5B-Instruct, y el sufijo "ReceiptAgent" sugiere un ajuste orientado a agentes que emiten recibos o registros verificables de sus acciones. La model card se estructura como una ficha de auditoria (`szl-card/v1`) con una "evidence lattice" que documenta que evidencias existen (licencia, base, entrenamiento, evaluacion, firma) y cuales faltan.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con `transformers` y text-generation-inference. Su relevancia actual es limitada pero ilustrativa: se trata de un ejemplo de publicacion con trazabilidad criptografica (recibos firmados de entrenamiento y evaluacion) y con transparencia explicita sobre lo que no se ha verificado, algo poco comun en el ecosistema. No obstante, la propia card declara que los benchmarks estandar no se han ejecutado (`STD BENCH: NOT_RUN`) y que la evaluacion held-out es desconocida.

La informacion disponible no permite confirmar la arquitectura exacta mas alla de la inferida del modelo base Qwen2 (transformer decoder-only), ni la longitud de contexto, ni los idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferida del modelo base Qwen2.5-1.5B-Instruct; no declarada explicitamente en la card) |
| Parametros totales | 1,5B segun el nombre del repositorio (no verificado en la card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base esta en bnb-4bit; el repo ocupa 3,3 GB, lo que sugiere pesos en safetensors de mayor precision o adaptador+full. No se detallan cuantizaciones publicadas |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por el campo `base_model` (`unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`) y la etiqueta `qwen2`, se infiere que se trata de un transformer decoder-only de la familia Qwen2.5, afinado mediante tecnicas de Unsloth sobre una version cuantizada en 4 bits del modelo instruct. El campo `szl-kind:adapter` indica que el artefacto publicado es un adaptador, aunque la card tambien menciona `Weights: adapter+full`, lo que sugiere que el repositorio puede contener tanto el adaptador como pesos completos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La card incluye recibos firmados (`training_receipt.signed.json` y `eval_receipt.signed.json`) verificables contra una clave embebida, pero el `keyId` no esta vinculado a un registro publico de claves SZL, por lo que la cadena de confianza queda en `UNKNOWN`. El estado de la evidencia indica `HELD-OUT: UNKNOWN` y `STD BENCH: NOT_RUN`, es decir, no hay evaluacion en conjunto reservado ni benchmarks estandar ejecutados.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- El sufijo "ReceiptAgent" y la presencia de recibos firmados sugieren capacidad de emitir registros verificables de sus acciones, aunque la card no detalla el mecanismo.
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso ni razonamiento extendido.
- No se documentan capacidades multilingues especificas.
- No se documenta vision, audio ni modo de razonamiento (etiquetas think).
- La evaluacion declarada incluye "contract-valid drafts" (5/5) y "adversarial refusals" (6/6), lo que sugiere cierta robustez ante prompts adversarios y cumplimiento de contratos de salida, aunque con muestras muy pequenas.

## Casos de uso

- Generacion de borradores con contrato de salida: el modelo declara una tasa de exito del 100% en 5 casos de "contract-valid drafts", por lo que podria usarse en pipelines donde la salida deba ajustarse a un esquema fijo, aunque la muestra es demasiado pequena para garantizar fiabilidad en produccion.
- Filtrado y rechazo de prompts adversarios: la tasa declarada de 6/6 en "adversarial refusals" sugiere su uso como primera capa de moderacion o rechazo en aplicaciones conversacionales, siempre con validacion adicional.
- Prototipado rapido de agentes conversacionales: al estar basado en Qwen2.5-1.5B-Instruct y caber en GPU de consumo, es adecuado para experimentar con flujos de agente en local antes de escalar a modelos mayores.
- Registro auditable de decisiones: el enfasis en recibos firmados lo hace interesante para escenarios donde se requiera trazabilidad de las respuestas generadas, como entornos de compliance o auditoria interna.
- Educacion y demostracion de trazabilidad de modelos: util como ejemplo didactico de publicacion con evidence lattice y recibos criptograficos verificables.
- Evaluacion comparativa de tecnicas de afinado: al documentar el modelo base y el tipo de adaptador, sirve como referencia para estudiar el efecto de Unsloth y cuantizacion 4-bit en modelos pequenos.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los declarados por el autor en el `model-index`, con conjuntos de evaluacion propios y muestras muy reducidas. No se han ejecutado benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| contract-valid drafts | SZL contract-valid drafts (n=5) | pass_rate | 1,0 (5/5) | No |
| adversarial refusals | SZL adversarial refusals (n=6) | pass_rate | 1,0 (6/6) | No |

Ambos resultados figuran con `verified: false` y proceden de recibos firmados cuyo `keyId` no esta vinculado a un registro publico de claves, por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 1,5B en precision completa (fp16) se situaria en torno a 3-4 GB, y en cuantizacion 4-bit en torno a 1-2 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponibles. Por tamano, cabria en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: previsiblemente si, en modelos con 6 GB o mas de VRAM, aunque no esta verificado.
- Opciones de despliegue: `transformers` (declarado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent | 1,5B (segun nombre) | No disponible | Solo evaluacion propia (n=5 y n=6) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion publica de Qwen) | Benchmarks publicos de Qwen | Apache 2.0 | Hugging Face |
| unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit | 1,5B | 32K (heredado) | Benchmarks del base | Apache 2.0 | Hugging Face |

El modelo se posiciona como un afinado especializado sobre Qwen2.5-1.5B-Instruct. Frente al base, anade recibos firmados y una evaluacion propia, pero carece de benchmarks estandar y de verificacion independiente. Para casos de uso generales, el modelo base de Qwen ofrece mayor documentacion y evaluacion publica.

## Limitaciones y advertencias

- Los benchmarks declarados se basan en muestras de 5 y 6 casos, insuficientes para inferir rendimiento en produccion.
- Los resultados figuran como no verificados y la cadena de confianza de las firmas esta en `UNKNOWN` (keyId no vinculado a registro publico).
- No se han ejecutado benchmarks estandar (`STD BENCH: NOT_RUN`), por lo que no hay comparacion objetiva con modelos equivalentes.
- La evaluacion held-out es desconocida (`HELD-OUT: UNKNOWN`), lo que impide descartar sobreajuste.
- No se documentan sesgos conocidos, pero al heredar el comportamiento de Qwen2.5-1.5B-Instruct, es previsible que arrastre los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado; en modelos de 1,5B es habitualmente alto en tareas de conocimiento factual.
- La visibilidad del repositorio figura como `private` en la lectura en vivo de la card, lo que puede afectar a la reproducibilidad y al acceso.
- El codigo fuente en GitHub (`szl-holdings/szl-atelier`) aparece como `REPO_NAMED_NO_COMMIT` y con estado `GAP`, sin commits fijados.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base y del adaptador.
- La model card contiene campos con estado `UNKNOWN` (relacion con el base, idiomas, contexto) que impiden confirmar especificaciones clave.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Revision concreta citada en la card: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent/tree/8f400b077684050b7b8138473bda60770a39c816
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio GitHub mencionado (sin commit fijado): `szl-holdings/szl-atelier` (no se proporciona URL directa en la informacion disponible)
