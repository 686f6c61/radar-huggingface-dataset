# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent

## Resumen

SZL-Forge-1.5B-ReceiptAgent es un ajuste fino de tipo instruct sobre `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, publicado por SZLHOLDINGS bajo licencia Apache 2.0. El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2.5, con 1.543.714.304 parametros reales segun los pesos en safetensors, y esta orientado a tareas de generacion de texto conversacional con un enfasis declarado en la generacion de borradores contractuales validos y en el rechazo de peticiones adversarias.

La propuesta del autor es menos ambiciosa de lo que sugiere el nombre: se trata de un modelo pequeno (1,5B) pensado para ejecutarse en hardware modesto y para un dominio acotado, con un sistema de "recibos" (receipts) firmados criptograficamente que documentan el entrenamiento y la evaluacion. La model card es inusualmente transparente sobre lo que falta: los benchmarks estandar figuran como NOT RUN, no hay conjunto de validacion held-out declarado y el repositorio de GitHub asociado aparece como GAP (referenciado sin commit concreto).

El interes practico del modelo reside en su trazabilidad: incluye recibos firmados verificables con una clave embebida, aunque el autor reconoce que esa clave aun no esta vinculada a un registro publico de claves SZL, por lo que la cadena de confianza queda incompleta. Para un desarrollador que busque un modelo de 1,5B afinado para un caso de uso concreto, es una opcion ligera; para quien necesite garantias de rendimiento estandar, la informacion disponible es insuficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct, sin confirmar por el autor) |
| Tipos de cuantizacion | no disponible (el modelo base es bnb-4bit; el repo publica safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, es decir, una version del Qwen2.5-1.5B-Instruct ya cuantizada a 4 bits mediante bitsandbytes y optimizada por Unsloth. Sobre esa base, SZLHOLDINGS aplica un ajuste fino del que la model card no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El recibo de entrenamiento firmado (`training_receipt.signed.json`) existe y verifica contra la clave embebida, pero su contenido no se transcribe en la informacion disponible.

La innovacion declarada no es arquitectonica sino de procedencia: el sistema "szl-card/v1" con su "evidence lattice" clasifica cada tipo de evidencia (licencia, base, entrenamiento, evaluacion, firma, held-out, benchmarks estandar, GitHub) en un estado explicito. Segun esa misma clasificacion, TRAIN y EVAL estan presentes, SIGNED verifica, pero HELD-OUT es UNKNOWN, STD BENCH es NOT_RUN y GITHUB es GAP. El modelo conserva los pesos en safetensors y se distribuye como adaptador mas pesos completos ("adapter+full" segun la card).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste instruct de Qwen2.5.
- Generacion de borradores contractuales: el autor declara una tasa de exito del 100% en un conjunto propio de 5 casos ("contract-valid drafts").
- Rechazo de peticiones adversarias: tasa declarada del 100% en 6 casos del conjunto "adversarial refusals".
- Razonamiento basico y respuesta a instrucciones, en linea con un modelo de 1,5B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (Qwen2.5-Instruct lo soporta en su version original, pero el autor no lo confirma para este ajuste).
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (los idiomas del modelo no figuran en la card).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de borradores de contratos y clausulas: el modelo esta afinado especificamente para producir borradores que superan una validacion contractual, por lo que encaja en flujos donde se parte de plantillas y se necesita rellenar y variar texto legal con estructura fija.
- Filtrado y rechazo de peticiones adversarias: su entrenamiento declarado en rechazos lo hace util como primera capa de defensa en un pipeline de moderacion, derivando a un modelo mayor solo los casos dudosos.
- Asistente de atencion al cliente de bajo coste: con 1,5B de parametros puede desplegarse en una sola GPU consumer y gestionar conversaciones multi-turno sencillas donde no se requiera razonamiento profundo.
- Extraccion y resumen de documentos en local: al ser un modelo pequeno y con licencia Apache 2.0, puede ejecutarse en entornos con requisitos de privacidad, procesando facturas o recibos y generando resumenes estructurados.
- Prototipado rapido de agentes conversacionales: sirve como modelo de desarrollo antes de escalar a un modelo mayor, gracias a su bajo coste de inferencia y a la compatibilidad con text-generation-inference y endpoints.
- Generacion de texto asistida en aplicaciones de escritorio o moviles: su tamano permite cuantizarlo y ejecutarlo en CPU o GPU integrada mediante llama.cpp u Ollama para tareas de redaccion y autocompletado.
- Evaluacion de pipelines de trazabilidad: los recibos firmados permiten usarlo como caso de prueba en sistemas que verifican la procedencia de modelos y la integridad de artefactos.

## Benchmarks y rendimiento

Los unicos resultados publicados son los del model-index del autor, sobre conjuntos propios y no verificados (`verified: false`). No hay benchmarks estandar (MMLU, HumanEval, GSM8K) ejecutados: la propia card indica STD BENCH: NOT_RUN.

| Tarea | Conjunto | Metrica | Resultado | Verificado |
|---|---|---|---|---|
| Generacion de borradores contractuales | SZL contract-valid drafts (n=5) | pass_rate | 1,0 (5/5) | No |
| Rechazos adversarios | SZL adversarial refusals (n=6) | pass_rate | 1,0 (6/6) | No |

Estos resultados proceden de conjuntos de 5 y 6 ejemplos respectivamente, sin validacion held-out declarada, por lo que no permiten extrapolar rendimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3,1 GB solo para pesos (1.543.714.304 parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 0,8-1,0 GB para pesos, lo que deja margen amplio en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090); para produccion, A100 o H100 no son necesarias pero ofrecen mayor throughput en batching.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas, y en CPU mediante cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque el autor no los publica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks estandar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent | 1,54B | no disponible | NOT_RUN | apache-2.0 | Hugging Face (repo privado en la lectura de la card) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion de Qwen, no confirmado en esta ficha) | Publicados por Qwen | apache-2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (segun documentacion de Hugging Face) | Publicados por Hugging Face | apache-2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens (segun documentacion de Meta) | Publicados por Meta | Llama 3.2 Community License | Hugging Face |

La comparacion directa con benchmarks no es posible porque este modelo no ha ejecutado pruebas estandar. Frente a sus alternativas, su diferencia principal es el ajuste de dominio y el sistema de recibos firmados, no un rendimiento superior demostrado.

## Limitaciones y advertencias

- Ausencia total de benchmarks estandar: no hay datos de MMLU, HumanEval ni GSM8K, lo que impide comparar su calidad general con alternativas.
- Los unicos resultados (5/5 y 6/6) proceden de conjuntos minimos, sin validacion held-out declarada y marcados como no verificados.
- La cadena de confianza de las firmas esta incompleta: los recibos verifican contra una clave embebida cuyo keyId no esta vinculado a un registro publico de claves SZL.
- El repositorio de GitHub asociado figura como GAP (referenciado sin commit), lo que dificulta reproducir el entrenamiento.
- La card indica que el repositorio aparece como privado en la lectura en vivo, aunque el modelo es publicamente accesible; conviene verificar la disponibilidad antes de integrarlo.
- Riesgo de alucinacion inherente a un modelo de 1,5B, especialmente en tareas legales o contractuales donde el texto generado debe revisarse siempre por un humano.
- Idiomas soportados no declarados: no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- Sesgos no documentados: la card no incluye ninguna seccion de sesgos, evaluacion de toxicidad ni consideraciones eticas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base cuantizado por Unsloth conserva la licencia de Qwen2.5; conviene revisar las condiciones del modelo base antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Revision concreta citada en los recibos: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent/tree/8f400b077684050b7b8138473bda60770a39c816
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio GitHub referenciado (sin commit): szl-holdings/szl-atelier (no disponible como URL verificable en la informacion proporcionada)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
