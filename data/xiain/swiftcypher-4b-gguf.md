# xiain/SwiftCypher-4B-GGUF

## Resumen

SwiftCypher-4B es un modelo de lenguaje especializado de 4.022 millones de parámetros, desarrollado por el usuario xiain, cuyo propósito es la traducción de lenguaje natural a Cypher (text-to-Cypher) para bases de datos de grafos de propiedades como Neo4j, Memgraph, FalkorDB y Kùzu, así como su integración en pipelines de GraphRAG. Está afinado a partir de Qwen/Qwen3-4B-Instruct-2507, un modelo base de la familia Qwen3 en su variante instruct sin modo de razonamiento extendido, lo que da como resultado un modelo compacto y orientado a la baja latencia.

El modelo se distribuye en formato GGUF, lo que facilita su ejecución local mediante llama.cpp u Ollama, y está pensado para entornos donde el coste computacional y la latencia importan. Su receta de entrenamiento combina generación bilingüe multi-formato, auto-reparación guiada por errores en un solo disparo y rechazo ante esquemas incompletos, con un verificador determinista de AST openCypher y de direccionalidad de relaciones que opera en menos de 2 ms.

Su relevancia actual reside en que aborda dos fallos recurrentes de los modelos pequeños en este dominio: la inversión de la dirección de las relaciones y la invención de propiedades inexistentes cuando el esquema está incompleto. Con licencia Apache 2.0 y soporte para inglés y chino, se posiciona como una alternativa ligera frente a especialistas de mayor tamaño en tareas de consulta sobre grafos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (Q4_K_M, Q8_0, entre otras; rango de pesos de 2,33 GB a 3,99 GB) |
| Idiomas soportados | inglés, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 6,8 GB); adaptador LoRA disponible por separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parámetros en su variante instruct sin etiquetas think, y se afina mediante LoRA sobre ese base. La receta de entrenamiento declarada por el autor es una mezcla 3-en-1: un 70% de generación bilingüe multi-formato, un 20% de auto-reparación guiada por errores en un solo disparo (1-shot error-guided self-repair) y un 10% de rechazo ante esquemas incompletos para prevenir alucinaciones. Los datos de entrenamiento citados incluyen el conjunto neo4j/text2cypher-2025v1 y el conjunto propio xiain/SwiftCypher-Kuzu-Live-300.

La innovación destacable no está en la arquitectura del modelo en sí, sino en el sistema que lo acompaña: un verificador determinista que combina el análisis del AST de openCypher con una lista blanca de direccionalidad de la forma (StartLabel)-[:REL]->(EndLabel), con una latencia declarada inferior a 2 ms y sin coste de modelo. Este guardrail se aplica en la evaluación "System + 1-Shot Guardrail" y es el responsable de buena parte de las métricas de validez estructural reportadas. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset más allá de las fuentes citadas.

## Capacidades

- Generación de consultas Cypher a partir de lenguaje natural para Neo4j, Memgraph, FalkorDB y Kùzu.
- Soporte bilingüe inglés-chino, con un rendimiento declarado superior en consultas en chino dentro de pipelines GraphRAG.
- Auto-reparación en un solo disparo: el modelo corrige consultas a partir de mensajes de error del motor de grafos.
- Rechazo ante esquemas incompletos (anti-hallucination refusal) cuando faltan propiedades o relaciones en el esquema proporcionado.
- Cumplimiento estricto de contratos JSON en la salida, con una tasa declarada del 99,33%.
- Integración con pipelines de GraphRAG y knowledge graphs.
- Compatibilidad con endpoints y despliegue local vía llama.cpp y Ollama.
- No dispone de modo de razonamiento extendido (no usa etiquetas think), lo que reduce la latencia.
- No se documentan capacidades de visión, audio ni tool calling genérico más allá del contrato JSON de salida.

## Casos de uso

