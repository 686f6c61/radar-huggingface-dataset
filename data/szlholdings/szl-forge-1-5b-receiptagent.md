# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent

## Resumen

SZL-Forge-1.5B-ReceiptAgent es un adaptador de generacion de texto publicado por SZLHOLDINGS sobre el modelo base `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, una version cuantizada a 4 bits de Qwen2.5-1.5B-Instruct. El modelo esta orientado a tareas de tipo "agente de recibos" (ReceiptAgent): generacion de borradores que cumplen un contrato predefinido y rechazo de peticiones adversarias. Se distribuye bajo licencia Apache 2.0 en formato safetensors para la libreria `transformers`.

La arquitectura subyacente es Qwen2, un transformer decoder-only con atencion completa, y el repositorio ocupa 3,3 GB pese a estar etiquetado como `szl-kind:adapter` y pesar sobre una base de 1.5B en 4 bits: la model card indica "adapter+full", por lo que no queda claro si el repo contiene pesos completos, adaptadores o ambos. El autor no publica especificaciones de contexto, idiomas ni cuantizaciones adicionales en la informacion disponible.

Su relevancia es limitada y experimental: cuenta con 1535 descargas y 0 likes, la model card declara explicitamente que los benchmarks estandar no se han ejecutado (`STD BENCH: NOT_RUN`) y que la evaluacion se limita a dos conjuntos propios muy pequenos (n=5 y n=6). Es un artefacto de investigacion con mecanismo de recibos firmados (receipts) mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) segun el modelo base |
| Parametros totales | no disponible (el nombre del repo indica escala 1.5B; la model card no verifica el recuento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base en 4 bits (bnb-4bit); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, un transformer decoder-only cuantizado a 4 bits mediante bitsandbytes. La model card etiqueta el artefacto como adaptador (`szl-kind:adapter`) pero tambien indica "adapter+full" en el campo de pesos, sin detallar si el entrenamiento fue LoRA, QLoRA o ajuste completo. No se especifican hiperparametros, numero de tokens de entrenamiento ni composicion del dataset; el autor solo declara un fichero `training_receipt.signed.json` con firma verificable contra una clave embebida.

El elemento tecnico distintivo no es arquitectonico sino de trazabilidad: el repositorio incluye recibos firmados de entrenamiento y evaluacion (`training_receipt.signed.json`, `eval_receipt.signed.json`) con hashes SHA-256 canonicos y verificacion de firma. La model card advierte que la clave usada (`keyId e7f01810aaa97394`) no esta emparejada con un registro publico de claves de SZL, lo que deja la cadena de confianza en estado `UNKNOWN`. No hay evidencia de RLHF, DPO ni de innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-1.5B-Instruct.
- Generacion de borradores que cumplen un contrato de formato (segun el autor, 5 de 5 en su conjunto de prueba de n=5).
- Rechazo de peticiones adversarias (segun el autor, 6 de 6 en su conjunto de n=6).
- Razonamiento de un solo turno o multi-turno: no confirmado por datos del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: el nombre sugiere un perfil de agente, pero no hay evidencia publicada.
- Capacidades multilingues: declaradas como no disponibles.
- Capacidades de vision y audio: no disponibles; el pipeline es `text-generation`.

## Casos de uso

- Generacion de borradores con formato contractual: el modelo se disena para producir salidas que cumplen una estructura fija; encaja en pipelines donde la validacion de esquema es obligatoria, aunque el contrato concreto no se documenta.
- Filtrado de peticiones adversarias: por su tasa declarada de rechazo 6/6 en un conjunto propio, podria actuar como primera capa de un clasificador de entrada, siempre que el patron de ataque coincida con el entrenado.
- Prototipos de agentes de recibos y auditoria: el repo incluye recibos firmados de entrenamiento y evaluacion, lo que permite trazar experimentalmente el origen de una respuesta en entornos de investigacion.
- Demos de bajo coste en GPU de consumo: al derivar de un Qwen2.5-1.5B en 4 bits, cabe en tarjetas con menos de 8 GB de VRAM, adecuado para pruebas locales con `transformers`.
- Evaluacion de metodologias de trazabilidad y firmas criptograficas: util para equipos que quieran estudiar formatos de recibos verificables adjuntos a modelos.
- Fines academicos: puede servir como ejemplo de model card con lattice de evidencia, aunque su rendimiento comparado no este medido contra benchmarks estandar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`). La model card indica `STD BENCH: NOT_RUN`: no hay MMLU, HumanEval, GSM8K ni similares.

