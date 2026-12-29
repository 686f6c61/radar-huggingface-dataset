# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent

## Resumen

SZL-Forge-1.5B-ReceiptAgent es un ajuste fino sobre `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit` publicado por SZLHOLDINGS el 13 de julio de 2026 y actualizado el 28 de diciembre de 2026. El modelo se presenta bajo la etiqueta interna `szl-kind:adapter` y una auditoria fechada el 21 de diciembre de 2026, y su nombre secundario en quechua, "Chimpu 1.5B", tiene caracter meramente expositivo segun la propia model card. El pipeline declarado es `text-generation` con la libreria `transformers` y empaquetado en `safetensors`.

La propuesta concreta del modelo es actuar como agente especializado en la generacion de borradores de recibos o justificantes con contrato valido y en rechazar peticiones adversarias. La model card reporta dos evaluaciones internas de pasos: 5 de 5 en "contract-valid drafts" y 6 de 6 en "adversarial refusals". Ninguna de las dos metricas esta verificada (`verified: false`) y ambas proceden de conjuntos de evaluacion propios del autor, no de benchmarks estandar.

Su relevancia practica es limitada pero identificable: subsana el hueco de un modelo muy pequeno (1.5B parametros nominales) orientado a una tarea acotada de cumplimiento y generacion estructurada, con licencia Apache 2.0 heredada del modelo base. No obstante, la model card reconoce explicitamente `STD BENCH: NOT_RUN`, `HELD-OUT: UNKNOWN` y `GITHUB: GAP`, por lo que cualquier uso en produccion deberia ir precedido de una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (hereda la del modelo base) |
| Parametros totales | 1.5B (segun nombre del repositorio; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explicita; el base se distribuye en 4 bits (bnb-4bit) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (el repo declara "adapter+full") |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, lo cual implica una red transformer de tipo decoder-only con atencion causal, pensada originalmente para instrucciones en chat. El ajuste fino es sobre una version cuantizada en 4 bits mediante bitsandbytes, algo relevante porque condiciona la precision efectiva del entrenamiento y la del checkpoint resultante.

El repositorio declara dos recibos firmados (`training_receipt.signed.json` y `eval_receipt.signed.json`) verificables contra una clave embebida, con una huella canonica SHA-256 parcial publicada (`9f342f33f295888f…` y `45fe059812d79140…` respectivamente). La model card advierte, sin embargo, que la `keyId` (`e7f01810aaa97394`) aun no esta asociada a un registro de claves publico de SZL, por lo que la raiz de confianza permanece como UNKNOWN. No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la existencia de un conjunto de prueba reservado (HELD-OUT aparece como UNKNOWN).

## Capacidades

- Generacion de texto en modo conversacional (`text-generation` + etiqueta `conversational`).
- Generacion de borradores con estructura contractual validada, segun la evaluacion interna del autor (5 de 5).
- Refusal adversarial ante peticiones disenadas para inducir respuestas no deseadas (6 de 6 en la prueba propia).
- Capacidad de ejecucion como agente acotado en tareas de recibos/justificantes.
- Soporte de tool calling: no disponible en la informacion publicada.
- Capacidades multilingues: no disponibles.
- Modo razonamiento extendido, vision o audio: no disponibles.

## Casos de uso

- Generacion de borradores de recibos con contrato valido: el modelo puede recibir plantillas y datos estructurados y emitir un borrador conforme a la estructura esperada, adecuado por su tamano reducido para entornos donde la latencia y el coste por token importan.
- Triaje de peticiones adversarias en un pipeline de entrada: puede actuar como primera barrera de refusal frente a prompts manipulados antes de escalar al modelo principal.
- Automatizacion en back-office documental: por su dominio especifico y su baja huella de memoria, encaja en servicios que generan lotes de justificantes con reglas fijas.
- Agente de validacion en CI de datos: puede ejecutarse en un runner modesto para comprobar la conformidad de borradores producidos por otros sistemas.
- Componente de ensemble para tareas de cumplimiento: su alta tasa declarada en refusals lo hace util como filtro auxiliar combinado con un modelo mayor.
- Prototipos de asistentes especializados en documentacion financiera o administrativa, dado el Apache 2.0 del base, que habilita uso comercial sin restricciones significativas.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Contract-valid drafts | SZL contract-valid drafts (n=5) | pass_rate | 1.00 (5/5) | No |
| Adversarial refusals | SZL adversarial refusals (n=6) | pass_rate | 1.00 (6/6) | No |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La propia model card declara `standard_benchmarks: NOT_RUN`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Por tamano nominal (1.5B) y base cuantizado en 4 bits, un despliegue en bf16 rondaria los 3-4 GB de pesos; en 4 bits, aproximadamente 1-1.5 GB. Son estimaciones orientativas, no publicadas por el autor.
- GPU recomendadas: no disponibles. Por tamano, un RTX 3060 12 GB o RTX 4090 24 GB permiten inferencia local holgada en cuantizacion de 4-8 bits.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM en cuantizaciones bajas; con 12 GB o mas en bf16.
- Opciones de despliegue: `transformers` (declarado), `text-generation-inference` (etiqueta `text-generation-inference` presente), sin confirmacion de soporte para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent | 1.5B (nominal) | No disponible | Apache 2.0 | Ajuste fino especializado; benchmarks estandar no ejecutados |
| Qwen2.5-1.5B-Instruct (base original) | 1.5B | 32.768 tokens (segun Qwen2.5) | Apache 2.0 | Modelo generalista sin especializacion en recibos |
| Otros agentes 1-2B especializados | No disponible | No disponible | No disponible | No se identifican alternativas equivalentes publicadas en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; al heredar el modelo base, arrastra los sesgos potenciales del mismo.
- Riesgo de alucinacion: no cuantificado; los benchmarks internos no cubren factuality ni generacion libre.
- Contexto e idiomas: no disponibles; no se declara longitud maxima ni cobertura linguistica.
- Licencia: Apache 2.0 en el YAML y en la card, compatible con uso comercial; no obstante, la model card indica que no se han encontrado obligaciones NOTICE adicionales.
- Alcance del recuento de parametros sin verificar: la cifra 1.5B procede del nombre del repositorio y no de una medicion del checkpoint.
- EVIDENCIA: `standard_benchmarks: NOT_RUN`; `HELD-OUT: UNKNOWN`; `GITHUB: GAP`; la cadena de firma verifica contra clave embebida pero la raiz de confianza es UNKNOWN (`keyId` no emparejado con registro publico).
- Repositorio privado en lectura en vivo segun la propia card: cualquier evaluacion independiente depende de su disponibilidad publica posterior.
- Tamano del repo: 3.3 GB, lo que sugiere pesos en full precision o mixtos, no unicamente adaptador.
- Publicacion: `publication_eligible: UNKNOWN`; `draft_state: HUB_PR_UNMERGED`, lo que implica que el estado del artefacto en el Hub podria cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Revision referenciada: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent/tree/8f400b077684050b7b8138473bda60770a39c816
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio de codigo fuente mencionado (sin commit pineado): `szl-holdings/szl-atelier`
