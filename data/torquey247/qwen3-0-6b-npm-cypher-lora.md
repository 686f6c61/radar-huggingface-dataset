# Torquey247/qwen3-0.6b-npm-cypher-lora

## Resumen

Qwen3-0.6B npm dependency Cypher LoRA es un adaptador LoRA de bajo rango (rank 8) entrenado sobre el modelo base `mlx-community/Qwen3-0.6B-4bit`, una version cuantizada a 4 bits del modelo Qwen3 de 0,6 mil millones de parametros de Alibaba. Lo desarrolla el usuario Torquey247 y su proposito es muy concreto: traducir preguntas en ingles sobre dependencias de paquetes npm a consultas Cypher de solo lectura para Neo4j. No es un modelo generalista, sino un ajuste de dominio que solo tiene sentido junto con el esquema de grafo del proyecto.

El adaptador se distribuye en formato MLX (pensado para Apple Silicon) y se ha probado tambien en llama.cpp mediante un adaptador GGUF exportado. El entrenamiento final se realizo sobre 340 filas de entrenamiento y 20 de validacion, con 60 actualizaciones a batch size 1, partiendo de un adaptador de dominio previo entrenado con el dataset Neo4j Text2Cypher 2024. La relevancia es acotada: demuestra un flujo completo de text-to-cypher sobre un grafo de dependencias npm, pero sus propios resultados de evaluacion son modestos y el autor recomienda tratar la salida como vista previa.

