# xiain/SwiftCypher-4B-LoRA

## Resumen

SwiftCypher-4B es un adaptador PEFT LoRA (r=32, lora_alpha=64) en bf16 entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 por el autor xiain. Su proposito es especializar un modelo de lenguaje de 4.000 millones de parametros en la tarea text-to-Cypher, es decir, traducir preguntas en lenguaje natural a consultas Cypher ejecutables sobre bases de datos de grafos como Neo4j, Memgraph, FalkorDB y Kuzu. El adaptador esta pensado para servir con vLLM mediante multi-LoRA, con Transformers y como punto de partida para fine-tuning secundario de dominio.

El modelo aborda dos problemas recurrentes en los modelos pequenos aplicados a text-to-Cypher: la inversion de la direccion de las relaciones en el grafo (escribir `(a)-[:R]->(b)` cuando el esquema exige `(b)-[:R]->(a)`) y la invencion de propiedades o relaciones inexistentes cuando el esquema no las contiene. Para ello el autor declara una receta de entrenamiento compuesta por un 70 % de generacion multiformato bilingue, un 20 % de auto-reparacion con un ejemplo ante errores y un 10 % de rechazo ante campos ausentes, complementada con una capa de validacion externa basada en AST de openCypher y una lista blanca de direcciones con latencia declarada inferior a 2 ms.

El adaptador se publica con licencia Apache 2.0, soporta ingles y chino, y se distribuye junto con pesos GGUF cuantizados (Q8_0 y Q4_K_M) en un repositorio separado. Su relevancia actual radica en que ocupa el segmento de 3B a 4B parametros para GraphRAG y consultas a grafos, un nicho donde los modelos generalistas fallan con frecuencia en la sintaxis y la semantica del esquema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre atencion y proyecciones; r=32, lora_alpha=64 |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | bf16 (adaptador LoRA); GGUF Q8_0 y Q4_K_M en el repositorio xiain/SwiftCypher-4B-GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros en su variante instruct sin modo de razonamiento extendido. El autor describe el fine-tuning como un LoRA de rango 32 y alpha 64 en bf16, disenado para ser cargado como adaptador PEFT sobre el modelo base, lo que permite servirlo con vLLM en modo multi-LoRA compartiendo los pesos base entre varios adaptadores.

La receta de entrenamiento declarada combina tres componentes: un 70 % de ejemplos de generacion bilingue en multiples formatos, un 20 % de ejemplos de auto-reparacion con un unico ejemplo de contexto ante errores de ejecucion (1-shot self-repair) y un 10 % de ejemplos de rechazo cuando el esquema carece de los campos solicitados. Los datasets citados son neo4j/text2cypher-2025v1 y xiain/SwiftCypher-Kuzu-Live-300. La innovacion tecnica destacada no reside solo en el ajuste, sino en el sistema que lo acompania: una capa de validacion de sintaxis mediante AST de openCypher y una lista blanca de direcciones de relacion con latencia declarada inferior a 2 ms, que actua como guardrail sin invocar al modelo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de consultas Cypher a partir de lenguaje natural para Neo4j, Memgraph, FalkorDB y Kuzu.
- Generacion bilingue en ingles y chino, con rendimiento declarado superior en consultas en chino dentro de GraphRAG.
- Cumplimiento estricto de un contrato JSON de salida (99,33 % declarado), lo que facilita su integracion en pipelines automatizados.
- Auto-reparacion ante errores de ejecucion con un unico ejemplo de contexto (1-shot guardrail).
- Rechazo controlado ante esquemas incompletos o campos inexistentes, con F1 de rechazo declarado del 88 %.
- Manejo de trampas de direccion asimetricas en relaciones de grafo, con una tasa de exito declarada del 60 %.
- No se documenta soporte explicito de tool calling, function calling generico ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Asistente de consultas para bases de datos de grafos: un usuario formula una pregunta en lenguaje natural y el adaptador genera la consulta Cypher correspondiente, validada despues por la capa de AST y la lista blanca de direcciones antes de ejecutarse contra Neo4j o Kuzu.
- GraphRAG en produccion: el adaptador traduce preguntas sobre una base de conocimiento en grafo a consultas ejecutables, lo que permite recuperar hechos estructurados y pasarlos a un modelo mayor para la respuesta final; el soporte de chino lo hace adecuado para corpus bilingues.
- Agente de auto-reparacion en pipelines de datos: si una consulta generada falla al ejecutarse, el adaptador recibe el error y el esquema como contexto de un unico ejemplo y reformula la consulta, reduciendo la intervencion manual.
- Generacion de consultas en herramientas de BI o paneles internos: el cumplimiento del contrato JSON (99,33 %) permite que el resultado se parsee de forma determinista y se inserte en un flujo automatizado sin post-procesado fragil.
- Servicio multi-tenant con vLLM: al ser un adaptador LoRA, varios adaptadores de dominio pueden compartir el mismo modelo base en memoria, lo que reduce el coste por cliente en despliegues con muchos esquemas de grafo distintos.
- Formacion y validacion de esquemas: el modelo puede usarse para generar consultas de prueba contra un esquema nuevo y detectar relaciones o propiedades mal definidas antes de desplegar la base de datos.
- Despliegue en hardware modesto: la version GGUF Q4_K_M permite ejecutar el modelo en estaciones de trabajo o portatiles con GPU de consumo, util para prototipado y entornos de desarrollo sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | SwiftCypher-4B | Neo4j oficial 4B (2025.04) | Qwen3-4B base |
|---|---|---|---|---|
| SwiftCypher-Kuzu-Live-300 (EN+ZH) | Execution Accuracy (System + 1-shot guardrail) | 70,83 % | 70,42 % | 51,67 % |
| SwiftCypher-Kuzu-Live-300 (ZH) | Chinese GraphRAG Execution Accuracy | 79,17 % | 76,67 % | 56,67 % |
| SwiftCypher-Kuzu-Live-300 | Asymmetric Direction-Trap EX | 60,00 % | 50,00 % | 38,33 % |
| SwiftCypher-Kuzu-Live-300 | Anti-Hallucination Refusal F1 | 88,00 % | 0,00 % | 88,89 % |
| SwiftCypher-Kuzu-Live-300 | Strict JSON Compliance | 99,33 % | 0,00 % | 100,00 % |
| neo4j/text2cypher-2025v1 | Schema & Direction Whitelist Valid Rate (System) | 95,40 % | 94,80 % | 65,40 % |
| neo4j/text2cypher-2025v1 | OpenCypher AST Syntax Valid Rate (Standalone) | 98,20 % | no disponible | no disponible |
| neo4j/text2cypher-2025v1 | Structural Cypher F1 | 90,64 % | no disponible | no disponible |

