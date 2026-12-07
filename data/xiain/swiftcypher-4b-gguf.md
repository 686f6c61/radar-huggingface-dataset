# xiain/SwiftCypher-4B-GGUF

## Resumen

SwiftCypher-4B es un modelo de lenguaje especializado de 4.022 millones de parámetros, afinado a partir de Qwen/Qwen3-4B-Instruct-2507 por el autor xiain, cuyo propósito es la traducción de lenguaje natural a Cypher (text-to-cypher) para bases de datos de grafos de propiedades como Neo4j, Memgraph, FalkorDB y Kùzu, así como para pipelines GraphRAG sobre grafos de conocimiento. El modelo no emplea modo de razonamiento: es puramente instructivo, sin etiquetas think, lo que reduce la latencia en producción.

La propuesta central combina una receta de entrenamiento en tres fases (70% generación bilingüe multi-formato, 20% autorreparación guiada por errores con 1-shot y 10% rechazo ante esquema ausente) con un verificador determinista externo que valida el AST de openCypher y una lista blanca de direcciones de relación con latencia inferior a 2 ms. Esto ataca dos fallos típicos de modelos pequeños en esta tarea: invertir la dirección de las flechas de relación y alucinar propiedades o etiquetas inexistentes en el esquema.

El modelo se distribuye en formato GGUF cuantizado (repo de 6,8 GB) y está pensado para despliegue local con llama.cpp u Ollama, con licencia Apache 2.0. Es relevante ahora por la creciente demanda de capas de consulta fiables en sistemas GraphRAG, donde un modelo compacto con guardarraíles deterministas puede sustituir a modelos mucho mayores en la generación de consultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se mencionan Q8_0 y Q4_K_M; rango de pesos 2,33 GB–3,99 GB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (existe también un adaptador LoRA publicado aparte) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parámetros en modo instructivo sin razonamiento explícito. Sobre esa base se aplica un ajuste fino supervisado con una receta declarada en tres componentes: un 70% de ejemplos de generación bilingüe (inglés y chino) en múltiples formatos de salida, un 20% de ejemplos de autorreparación guiada por mensajes de error en un solo disparo (1-shot self-repair) y un 10% de ejemplos de rechazo cuando falta el esquema o la propiedad solicitada. Los datasets citados son neo4j/text2cypher-2025v1 y xiain/SwiftCypher-Kuzu-Live-300.

La innovación destacable no está en la arquitectura interna sino en el sistema que la rodea: un verificador determinista que analiza el AST de openCypher y comprueba una lista blanca de direcciones con el patrón (etiqueta de inicio)-[:REL]->(etiqueta de fin), con latencia declarada inferior a 2 ms y sin coste de modelo. El autor reporta además un guardarraíl de 1-shot y una política de rechazo ante esquema ausente. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO; esa información no está disponible.

## Capacidades

- Generación de consultas Cypher a partir de lenguaje natural para Neo4j, Memgraph, FalkorDB y Kùzu.
- Salida con contrato JSON estricto, con una tasa de cumplimiento declarada del 99,33%.
- Autorreparación en un solo disparo a partir de mensajes de error de la base de datos.
- Rechazo ante esquema o propiedad inexistente (anti-alucinación), con F1 declarado de 88.
- Manejo de trampas de dirección asimétrica en relaciones (flechas invertidas).
- Capacidad bilingüe inglés-chino, con rendimiento declarado superior en consultas en chino.
- Integración en pipelines GraphRAG y sistemas de recuperación sobre grafos de conocimiento.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de consultas para analistas de datos: el modelo traduce preguntas en lenguaje natural a Cypher ejecutable sobre Neo4j o Kùzu, y el verificador de AST y direcciones filtra consultas sintácticamente inválidas antes de enviarlas a la base de datos.
- Capa de recuperación en GraphRAG: en un pipeline de generación aumentada, el modelo convierte la pregunta del usuario en una consulta al grafo de conocimiento; su tasa de rechazo ante esquemas ausentes evita recuperaciones basadas en propiedades inventadas.
- Autorreparación en producción: cuando la base de datos devuelve un error de sintaxis o de esquema, el modelo recibe el mensaje y regenera la consulta en un solo disparo, lo que reduce la intervención manual en pipelines automatizados.
- Herramienta de autoservicio para equipos no técnicos: interfaz de chat que permite a usuarios de negocio consultar un grafo de propiedades sin conocer Cypher, con salida JSON estricta que facilita el parseo en el backend.
- Migración y validación entre motores de grafos: al cubrir Neo4j, Memgraph, FalkorDB y Kùzu, sirve para generar y comprobar consultas equivalentes entre motores durante una migración.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M y Q8_0 en formato GGUF, puede ejecutarse con Ollama o llama.cpp en equipos sin GPU dedicada de gran tamaño, útil para entornos con requisitos de privacidad.
- Soporte multilingüe en mercados asiáticos: su rendimiento declarado en chino (79,17% de ejecución en GraphRAG) lo hace adecuado para productos dirigidos a usuarios sinohablantes.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Evaluacion | Metrica | Valor |
|---|---|---|
| Text-to-Cypher Live Graph Execution (bilingue + trampas de direccion), dataset SwiftCypher-Kuzu-Live-300 | Execution Accuracy (sistema + guardarraíl 1-shot) | 70,83 |
| Igual | Chinese GraphRAG Execution Accuracy | 79,17 |
| Igual | Asymmetric Direction-Trap EX | 60,00 |
| Igual | Anti-Hallucination Refusal F1 | 88,00 |
| Igual | Strict JSON Compliance | 99,33 |
| Schema & Structural Evaluation, dataset neo4j/text2cypher-2025v1 | Schema & Direction Whitelist Valid Rate (sistema) | 95,40 |
| Igual | OpenCypher AST Syntax Valid Rate (standalone) | 98,20 |
| Igual | Structural Cypher F1 | 90,64 |