- Asistente de consultas sobre Neo4j: el modelo traduce preguntas de negocio en lenguaje natural a Cypher ejecutable, con el guardrail de AST y direccionalidad filtrando consultas inválidas antes de llegar a la base de datos.
- GraphRAG en producción: se integra como generador de consultas en pipelines de recuperación aumentada sobre grafos de conocimiento, donde el rechazo ante esquemas incompletos evita recuperaciones espurias.
- Auto-reparación de consultas fallidas: ante un error devuelto por el motor (Kùzu, Memgraph, FalkorDB), el modelo recibe el mensaje y regenera la consulta corregida en un solo disparo, reduciendo la intervención manual.
- Atención al cliente sobre grafos de productos: permite a usuarios no técnicos consultar catálogos modelados como grafos mediante preguntas en inglés o chino, con salida JSON validable.
- Despliegue en el borde o en local: gracias a sus cuantizaciones GGUF de 2,33 a 3,99 GB, puede ejecutarse en estaciones de trabajo sin GPU dedicada mediante Ollama, útil para prototipos y demos.
- Generación de consultas en CI/CD de datos: el contrato JSON estricto y la validación sintáctica permiten usar el modelo en pruebas automatizadas que verifican que las consultas generadas cumplen el esquema del grafo.
- Análisis de grafos en entornos con requisitos de privacidad: al ejecutarse localmente con pesos Apache 2.0, los esquemas y consultas no salen de la infraestructura del cliente.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Evaluación | Métrica | SwiftCypher-4B | Neo4j oficial 4B (2025.04) | Qwen3-4B base |
|---|---|---|---|---|
| Ejecución en grafo real (EN+ZH) | Execution Accuracy | 70,83% | 70,42% | 51,67% |
| GraphRAG en chino | Execution Accuracy | 79,17% | 76,67% | 56,67% |
| Trampa de dirección asimétrica | Execution Accuracy | 60,00% | 50,00% | 38,33% |
| Rechazo anti-alucinación | F1 | 88,00% | 0,00% | 88,89% |
| Neo4j 2025v1 (esquema + dirección) | Valid Rate | 95,40% | 94,80% | 65,40% |
| Cumplimiento JSON estricto | Accuracy | 99,33% | 0,00% | 100,00% |
| Latencia p95 | ms | 2105 | 4081 | 3135 |
| AST openCypher válido (standalone) | Valid Rate | 98,20% | no disponible | no disponible |
| F1 estructural Cypher | F1 | 90,64% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con cuantización Q4_K_M y 4-5 GB con Q8_0, según el rango de pesos de 2,33 a 3,99 GB indicado por el autor.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070); para mayor throughput, A100 o H100 en despliegues por lotes.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más de VRAM; también puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/xiain/SwiftCypher-4B-GGUF:Q4_K_M`), y endpoints compatibles; no se documenta soporte explícito de vLLM o TGI en la información disponible.
- Latencia: p95 declarada de 2105 ms en la evaluación del autor, un 48,4% inferior a la del modelo oficial de Neo4j según sus propias mediciones.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento declarado |
|---|---|---|---|---|---|
| SwiftCypher-4B | 4,02 B | no disponible | Apache 2.0 | Text-to-Cypher bilingüe con guardrail | EX 70,83%; JSON 99,33% |
| Neo4j oficial 4B (2025.04) | ~4 B | no disponible | no disponible | Text-to-Cypher | EX 70,42%; JSON 0,00% |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | Apache 2.0 | Modelo generalista instruct | EX 51,67%; JSON 100% |
| Qwen2.5-Coder-3B-Instruct | 3 B | no disponible | Apache 2.0 | Generación de código general | no disponible en esta ficha |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- El modelo solo soporta inglés y chino; no se documenta rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no disponible en la información proporcionada, lo que impide planificar su uso con esquemas de grafo extensos.
- El rendimiento en la trampa de dirección asimétrica es del 60%, lo que indica que la direccionalidad de relaciones sigue siendo un punto débil incluso con el guardrail.
- El rechazo anti-alucinación (F1 88%) es ligeramente inferior al del modelo base (88,89%), aunque el autor lo presenta como ventaja frente al especialista de Neo4j, que no rechaza en ningún caso.
- La evaluación se apoya en un guardrail externo determinista; el rendimiento "standalone" del modelo sin ese sistema puede ser inferior.
- Riesgo de alucinación en esquemas muy grandes o incompletos pese al entrenamiento específico de rechazo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 debe cumplir también su propia licencia.
- No se documentan sesgos específicos; al ser un modelo especializado en un dominio técnico, el riesgo de sesgo social es bajo, pero persiste el de sesgo hacia los esquemas de entrenamiento.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/xiain/SwiftCypher-4B-GGUF
- Adaptador LoRA: https://huggingface.co/xiain/SwiftCypher-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio GitHub: https://github.com/2422725977/swift-cypher
- Demo interactiva: https://huggingface.co/spaces/xiain/targeted-slms-playground
- Benchmarks: https://huggingface.co/spaces/xiain/targeted-slm-benchmarks
- Dataset de evaluación: https://huggingface.co/datasets/xiain/SwiftCypher-Kuzu-Live-300
- Dataset Neo4j: https://huggingface.co/datasets/neo4j/text2cypher-2025v1