El autor declara ademas una latencia p95 de 2.105 ms para SwiftCypher-4B frente a 4.081 ms de la alternativa oficial de Neo4j, y una latencia p50 con batch size 1 no especificada en el extracto disponible. No hay resultados publicados de MMLU, HumanEval ni GSM8K en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en bf16 con el adaptador LoRA: requiere cargar el modelo base Qwen3-4B-Instruct-2507 (aproximadamente 8 GB en bf16) mas el adaptador; se recomienda una GPU con al menos 12-16 GB de VRAM para dejar margen a la cache KV.
- Cuantizacion GGUF Q8_0: aproximadamente 4,5 GB de pesos, ejecutable en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090.
- Cuantizacion GGUF Q4_K_M: aproximadamente 2,5-3 GB de pesos, ejecutable en GPUs de 8 GB o incluso en CPU con llama.cpp u Ollama, con latencia mayor.
- Despliegue con vLLM: soportado en modo multi-LoRA, recomendado para servir varios adaptadores sobre el mismo modelo base; GPUs recomendadas A100, H100, L40S o RTX 4090 para cargas concurrentes.
- Despliegue con Transformers y PEFT para inferencia directa o fine-tuning secundario.
- Despliegue con llama.cpp u Ollama mediante los pesos GGUF del repositorio xiain/SwiftCypher-4B-GGUF.
- Latencia declarada por el autor: p95 de 2.105 ms en el benchmark de cumplimiento JSON, con una reduccion del 48,4 % frente a la alternativa oficial de Neo4j (4.081 ms). No se especifica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftCypher-4B (LoRA) | 4.000 M (base) | no disponible | Text-to-Cypher bilingue con guardrails | Apache 2.0 | Hugging Face (LoRA y GGUF) |
| Neo4j oficial 4B (2025.04) | 4.000 M (aproximado) | no disponible | Text-to-Cypher para Neo4j | no disponible | Distribucion oficial de Neo4j |
| Qwen3-4B-Instruct-2507 (base) | 4.000 M | no disponible | Modelo generalista instruct | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3.000 M | no disponible | Generacion de codigo generalista | Apache 2.0 | Hugging Face |

El autor situa a SwiftCypher-4B como primera opcion en su categoria de 3B a 4B parametros en las seis dimensiones evaluadas, con mejoras moderadas frente al modelo oficial de Neo4j (entre 0,41 y 2,50 puntos porcentuales en ejecucion y hasta 10 puntos en trampas de direccion) y mejoras sustanciales frente al modelo base Qwen3-4B (entre 19 y 30 puntos en las metricas de ejecucion y validez de esquema). La ventaja mas marcada frente al modelo oficial de Neo4j es la tasa de rechazo ante esquemas incompletos (88 % frente a 0 %), aunque el modelo base Qwen3-4B ya alcanza un 88,89 % en esa misma metrica.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; deben interpretarse con cautela.
- La tasa de exito en trampas de direccion asimetricas es del 60 %, lo que implica que un 40 % de esos casos puede requerir la capa de validacion externa para corregirse.
- El modelo esta especializado en text-to-Cypher; su rendimiento en tareas generales de lenguaje, codigo o matematicas no se documenta y probablemente sea inferior al del modelo base sin adaptar.
- Solo se declaran idiomas ingles y chino; no hay evidencia de soporte para castellano ni para otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible; depende del modelo base y no se ha validado para esquemas de grafo muy extensos.
- El adaptador requiere cargar el modelo base Qwen3-4B-Instruct-2507, por lo que el coste de despliegue no es el de un modelo de 4B aislado sino el del base mas el adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion de las consultas generadas; en produccion es imprescindible validar la sintaxis y la semantica antes de ejecutar contra una base de datos real.
- Riesgo de alucinacion en propiedades o relaciones no presentes en el esquema: aunque el autor declara un F1 de rechazo del 88 %, un 12 % de los casos podria generar consultas con campos inventados.
- El modelo no documenta soporte de tool calling generico ni capacidades multimodales, lo que limita su uso fuera del ambito de grafos.

## Enlaces

- Modelo LoRA en Hugging Face: https://huggingface.co/xiain/SwiftCypher-4B-LoRA
- Pesos GGUF: https://huggingface.co/xiain/SwiftCypher-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio GitHub: https://github.com/2422725977/swift-cypher
- Dataset neo4j/text2cypher-2025v1: https://huggingface.co/datasets/neo4j/text2cypher-2025v1
- Dataset SwiftCypher-Kuzu-Live-300: https://huggingface.co/datasets/xiain/SwiftCypher-Kuzu-Live-300