El modelo hereda la licencia Apache 2.0 del base y no publica informacion sobre idiomas soportados ni sobre el numero de parametros del adaptador. Su tamano de repositorio es practicamente nulo (0,0 GB), coherente con un adaptador LoRA de rango bajo sobre un modelo de 0,6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA de rango 8 sobre las ultimas 8 capas |
| Parametros totales | 0,6 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base en 4 bits (MLX); adaptador GGUF probado con base Q4_K_M en llama.cpp |
| Idiomas soportados | no disponible (las preguntas de entrenamiento y evaluacion estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador MLX (con script de ensamblado) y adaptador GGUF exportado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El LoRA tiene rango 8 y se inserta sobre las ultimas 8 capas del modelo base, que se mantiene congelado. El entrenamiento final se ejecuto con el base MLX expandido a FP32 en RAM sobre CPU Linux, usando el optimizador Adam con tasa de aprendizaje 0,00015, 340 filas de entrenamiento, 20 de validacion y 60 actualizaciones con batch size 1. El adaptador parte de un ajuste de dominio previo inicializado con un LoRA entrenado sobre el dataset Neo4j Text2Cypher 2024, de modo que el entrenamiento final solo cubre la especializacion en el esquema de dependencias npm.

Los datos del grafo provienen de Google Open Source Insights (deps.dev) bajo licencia CC BY 4.0, y el dataset final esta publicado en el Hub. El adaptador se distribuye en partes que un script (`assemble_adapter.py`) descarga y verifica; el SHA-256 del adaptador es `615d3b97cf67c4e78dac02eb29b5d244bc41f31746df476b2d901338c992d9fe`. No se documentan innovaciones de decodificacion especulativa ni tecnicas de atencion alternativa; el interes tecnico esta en el pipeline de especializacion y en la exportacion a GGUF para servir con llama.cpp.

## Capacidades

- Generacion de consultas Cypher de solo lectura a partir de preguntas en ingles sobre dependencias npm.
- Traduccion de preguntas de conteo y de listado (por ejemplo, paquetes alcanzables en un numero de saltos) al esquema de grafo del proyecto.
- Uso de un esquema de dependencias proporcionado en el prompt como unica fuente de verdad para la generacion.
- Modo sin razonamiento explicito: el ejemplo de uso desactiva el pensamiento del modelo base (`enable_thinking=False`); no se documenta soporte de etiquetas think en el adaptador.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingues mas alla del ingles de los ejemplos.

## Casos de uso

- Exploracion de grafos de dependencias npm: un ingeniero pregunta en lenguaje natural cuantos paquetes distintos son alcanzables en seis saltos desde `chalk@4.1.2` y el adaptador genera la consulta Cypher para lanzarla contra Neo4j.
- Auditoria de cadena de suministro: generar consultas que localicen dependencias transitivas de un paquete concreto para revisar su superficie de riesgo antes de una actualizacion.
- Asistente interno de consultas para equipos de plataforma: integrar el adaptador en una herramienta que traduzca preguntas de desarrolladores a Cypher sobre el grafo de deps.dev, con revision humana antes de ejecutar.
- Generacion de borradores en pipelines de documentacion: producir consultas de ejemplo para documentar el esquema de dependencias y validarlas contra Neo4j 5.26.0 en modo solo lectura.
- Prototipado de interfaces text-to-cypher: servir como base para experimentar con tecnicas de recuperacion de esquema y evaluacion de exactitud en dominios de grafos.
- Educacion y demos: mostrar en talleres como un LoRA de rango 8 sobre un modelo de 0,6B puede especializarse en un esquema concreto con muy pocos datos.
- Pruebas de despliegue en local: ejecutar el adaptador con mlx-lm en Apple Silicon o con llama.cpp y el adaptador GGUF en equipos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre preguntas npm retenidas, con base Q4_K_M, llama.cpp b13006 y Neo4j 5.26.0 en modo solo lectura:

| Preguntas npm retenidas | Adaptador de dominio inicial | Adaptador de 12 actualizaciones | Adaptador publicado (60 actualizaciones) |
|---|---:|---:|---:|
| Filas de resultado correctas en Neo4j | 8/20 | 10/20 | 13/20 |
| Consultas de listado | 8/10 | 7/10 | 10/10 |
| Consultas de conteo | 0/10 | 3/10 | 3/10 |

Prueba adicional cruzada de esquema (Mind the Query, EMNLP 2025):

| Prueba | Adaptador publicado | Modelo sin ajustar |
|---|---:|---:|
| Smoke test cross-schema | 0/12 | 0/12 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el base en 4 bits ocupa del orden de 0,5 GB, mas el adaptador. No se publican cifras oficiales.
- GPU recomendadas: no se especifican; al ser un modelo de 0,6B en 4 bits, cabe en practicamente cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, incluidas GPUs de gama baja y entornos integrados; el flujo principal usa MLX en Apple Silicon.
- Opciones de despliegue: mlx-lm (flujo documentado), llama.cpp b13006 con adaptador GGUF exportado, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B npm Cypher LoRA (este) | 0,6B + LoRA rango 8 | no disponible | Text-to-cypher para dependencias npm | Apache 2.0 | Hugging Face (adaptador MLX/GGUF) |
| Qwen3-0.6B base | 0,6B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Adaptador de dominio Neo4j Text2Cypher 2024 | 0,6B + LoRA | no disponible | Text-to-cypher generico | no disponible | Hugging Face (dataset y adaptador referenciados) |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Exactitud limitada: el adaptador publicado acierta 13 de 20 filas de resultado en su propia evaluacion y solo 3 de 10 consultas de conteo; no debe usarse sin validacion.
- Fallo total en esquemas distintos: obtiene 0/12 en la prueba cruzada Mind the Query, igual que el modelo sin ajustar, por lo que no generaliza fuera del esquema de dependencias npm.
- Dependencia del esquema: requiere el archivo `dependency-schema.txt` del proyecto; sin el, la generacion no es fiable.
- Solo ingles: los ejemplos y el entrenamiento estan en ingles; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion: puede inventar propiedades o relaciones no presentes en el esquema; el autor recomienda usar la salida como vista previa y ejecutar solo en modo de lectura.
- Datos de entrenamiento muy reducidos (340 filas, 60 actualizaciones), lo que limita la robustez.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de deps.dev tienen sus propias condiciones (deps.dev bajo CC BY 4.0) que deben respetarse.
- Sin informacion sobre sesgos, contexto maximo ni latencia; no apto para produccion sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Torquey247/qwen3-0.6b-npm-cypher-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Torquey247/npm-dependency-text-to-cypher
- Modelo base: https://huggingface.co/mlx-community/Qwen3-0.6B-4bit
- Dataset Neo4j Text2Cypher 2024: https://huggingface.co/datasets/neo4j/text2cypher-2024v1
- Guia de serving y conversion a GGUF: https://github.com/hari-247/NLP-to-Cypher-Query/blob/main/docs/SETUP.md
- Paper Mind the Query (EMNLP 2025): https://aclanthology.org/2025.emnlp-industry.133/
- Documentacion de la API de deps.dev: https://docs.deps.dev/api/v3/#data