| Tarea | Conjunto | Metrica | Valor | Verificado |
|---|---|---|---|---|
| contract-valid drafts | SZL contract-valid drafts (n=5) | pass_rate | 1.00 (5/5) | no |
| adversarial refusals | SZL adversarial refusals (n=6) | pass_rate | 1.00 (6/6) | no |

El tamano muestral (n=5 y n=6) es estadisticamente insuficiente para extrapolar rendimiento; el autor no publica comparativa con modelos similares.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 3,3 GB y deriva de un modelo de 1.5B en 4 bits; en cuantizacion 4 bits el peso ocuparia en torno a 1 GB, aunque el repo es mayor (posiblemente por contener pesos completos y adaptadores). La model card no aporta cifras propias.
- GPU recomendadas: no disponibles en la informacion del autor; por tamano del base, una RTX 4090, RTX 3090 o cualquier GPU con >= 8 GB deberia manejar la inferencia 4 bits.
- GPU de consumo: si cabe en tarjetas de gama media (>= 8 GB) partiendo del base; validar con la cuantizacion real antes de desplegar.
- Opciones de despliegue: `transformers` (unico confirmado en el YAML), `text-generation-inference` (tag presente) y `endpoints_compatible`. `llama.cpp` y `Ollama` requeririan conversion a GGUF no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent | 1.5B (escala del repo) | no disponible | solo tests propios n=5/n=6 | apache-2.0 | HF publico (1535 descargas) |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (segun ficha oficial de Qwen) | benchmarks publicos de Qwen | apache-2.0 | HF / ModelScope |
| unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit | 1.5B en 4 bits | heredado de Qwen2.5 | derivado del base | apache-2.0 | HF |
| no disponible | - | - | - | - | - |

No hay benchmarks comparativos publicados por SZL, por lo que la comparacion debe hacerse contra el modelo base Qwen2.5-1.5B-Instruct, cuyo perfil general esta documentado; el SZL solo se distingue por los tests propios y los recibos firmados.

## Limitaciones y advertencias

- Paper de tareas extremadamente pequenos: los resultados publicados provienen de n=5 y n=6; no hay evidencia estadistica de calidad general.
- `STD BENCH: NOT_RUN`: no se ejecutaron benchmarks estandar, con lo que no se conoce rendimiento frente a alternativas.
- Confianza criptografica incompleta: las firmas de los recibos verifican contra una clave embebida cuyo `keyId e7f01810aaa97394` no esta en un registro publico, marcado como `UNKNOWN`.
- Visibilidad del repo: la model card la declara "private" en la lectura en vivo, mientras el tag `region:us` y las 1535 descargas estan publicas; inconsistencia a tener en cuenta.
- Relacion "adapter+full" y `szl-kind:adapter`: no queda claro si es un adaptador o un modelo completo, lo que complica la carga correcta y la atribucion de responsabilidades.
- Origen en GitHub `szl-holdings/szl-atelier` con `REPO_NAMED_NO_COMMIT` y estado `GAP`: no existe codigo reproducible asociado.
- `draft_state: HUB_PR_UNMERGED`: la model card es un borrador sin fusionar en `main`, por lo que la metadata puede cambiar.
- Riesgo de alucinacion: heredado del base Qwen2.5-1.5B, agravado por el finetuning no documentado; sin datos de evaluacion de veracidad.
- Sesgos y limitaciones de idioma: no disponibles; la model card no describe sesgos conocidos ni cobertura linguistica.
- Restricciones de licencia: Apache 2.0 sin NOTICE adicional detectado; aun asi, verificar obligaciones de la licencia del modelo base y de unsloth antes de produccion.
- No usar en produccion sin auditoria propia: es un artefacto de investigacion con trazabilidad parcial.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Revision citada: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent/tree/8f400b077684050b7b8138473bda60770a39c816
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Banner: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent/resolve/main/assets/banner.svg
- Repositorio GitHub referenciado (sin commit fijado): `szl-holdings/szl-atelier`
- Papel, blog, demo: no disponibles en la informacion proporcionada.