La model card incluye además una tabla comparativa con Neo4j Official 4B (2025.04) y el Qwen3-4B base, con ganancias declaradas de +0,41 puntos en EX bilingüe, +2,50 en EX en chino, +10,00 en trampas de dirección y una latencia p95 de 2105 ms frente a 4081 ms del modelo oficial de Neo4j. Estos datos proceden del autor y no consta verificación externa.

## Requisitos de hardware

- VRAM estimada: entre 2,33 GB (Q4_K_M) y 3,99 GB (Q8_0) de pesos, más overhead de contexto; en la práctica, unos 4-6 GB para Q8_0 con contexto moderado (estimación, no declarada por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 6-8 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/xiain/SwiftCypher-4B-GGUF:Q8_0` o `:Q4_K_M`), y presumiblemente vLLM o TGI mediante conversión, aunque no se documenta explícitamente.
- Latencia: el autor declara p95 de 2105 ms para la generación con contrato JSON estricto, y menos de 2 ms para el verificador AST y de direcciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EX bilingue | EX chino | Refusal F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| SwiftCypher-4B | 4,02B | no disponible | 70,83% | 79,17% | 88,00% | Apache 2.0 | GGUF en HF, LoRA |
| Neo4j Official 4B (2025.04) | ~4B | no disponible | 70,42% | 76,67% | 0,00% | no disponible | modelo oficial de Neo4j |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 51,67% | 56,67% | 88,89% | Apache 2.0 | safetensors en HF |

Los datos de la comparativa proceden de la tabla publicada por el autor en la model card; no se han verificado de forma independiente. La ventaja principal de SwiftCypher-4B frente al modelo oficial de Neo4j se concentra en la capacidad de rechazo ante esquema ausente y en la latencia p95.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El modelo solo cubre inglés y chino; no se declara soporte para castellano ni otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar su uso con esquemas de grafo muy extensos.
- El rendimiento en trampas de dirección asimétrica es del 60%, por debajo del resto de métricas; conviene mantener el verificador determinista en producción.
- El rechazo ante esquema ausente (F1 88) implica que un 12% de los casos puede fallar, ya sea alucinando o rechazando de más.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3-4B-Instruct-2507 antes de un uso comercial a gran escala.
- Es un modelo especializado: fuera de la generación de Cypher y tareas afines su rendimiento como modelo general será inferior al de su base.
- La información sobre el proceso de entrenamiento (número de tokens, RLHF/DPO) no está disponible, lo que limita la evaluación de su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiain/SwiftCypher-4B-GGUF
- Adaptador LoRA: https://huggingface.co/xiain/SwiftCypher-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio GitHub: https://github.com/2422725977/swift-cypher
- Dataset neo4j/text2cypher-2025v1: https://huggingface.co/datasets/neo4j/text2cypher-2025v1
- Dataset SwiftCypher-Kuzu-Live-300: https://huggingface.co/datasets/xiain/SwiftCypher-Kuzu-Live-300
